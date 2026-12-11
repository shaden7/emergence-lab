"""Issue #37 causal-set gate 1: non-gated extension measurement E1 (d_m / d_c calibration inputs).

FROZEN before execution; see docs/ISSUE37_CAUSAL_SET_E1_FREEZE_20261211.md (sections 1-6).
Non-gated, non-confirmatory engineering measurement on the project-defined flat 2+1
Minkowski slab M(T, L, L) = [0, T) x [-L/2, L/2)^2, density rho = 1 (lengths in
rho^(-1/3)). It draws NO Issue-37 target seeds and computes NO walk, Q curve, n-bar
slope or UV/IR contrast. It uses the merged scalable path (PR #128) unchanged.

Two arms, run in this order (arm E1-T first; its verdict decides whether E1-M may run
as frozen, see the freeze record section 3):

  E1-T  top-censoring check.  T' = 6.5, L = 38 (Poisson mean 9386).  The same sprinkling
        is analysed twice: truncated to t < T = 4.5 (which is exactly a Poisson sprinkling
        of M(4.5, 38, 38)) and untruncated.  Minimal elements and suspended volumes of
        elements with t < 4.5 are identical in both (asserted).  For antichain pairs with
        s < 5 and both endpoints within Euclidean radius 8 of the origin, record per
        s-bin (width 0.5) whether V changes, and whether the d_m edge status or edge
        weight changes (top-censored at d_m).  S = 10.
  E1-M  main measurement.  T = 4.5, L = 65 (Poisson mean 19012.5).  S = 20.

Seed namespace (fresh; excluded from any Issue-37 gated inventory):
    rng = numpy.random.default_rng(SeedSequence([20261211, 37, 5, arm, rep]))
    arm 0 = E1-T, arm 1 = E1-M.  Timing: [20261211, 37, 5, 999, arm, rep], 2 reps,
    values not reported.

Definitions (A = all minimal elements; s = Euclidean (x, y) distance; zeta3 = pi/3):
  V(a, b)      minimum suspended volume |Fut(A) & Past(c)| over common-future c
  d~(a, b)     2 (V / zeta3)^(1/3); +inf if no common future (nocf)
  class        nocf | side (every min-volume witness side-unsafe) | kept
  edge(d_m)    kept pair with d~ < d_m; weight d~.  D_M = (2.0, 2.5, 3.0, 4.0)
  t*           (t_a + t_b + s) / 2;  future-safe(g = 2): t* + 2 <= T
  roots        a in A, side-safe, |xy| <= R_ROOT = 3
  disc_in      vertices (A) with |xy| <= D_IN = 25.5 = R_ROOT + 21.5 + delta_p (delta_p = 1)
  disc_out     |xy| <= D_OUT = 26.5 (delta_p doubled); side margin L/2 - D_OUT = 6
  d            Dijkstra path metric on the edge(d_m) graph restricted to the disc
  stable(r,R)  the set of vertices with d <= R from root r and their distances agree
               (tolerance 1e-9) between the disc_in and disc_out graphs
Per sprinkling and d_m (E1-M): per-s-bin pair classes and edge counts; fine (0.05) edge-s
histogram for s_e (both endpoints in disc_in); d~ - s quantile inputs; per-root stability
at R in RADII; connectivity of each root within Euclidean radius 14 and 21.5; d/s ratios
for vertices at Euclidean 8 <= s <= 16 from a root (stable only); singleton fractions for
d_c^(s) in (1.5, 2, 3) among vertices within path distance 14 of a root; P4 retained
(kept and future-safe g=2) fractions among pairs with both endpoints within path
distance R of the same root, s-bins [0,3) and [3,5).

Exact analytic controls (Mecke; no fitted parameter):
  E[n_safe] = rho int_0^{min(T, L/2)} (L - 2t)^2 exp(-rho pi t^3 / 3) dt
  E[n_roots] = rho pi R_ROOT^2 int_0^T exp(-rho pi t^3 / 3) dt   (R_ROOT + T < L/2)
PASS iff |z| < 3 for each control in each arm.  A FAIL means no other number is used.

Usage:  python scripts/causal_set_e1_extension.py OUTDIR [--timing] [--arm T|M|both]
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
from scipy.spatial import cKDTree

from emergence_lab.causal_set_scalable import (
    PoissonDrawExceedsLimit,
    minimal_antichain_packed,
    minimum_common_future_witnesses_packed,
    minkowski_slab_relation_packed,
    poisson_sprinkle_minkowski_slab_scalable,
    side_safe_elements,
    suspended_volumes_packed,
)

RHO = 1.0
ZETA3 = math.pi / 3.0
NAMESPACE = [20261211, 37, 5]
S_MAX = 5.0
SBIN_W = 0.5
SBINS = [f"{k * SBIN_W:g}-{(k + 1) * SBIN_W:g}" for k in range(int(S_MAX / SBIN_W))]
D_M = [2.0, 2.5, 3.0, 4.0]
G_FS = 2.0
T_MAIN = 4.5
ARM_T = {"name": "E1-T", "arm": 0, "T_full": 6.5, "T": T_MAIN, "L": 38.0, "disc": 8.0, "reps": 10}
ARM_M = {"name": "E1-M", "arm": 1, "T": T_MAIN, "L": 65.0, "reps": 20}
R_ROOT = 3.0
R_MAX = 21.5
DELTA_P = 1.0
D_IN = R_ROOT + R_MAX + DELTA_P            # 25.5
D_OUT = D_IN + DELTA_P                     # 26.5 (delta_p doubled)
RADII = [6.0, 10.0, 14.0, 18.0, 21.5]
CONN_RADII = [14.0, 21.5]
DS_BAND = (8.0, 16.0)
D2_RADIUS = 14.0
DC_S = [1.5, 2.0, 3.0]
P4_BINS = [(0.0, 3.0), (3.0, 5.0)]
HIST_W = 0.05
TOL = 1e-9


def dtilde(v: np.ndarray) -> np.ndarray:
    return 2.0 * np.cbrt(np.asarray(v, dtype=float) / ZETA3)


def sbin_index(s: np.ndarray) -> np.ndarray:
    return np.minimum((np.asarray(s) / SBIN_W).astype(int), len(SBINS) - 1)


def expected_safe_minimal(T: float, L: float) -> float:
    upper = min(T, L / 2.0)
    val, _ = integrate.quad(lambda t: (L - 2 * t) ** 2 * math.exp(-RHO * math.pi * t ** 3 / 3),
                            0.0, upper, epsabs=1e-12, epsrel=1e-12)
    return RHO * val


def expected_roots(T: float) -> float:
    val, _ = integrate.quad(lambda t: math.exp(-RHO * math.pi * t ** 3 / 3), 0.0, T,
                            epsabs=1e-13, epsrel=1e-13)
    return RHO * math.pi * R_ROOT ** 2 * val


def pair_data(points, rel, a, vol, safe_all, idx_sel):
    """Antichain pairs (s < S_MAX) among antichain positions idx_sel.

    Returns ij (positions in a), s, V (inf if nocf), cls (0 nocf, 1 side, 2 kept), t_c.
    """
    xy = points[a][:, 1:3]
    sub = xy[idx_sel]
    ij = cKDTree(sub).query_pairs(r=S_MAX, output_type="ndarray")
    if ij.size == 0:
        ij = np.zeros((0, 2), dtype=np.int64)
    ij = idx_sel[ij]
    s = np.hypot(*(xy[ij[:, 0]] - xy[ij[:, 1]]).T)
    keep = s < S_MAX
    ij, s = ij[keep], s[keep]
    pairs = [(int(a[i]), int(a[j])) for i, j in ij]
    wit = minimum_common_future_witnesses_packed(rel, a, pairs=pairs, volumes=vol)
    V = np.full(len(pairs), np.inf)
    cls = np.zeros(len(pairs), dtype=np.int8)
    tc = np.full(len(pairs), np.nan)
    for k, (p, q) in enumerate(pairs):
        w = wit[(min(p, q), max(p, q))]
        if w:
            V[k] = vol[w[0]]
            cls[k] = 2 if bool(np.any(safe_all[list(w)])) else 1
            tc[k] = float(min(points[c, 0] for c in w))
    return ij, s, V, cls, tc


def base(points, T, L):
    rel = minkowski_slab_relation_packed(points)
    a = minimal_antichain_packed(rel)
    vol = suspended_volumes_packed(rel, a)
    safe_all = side_safe_elements(points, time_extent=T, x_extent=L, y_extent=L)
    return rel, a, vol, safe_all


# ---------------------------------------------------------------- arm E1-T
def measure_top(points_full: np.ndarray, cfg: dict) -> dict:
    T, Tf, L = cfg["T"], cfg["T_full"], cfg["L"]
    rel_f, a_f, vol_f, safe_f = base(points_full, Tf, L)
    low = np.flatnonzero(points_full[:, 0] < T)
    pts_t = points_full[low]
    rel_t, a_t, vol_t, safe_t = base(pts_t, T, L)
    # Structural identities (exact): same minimal elements, same volumes below T.
    if not np.array_equal(low[a_t], a_f):
        raise AssertionError("minimal elements differ under truncation")
    if not np.array_equal(vol_t, vol_f[low]):
        raise AssertionError("suspended volumes differ under truncation")
    xy = points_full[a_f][:, 1:3]
    sel = np.flatnonzero(np.hypot(xy[:, 0], xy[:, 1]) <= cfg["disc"])
    ij, s, Vf, cf, _ = pair_data(points_full, rel_f, a_f, vol_f, safe_f, sel)
    ij_t, s_t, Vt, ct, _ = pair_data(pts_t, rel_t, a_t, vol_t, safe_t, sel)
    if not (np.array_equal(ij, ij_t) and np.array_equal(s, s_t)):
        raise AssertionError("pair sets differ under truncation")
    if np.any(Vf > Vt):
        raise AssertionError("untruncated minimum volume exceeds truncated one")
    b = sbin_index(s)
    nb = len(SBINS)
    out = {"N_full": int(points_full.shape[0]), "N_trunc": int(low.size), "n_A": int(a_f.size),
           "n_safe": int(np.count_nonzero(safe_t[a_t])), "pairs": int(s.size),
           "per_bin": {}}
    vchg = Vf != Vt
    for k in range(nb):
        m = b == k
        e = {"n": int(m.sum()), "nocf_T": int(np.sum(m & (ct == 0))),
             "nocf_Tfull": int(np.sum(m & (cf == 0))), "side_T": int(np.sum(m & (ct == 1))),
             "V_changed": int(np.sum(m & vchg))}
        for dm in D_M:
            et = (ct == 2) & (dtilde(Vt) < dm)
            ef = (cf == 2) & (dtilde(Vf) < dm)
            with np.errstate(invalid="ignore"):
                chg = (et != ef) | (et & ef & (np.abs(dtilde(Vt) - dtilde(Vf)) > TOL))
            e[f"edges_T_dm{dm:g}"] = int(np.sum(m & et))
            e[f"edge_censored_dm{dm:g}"] = int(np.sum(m & chg))
        out["per_bin"][SBINS[k]] = e
    rt = a_t[safe_t[a_t]]
    rxy = pts_t[rt][:, 1:3]
    out["n_roots"] = int(np.sum(np.hypot(rxy[:, 0], rxy[:, 1]) <= R_ROOT))
    return out


# ---------------------------------------------------------------- arm E1-M
def _graph(nv, ii, jj, w):
    g = coo_matrix((np.concatenate([w, w]), (np.concatenate([ii, jj]), np.concatenate([jj, ii]))),
                   shape=(nv, nv)).tocsr()
    return g


def measure_main(points: np.ndarray, cfg: dict) -> dict:
    T, L = cfg["T"], cfg["L"]
    rel, a, vol, safe_all = base(points, T, L)
    pa = points[a]
    t, xy = pa[:, 0], pa[:, 1:3]
    r0 = np.hypot(xy[:, 0], xy[:, 1])
    safe = safe_all[a]
    out_v = np.flatnonzero(r0 <= D_OUT)           # vertex set (positions in a)
    nv = out_v.size
    pos = -np.ones(a.size, dtype=np.int64)
    pos[out_v] = np.arange(nv)
    in_mask = r0[out_v] <= D_IN
    roots_l = np.flatnonzero(safe[out_v] & (r0[out_v] <= R_ROOT))   # local ids
    ij, s, V, cls, tc = pair_data(points, rel, a, vol, safe_all, out_v)
    li, lj = pos[ij[:, 0]], pos[ij[:, 1]]
    dt = dtilde(V)
    b = sbin_index(s)
    tstar = 0.5 * (t[ij[:, 0]] + t[ij[:, 1]] + s)
    fs = tstar + G_FS <= T
    both_in = in_mask[li] & in_mask[lj]
    vxy = xy[out_v]
    row = {"N": int(points.shape[0]), "n_A": int(a.size), "n_safe": int(np.count_nonzero(safe)),
           "n_roots": int(roots_l.size), "n_vertices_out": int(nv),
           "n_vertices_in": int(in_mask.sum()), "pairs": int(s.size),
           "exact_fallback_pairs": int(rel.exact_fallback_pairs), "per_bin": {}, "dm": {}}
    for k in range(len(SBINS)):
        m = (b == k) & both_in
        kept = m & (cls == 2)
        e = {"n": int(m.sum()), "nocf": int(np.sum(m & (cls == 0))), "side": int(np.sum(m & (cls == 1))),
             "kept": int(kept.sum()), "future_unsafe_g2": int(np.sum(m & ~fs))}
        dd = dt[kept] - s[kept]
        # Zero-volume degeneracy diagnostic (spatial reference section 2: d~ = 0 is kept,
        # not regularized, and must be reported).  V histogram 0..8 and >= 9, kept pairs.
        e["V_hist_kept"] = np.bincount(np.minimum(V[kept], 9).astype(int), minlength=10).tolist()
        e["dtilde_minus_s"] = ({"q01": float(np.quantile(dd, .01)), "q50": float(np.median(dd)),
                                "q99": float(np.quantile(dd, .99)), "mean": float(dd.mean())}
                               if dd.size else None)
        row["per_bin"][SBINS[k]] = e
    nh = int(round(S_MAX / HIST_W))
    for dm in D_M:
        em = (cls == 2) & (dt < dm)
        hist = np.bincount(np.minimum((s[em & both_in] / HIST_W).astype(int), nh - 1),
                           minlength=nh)
        side_edges = int(np.sum((cls == 1) & (dt < dm) & both_in))
        e_in = em & both_in
        g_in = _graph(nv, li[e_in], lj[e_in], dt[e_in])
        g_out = _graph(nv, li[em], lj[em], dt[em])
        # scipy csgraph treats explicit stored zeros of a sparse matrix as edges; the
        # zero-weight (V = 0) edges must be kept (asserted).
        if g_in.nnz != 2 * int(e_in.sum()) or g_out.nnz != 2 * int(em.sum()):
            raise AssertionError("edge count mismatch: zero-weight edges dropped")
        # V = 0 gives d~ = 0: zero-weight edges are kept, so d is a pseudometric.
        zero_w = int(np.sum(em & (dt <= 0)))
        D_in = dijkstra(g_in, indices=roots_l) if roots_l.size else np.zeros((0, nv))
        D_out = dijkstra(g_out, indices=roots_l) if roots_l.size else np.zeros((0, nv))
        D_in[:, ~in_mask] = np.inf
        stable = {f"R{R:g}": 0 for R in RADII}
        conn = {f"E{c:g}": 0 for c in CONN_RADII}
        ds_ratios = []
        ds_unstable = 0
        for q, r in enumerate(roots_l):
            di, do = D_in[q], D_out[q]
            for R in RADII:
                bi = di <= R
                bo = do <= R
                if np.array_equal(bi, bo) and np.all(np.abs(di[bi] - do[bi]) <= TOL):
                    stable[f"R{R:g}"] += 1
            se = np.hypot(*(vxy - vxy[r]).T)
            for c in CONN_RADII:
                inside = (se <= c) & in_mask
                conn[f"E{c:g}"] += int(np.all(np.isfinite(di[inside])))
            band = (se >= DS_BAND[0]) & (se <= DS_BAND[1]) & in_mask & np.isfinite(di)
            with np.errstate(invalid="ignore"):
                ok = band & (np.abs(di - do) <= TOL)
            ds_unstable += int(np.sum(band & ~ok))
            ds_ratios.extend((di[ok] / se[ok]).tolist())
        # D2: singleton fractions among vertices within path distance D2_RADIUS of a root.
        near = np.any(D_in <= D2_RADIUS, axis=0) if roots_l.size else np.zeros(nv, bool)
        minw = np.full(nv, np.inf)
        np.minimum.at(minw, li[em], dt[em])
        np.minimum.at(minw, lj[em], dt[em])
        singles = {f"dcs{c:g}": int(np.sum(near & (minw > c))) for c in DC_S}
        # P4: pairs with both endpoints within path distance R of the same root.
        p4 = {}
        for R in RADII:
            within = D_in <= R
            anyroot = np.zeros(s.size, dtype=bool)
            for q in range(roots_l.size):
                anyroot |= within[q, li] & within[q, lj]
            for lo, hi in P4_BINS:
                m = anyroot & (s >= lo) & (s < hi)
                p4[f"R{R:g}_s{lo:g}-{hi:g}"] = [int(m.sum()), int(np.sum(m & (cls == 2) & fs))]
        row["dm"][f"{dm:g}"] = {
            "edges_in": int(e_in.sum()), "side_edges_in": side_edges, "zero_weight_edges": zero_w,
            "edge_s_hist": hist.tolist(), "edge_s_max": float(s[e_in].max()) if e_in.any() else None,
            "stable_roots": stable, "connected_roots": conn,
            "ds_ratios_n": len(ds_ratios), "ds_unstable": ds_unstable,
            "ds_ratio_q": ({"q05": float(np.quantile(ds_ratios, .05)),
                            "q50": float(np.median(ds_ratios)),
                            "q95": float(np.quantile(ds_ratios, .95))} if ds_ratios else None),
            "ds_ratios_sum_hist": np.histogram(ds_ratios, bins=200, range=(0.5, 2.5))[0].tolist(),
            "d2_near_vertices": int(near.sum()), "d2_singletons": singles, "p4": p4,
        }
    return row


# ---------------------------------------------------------------- summary
def control(values, expect):
    v = np.asarray(values, dtype=float)
    S = v.size
    sd = float(v.std(ddof=1)) if S > 1 else float("nan")
    z = (float(v.mean()) - expect) / (sd / math.sqrt(S)) if S > 1 and sd > 0 else float("nan")
    return {"mean": float(v.mean()), "sd": sd, "expected": expect, "z": z, "pass": bool(abs(z) < 3)}


def summarize_top(rows, cfg):
    ok = [r for r in rows if r["status"] == "ok"]
    out = {"config": cfg, "S_ok": len(ok), "S_refused": len(rows) - len(ok),
           "control_n_safe": control([r["n_safe"] for r in ok], expected_safe_minimal(cfg["T"], cfg["L"])),
           "control_n_roots": control([r["n_roots"] for r in ok], expected_roots(cfg["T"])),
           "per_bin": {}}
    out["control_pass"] = out["control_n_safe"]["pass"] and out["control_n_roots"]["pass"]
    for sb in SBINS:
        tot = {k: sum(r["per_bin"][sb][k] for r in ok) for k in ok[0]["per_bin"][sb]}
        n = tot["n"]
        e = {"n": n, "frac_V_changed": tot["V_changed"] / n if n else None,
             "frac_nocf_T": tot["nocf_T"] / n if n else None,
             "frac_side_T": tot["side_T"] / n if n else None}
        for dm in D_M:
            e[f"frac_edge_censored_dm{dm:g}"] = tot[f"edge_censored_dm{dm:g}"] / n if n else None
            e[f"edges_T_dm{dm:g}"] = tot[f"edges_T_dm{dm:g}"]
        out["per_bin"][sb] = e
    # Verdict rule (freeze record section 3): bin usable at d_m iff edge-censored <= 1 %.
    out["usable_bins"] = {f"{dm:g}": [sb for sb in SBINS if out["per_bin"][sb]["n"] and
                                      out["per_bin"][sb][f"frac_edge_censored_dm{dm:g}"] <= 0.01]
                          for dm in D_M}
    return out


def _hist_quantile(hist, q):
    c = np.cumsum(hist)
    if c[-1] == 0:
        return None
    k = int(np.searchsorted(c, q * c[-1]))
    return (k + 1) * HIST_W   # upper edge of the bin (conservative)


def summarize_main(rows, cfg, top_summary):
    ok = [r for r in rows if r["status"] == "ok"]
    out = {"config": cfg, "S_ok": len(ok), "S_refused": len(rows) - len(ok),
           "control_n_safe": control([r["n_safe"] for r in ok], expected_safe_minimal(cfg["T"], cfg["L"])),
           "control_n_roots": control([r["n_roots"] for r in ok], expected_roots(cfg["T"])),
           "n_roots_total": sum(r["n_roots"] for r in ok), "per_bin": {}, "dm": {}}
    out["control_pass"] = out["control_n_safe"]["pass"] and out["control_n_roots"]["pass"]
    nroots = out["n_roots_total"]
    for sb in SBINS:
        tot = {k: sum(r["per_bin"][sb][k] for r in ok) for k in ("n", "nocf", "side", "kept", "future_unsafe_g2")}
        n = tot["n"]
        out["per_bin"][sb] = {"n": n} | {f"frac_{k}": (tot[k] / n if n else None)
                                         for k in ("nocf", "side", "kept", "future_unsafe_g2")}
        out["per_bin"][sb]["V_hist_kept"] = np.sum([r["per_bin"][sb]["V_hist_kept"] for r in ok], axis=0).tolist()
        dq = [r["per_bin"][sb]["dtilde_minus_s"] for r in ok if r["per_bin"][sb]["dtilde_minus_s"]]
        out["per_bin"][sb]["dtilde_minus_s_median_of_sprinkling_medians"] = (
            float(np.median([x["q50"] for x in dq])) if dq else None)
        out["per_bin"][sb]["side_ok"] = bool(n and tot["side"] / n <= 0.01)
    for dm in D_M:
        key = f"{dm:g}"
        rs = [r["dm"][key] for r in ok]
        hist = np.sum([x["edge_s_hist"] for x in rs], axis=0)
        usable_top = set(top_summary["usable_bins"][key]) if top_summary else set()
        usable = [sb for sb in SBINS if sb in usable_top and out["per_bin"][sb]["side_ok"]]
        # s_e is defined only if every edge lies in a usable bin.
        edge_bins = sorted({SBINS[min(int(k * HIST_W / SBIN_W), len(SBINS) - 1)]
                            for k in np.flatnonzero(hist)}, key=SBINS.index)
        s_e_defined = all(sb in usable for sb in edge_bins)
        dsh = np.sum([x["ds_ratios_sum_hist"] for x in rs], axis=0)
        ds_n = int(sum(x["ds_ratios_n"] for x in rs))
        ds_med = None
        if ds_n:
            c = np.cumsum(dsh)
            ds_med = 0.5 + (int(np.searchsorted(c, 0.5 * c[-1])) + 0.5) * 0.01
        near = sum(x["d2_near_vertices"] for x in rs)
        e = {
            "edges_in": int(sum(x["edges_in"] for x in rs)),
            "side_edges_in": int(sum(x["side_edges_in"] for x in rs)),
            "zero_weight_edges": int(sum(x["zero_weight_edges"] for x in rs)),
            "edge_bins": edge_bins, "usable_bins": usable, "s_e_defined": s_e_defined,
            "s_e_q999_upper": _hist_quantile(hist, 0.999),
            # True if any edge reaches the last fine bin below S_MAX: s_e is then reported
            # as not covered (>= S_MAX - HIST_W), not as a value.
            "s_e_capped": bool(hist[-1] > 0),
            "edge_s_max": max((x["edge_s_max"] or 0.0) for x in rs),
            "stable_frac": {k: sum(x["stable_roots"][k] for x in rs) / nroots for k in rs[0]["stable_roots"]},
            "connected_frac": {k: sum(x["connected_roots"][k] for x in rs) / nroots for k in rs[0]["connected_roots"]},
            "ds_ratio_n": ds_n, "ds_unstable": int(sum(x["ds_unstable"] for x in rs)),
            "ds_ratio_median_binned": ds_med,
            "ds_ratio_median_per_sprinkling": [x["ds_ratio_q"]["q50"] if x["ds_ratio_q"] else None for x in rs],
            "d2_near_vertices": near,
            "d2_singleton_frac": {k: (sum(x["d2_singletons"][k] for x in rs) / near if near else None)
                                  for k in rs[0]["d2_singletons"]},
            "p4": {},
        }
        for k in rs[0]["p4"]:
            n = sum(x["p4"][k][0] for x in rs)
            kept = sum(x["p4"][k][1] for x in rs)
            per = [x["p4"][k][1] / x["p4"][k][0] for x in rs if x["p4"][k][0]]
            e["p4"][k] = {"pairs": n, "frac": kept / n if n else None,
                          "per_sprinkling_min": min(per) if per else None}
        # Radius coverage rule (freeze record section 3.3): R covered iff >= 0.99 of roots stable.
        e["covered_R"] = [k for k, v in e["stable_frac"].items() if v >= 0.99]
        # D1 (frozen order, section 4 of the freeze record)
        e["D1a_pass"] = bool(e["connected_frac"]["E14"] >= 0.99)
        e["D1b_pass"] = bool(ds_med is not None and 0.95 <= ds_med <= 1.05)
        e["D1_pass"] = bool(e["D1a_pass"] and e["D1b_pass"] and s_e_defined and not e["s_e_capped"])
        out["dm"][key] = e
    chosen = next((k for k in (f"{d:g}" for d in D_M) if out["dm"][k]["D1_pass"]), None)
    out["D1_chosen_dm"] = chosen
    if chosen:
        sf = out["dm"][chosen]["d2_singleton_frac"]
        out["D2_chosen_dcs"] = next((k for k in (f"dcs{c:g}" for c in DC_S) if sf[k] is not None and sf[k] <= 0.01), None)
    else:
        out["D2_chosen_dcs"] = None
    return out


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_arm(cfg, timing, measure):
    rows = []
    reps = 2 if timing else cfg["reps"]
    Tdraw = cfg.get("T_full", cfg["T"])
    for rep in range(reps):
        ns = NAMESPACE + ([999] if timing else []) + [cfg["arm"], rep]
        rng = np.random.default_rng(np.random.SeedSequence(ns))
        ts = time.time()
        try:
            pts = poisson_sprinkle_minkowski_slab_scalable(
                rng, density=RHO, time_extent=Tdraw, x_extent=cfg["L"], y_extent=cfg["L"])
        except PoissonDrawExceedsLimit as exc:
            rows.append({"rep": rep, "seed": ns, "status": "refused", "N": exc.sampled_count})
            continue
        r = measure(pts, cfg)
        r.update({"rep": rep, "seed": ns, "status": "ok", "wall_s": time.time() - ts,
                  "peak_rss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0})
        rows.append(r)
        print(cfg["name"], rep, "wall", round(r["wall_s"], 1), "rss", round(r["peak_rss_mb"]), flush=True)
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("--timing", action="store_true")
    ap.add_argument("--arm", choices=["T", "M", "both"], default="both")
    args = ap.parse_args()
    out = Path(args.outdir)
    out.mkdir(parents=True, exist_ok=True)
    root = Path(__file__).resolve().parents[1]
    t0 = time.time()
    summary = {"timing_only": bool(args.timing)}
    rows = {}
    top = None
    if args.arm in ("T", "both"):
        rows["E1-T"] = run_arm(ARM_T, args.timing, measure_top)
        top = summarize_top(rows["E1-T"], ARM_T)
        summary["E1-T"] = top
    if args.arm == "M":
        prev = out / "summary_T.json"
        top = json.loads(prev.read_text())["E1-T"] if prev.exists() else None
    if args.arm in ("M", "both"):
        rows["E1-M"] = run_arm(ARM_M, args.timing, measure_main)
        summary["E1-M"] = summarize_main(rows["E1-M"], ARM_M, top)
    tag = "" if args.arm == "both" else f"_{args.arm}"
    (out / f"rows{tag}.json").write_text(json.dumps(rows, indent=1, sort_keys=True))
    (out / f"summary{tag}.json").write_text(json.dumps(summary, indent=1, sort_keys=True))
    rev = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True,
                         check=False).stdout.strip()
    manifest = {
        "code_revision": rev, "arm": args.arm,
        "script_sha256": sha256(Path(__file__).resolve()),
        "scalable_sha256": sha256(root / "src/emergence_lab/causal_set_scalable.py"),
        "slab_sha256": sha256(root / "src/emergence_lab/causal_set_slab.py"),
        "python": sys.version, "numpy": np.__version__, "scipy": __import__("scipy").__version__,
        "platform": platform.platform(),
        "seed_namespace": NAMESPACE + ([999] if args.timing else []),
        "wall_s_total": time.time() - t0,
        "cpu_s_total": resource.getrusage(resource.RUSAGE_SELF).ru_utime
        + resource.getrusage(resource.RUSAGE_SELF).ru_stime,
        "peak_rss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0,
        "rows_sha256": sha256(out / f"rows{tag}.json"),
        "summary_sha256": sha256(out / f"summary{tag}.json"),
    }
    (out / f"manifest{tag}.json").write_text(json.dumps(manifest, indent=1, sort_keys=True))
    print("done wall_s", round(manifest["wall_s_total"], 1), "cpu_s", round(manifest["cpu_s_total"], 1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
