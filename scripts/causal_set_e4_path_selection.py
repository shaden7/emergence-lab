"""Issue #37 causal-set arm: E4 path-selection test (hypothesis H_P).

Preregistration: docs/ISSUE37_CAUSAL_SET_E4_PATH_SELECTION_PREREG_20261213.md (frozen
sections 1-7 before any seed of namespace [20261212, 37, 8, rep] is drawn).
Builds on E3 (docs/ISSUE37_CAUSAL_SET_E3_VERTEX_COUNT_PREREG_20261212.md, sections 9-10).

Same sprinkling, antichain, side-safety and vertex count as E3: flat 2+1 Minkowski slab
[0, T) x [-L/2, L/2)^2, rho = 1, T = 20, L = 60; A = all minimal elements; for every
antichain pair the minimum of V_v(c) = |Fut(A) & Past(c)| + 1 over common-future elements
c; d~ = 2 (V / zeta3)^(1/3); edge iff kept (some minimum witness side-safe) and d~ < 24.
The vertex minimum is the exclusive minimum + 1 with the same witnesses (E3 tests), so
only the exclusive minimum is computed.

On ONE fixed edge set (the vertex-count graph) the path metric is computed for three
weightings of the same edges:

  vertex   weight d~_e                                  (E3 replication)
  exact    weight s_e (Euclidean edge length)            (positive control: d >= s)
  perm_p   weight s_e + e_pi(e), residual e = d~ - s permuted among all edges in the same
           1-unit s-bin, p = 0, 1, 2 (seed [.., rep, 1, p])   (marginal-noise null)

The permuted weighting keeps each bin's marginal law of d~ - s but destroys any relation of
an edge's error to geometry, shared endpoints or neighbouring edges.

Chunk contract (docs/BATCH_RUNS.md): one work item = one replicate; seeds are per item.

Usage:
  python scripts/causal_set_e4_path_selection.py --chunk-index i --chunk-count n --out DIR
      [--timing] [--reps R] [--T 20 --T-a 16 --L 60]   (geometry overrides: tests only)
  python scripts/causal_set_e4_path_selection.py --summarize DIR [DIR ...] --out DIR
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import resource
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from scipy import integrate
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

from emergence_lab.batch_spec import chunk_slice
from emergence_lab.causal_set_scalable import (
    PoissonDrawExceedsLimit,
    minimal_antichain_packed,
    minkowski_slab_relation_packed,
    poisson_sprinkle_minkowski_slab_scalable,
    side_safe_elements,
    suspended_volumes_packed,
)

NAMESPACE = [20261212, 37, 8]
TIMING_TAG = 999
RHO = 1.0
ZETA3 = math.pi / 3.0
T_FROZEN, T_A_FROZEN, L_FROZEN = 20.0, 16.0, 60.0
REPS_FROZEN = 10
ELL = 24.0
SIDE_MARGIN = ELL / 2.0                 # core: |x|, |y| <= L/2 - 12
BAND = (12.0, 36.0)                     # primary d/s band [ELL/2, 1.5 ELL]
SUB_BANDS = ((12.0, 24.0), (24.0, 36.0))
SBIN_W = 2.0
S_TOP = 36.0                            # bins of width 2 on [0, 36) plus one overflow bin
N_SBINS = int(S_TOP / SBIN_W) + 1
MAX_ELEMENTS = 90000                    # P(Poisson(72000) > 90000) is negligible; refusal recorded
WEIGHTINGS = ("vertex", "exact", "perm")
N_PERM = 3
PERM_TAG = 1
PBIN_W = 1.0                            # permutation bins of width 1 in s
EDGE_BAND = (12.0, 24.0)                # direct-edge statistic band (descriptive)
TOP_GATE_MAX = 0.01
D1B_BAND = (0.95, 1.05)                 # E1 D1(b) band (descriptive only in E4)
TOL_P = 0.03                            # MARGINAL-SUFFICIENT band for Delta_P = M_perm - M_vertex
EXACT_MAX = 1.02                        # positive control: every M_exact <= 1.02
HP_PRED = 0.95                          # H_P secondary prediction: median M_perm <= 0.95
MAX_HOPS = 64
TOL = 1e-9
BIG = np.iinfo(np.int32).max
BLOCK = 256


def dtilde(v) -> np.ndarray:
    return 2.0 * np.cbrt(np.asarray(v, dtype=float) / ZETA3)


def sbin_index(s: np.ndarray) -> np.ndarray:
    return np.minimum((np.asarray(s) / SBIN_W).astype(np.int64), N_SBINS - 1)


def expected_safe_minimal(T: float, L: float) -> float:
    upper = min(T, L / 2.0)
    val, _ = integrate.quad(lambda t: (L - 2 * t) ** 2 * math.exp(-RHO * math.pi * t ** 3 / 3),
                            0.0, upper, epsabs=1e-10, epsrel=1e-12, limit=200)
    return RHO * val


# ------------------------------------------------------------------ measurement
def group_order(points: np.ndarray, safe: np.ndarray, T_a: float):
    """Permutation putting points in column groups g0..g3 and the group bounds.

    g0: t < T_a, side-safe; g1: t < T_a, unsafe; g2: t >= T_a, safe; g3: t >= T_a, unsafe.
    """
    grp = 2 * (points[:, 0] >= T_a).astype(np.int64) + (~safe).astype(np.int64)
    perm = np.argsort(grp, kind="stable")
    bounds = np.searchsorted(grp[perm], np.arange(5))
    return perm, bounds


def fused_pair_minima(rel, a: np.ndarray, vols: list[np.ndarray], bounds: np.ndarray):
    """For all antichain pairs (positions i < j): minimum volume per convention and group.

    Returns (ii, jj, mins) with mins of shape (n_pairs, n_conv, 4), int32, BIG = empty.
    """
    na = a.size
    n_pairs = na * (na - 1) // 2
    ii = np.empty(n_pairs, dtype=np.int32)
    jj = np.empty(n_pairs, dtype=np.int32)
    mins = np.full((n_pairs, len(vols), 4), BIG, dtype=np.int32)
    v32 = [np.asarray(v, dtype=np.int32)[None, :] for v in vols]
    pos = 0
    for i in range(na - 1):
        row_p = rel.rows[a[i]]
        for k0 in range(i + 1, na, BLOCK):
            js = np.arange(k0, min(na, k0 + BLOCK))
            common = np.unpackbits(rel.rows[a[js]] & row_p, axis=1, count=rel.n,
                                   bitorder="little").astype(np.bool_)
            m = js.size
            ii[pos:pos + m] = i
            jj[pos:pos + m] = js
            for c, v in enumerate(v32):
                w = np.where(common, v, BIG)
                for g in range(4):
                    lo, hi = bounds[g], bounds[g + 1]
                    if hi > lo:
                        mins[pos:pos + m, c, g] = w[:, lo:hi].min(axis=1)
            pos += m
    assert pos == n_pairs
    return ii, jj, mins


def edges_from_minima(gmins: np.ndarray, truncated: bool):
    """(V, kept) from the four group minima of one convention.

    Full slab: safe = min(g0, g2), unsafe = min(g1, g3). Truncated (t < T_a): g0, g1.
    kept iff a common future exists and some minimum-volume witness is side-safe.
    """
    if truncated:
        vs, vu = gmins[:, 0], gmins[:, 1]
    else:
        vs, vu = np.minimum(gmins[:, 0], gmins[:, 2]), np.minimum(gmins[:, 1], gmins[:, 3])
    V = np.minimum(vs, vu)
    kept = (vs < BIG) & (vs <= vu)
    return V, kept


def permuted_residuals(s_e: np.ndarray, e_e: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Residuals e = d~ - s permuted uniformly at random among edges in the same PBIN_W-wide s-bin."""
    pb = np.floor(s_e / PBIN_W).astype(np.int64)
    order = np.argsort(pb, kind="stable")
    bounds = np.flatnonzero(np.diff(pb[order])) + 1
    out = np.empty_like(e_e)
    for idx in np.split(order, bounds):
        out[idx] = e_e[idx[rng.permutation(idx.size)]]
    return out


def hop_counts(pred: np.ndarray, sources: np.ndarray) -> np.ndarray:
    """Number of edges on each shortest path from the Dijkstra predecessor matrix (-1 = none)."""
    n_src, n = pred.shape
    h = np.full((n_src, n), -1, dtype=np.int64)
    h[np.arange(n_src), sources] = 0
    rows = np.arange(n_src)[:, None]
    for _ in range(MAX_HOPS):
        ok = pred >= 0
        parent = np.where(ok, h[rows, np.where(ok, pred, 0)], -1)
        new = np.where(ok & (parent >= 0), parent + 1, h)
        if np.array_equal(new, h):
            break
        h = new
    else:
        raise AssertionError("hop counts did not converge within MAX_HOPS")
    return h


def path_stats(g, core_ids: np.ndarray, xy: np.ndarray, hops: bool = False) -> dict:
    """Median d/s and quantiles in the band and sub-bands for core-core pairs."""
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
    stats = {}
    for lab, (lo, hi) in [("band", BAND)] + [(f"{lo:g}-{hi:g}", (lo, hi)) for lo, hi in SUB_BANDS]:
        sel = (sv >= lo) & (sv <= hi) if lab == "band" or hi == BAND[1] else (sv >= lo) & (sv < hi)
        r = dv[sel] / sv[sel]
        stats[lab] = {"n": int(r.size), "unreachable": int(np.sum(~np.isfinite(r))),
                      "zero": int(np.sum(r == 0)), "below_one": int(np.sum(r < 1.0 - 1e-12)),
                      "median": float(np.median(r)) if r.size else None,
                      "q": ({q: float(np.quantile(r, float(q))) for q in ("0.05", "0.25", "0.75", "0.95")}
                            if r.size else None)}
    if hops:
        H = hop_counts(pred, core_ids)[:, core_ids][iu]
        sel = (sv >= BAND[0]) & (sv <= BAND[1]) & fin
        hb = H[sel]
        stats["hops_band"] = {"median": float(np.median(hb)) if hb.size else None,
                              "mean": float(hb.mean()) if hb.size else None,
                              "hist": np.bincount(hb, minlength=1).tolist() if hb.size else []}
        stats["hops_by_sbin"] = []
        sb = sbin_index(sv)
        for k in range(N_SBINS):
            m = (sb == k) & fin
            stats["hops_by_sbin"].append(float(np.median(H[m])) if m.any() else None)
    return stats


def measure(points: np.ndarray, T: float, T_a: float, L: float, perm_seed: list[int]) -> dict:
    safe0 = side_safe_elements(points, time_extent=T, x_extent=L, y_extent=L,
                               max_elements=MAX_ELEMENTS)
    perm, bounds = group_order(points, safe0, T_a)
    pts = points[perm]
    safe = safe0[perm]
    t0 = time.time()
    rel = minkowski_slab_relation_packed(pts, max_elements=MAX_ELEMENTS)
    t_rel = time.time() - t0
    a = minimal_antichain_packed(rel)
    if np.any(pts[a, 0] >= T_a):
        raise AssertionError("a minimal element lies at t >= T_a; truncation identity fails")
    vol_x = suspended_volumes_packed(rel, a)
    t0 = time.time()
    ii, jj, mins = fused_pair_minima(rel, a, [vol_x], bounds)
    t_wit = time.time() - t0
    del rel
    xy = pts[a][:, 1:3]
    s = np.hypot(*(xy[ii] - xy[jj]).T)
    half = L / 2.0 - SIDE_MARGIN
    core = (np.abs(xy[:, 0]) <= half) & (np.abs(xy[:, 1]) <= half)
    core_pair = core[ii] & core[jj]
    b = sbin_index(s)
    row = {"N": int(points.shape[0]), "n_A": int(a.size),
           "n_safe_minimal": int(np.count_nonzero(safe[a])), "n_core": int(core.sum()),
           "pairs": int(s.size), "group_sizes": np.diff(bounds).tolist(),
           "wall_relation_s": t_rel, "wall_witness_s": t_wit}
    core_ids = np.flatnonzero(core)
    na = a.size
    t0 = time.time()
    # vertex count = exclusive minimum + 1 (same witnesses, same kept class)
    Vx, kept = edges_from_minima(mins[:, 0, :], truncated=False)
    Vxt, kept_t = edges_from_minima(mins[:, 0, :], truncated=True)
    del mins
    dt = np.where(Vx < BIG, dtilde(Vx.astype(np.int64) + 1), np.inf)
    dtt = np.where(Vxt < BIG, dtilde(Vxt.astype(np.int64) + 1), np.inf)
    edge = kept & (dt < ELL)
    edge_t = kept_t & (dtt < ELL)
    with np.errstate(invalid="ignore"):
        changed = (edge != edge_t) | (edge & edge_t & (np.abs(dt - dtt) > TOL))
    if np.any(s[edge] <= 0):
        raise AssertionError("coincident antichain elements")
    nocf = Vx >= BIG
    row["edges"] = int(edge.sum())
    row["edges_trunc"] = int(edge_t.sum())
    row["max_edge_s"] = float(s[edge].max()) if edge.any() else None
    row["per_bin"] = []
    ratio_all = dt / np.where(s > 0, s, np.inf)
    for k in range(N_SBINS):
        m = b == k
        km = m & kept
        me = m & edge
        mc = m & core_pair
        re = ratio_all[me]
        row["per_bin"].append({
            "n": int(m.sum()), "nocf": int(np.sum(m & nocf)),
            "side": int(np.sum(m & ~nocf & ~kept)), "kept": int(km.sum()), "edges": int(me.sum()),
            "dtilde_minus_s_median": float(np.median(dt[km] - s[km])) if km.any() else None,
            "edge_ratio_q": ({q: float(np.quantile(re, float(q))) for q in ("0.05", "0.25", "0.5")}
                             if re.size else None),
            "core_n": int(mc.sum()), "core_edges": int(np.sum(mc & edge)),
            "core_edge_changed_trunc": int(np.sum(mc & changed)),
        })
    eb = edge & core_pair & (s >= EDGE_BAND[0]) & (s < EDGE_BAND[1])
    rb = ratio_all[eb]
    row["edge_level"] = {"n": int(rb.size), "median": float(np.median(rb)) if rb.size else None,
                         "q": ({q: float(np.quantile(rb, float(q))) for q in ("0.05", "0.25", "0.75", "0.95")}
                               if rb.size else None),
                         "core_band_pairs_with_edge": int(eb.sum())}
    ie, je, se, de = ii[edge], jj[edge], s[edge], dt[edge]

    def graph(w):
        g = coo_matrix((np.concatenate([w, w]), (np.concatenate([ie, je]), np.concatenate([je, ie]))),
                       shape=(na, na)).tocsr()
        if g.nnz != 2 * w.size:
            raise AssertionError("edge count mismatch: zero-weight edges dropped or duplicated")
        return g

    row["w"] = {"vertex": path_stats(graph(de), core_ids, xy, hops=True),
                "exact": path_stats(graph(se), core_ids, xy)}
    if row["w"]["exact"]["band"]["below_one"]:
        raise AssertionError("Euclidean-weight path shorter than Euclidean distance")
    res = de - se
    perms = []
    for p in range(N_PERM):
        rng = np.random.default_rng(np.random.SeedSequence(perm_seed + [PERM_TAG, p]))
        wp = se + permuted_residuals(se, res, rng)
        if np.any(wp <= 0):       # cannot happen: d~ >= 1.97 and bins are 1 wide
            raise AssertionError("non-positive permuted weight")
        perms.append(path_stats(graph(wp), core_ids, xy))
    row["w"]["perm"] = perms
    row["M_perm"] = float(np.mean([q["band"]["median"] for q in perms]))
    row["wall_graph_s"] = time.time() - t0
    return row


def run_reps(reps: range, timing: bool, T: float, T_a: float, L: float, out: Path) -> list[dict]:
    rows = []
    for rep in reps:
        ns = NAMESPACE + ([TIMING_TAG] if timing else []) + [rep]
        rng = np.random.default_rng(np.random.SeedSequence(ns))
        ts = time.time()
        try:
            pts = poisson_sprinkle_minkowski_slab_scalable(
                rng, density=RHO, time_extent=T, x_extent=L, y_extent=L, max_elements=MAX_ELEMENTS)
        except PoissonDrawExceedsLimit as exc:
            row = {"rep": rep, "seed": ns, "status": "refused", "N": exc.sampled_count}
        else:
            row = measure(pts, T, T_a, L, ns)
            row.update({"rep": rep, "seed": ns, "status": "ok", "wall_s": time.time() - ts,
                        "peak_rss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0})
        (out / f"rep_{rep:03d}.json").write_text(json.dumps(row, indent=1, sort_keys=True) + "\n")
        print("rep", rep, row["status"], "wall", round(row.get("wall_s", 0.0), 1),
              "rss_mb", round(row.get("peak_rss_mb", 0.0)), flush=True)
        rows.append(row)
    return rows


# ------------------------------------------------------------------ frozen analysis
def _z(values: list[float], expect: float) -> float | None:
    x = np.asarray(values, dtype=float)
    if x.size < 2 or x.std(ddof=1) == 0:
        return None
    return float((x.mean() - expect) / (x.std(ddof=1) / math.sqrt(x.size)))


def _ci(x: list[float]):
    v = sorted(x)
    return (v[1], v[-2]) if len(v) == 10 else None     # order statistics x(2), x(9) for n = 10


def _med(x: list) -> float | None:
    v = [u for u in x if u is not None]
    return float(np.median(v)) if v else None


def summarize(rows: list[dict], T: float, L: float, n_expected: int) -> dict:
    ok = sorted((r for r in rows if r.get("status") == "ok"), key=lambda r: r["rep"])
    out = {"n_rows": len(rows), "n_ok": len(ok), "n_refused": sum(r.get("status") == "refused" for r in rows),
           "reps": [r["rep"] for r in ok]}
    if len(ok) != n_expected or sorted(r["rep"] for r in rows) != list(range(n_expected)):
        out["verdict"] = "INCOMPLETE"
        return out
    zN = _z([r["N"] for r in ok], RHO * T * L * L)
    zS = _z([r["n_safe_minimal"] for r in ok], expected_safe_minimal(T, L))
    out["controls"] = {"N": zN, "n_safe_minimal": zS,
                       "pass": zN is not None and zS is not None and abs(zN) < 3 and abs(zS) < 3}
    if not out["controls"]["pass"]:
        out["verdict"] = "CONTROL-FAIL"
        return out
    bins = []
    for k in range(N_SBINS):
        ce = sum(r["per_bin"][k]["core_edges"] for r in ok)
        ch = sum(r["per_bin"][k]["core_edge_changed_trunc"] for r in ok)
        cn = sum(r["per_bin"][k]["core_n"] for r in ok)
        bins.append({"core_n": cn, "core_edges": ce, "changed": ch, "frac": ch / cn if cn else 0.0})
    out["top_gate"] = {"bins": bins, "pass": all(bb["frac"] <= TOP_GATE_MAX for bb in bins if bb["core_edges"] > 0)}
    M = {"vertex": [r["w"]["vertex"]["band"]["median"] for r in ok],
         "exact": [r["w"]["exact"]["band"]["median"] for r in ok],
         "perm": [r["M_perm"] for r in ok]}
    out["M"] = M
    dP = [p - v for p, v in zip(M["perm"], M["vertex"])]
    ci = _ci(dP)
    out["primary"] = {"delta_perm_minus_vertex": dP, "median": float(np.median(dP)), "ci_x2_x9": ci}
    out["positive_control"] = {"max_M_exact": max(M["exact"]), "pass": max(M["exact"]) <= EXACT_MAX}
    mp = float(np.median(M["perm"]))
    out["secondary"] = {
        "median_M_vertex": float(np.median(M["vertex"])), "ci_M_vertex": _ci(M["vertex"]),
        "median_M_perm": mp, "ci_M_perm": _ci(M["perm"]),
        "hp_prediction_met": bool(mp <= HP_PRED),
        "median_M_exact": float(np.median(M["exact"])),
        "edge_level_median": _med([r["edge_level"]["median"] for r in ok]),
        "median_hops_band": _med([r["w"]["vertex"]["hops_band"]["median"] for r in ok]),
    }
    if not out["top_gate"]["pass"]:
        out["verdict"] = "TOP-LIMITED"
    elif not out["positive_control"]["pass"]:
        out["verdict"] = "DETOUR-LIMITED"
    elif ci is not None and -TOL_P - TOL <= ci[0] and ci[1] <= TOL_P + TOL:   # TOL: float rounding only
        out["verdict"] = "MARGINAL-SUFFICIENT"
    elif ci is not None and ci[0] > TOL_P + TOL:
        out["verdict"] = "CORRELATION-COMPRESSES"
    elif ci is not None and ci[1] < -TOL_P - TOL:
        out["verdict"] = "CORRELATION-RELIEVES"
    else:
        out["verdict"] = "INCONCLUSIVE"
    return out


# ------------------------------------------------------------------ CLI
def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--chunk-index", type=int)
    ap.add_argument("--chunk-count", type=int)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--timing", action="store_true", help="timing namespace [.., 999, rep]")
    ap.add_argument("--reps", type=int, default=REPS_FROZEN)
    ap.add_argument("--T", type=float, default=T_FROZEN)
    ap.add_argument("--T-a", type=float, default=T_A_FROZEN)
    ap.add_argument("--L", type=float, default=L_FROZEN)
    ap.add_argument("--summarize", nargs="+", type=Path, default=None)
    a = ap.parse_args(argv)
    frozen = (a.T, a.T_a, a.L, a.reps) == (T_FROZEN, T_A_FROZEN, L_FROZEN, REPS_FROZEN)
    if not a.timing and not frozen:
        print("refusing: non-frozen geometry requires --timing (seed namespace 999)", file=sys.stderr)
        return 2
    a.out.mkdir(parents=True, exist_ok=True)
    root = Path(__file__).resolve().parents[1]
    if a.summarize:
        rows = [json.loads(p.read_text()) for d in a.summarize for p in sorted(d.rglob("rep_*.json"))]
        summ = summarize(rows, a.T, a.L, a.reps)
        summ["timing_only"] = bool(a.timing)
        (a.out / "summary.json").write_text(json.dumps(summ, indent=1, sort_keys=True) + "\n")
        print(json.dumps({k: summ.get(k) for k in ("verdict", "primary", "controls")}, default=str))
        return 0
    if a.chunk_index is None or a.chunk_count is None:
        ap.error("--chunk-index and --chunk-count are required unless --summarize is given")
    t0 = time.time()
    reps = chunk_slice(a.reps, a.chunk_index, a.chunk_count)
    rows = run_reps(reps, a.timing, a.T, a.T_a, a.L, a.out)
    rev = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True,
                         check=False).stdout.strip()
    ru = resource.getrusage(resource.RUSAGE_SELF)
    manifest = {
        "code_revision": rev, "script_sha256": sha256(Path(__file__).resolve()),
        "scalable_sha256": sha256(root / "src/emergence_lab/causal_set_scalable.py"),
        "python": sys.version, "numpy": np.__version__, "scipy": __import__("scipy").__version__,
        "platform": platform.platform(), "nproc": __import__("os").cpu_count(),
        "seed_namespace": NAMESPACE + ([TIMING_TAG] if a.timing else []),
        "geometry": {"T": a.T, "T_a": a.T_a, "L": a.L, "rho": RHO, "ell": ELL},
        "n_perm": N_PERM, "perm_bin_width": PBIN_W,
        "reps": [reps.start, reps.stop], "chunk": [a.chunk_index, a.chunk_count],
        "wall_s_total": time.time() - t0, "cpu_s_total": ru.ru_utime + ru.ru_stime,
        "peak_rss_mb": ru.ru_maxrss / 1024.0,
        "rows_sha256": {f"rep_{r['rep']:03d}.json": sha256(a.out / f"rep_{r['rep']:03d}.json") for r in rows},
    }
    (a.out / f"manifest_chunk_{a.chunk_index:03d}.json").write_text(
        json.dumps(manifest, indent=1, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
