"""Issue #37 causal-set arm: E6 measurement script (scale-free path calibration, option A).

Design: docs/ISSUE37_CAUSAL_SET_E6_DESIGN_NOTE_20261214.md (reviewed PASS incl. review §7).
Status: ENGINEERING / PREREGISTRATION DRAFT. Nothing here is frozen; no seed of the
proposed science namespaces 12-14 may be drawn before a reviewed preregistration merges.
Timing rows (--timing, tag 999) are REDACTED: engineering fields only (sizes, wall
times, peak RSS), never a distance, ratio, edge or bin statistic, so a probe on a
hosted runner is value-blind by construction.

Same sprinkling, antichain, side-safety, group order, vertex count, edge rule and path
metric as E4/E5 (frozen E4 helpers imported unchanged). The witness inputs come from the
memory-lean exact path ``emergence_lab.causal_set_lean`` (PR #146, byte-identical to the
dense path), with the exact pair cut s < 2T.

Geometry (margin rule of the target-scale note, plus review §7 items 1-2):
  h = ell/2, T = h + 8, T_a = h + 4, L = 5.5 ell, core |x|, |y| <= L/2 - h,
  so L/ell is the same in every arm and the core side 4.5 ell exceeds the largest
  analysed separation s = 4 ell (x = 4) by the margin h.

Arms (proposal; namespaces [20261212, 37, ns, rep]):
  fit        ell = 24, T = 20, T_a = 16, L = 132, ns 12   (form fit on x in [0.5, 2.5])
  heldout    ell = 24, T = 20, T_a = 16, L = 132, ns 13   (same geometry, fresh draws: x in [2.5, 4])
  transport  ell = 32, T = 24, T_a = 20, L = 176, ns 14   (other cutoff, same L/ell)
  toy        ell = 24, T = 4,  T_a = 3,  L = 40,  ns 0    (tests only)

Path statistics are recorded PER PAIR through fine bins in x = s/ell (width XW) that
carry the count, sum of 1/x (effective x of the bin, review §7 item 2) and a histogram of
d/s with resolution R_W; no hop-conditioned quantity enters a fit (review §7 item 3;
hop counts are descriptive only). Core-source Dijkstra runs in chunks, so memory does not
grow with the square of the core size.

Chunk contract (docs/BATCH_RUNS.md): one work item = one (arm, replicate); seeds per item.

Usage:
  python scripts/causal_set_e6_scalefree.py --timing --arms fit transport --reps 1 \
      --chunk-index i --chunk-count n --out DIR
"""
from __future__ import annotations

import argparse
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
from emergence_lab.causal_set_lean import (
    LEAN_HARD_MAX_ELEMENTS,
    fused_pair_minima_lean,
    lean_relation_inputs,
    poisson_sprinkle_lean,
)
from emergence_lab.causal_set_scalable import PoissonDrawExceedsLimit, side_safe_elements

_ROOT = Path(__file__).resolve().parents[1]
_E4_PATH = _ROOT / "scripts/causal_set_e4_path_selection.py"
_spec = importlib.util.spec_from_file_location("_e4_frozen", _E4_PATH)
e4 = importlib.util.module_from_spec(_spec)
sys.modules.setdefault("_e4_frozen", e4)
_spec.loader.exec_module(e4)

BASE = [20261212, 37]
TIMING_TAG = 999
RHO = 1.0
L_OVER_ELL = 5.5
SBIN_W = 2.0                 # per_bin edge-census bins in s (as E4/E5)
XW = 0.05                    # fine x bins on [0, X_HI) plus one overflow bin
X_HI = 4.5
NX = int(round(X_HI / XW)) + 1
R_LO, R_HI, R_W = 0.5, 1.5, 1e-4   # d/s histogram on [R_LO, R_HI) plus underflow and overflow
NR = int(round((R_HI - R_LO) / R_W)) + 2
SRC_CHUNK = 256
# Boundary classes of a pair (review of PR #147, 2026-12-14): b = min over the two endpoints of the
# distance to the nearest side of the slab, L/2 - max(|x|, |y|). The distance to the boundary of a
# square is concave, so b is also the closest approach of the straight segment between the pair.
# Class edges in units of ell; core pairs have b >= h = ell/2, so class 0 is [0.5, 0.75) ell.
BCLASS_EDGES = (0.75, 1.0, 1.5)
NBC = len(BCLASS_EDGES) + 1
TOL = 1e-9
BIG = e4.BIG
PREREGISTERED = True            # PR #147; frozen at merge after later-pass review PASS of e64a090/cce0cf6 (docs/ISSUE37_CAUSAL_SET_E6_SCALEFREE_PREREG_20261214.md)

ARMS = {
    "fit": {"ns": 12, "ell": 24.0},
    "heldout": {"ns": 13, "ell": 24.0},
    "transport": {"ns": 14, "ell": 32.0},
    "toy": {"ns": 0, "ell": 24.0, "T": 4.0, "T_a": 3.0, "L": 40.0},
}
REDACTED_KEYS = ("status", "rep", "arm", "seed", "N", "n_A", "n_safe_minimal", "n_core", "pairs_total",
                 "pairs_computed", "pairs_skipped", "max_elements", "group_sizes", "rows_a_mb",
                 "wall_inputs_s", "wall_witness_s", "wall_graph_s", "wall_s", "rss_after_inputs_mb",
                 "rss_after_witness_mb", "peak_rss_mb", "host")


def arm_geometry(arm: str) -> dict:
    g = dict(ARMS[arm])
    ell = g["ell"]
    h = ell / 2.0
    if arm != "toy":
        g.update({"T": h + 8.0, "T_a": h + 4.0, "L": L_OVER_ELL * ell})
    g["core_half"] = g["L"] / 2.0 - h
    g["n_sbins"] = int(2.0 * g["T"] / SBIN_W) + 1       # width-2 bins on [0, 2T) + overflow
    mean = RHO * g["T"] * g["L"] ** 2
    g["max_elements"] = int(mean + 10.0 * mean ** 0.5) + 1   # 10 sigma: a refusal is not expected
    assert g["max_elements"] <= LEAN_HARD_MAX_ELEMENTS
    if arm != "toy":
        assert 2.0 * g["core_half"] >= 4.0 * ell + h - TOL, "core side >= s(x = 4) + h"
    return g


def _rss_mb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def _progress(stage: str, **fields) -> None:
    """Engineering progress line on stderr (stage, sizes, wall, peak RSS only; never a value)."""
    print(json.dumps({"stage": stage, "peak_rss_mb": round(_rss_mb()), **fields}, sort_keys=True),
          file=sys.stderr, flush=True)


def host() -> dict:
    mem = None
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemTotal:"):
                mem = int(line.split()[1])
    except OSError:
        pass
    try:
        rev = subprocess.run(["git", "rev-parse", "HEAD"], cwd=_ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        rev = None
    return {"nproc": os.cpu_count(), "mem_total_kib": mem, "platform": platform.platform(),
            "python": platform.python_version(), "numpy": np.__version__, "commit": rev}


def x_bin(x: np.ndarray) -> np.ndarray:
    return np.minimum((np.asarray(x) / XW).astype(np.int64), NX - 1)


def r_bin(r: np.ndarray) -> np.ndarray:
    """0 = underflow (< R_LO), NR - 1 = overflow (>= R_HI, incl. inf is NOT allowed here)."""
    k = np.floor((np.asarray(r) - R_LO) / R_W).astype(np.int64) + 1
    return np.clip(k, 0, NR - 1)


def boundary_class(b: np.ndarray, ell: float) -> np.ndarray:
    """Boundary class 0..NBC-1 of pair boundary distances b (class k: b/ell in [edge_{k-1}, edge_k))."""
    return np.searchsorted(np.asarray(BCLASS_EDGES) * ell, np.asarray(b), side="right").astype(np.int64)


def path_hists(g, core_ids: np.ndarray, xy: np.ndarray, ell: float, hops: bool,
               chunk: int = SRC_CHUNK, bdist: np.ndarray | None = None) -> dict:
    """Per-pair d/s statistics for all core-core pairs (each unordered pair once), fine x bins.

    Returns arrays: n, unreachable, sum_inv_x, hist (NX, NR) of finite d/s, below_one (count of
    d/s < 1 - 1e-12), and (if hops) hop_hist (NX, MAX_HOPS + 1) of finite pairs. If ``bdist``
    (distance of every antichain element to the nearest slab side) is given, also
    bclass_n (NX, NBC) of all pairs and bclass_hist (NX, NBC, NR) of finite d/s, by the boundary
    class of the pair (``boundary_class`` of the smaller endpoint distance).
    """
    nc = core_ids.size
    cx = xy[core_ids]
    cb = None if bdist is None else bdist[core_ids]
    bc_n = np.zeros(NX * NBC, dtype=np.int64)
    bc_hist = np.zeros(NX * NBC * NR, dtype=np.int64) if bdist is not None else None
    n = np.zeros(NX, dtype=np.int64)
    unreach = np.zeros(NX, dtype=np.int64)
    inv_x = np.zeros(NX, dtype=np.float64)
    hist = np.zeros(NX * NR, dtype=np.int64)
    hh = e4.MAX_HOPS + 1
    hop_hist = np.zeros(NX * hh, dtype=np.int64)
    below_one = 0
    pos = np.arange(nc)
    t_start = time.time()
    n_chunks = -(-nc // chunk)
    for ci, c0 in enumerate(range(0, nc, chunk)):
        if ci and ci % max(1, n_chunks // 10) == 0:
            _progress("graph", chunk=ci, chunks=n_chunks, wall_s=round(time.time() - t_start, 1))
        src = core_ids[c0:c0 + chunk]
        m = src.size
        out = dijkstra(g, indices=src, return_predecessors=hops)
        D, pred = (out if hops else (out, None))
        Dc = D[:, core_ids]
        blk = Dc[:, c0:c0 + m]
        fb = np.isfinite(blk)
        if not (np.array_equal(fb, fb.T) and np.allclose(blk[fb], blk.T[fb], rtol=0, atol=1e-6)):
            raise AssertionError("path metric not symmetric")
        mask = pos[None, :] > (c0 + np.arange(m))[:, None]
        sx = cx[c0:c0 + m]
        s = np.hypot(sx[:, None, 0] - cx[None, :, 0], sx[:, None, 1] - cx[None, :, 1])[mask]
        if np.any(s <= 0):
            raise AssertionError("coincident core elements")
        d = Dc[mask]
        x = s / ell
        xb = x_bin(x)
        n += np.bincount(xb, minlength=NX)
        inv_x += np.bincount(xb, weights=1.0 / x, minlength=NX)
        fin = np.isfinite(d)
        unreach += np.bincount(xb[~fin], minlength=NX)
        r = d[fin] / s[fin]
        below_one += int(np.sum(r < 1.0 - 1e-12))
        hist += np.bincount(xb[fin] * NR + r_bin(r), minlength=NX * NR)
        if cb is not None:
            bk = boundary_class(np.minimum(cb[c0:c0 + m][:, None], cb[None, :])[mask], ell)
            xk = xb * NBC + bk
            bc_n += np.bincount(xk, minlength=NX * NBC)
            bc_hist += np.bincount(xk[fin] * NR + r_bin(r), minlength=NX * NBC * NR)
        if hops:
            H = e4.hop_counts(pred, src)[:, core_ids][mask]
            hop_hist += np.bincount(xb[fin] * hh + H[fin], minlength=NX * hh)
        del D, Dc, pred, out
    res = {"n": n, "unreachable": unreach, "sum_inv_x": inv_x, "hist": hist.reshape(NX, NR),
           "below_one": below_one}
    if hops:
        res["hop_hist"] = hop_hist.reshape(NX, hh)
    if bc_hist is not None:
        res["bclass_n"] = bc_n.reshape(NX, NBC)
        res["bclass_hist"] = bc_hist.reshape(NX, NBC, NR)
    return res


def edge_set(points: np.ndarray, geo: dict, row: dict) -> dict:
    """Lean witness path -> vertex-count edge set (E4/E5 rule) and per-bin census."""
    T, T_a, L, ell = geo["T"], geo["T_a"], geo["L"], geo["ell"]
    safe0 = side_safe_elements(points, time_extent=T, x_extent=L, y_extent=L,
                               max_elements=geo["max_elements"])
    perm, bounds = e4.group_order(points, safe0, T_a)
    pts = points[perm]
    safe = safe0[perm]
    del safe0, points
    t0 = time.time()
    li = lean_relation_inputs(pts, max_elements=geo["max_elements"])
    row["wall_inputs_s"] = time.time() - t0
    row["rss_after_inputs_mb"] = _rss_mb()
    _progress("inputs", N=int(pts.shape[0]), n_A=int(li.a.size), wall_s=round(row["wall_inputs_s"], 1))
    a = li.a
    if np.any(pts[a, 0] >= T_a):
        raise AssertionError("a minimal element lies at t >= T_a; truncation identity fails")
    xy = pts[a][:, 1:3].copy()
    row.update({"N": int(pts.shape[0]), "n_A": int(a.size), "n_safe_minimal": int(np.count_nonzero(safe[a])),
                "group_sizes": np.diff(bounds).tolist(), "rows_a_mb": li.rows_a.nbytes / 2 ** 20,
                "pairs_total": int(a.size * (a.size - 1) // 2)})
    del pts, safe
    t0 = time.time()
    ii, jj, mins, skipped = fused_pair_minima_lean(li, [li.volumes], bounds, xy=xy, max_separation=2.0 * T)
    row["wall_witness_s"] = time.time() - t0
    row["rss_after_witness_mb"] = _rss_mb()
    row["pairs_computed"] = int(ii.size)
    row["pairs_skipped"] = int(skipped)
    _progress("witness", pairs_computed=int(ii.size), wall_s=round(row["wall_witness_s"], 1))
    del li
    Vx, kept = e4.edges_from_minima(mins[:, 0, :], truncated=False)
    Vxt, kept_t = e4.edges_from_minima(mins[:, 0, :], truncated=True)
    del mins
    dt = np.where(Vx < BIG, e4.dtilde(Vx.astype(np.int64) + 1), np.inf)
    dtt = np.where(Vxt < BIG, e4.dtilde(Vxt.astype(np.int64) + 1), np.inf)
    del Vxt
    edge = kept & (dt < ell)
    edge_t = kept_t & (dtt < ell)
    with np.errstate(invalid="ignore"):
        changed = (edge != edge_t) | (edge & edge_t & (np.abs(dt - dtt) > TOL))
    del dtt, edge_t, kept_t
    s = np.hypot(xy[ii, 0] - xy[jj, 0], xy[ii, 1] - xy[jj, 1])
    if np.any(s[edge] <= 0):
        raise AssertionError("coincident antichain elements")
    half = geo["core_half"]
    core = (np.abs(xy[:, 0]) <= half) & (np.abs(xy[:, 1]) <= half)
    core_pair = core[ii] & core[jj]
    nocf = Vx >= BIG
    del Vx
    nb = geo["n_sbins"]
    b = np.minimum((s / SBIN_W).astype(np.int64), nb - 1)

    def cnt(m):
        return np.bincount(b[m], minlength=nb)

    cols = {"n": np.bincount(b, minlength=nb), "nocf": cnt(nocf), "side": cnt(~nocf & ~kept),
            "kept": cnt(kept), "edges": cnt(edge), "core_n": cnt(core_pair),
            "core_edges": cnt(core_pair & edge), "core_edge_changed_trunc": cnt(core_pair & changed)}
    row["per_bin"] = [{k: int(v[i]) for k, v in cols.items()} for i in range(nb)]
    row["n_core"] = int(core.sum())
    row["edges"] = int(edge.sum())
    row["max_edge_s"] = float(s[edge].max()) if edge.any() else None
    eb = edge & core_pair & (s >= ell / 2.0) & (s < ell)
    rb = dt[eb] / s[eb]
    row["edge_level"] = {"band": [ell / 2.0, ell], "n": int(rb.size),
                         "median": float(np.median(rb)) if rb.size else None,
                         "q": ({q: float(np.quantile(rb, float(q))) for q in ("0.05", "0.25", "0.75", "0.95")}
                               if rb.size else None)}
    return {"na": int(a.size), "xy": xy, "core_ids": np.flatnonzero(core),
            "ie": ii[edge].astype(np.int64), "je": jj[edge].astype(np.int64), "se": s[edge], "de": dt[edge]}


def graph_from_edges(na: int, ie: np.ndarray, je: np.ndarray, w: np.ndarray):
    g = coo_matrix((np.concatenate([w, w]), (np.concatenate([ie, je]), np.concatenate([je, ie]))),
                   shape=(na, na)).tocsr()
    if g.nnz != 2 * w.size:
        raise AssertionError("edge count mismatch: zero-weight edges dropped or duplicated")
    return g


def measure(points: np.ndarray, geo: dict) -> tuple[dict, dict]:
    """(row, arrays): row is JSON-able; arrays hold the per-pair fine-bin statistics."""
    row: dict = {"max_elements": geo["max_elements"]}
    es = edge_set(points, geo, row)
    t0 = time.time()
    arrays = {}
    bdist = geo["L"] / 2.0 - np.max(np.abs(es["xy"]), axis=1)
    for name, w, hops in (("vertex", es["de"], True), ("exact", es["se"], False)):
        res = path_hists(graph_from_edges(es["na"], es["ie"], es["je"], w), es["core_ids"], es["xy"],
                         geo["ell"], hops, bdist=(bdist if name == "vertex" else None))
        for k, v in res.items():
            if isinstance(v, np.ndarray):
                arrays[f"{name}_{k}"] = v
        row[f"{name}_below_one"] = int(res["below_one"])
        row[f"{name}_core_pairs"] = int(res["n"].sum())
        row[f"{name}_unreachable"] = int(res["unreachable"].sum())
    if row["exact_below_one"]:
        raise AssertionError("Euclidean-weight path shorter than Euclidean distance")
    row["wall_graph_s"] = time.time() - t0
    return row, arrays


def redact(row: dict) -> dict:
    """Engineering fields only: no distance, ratio, edge or bin statistic survives."""
    return {k: row[k] for k in REDACTED_KEYS if k in row}


def work_items(arms: list[str], reps: int) -> list[tuple[str, int]]:
    return [(arm, rep) for arm in arms for rep in range(reps)]


def run_items(items: list[tuple[str, int]], timing: bool, out: Path) -> list[dict]:
    if not timing and not PREREGISTERED and any(arm != "toy" for arm, _ in items):
        raise SystemExit("science namespaces are locked until the E6 preregistration is merged")
    rows = []
    for arm, rep in items:
        geo = arm_geometry(arm)
        ns = BASE + [geo["ns"]] + ([TIMING_TAG] if timing else []) + [rep]
        rng = np.random.default_rng(np.random.SeedSequence(ns))
        ts = time.time()
        arrays = None
        try:
            pts = poisson_sprinkle_lean(rng, density=RHO, time_extent=geo["T"], x_extent=geo["L"],
                                        y_extent=geo["L"], max_elements=geo["max_elements"])
        except PoissonDrawExceedsLimit as exc:
            row = {"status": "refused", "N": exc.sampled_count}
        else:
            row, arrays = measure(pts, geo)
            row.update({"status": "ok", "wall_s": time.time() - ts, "peak_rss_mb": _rss_mb()})
        row.update({"arm": arm, "rep": rep, "seed": ns, "host": host()})
        if timing:
            row = redact(row)
        elif arrays is not None:
            np.savez_compressed(out / f"hist_{arm}_{rep:03d}.npz", **arrays)
        (out / f"row_{arm}_{rep:03d}.json").write_text(json.dumps(row, indent=1, sort_keys=True) + "\n")
        if timing:      # redacted row: engineering fields only
            print(json.dumps(row, sort_keys=True), flush=True)
        else:
            print("arm", arm, "rep", rep, row["status"], "N", row.get("N"), "wall", round(row.get("wall_s", 0.0), 1),
                  "rss_mb", round(row.get("peak_rss_mb", 0.0)), flush=True)
        rows.append(row)
    return rows

# ------------------------------------------------------------------ frozen analysis (PROPOSAL until review)
REPS_FROZEN = 10
SCIENCE_ARMS = ("fit", "heldout", "transport")
FIT_RANGE = (0.5, 2.5)          # form fitted on x in [0.5, 2.5) (fit arm only)
HELD_RANGE = (2.5, 4.0)         # held-out x (heldout and transport arms)
ABIN_W = 0.25                   # analysis bins in x (each = 5 fine bins)
NEAR = (1.0, 2.0)               # within-replicate contrast: m(FAR) - m(NEAR)
FAR = (3.0, 4.0)
TOL_D = 0.005                   # PASS band for the contrast: |Delta - Delta_pred| <= TOL_D (interval-wise)
TOL_L = 0.02                    # TRANSPORTS band for the level ratio at NEAR: [1 - TOL_L, 1 + TOL_L]
EXACT_MAX = e4.EXACT_MAX        # positive control: exact-weight median d/s <= 1.02 in [0.5, 4)
TOP_GATE_MAX = e4.TOP_GATE_MAX  # truncation control per s-bin up to s = 4 ell
BOUNDARY_BIAS_MAX = TOL_D / 2   # boundary-proximity bound on the contrast (review of PR #147, §5a)


def _fine(lo: float, hi: float) -> slice:
    return slice(int(round(lo / XW)), int(round(hi / XW)))


def hist_median(hist: np.ndarray, n_total: int) -> float:
    """Lower median of a pair set from its d/s histogram; unreachable pairs count as +inf.

    Value = centre of the R_W bin holding order statistic ceil(n/2); -inf / +inf when it falls in
    the underflow / overflow bin or among the unreachable pairs.
    """
    if n_total <= 0:
        return float("nan")
    k = (n_total + 1) // 2
    cum = np.cumsum(hist)
    if cum[-1] < k:
        return float("inf")
    b = int(np.searchsorted(cum, k))
    if b == 0:
        return float("-inf")
    if b == NR - 1:
        return float("inf")
    return R_LO + (b - 0.5) * R_W


def band(z: dict, w: str, lo: float, hi: float) -> tuple[float, float]:
    """(median d/s, mean 1/x) of the core-core pairs with x in [lo, hi) for weighting w."""
    sl = _fine(lo, hi)
    n = int(z[f"{w}_n"][sl].sum())
    hist = z[f"{w}_hist"][sl].sum(axis=0)
    return hist_median(hist, n), (float(z[f"{w}_sum_inv_x"][sl].sum() / n) if n else float("nan"))


def band_class(z: dict, lo: float, hi: float, k: int) -> float:
    """Median vertex d/s of the core-core pairs with x in [lo, hi) and boundary class k."""
    sl = _fine(lo, hi)
    return hist_median(z["vertex_bclass_hist"][sl, k].sum(axis=0), int(z["vertex_bclass_n"][sl, k].sum()))


def boundary_check(rs: list) -> dict:
    """Boundary-proximity bound on the contrast m(FAR) - m(NEAR) of one arm (prereg §5a).

    beta_r = m_r(NEAR, class 0) - m_r(NEAR, interior class), per replicate; B = max |endpoint| of
    [beta(2), beta(9)]. tv = total-variation distance between the boundary-class compositions of
    the FAR and NEAR pair sets (pair counts pooled over replicates; value-free). Under the stated
    assumption that the boundary shift of a pair's d/s is monotone in its class, the boundary part
    of the contrast is at most B * tv. ok iff B * tv <= BOUNDARY_BIAS_MAX.
    """
    beta = [band_class(z, *NEAR, 0) - band_class(z, *NEAR, NBC - 1) for _, z in rs]
    ci = _ci(beta) if beta and all(np.isfinite(beta)) else None
    big = float(max(abs(ci[0]), abs(ci[1]))) if ci else float("inf")
    near = sum(z["vertex_bclass_n"][_fine(*NEAR)].sum(axis=0) for _, z in rs) if rs else np.zeros(NBC)
    far = sum(z["vertex_bclass_n"][_fine(*FAR)].sum(axis=0) for _, z in rs) if rs else np.zeros(NBC)
    fn = near / max(1, int(near.sum()))
    ff = far / max(1, int(far.sum()))
    tv = float(0.5 * np.abs(fn - ff).sum())
    bound = big * tv if np.isfinite(big) else float("inf")
    return {"beta_median": float(np.median(beta)) if beta and all(np.isfinite(beta)) else None,
            "beta_ci": ci, "B": big, "near_class_fractions": fn.tolist(),
            "far_class_fractions": ff.tolist(), "tv": tv, "bias_bound": bound,
            "ok": bool(bound <= BOUNDARY_BIAS_MAX + TOL)}


def abins(lo: float, hi: float) -> list[tuple[float, float]]:
    k = int(round((hi - lo) / ABIN_W))
    return [(lo + i * ABIN_W, lo + (i + 1) * ABIN_W) for i in range(k)]


def _ci(x: list[float]):
    v = sorted(x)
    return (v[1], v[-2]) if len(v) == 10 else None     # order statistics x(2), x(9) for n = 10


def fit_form(M: np.ndarray, U: np.ndarray) -> dict:
    """OLS of medians M on mean 1/x U: d/s = mu + c/x; plus constant and quadratic comparators."""
    A = np.stack([np.ones_like(U), U], axis=1)
    (mu, c), *_ = np.linalg.lstsq(A, M, rcond=None)
    A3 = np.stack([np.ones_like(U), U, U * U], axis=1)
    p3, *_ = np.linalg.lstsq(A3, M, rcond=None)
    return {"mu": float(mu), "c": float(c), "max_resid": float(np.max(np.abs(M - mu - c * U))),
            "kappa_const": float(M.mean()), "quad": [float(v) for v in p3]}


def contrast_verdict(ci, pred: float) -> str:
    if ci is None:
        return "INCONCLUSIVE"
    lo, hi = ci
    if pred - TOL_D - TOL <= lo and hi <= pred + TOL_D + TOL:
        return "PASS"
    if hi < pred - TOL_D - TOL or lo > pred + TOL_D + TOL:
        return "FAIL"
    return "INCONCLUSIVE"


def level_verdict(ci) -> str:
    if ci is None:
        return "INCONCLUSIVE"
    lo, hi = ci
    if 1 - TOL_L - TOL <= lo and hi <= 1 + TOL_L + TOL:
        return "TRANSPORTS"
    if lo > 1 + TOL_L + TOL:
        return "DRIFTS-UP"
    if hi < 1 - TOL_L - TOL:
        return "DRIFTS-DOWN"
    return "INCONCLUSIVE"


def summarize_arms(data: dict) -> dict:
    """data[arm] = list of (row, npz-dict) for status-ok replicates. Frozen rules (proposal)."""
    out = {"n_ok": {a: len(data.get(a, [])) for a in SCIENCE_ARMS}}
    checks = {}
    for arm in SCIENCE_ARMS:
        geo = arm_geometry(arm)
        rs = data.get(arm, [])
        mex = [band(z, "exact", 0.5, 4.0)[0] for _, z in rs]
        n_s4 = int(round(4.0 * geo["ell"] / SBIN_W))
        frac = []
        for k in range(min(n_s4, geo["n_sbins"])):
            cn = sum(r["per_bin"][k]["core_n"] for r, _ in rs)
            ch = sum(r["per_bin"][k]["core_edge_changed_trunc"] for r, _ in rs)
            frac.append(ch / cn if cn else 0.0)
        checks[arm] = {"z_N": e4._z([r["N"] for r, _ in rs], RHO * geo["T"] * geo["L"] ** 2),
                       "max_exact_median": max(mex) if mex else None,
                       "exact_ok": bool(mex) and max(mex) <= EXACT_MAX,
                       "top_gate_max_frac": max(frac) if frac else None,
                       "top_gate_ok": bool(frac) and max(frac) <= TOP_GATE_MAX,
                       "reps_ok": len(rs) == REPS_FROZEN}
    out["checks"] = checks
    controls_ok = all(c["exact_ok"] and c["top_gate_ok"] and c["reps_ok"] for c in checks.values())
    fit = data.get("fit", [])
    fb = abins(*FIT_RANGE)
    per_rep = np.array([[band(z, "vertex", lo, hi) for lo, hi in fb] for _, z in fit])  # (reps, bins, 2)
    if per_rep.size == 0:
        out["verdict"] = "INVALID"
        return out
    M, U = np.median(per_rep[:, :, 0], axis=0), np.median(per_rep[:, :, 1], axis=0)
    form = fit_form(M, U)
    out["fit"] = {"bins": fb, "M": M.tolist(), "U": U.tolist(), **form}
    loo = [fit_form(np.median(np.delete(per_rep[:, :, 0], i, axis=0), axis=0),
                    np.median(np.delete(per_rep[:, :, 1], i, axis=0), axis=0))["c"] for i in range(len(fit))]
    out["fit"]["c_leave_one_out"] = [min(loo), max(loo)]
    out["fit"]["boundary_descriptive"] = boundary_check(fit)

    def contrast(arm: str) -> dict:
        rs = data.get(arm, [])
        near = [band(z, "vertex", *NEAR) for _, z in rs]
        far = [band(z, "vertex", *FAR) for _, z in rs]
        d = [f[0] - n[0] for f, n in zip(far, near)]
        u_n, u_f = float(np.median([n[1] for n in near])), float(np.median([f[1] for f in far]))
        pred = form["c"] * (u_f - u_n)
        ci = _ci(d)
        held = [{"bin": [lo, hi], "observed": float(np.median([band(z, "vertex", lo, hi)[0] for _, z in rs])),
                 "predicted": form["mu"] + form["c"] * float(np.median([band(z, "vertex", lo, hi)[1] for _, z in rs]))}
                for lo, hi in abins(*HELD_RANGE)]
        raw = contrast_verdict(ci, pred)
        bnd = boundary_check(rs)
        verdict = raw if bnd["ok"] or raw == "INCONCLUSIVE" else "INCONCLUSIVE"
        return {"delta_median": float(np.median(d)) if d else None, "ci": ci, "pred": pred,
                "pred_leave_one_out": [v * (u_f - u_n) for v in out["fit"]["c_leave_one_out"]],
                "verdict_before_boundary_cap": raw, "boundary": bnd,
                "boundary_limited": verdict != raw, "verdict": verdict,
                "held_bins_descriptive": held, "near_medians": [n[0] for n in near]}

    p1, p2 = contrast("heldout"), contrast("transport")
    fit_near = [band(z, "vertex", *NEAR)[0] for _, z in fit]
    num, den = p2["near_medians"], fit_near
    cn, cd = _ci(num), _ci(den)
    p3 = {"point": float(np.median(num) / np.median(den)) if num and den else None,
          "ci": (cn[0] / cd[1], cn[1] / cd[0]) if cn and cd else None}
    p3["verdict"] = level_verdict(p3["ci"])
    out.update({"P1_heldout_contrast": p1, "P2_transport_contrast": p2, "P3_transport_level": p3})
    if not controls_ok:
        out["verdict"] = "INVALID"
    elif p1["verdict"] == "PASS" and p2["verdict"] == "PASS" and p3["verdict"] == "TRANSPORTS":
        out["verdict"] = "SCALE-FREE-SUPPORTED"
    elif "FAIL" in (p1["verdict"], p2["verdict"]):
        out["verdict"] = "FORM-REFUTED"
    else:
        out["verdict"] = "INCONCLUSIVE"
    return out


def load_dirs(dirs: list[Path]) -> dict:
    data: dict = {}
    for d in dirs:
        for f in sorted(Path(d).rglob("row_*.json")):
            row = json.loads(f.read_text())
            if row.get("status") != "ok" or row.get("arm") not in SCIENCE_ARMS:
                continue
            z = dict(np.load(f.with_name(f"hist_{row['arm']}_{row['rep']:03d}.npz")))
            data.setdefault(row["arm"], []).append((row, z))
    return data


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--arms", nargs="+", default=["fit", "heldout", "transport"], choices=sorted(ARMS))
    ap.add_argument("--reps", type=int, default=10)
    ap.add_argument("--timing", action="store_true", help="timing namespace (tag 999), redacted rows")
    ap.add_argument("--chunk-index", type=int, default=0)
    ap.add_argument("--chunk-count", type=int, default=1)
    ap.add_argument("--out", required=True)
    ap.add_argument("--summarize", nargs="+", type=Path, help="result directories (frozen analysis)")
    args = ap.parse_args(argv)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if args.summarize:
        summ = summarize_arms(load_dirs(args.summarize))
        (out / "summary.json").write_text(json.dumps(summ, indent=1, sort_keys=True, default=float) + "\n")
        print(summ.get("verdict"))
        return 0
    items = work_items(args.arms, args.reps)
    share = chunk_slice(len(items), args.chunk_index, args.chunk_count)
    rows = run_items([items[k] for k in share], args.timing, out)
    return 0 if all(r["status"] == "ok" for r in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
