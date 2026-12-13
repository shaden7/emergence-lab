"""Issue #37 causal-set arm: E5 engineering script (calibration fit, cutoff transport, hop arm).

Design: docs/ISSUE37_CAUSAL_SET_E5_DESIGN_NOTE_20261213.md (reviewed, incl. addendum 5a).
NOT YET PREREGISTERED. Until a reviewed preregistration freezes the arms, thresholds and seed
namespaces, this script runs only in the timing namespace (--timing, tag 999), and timing
rows are REDACTED: they hold engineering fields only (sizes, wall times, peak RSS), never a
distance, ratio or edge statistic. A probe on a hosted runner is therefore value-blind by
construction.

Same sprinkling, antichain, side-safety, vertex count and path metric as E4 (the frozen E4
helpers are imported from scripts/causal_set_e4_path_selection.py, unchanged). The cutoff ell
is a parameter; geometry follows the margin rule of docs/ISSUE37_CAUSAL_SET_TARGET_SCALE_20261212.md:
h = ell/2, T = h + 8, T_a = h + 4 (top-gate truncation), core |x|, |y| <= L/2 - h.

Arms (design proposal, not frozen):
  fit        ell = 24, T = 20, T_a = 16, L = 60, band [12, 36]   (E4 geometry)
  transport  ell = 32, T = 24, T_a = 20, L = 80, band [16, 48]   (design note s3)
  hops       ell = 24, T = 20, T_a = 16, L = 84, band [12, 60]   (addendum 5a: fixed ell, more hops)
  toy        ell = 24, T = 4,  T_a = 3,  L = 40                  (tests only)

Weightings on the vertex-count edge set: vertex (d~) and exact (s, positive control). Added
descriptives over E4: path ratio per hop count, edge-level d~/s quantiles in [ell/2, ell).

Chunk contract (docs/BATCH_RUNS.md): one work item = one (arm, replicate); seeds per item.

Usage:
  python scripts/causal_set_e5_transport.py --timing --arms transport hops --reps 1 \
      --chunk-index i --chunk-count n --out DIR
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import platform
import resource
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

from emergence_lab.batch_spec import chunk_slice
from emergence_lab.causal_set_scalable import (
    SCALABLE_HARD_MAX_ELEMENTS,
    PoissonDrawExceedsLimit,
    minimal_antichain_packed,
    minkowski_slab_relation_packed,
    poisson_sprinkle_minkowski_slab_scalable,
    side_safe_elements,
    suspended_volumes_packed,
)

_ROOT = Path(__file__).resolve().parents[1]
_E4_PATH = _ROOT / "scripts/causal_set_e4_path_selection.py"
_spec = importlib.util.spec_from_file_location("_e4_frozen", _E4_PATH)
e4 = importlib.util.module_from_spec(_spec)
sys.modules.setdefault("_e4_frozen", e4)
_spec.loader.exec_module(e4)

BASE = [20261212, 37]
TIMING_TAG = 999
RHO = 1.0
SBIN_W = 2.0
TOP_GATE_MAX = e4.TOP_GATE_MAX
TOL = 1e-9
BIG = e4.BIG
PREREGISTERED = False          # set True only by the reviewed preregistration PR

ARMS = {
    # namespaces are proposals: fit 9, transport 10 (design note s3), hops 11 (addendum 5a)
    "fit": {"ns": 9, "ell": 24.0, "T": 20.0, "T_a": 16.0, "L": 60.0,
            "band": (12.0, 36.0), "subs": ((12.0, 24.0), (24.0, 36.0))},
    "transport": {"ns": 10, "ell": 32.0, "T": 24.0, "T_a": 20.0, "L": 80.0,
                  "band": (16.0, 48.0), "subs": ((16.0, 32.0), (32.0, 48.0))},
    "hops": {"ns": 11, "ell": 24.0, "T": 20.0, "T_a": 16.0, "L": 84.0,
             "band": (12.0, 60.0),
             "subs": ((12.0, 24.0), (24.0, 36.0), (36.0, 48.0), (48.0, 60.0), (12.0, 36.0), (36.0, 60.0))},
    "toy": {"ns": 0, "ell": 24.0, "T": 4.0, "T_a": 3.0, "L": 40.0,
            "band": (12.0, 36.0), "subs": ((12.0, 24.0), (24.0, 36.0))},
}
REDACTED_KEYS = ("status", "rep", "arm", "seed", "N", "n_A", "n_safe_minimal", "n_core", "pairs",
                 "max_elements", "group_sizes", "wall_relation_s", "wall_witness_s", "wall_graph_s",
                 "wall_s", "rss_after_relation_mb", "rss_after_witness_mb", "peak_rss_mb")


def arm_geometry(arm: str) -> dict:
    g = dict(ARMS[arm])
    h = g["ell"] / 2.0
    if arm != "toy":
        assert (g["T"], g["T_a"]) == (h + 8.0, h + 4.0), "margin rule"
        assert g["band"][0] == h, "band starts at ell/2"
        assert g["band"][1] == (5.0 * h if arm == "hops" else 3.0 * h), "band ends at 1.5 ell (2.5 ell: hops)"
        assert g["L"] == 2.0 * h + g["band"][1], "L = 2 h + band_hi (margin rule)"
    g["core_half"] = g["L"] / 2.0 - h
    g["n_sbins"] = int(g["band"][1] / SBIN_W) + 1          # width-2 bins on [0, band_hi) + overflow
    mean = RHO * g["T"] * g["L"] ** 2
    g["max_elements"] = int(mean + 10.0 * mean ** 0.5) + 1      # 10 sigma: a refusal is not expected
    assert g["max_elements"] <= SCALABLE_HARD_MAX_ELEMENTS
    return g


def _rss_mb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def sbin_index(s: np.ndarray, n_sbins: int) -> np.ndarray:
    return np.minimum((np.asarray(s) / SBIN_W).astype(np.int64), n_sbins - 1)


def _sel(sv: np.ndarray, lo: float, hi: float, closed_hi: bool) -> np.ndarray:
    return (sv >= lo) & ((sv <= hi) if closed_hi else (sv < hi))


def path_stats(g, core_ids: np.ndarray, xy: np.ndarray, geo: dict, hops: bool = False) -> dict:
    """Median d/s in the band and sub-bands for core-core pairs; optionally per hop count."""
    out = dijkstra(g, indices=core_ids, return_predecessors=hops)
    D, pred = (out if hops else (out, None))
    dc = D[:, core_ids]
    cx = xy[core_ids]
    sc = np.hypot(cx[:, None, 0] - cx[None, :, 0], cx[:, None, 1] - cx[None, :, 1])
    iu = np.triu_indices(core_ids.size, k=1)
    dv, sv = dc[iu], sc[iu]
    dT = dc.T[iu]
    fin = np.isfinite(dv)
    if not (np.array_equal(fin, np.isfinite(dT)) and np.allclose(dv[fin], dT[fin], rtol=0, atol=1e-6)):
        raise AssertionError("path metric not symmetric")
    blo, bhi = geo["band"]
    stats = {}
    # sub-bands are half-open [lo, hi) except closed at the band top and at 36 (= the fit band
    # [12, 36], so the hops arm's "12-36" is directly comparable with the fit arm's band)
    labels = [("band", (blo, bhi), True)] + [
        (f"{lo:g}-{hi:g}", (lo, hi), hi == bhi or (lo, hi) == (12.0, 36.0)) for lo, hi in geo["subs"]]
    for lab, (lo, hi), closed in labels:
        r = dv[_sel(sv, lo, hi, closed)] / sv[_sel(sv, lo, hi, closed)]
        stats[lab] = {"n": int(r.size), "unreachable": int(np.sum(~np.isfinite(r))),
                      "zero": int(np.sum(r == 0)), "below_one": int(np.sum(r < 1.0 - 1e-12)),
                      "median": float(np.median(r)) if r.size else None,
                      "q": ({q: float(np.quantile(r, float(q))) for q in ("0.05", "0.25", "0.75", "0.95")}
                            if r.size else None)}
    if hops:
        H = e4.hop_counts(pred, core_ids)[:, core_ids][iu]
        sel = _sel(sv, blo, bhi, True) & fin
        hb, rb = H[sel], dv[sel] / sv[sel]
        stats["hops_band"] = {"median": float(np.median(hb)) if hb.size else None,
                              "mean": float(hb.mean()) if hb.size else None,
                              "hist": np.bincount(hb, minlength=1).tolist() if hb.size else []}
        stats["ratio_by_hops"] = {int(h): {"n": int(np.sum(hb == h)), "median": float(np.median(rb[hb == h]))}
                                  for h in np.unique(hb)}
    return stats


def measure(points: np.ndarray, geo: dict) -> dict:
    T, T_a, L, ell = geo["T"], geo["T_a"], geo["L"], geo["ell"]
    safe0 = side_safe_elements(points, time_extent=T, x_extent=L, y_extent=L,
                               max_elements=geo["max_elements"])
    perm, bounds = e4.group_order(points, safe0, T_a)
    pts = points[perm]
    safe = safe0[perm]
    del safe0
    t0 = time.time()
    rel = minkowski_slab_relation_packed(pts, max_elements=geo["max_elements"])
    t_rel = time.time() - t0
    rss_rel = _rss_mb()
    a = minimal_antichain_packed(rel)
    if np.any(pts[a, 0] >= T_a):
        raise AssertionError("a minimal element lies at t >= T_a; truncation identity fails")
    vol_x = suspended_volumes_packed(rel, a)
    t0 = time.time()
    ii, jj, mins = e4.fused_pair_minima(rel, a, [vol_x], bounds)
    t_wit = time.time() - t0
    del rel
    rss_wit = _rss_mb()
    xy = pts[a][:, 1:3]
    s = np.hypot(*(xy[ii] - xy[jj]).T)
    half = geo["core_half"]
    core = (np.abs(xy[:, 0]) <= half) & (np.abs(xy[:, 1]) <= half)
    core_pair = core[ii] & core[jj]
    nb = geo["n_sbins"]
    b = sbin_index(s, nb)
    row = {"N": int(points.shape[0]), "n_A": int(a.size), "max_elements": geo["max_elements"],
           "n_safe_minimal": int(np.count_nonzero(safe[a])), "n_core": int(core.sum()),
           "pairs": int(s.size), "group_sizes": np.diff(bounds).tolist(),
           "wall_relation_s": t_rel, "wall_witness_s": t_wit,
           "rss_after_relation_mb": rss_rel, "rss_after_witness_mb": rss_wit}
    core_ids = np.flatnonzero(core)
    na = a.size
    t0 = time.time()
    Vx, kept = e4.edges_from_minima(mins[:, 0, :], truncated=False)
    Vxt, kept_t = e4.edges_from_minima(mins[:, 0, :], truncated=True)
    del mins
    dt = np.where(Vx < BIG, e4.dtilde(Vx.astype(np.int64) + 1), np.inf)
    dtt = np.where(Vxt < BIG, e4.dtilde(Vxt.astype(np.int64) + 1), np.inf)
    edge = kept & (dt < ell)
    edge_t = kept_t & (dtt < ell)
    with np.errstate(invalid="ignore"):
        changed = (edge != edge_t) | (edge & edge_t & (np.abs(dt - dtt) > TOL))
    if np.any(s[edge] <= 0):
        raise AssertionError("coincident antichain elements")
    nocf = Vx >= BIG
    row["edges"] = int(edge.sum())
    row["edges_trunc"] = int(edge_t.sum())
    row["max_edge_s"] = float(s[edge].max()) if edge.any() else None
    ratio_all = dt / np.where(s > 0, s, np.inf)
    row["per_bin"] = []
    for k in range(nb):
        m = b == k
        km, me, mc = m & kept, m & edge, m & core_pair
        row["per_bin"].append({
            "n": int(m.sum()), "nocf": int(np.sum(m & nocf)),
            "side": int(np.sum(m & ~nocf & ~kept)), "kept": int(km.sum()), "edges": int(me.sum()),
            "core_n": int(mc.sum()), "core_edges": int(np.sum(mc & edge)),
            "core_edge_changed_trunc": int(np.sum(mc & changed)),
        })
    eb = edge & core_pair & (s >= ell / 2.0) & (s < ell)
    rb = ratio_all[eb]
    row["edge_level"] = {"band": [ell / 2.0, ell], "n": int(rb.size),
                         "median": float(np.median(rb)) if rb.size else None,
                         "q": ({q: float(np.quantile(rb, float(q))) for q in ("0.05", "0.25", "0.75", "0.95")}
                               if rb.size else None),
                         "iqr_over_median": (float((np.quantile(rb, 0.75) - np.quantile(rb, 0.25)) / np.median(rb))
                                             if rb.size else None)}
    ie, je, se, de = ii[edge], jj[edge], s[edge], dt[edge]

    def graph(w):
        g = coo_matrix((np.concatenate([w, w]), (np.concatenate([ie, je]), np.concatenate([je, ie]))),
                       shape=(na, na)).tocsr()
        if g.nnz != 2 * w.size:
            raise AssertionError("edge count mismatch: zero-weight edges dropped or duplicated")
        return g

    row["w"] = {"vertex": path_stats(graph(de), core_ids, xy, geo, hops=True),
                "exact": path_stats(graph(se), core_ids, xy, geo)}
    if row["w"]["exact"]["band"]["below_one"]:
        raise AssertionError("Euclidean-weight path shorter than Euclidean distance")
    row["wall_graph_s"] = time.time() - t0
    return row


def redact(row: dict) -> dict:
    """Engineering fields only: no distance, ratio, edge or bin statistic survives."""
    return {k: row[k] for k in REDACTED_KEYS if k in row}


def work_items(arms: list[str], reps: int) -> list[tuple[str, int]]:
    return [(arm, rep) for arm in arms for rep in range(reps)]


def run_items(items: list[tuple[str, int]], timing: bool, out: Path) -> list[dict]:
    rows = []
    for arm, rep in items:
        geo = arm_geometry(arm)
        ns = BASE + [geo["ns"]] + ([TIMING_TAG] if timing else []) + [rep]
        rng = np.random.default_rng(np.random.SeedSequence(ns))
        ts = time.time()
        try:
            pts = poisson_sprinkle_minkowski_slab_scalable(
                rng, density=RHO, time_extent=geo["T"], x_extent=geo["L"], y_extent=geo["L"],
                max_elements=geo["max_elements"])
        except PoissonDrawExceedsLimit as exc:
            row = {"status": "refused", "N": exc.sampled_count}
        else:
            row = measure(pts, geo)
            row.update({"status": "ok", "wall_s": time.time() - ts, "peak_rss_mb": _rss_mb()})
        row.update({"arm": arm, "rep": rep, "seed": ns})
        if timing:
            row = redact(row)
        (out / f"row_{arm}_{rep:03d}.json").write_text(json.dumps(row, indent=1, sort_keys=True) + "\n")
        if timing:      # redacted row: engineering fields only
            print(json.dumps(row, sort_keys=True), flush=True)
        else:
            print("arm", arm, "rep", rep, row["status"], "N", row.get("N"), "wall", round(row.get("wall_s", 0.0), 1),
                  "rss_mb", round(row.get("peak_rss_mb", 0.0)), flush=True)
        rows.append(row)
    return rows


# ------------------------------------------------------------------ frozen analysis (proposal until review)
REPS_FROZEN = 10
FROZEN_ARMS = ("fit", "transport", "hops")
TOL_T = 0.03                 # TRANSPORTS band for a ratio of medians: [1 - TOL_T, 1 + TOL_T]
EXACT_MAX = e4.EXACT_MAX     # positive control: every M_exact <= 1.02
HOP_FAR = "36-60"            # hops-arm sub-band beyond the fit band


def _ci(x: list[float]):
    v = sorted(x)
    return (v[1], v[-2]) if len(v) == 10 else None     # order statistics x(2), x(9) for n = 10


def ratio_interval(num: list[float], den: list[float]) -> dict:
    """Ratio of replicate medians with the conservative order-statistic interval.

    [x(2)_num / x(9)_den, x(9)_num / x(2)_den]; each order-statistic interval covers its
    population median with probability 1 - 2 * 11/1024 = 0.9785, so the ratio interval covers
    the ratio of population medians with probability >= 0.9785**2 = 0.957 (independent arms).
    """
    cn, cd = _ci(num), _ci(den)
    out = {"point": float(np.median(num) / np.median(den))}
    out["ci"] = (cn[0] / cd[1], cn[1] / cd[0]) if cn and cd else None
    return out


def ratio_verdict(ci) -> str:
    if ci is None:
        return "INCONCLUSIVE"
    lo, hi = ci
    if 1 - TOL_T - TOL <= lo and hi <= 1 + TOL_T + TOL:     # TOL: float rounding only
        return "TRANSPORTS"
    if lo > 1 + TOL_T + TOL:
        return "DRIFTS-UP"
    if hi < 1 - TOL_T - TOL:
        return "DRIFTS-DOWN"
    return "INCONCLUSIVE"


def arm_checks(ok: list[dict], geo: dict) -> dict:
    zN = e4._z([r["N"] for r in ok], RHO * geo["T"] * geo["L"] ** 2)
    zS = e4._z([r["n_safe_minimal"] for r in ok], e4.expected_safe_minimal(geo["T"], geo["L"]))
    bins = []
    for k in range(geo["n_sbins"]):
        ce = sum(r["per_bin"][k]["core_edges"] for r in ok)
        ch = sum(r["per_bin"][k]["core_edge_changed_trunc"] for r in ok)
        cn = sum(r["per_bin"][k]["core_n"] for r in ok)
        bins.append({"core_n": cn, "core_edges": ce, "changed": ch, "frac": ch / cn if cn else 0.0})
    mex = max(r["w"]["exact"]["band"]["median"] for r in ok)
    return {"controls": {"N": zN, "n_safe_minimal": zS,
                         "pass": zN is not None and zS is not None and abs(zN) < 3 and abs(zS) < 3},
            "top_gate": {"bins": bins,
                         "pass": all(bb["frac"] <= TOP_GATE_MAX for bb in bins if bb["core_edges"] > 0)},
            "positive_control": {"max_M_exact": mex, "pass": mex <= EXACT_MAX}}


def gated(checks: list[dict], ci) -> str:
    if not all(c["controls"]["pass"] for c in checks):
        return "CONTROL-FAIL"
    if not all(c["top_gate"]["pass"] for c in checks):
        return "TOP-LIMITED"
    if not all(c["positive_control"]["pass"] for c in checks):
        return "DETOUR-LIMITED"
    return ratio_verdict(ci)


def summarize(rows: list[dict], n_expected: int = REPS_FROZEN) -> dict:
    out = {"n_rows": len(rows), "n_refused": sum(r.get("status") == "refused" for r in rows)}
    ok = {arm: sorted((r for r in rows if r.get("arm") == arm and r.get("status") == "ok"),
                      key=lambda r: r["rep"]) for arm in FROZEN_ARMS}
    out["n_ok"] = {arm: len(v) for arm, v in ok.items()}
    for arm in FROZEN_ARMS:
        got = sorted(r["rep"] for r in rows if r.get("arm") == arm)
        if len(ok[arm]) != n_expected or got != list(range(n_expected)):
            out["verdict"] = "INCOMPLETE"
            return out
    geo = {arm: arm_geometry(arm) for arm in FROZEN_ARMS}
    chk = {arm: arm_checks(ok[arm], geo[arm]) for arm in FROZEN_ARMS}
    out["checks"] = chk
    med = lambda arm, lab, w="vertex": [r["w"][w][lab]["median"] for r in ok[arm]]
    M_fit = med("fit", "band")
    kappa = 1.0 / float(np.median(M_fit))
    tr = ratio_interval(med("transport", "band"), M_fit)
    hp = ratio_interval(med("hops", HOP_FAR), M_fit)
    out["kappa_24"] = kappa
    out["M"] = {"fit": M_fit, "transport": med("transport", "band"), "hops_far": med("hops", HOP_FAR)}
    out["transport"] = dict(tr, verdict=gated([chk["fit"], chk["transport"]], tr["ci"]),
                            fpp_prediction="DRIFTS-UP")
    out["hops"] = dict(hp, verdict=gated([chk["fit"], chk["hops"]], hp["ci"]), fpp_prediction="DRIFTS-DOWN")
    both = (out["transport"]["verdict"], out["hops"]["verdict"])
    out["kappa_admissible_for_gate1"] = both == ("TRANSPORTS", "TRANSPORTS")
    out["verdict"] = f"transport={both[0]}; hops={both[1]}"
    # descriptive only (no verdict depends on these)
    desc = {}
    for arm in FROZEN_ARMS:
        g = geo[arm]
        subs = {f"{lo:g}-{hi:g}": ratio_interval(med(arm, f"{lo:g}-{hi:g}"), M_fit) for lo, hi in g["subs"]}
        byh = {}
        for r in ok[arm]:
            for h, v in r["w"]["vertex"]["ratio_by_hops"].items():
                byh.setdefault(int(h), []).append(v["median"])
        desc[arm] = {"subband_ratio_to_fit": subs,
                     "median_M_exact": float(np.median(med(arm, "band", "exact"))),
                     "median_hops_band": e4._med([r["w"]["vertex"]["hops_band"]["median"] for r in ok[arm]]),
                     "ratio_by_hops_median_of_medians": {h: float(np.median(v)) for h, v in sorted(byh.items())},
                     "edge_level_median": e4._med([r["edge_level"]["median"] for r in ok[arm]]),
                     "edge_level_iqr_over_median": e4._med([r["edge_level"]["iqr_over_median"] for r in ok[arm]])}
    desc["hops_12_36_vs_fit"] = ratio_interval(med("hops", "12-36"), M_fit)
    out["descriptive"] = desc
    return out


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _mem_total_mb() -> float | None:
    try:
        with open("/proc/meminfo") as fh:
            for line in fh:
                if line.startswith("MemTotal:"):
                    return int(line.split()[1]) / 1024.0
    except OSError:
        pass
    return None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--chunk-index", type=int)
    ap.add_argument("--chunk-count", type=int)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--timing", action="store_true", help="timing namespace [.., ns, 999, rep], redacted rows")
    ap.add_argument("--arms", nargs="+", choices=sorted(ARMS))
    ap.add_argument("--reps", type=int, default=1)
    ap.add_argument("--summarize", nargs="+", type=Path, default=None)
    a = ap.parse_args(argv)
    if a.summarize:
        a.out.mkdir(parents=True, exist_ok=True)
        rows = [json.loads(p.read_text()) for d in a.summarize for p in sorted(d.rglob("row_*.json"))]
        if any(r.get("seed", [None] * 4)[3] == TIMING_TAG for r in rows):
            print("refusing: timing rows are redacted and carry no values", file=sys.stderr)
            return 2
        summ = summarize(rows)
        (a.out / "summary.json").write_text(json.dumps(summ, indent=1, sort_keys=True, default=list) + "\n")
        print(json.dumps({k: summ.get(k) for k in ("verdict", "kappa_admissible_for_gate1")}))
        return 0
    if a.chunk_index is None or a.chunk_count is None or not a.arms:
        ap.error("--chunk-index, --chunk-count and --arms are required unless --summarize is given")
    if not a.timing and not PREREGISTERED:
        print("refusing: E5 is not preregistered; only --timing (namespace tag 999) may run", file=sys.stderr)
        return 2
    if not a.timing and (set(a.arms) != set(FROZEN_ARMS) or a.reps != REPS_FROZEN):
        print("refusing: frozen runs use exactly the arms fit transport hops and 10 replicates", file=sys.stderr)
        return 2
    if not a.timing and "toy" in a.arms:
        print("refusing: the toy arm is timing-only", file=sys.stderr)
        return 2
    a.out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    items = work_items(a.arms, a.reps)
    sl = chunk_slice(len(items), a.chunk_index, a.chunk_count)
    mine = items[sl.start:sl.stop]
    rows = run_items(mine, a.timing, a.out)
    rev = subprocess.run(["git", "rev-parse", "HEAD"], cwd=_ROOT, capture_output=True, text=True,
                         check=False).stdout.strip()
    ru = resource.getrusage(resource.RUSAGE_SELF)
    manifest = {
        "code_revision": rev, "script_sha256": sha256(Path(__file__).resolve()),
        "e4_script_sha256": sha256(_E4_PATH),
        "scalable_sha256": sha256(_ROOT / "src/emergence_lab/causal_set_scalable.py"),
        "python": sys.version, "numpy": np.__version__, "scipy": __import__("scipy").__version__,
        "platform": platform.platform(), "nproc": os.cpu_count(), "mem_total_mb": _mem_total_mb(),
        "timing": bool(a.timing), "redacted": bool(a.timing), "preregistered": PREREGISTERED,
        "items": [list(x) for x in mine], "chunk": [a.chunk_index, a.chunk_count],
        "geometry": {arm: {k: v for k, v in arm_geometry(arm).items()} for arm in sorted(set(a.arms))},
        "wall_s_total": time.time() - t0, "cpu_s_total": ru.ru_utime + ru.ru_stime,
        "peak_rss_mb": ru.ru_maxrss / 1024.0,
        "rows_sha256": {p.name: sha256(p) for p in sorted(a.out.glob("row_*.json"))},
    }
    (a.out / f"manifest_chunk_{a.chunk_index:03d}.json").write_text(
        json.dumps(manifest, indent=1, sort_keys=True, default=list) + "\n")
    return 0 if all(r["status"] == "ok" for r in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
