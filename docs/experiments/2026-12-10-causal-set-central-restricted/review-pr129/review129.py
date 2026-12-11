"""Later-pass review checks for PR #129 (reviewer code; independent of the PR script).

Usage: python review129.py ROWS_JSON SUMMARY_JSON OUT_JSON [--all]

1) Independent recomputation of per-(R, s-bin) counts for a subset of recorded seeds.
   Positions are regenerated from the recorded seeds with the merged sampler (the sampler
   itself was oracle-checked in the PR #128 review). Everything downstream is reviewer
   code that does NOT import the scalable module: a chunked float relation with exact
   Fraction rechecks near the light cone, minimal elements, suspended volumes, exact
   Fraction side safety, brute-force pair enumeration over A (no KD-tree), brute-force
   rho_min over all roots, floor-based binning, witness classes, t* and fs(g).
2) Recompute every pooled fraction, per-sprinkling statistic and the Mecke control in
   summary.json from rows.json, with an independent integrator (trapezoid on a fine grid).
No new seeds are drawn.
"""
import json
import math
import sys
import time
from fractions import Fraction

import numpy as np

from emergence_lab.causal_set_scalable import poisson_sprinkle_minkowski_slab_scalable

CONFIGS = {"k0": (3.5, 17.0), "k1": (3.5, 29.25), "k2": (3.5, 53.5), "k3": (4.5, 47.0), "k4": (5.5, 42.5)}
RADII = [2, 3, 4, 5, 6]
GS = [1, 2, 3]
BINS = ["s<1", "1<=s<2", "2<=s<3"]


def ref_relation(p, loose=1e-6, chunk=400):
    n = len(p)
    R = np.zeros((n, n), dtype=bool)
    nexact = 0
    for i0 in range(0, n, chunk):
        sl = slice(i0, min(n, i0 + chunk))
        dt = p[None, :, 0] - p[sl, None, 0]
        dx = p[None, :, 1] - p[sl, None, 1]
        dy = p[None, :, 2] - p[sl, None, 2]
        q = dt * dt - dx * dx - dy * dy
        S = dt * dt + dx * dx + dy * dy
        blk = (dt > 0) & (q > 0)
        unc = (dt > 0) & (np.abs(q) <= loose * S)
        for ii, j in zip(*np.nonzero(unc)):
            i = i0 + ii
            a = [Fraction(float(v)) for v in p[i]]
            b = [Fraction(float(v)) for v in p[j]]
            DT, DX, DY = b[0] - a[0], b[1] - a[1], b[2] - a[2]
            blk[ii, j] = DT > 0 and DT * DT > DX * DX + DY * DY
            nexact += 1
        R[sl] = blk
    return R, nexact


def recompute(p, T, L):
    R, nexact = ref_relation(p)
    A = np.flatnonzero(~R.any(axis=0))
    futA = R[A].any(axis=0)
    vol = np.zeros(len(p), dtype=np.int64)
    idx = np.flatnonzero(futA)
    for k0 in range(0, idx.size, 2000):
        vol += R[idx[k0:k0 + 2000]].sum(axis=0)
    h = Fraction(L) / 2
    safe = np.array([min(Fraction(float(r[1])) + h, h - Fraction(float(r[1])),
                         Fraction(float(r[2])) + h, h - Fraction(float(r[2]))) >= Fraction(float(r[0]))
                     for r in p])
    tA, xyA = p[A, 0], p[A, 1:3]
    roots = xyA[safe[A] & (np.maximum(np.abs(xyA[:, 0]), np.abs(xyA[:, 1])) <= L / 4)]
    counts = {f"R{R_}": {b: {"n": 0, "nocf": 0, "side": 0, "kept": 0, "tstar_ge_T": 0,
                              **{f"fs{g}": 0 for g in GS}, **{f"kept_fs{g}": 0 for g in GS}}
                         for b in BINS} for R_ in RADII}
    droot = np.hypot(xyA[:, None, 0] - roots[None, :, 0], xyA[:, None, 1] - roots[None, :, 1])
    ncand = 0
    for i in range(len(A)):
        dj = np.hypot(xyA[i + 1:, 0] - xyA[i, 0], xyA[i + 1:, 1] - xyA[i, 1])
        for jj in np.flatnonzero(dj < 3.0):
            j = i + 1 + jj
            s = float(dj[jj])
            ncand += 1
            rmin = float(np.maximum(droot[i], droot[j]).min()) if roots.size else math.inf
            if rmin > 6:
                continue
            b = BINS[int(math.floor(s))]
            common = R[A[i]] & R[A[j]]
            if not common.any():
                cls = "nocf"
            else:
                m = vol[common].min()
                w = np.flatnonzero(common & (vol == m))
                cls = "kept" if safe[w].any() else "side"
            tstar = 0.5 * (tA[i] + tA[j] + s)
            for R_ in RADII:
                if rmin <= R_:
                    c = counts[f"R{R_}"][b]
                    c["n"] += 1
                    c[cls] += 1
                    c["tstar_ge_T"] += int(tstar >= T)
                    for g in GS:
                        fs = tstar + g <= T
                        c[f"fs{g}"] += int(fs)
                        c[f"kept_fs{g}"] += int(fs and cls == "kept")
    return {"N": len(p), "n_A": int(A.size), "n_safe": int(safe[A].sum()), "n_roots": int(len(roots)),
            "candidate_pairs_s_lt_3": ncand, "ref_exact_rechecks": nexact}, counts


def main():
    rows = json.load(open(sys.argv[1]))
    summary = json.load(open(sys.argv[2]))
    out = {"recompute": [], "summary_check": {}}
    if len(sys.argv) > 4 and sys.argv[4] == "--all":
        subset = [(k, r) for k in CONFIGS for r in range(len(rows[k]))]
    else:
        subset = [("k0", r) for r in range(10)] + [("k1", r) for r in range(4)] + [("k2", 0), ("k3", 0), ("k4", 0)]
    for name, rep in subset:
        T, L = CONFIGS[name]
        rec = rows[name][rep]
        assert rec["rep"] == rep and rec["status"] == "ok"
        t0 = time.perf_counter()
        p = poisson_sprinkle_minkowski_slab_scalable(
            np.random.default_rng(np.random.SeedSequence(rec["seed"])),
            density=1.0, time_extent=T, x_extent=L, y_extent=L)
        meta, counts = recompute(p, T, L)
        match_meta = all(meta[k] == rec[k] for k in ("N", "n_A", "n_safe", "n_roots", "candidate_pairs_s_lt_3"))
        match_counts = counts == rec["counts"]
        r = {"config": name, "rep": rep, **meta, "meta_match": match_meta, "counts_match": match_counts,
             "pairs_R6": sum(counts["R6"][b]["n"] for b in BINS), "wall_s": round(time.perf_counter() - t0, 1)}
        out["recompute"].append(r)
        print(r, flush=True)

    # 2) summary from rows
    worst = 0.0
    nchk = 0
    for cs in summary["configs"]:
        name = cs["config"]["name"]
        T, L = CONFIGS[name]
        ok = [r for r in rows[name] if r["status"] == "ok"]
        ns = np.array([r["n_safe"] for r in ok], float)
        tt = np.linspace(0, min(T, L / 2), 400001)
        f = (L - 2 * tt) ** 2 * np.exp(-math.pi * tt ** 3 / 3)
        E = float(np.sum((f[1:] + f[:-1]) * np.diff(tt)) / 2)
        z = (ns.mean() - E) / (ns.std(ddof=1) / math.sqrt(len(ns)))
        worst = max(worst, abs(E - cs["n_safe_expected"]), abs(z - cs["control_z"]))
        for R_ in RADII:
            for b in BINS:
                e = cs["radii"][f"R{R_}"][b]
                n = sum(r["counts"][f"R{R_}"][b]["n"] for r in ok)
                assert n == e["pairs"]
                for k in ("nocf", "side", "kept", "tstar_ge_T"):
                    v = sum(r["counts"][f"R{R_}"][b][k] for r in ok) / n
                    worst = max(worst, abs(v - e[f"frac_{k}"])); nchk += 1
                for g in GS:
                    v = sum(r["counts"][f"R{R_}"][b][f"kept_fs{g}"] for r in ok) / n
                    worst = max(worst, abs(v - e[f"frac_kept_fs{g}"])); nchk += 1
                    per = [r["counts"][f"R{R_}"][b][f"kept_fs{g}"] / r["counts"][f"R{R_}"][b]["n"]
                           for r in ok if r["counts"][f"R{R_}"][b]["n"] > 0]
                    ps = e[f"per_sprinkling_kept_fs{g}"]
                    assert sum(x < 0.95 for x in per) == ps["count_below_0.95"]
                    worst = max(worst, abs(min(per) - ps["min"])); nchk += 1
        out["summary_check"][name] = {"E_mecke_trapz": E, "E_pr": cs["n_safe_expected"], "z": z,
                                      "z_pr": cs["control_z"], "S_ok": len(ok)}
    out["summary_check"]["max_abs_discrepancy"] = worst
    out["summary_check"]["values_checked"] = nchk
    print(out["summary_check"], flush=True)
    json.dump(out, open(sys.argv[3], "w"), indent=1)


if __name__ == "__main__":
    main()
