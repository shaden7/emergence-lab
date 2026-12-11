"""Issue #37 causal-set gate 1: non-gated central-restricted P3/P4 measurement (N ~ 1e3-1e4).

FROZEN before execution (see docs/ISSUE37_CAUSAL_SET_CENTRAL_RESTRICTED_20261210.md).
Non-gated, non-confirmatory engineering measurement on the project-defined flat 2+1
Minkowski slab M(T, L, L) = [0, T) x [-L/2, L/2)^2 with density rho = 1 (lengths in
units of rho^(-1/3)). It draws NO Issue-37 target seeds. It uses only the merged,
reviewed scalable path (src/emergence_lab/causal_set_scalable.py, PR #128), unchanged.

Question: with the central restriction proposed in the PR #127 record (section 5.5
item 1), what fraction of short antichain pairs near the P2 roots is both side-retained
and future-safe (P4 revised), and how many candidate pairs does the P3 future-safety
rule remove, as a function of T and N?

Seed namespace (fresh; excluded from any Issue-37 gated inventory):
    rng = numpy.random.default_rng(SeedSequence([20261210, 37, 3, config_index, rep]))
A timing run uses [20261210, 37, 3, 999, config_index, rep]; its values are not reported.
Configurations (rho = 1, square cross-section; Poisson mean = T L^2):
    k0: T = 3.5, L = 17.0    (1011.5)     k1: T = 3.5, L = 29.25 (2994.5)
    k2: T = 3.5, L = 53.5    (10017.9)    k3: T = 4.5, L = 47.0  (9940.5)
    k4: T = 5.5, L = 42.5    (9934.4)
Reps: 100 per configuration. A Poisson draw above 20000 is recorded as a
refusal and not redrawn (expected never).

Definitions (A = all minimal elements; for p = (t, x, y), m(p) = distance of (x, y) to
the nearest side; spatial distance d is Euclidean in (x, y)):
  side-safe       m(p) >= t_p, evaluated exactly (side_safe_elements)
  P2 roots        p in A, side-safe, max(|x_p|, |y_p|) <= L/4
  candidate pair  unordered (a, b) in A with s = d(a, b) < 3
  rho_min(a, b)   min over roots r of max(d(a, r), d(b, r)); the pair is "within R of a
                  root" iff rho_min <= R (both endpoints within R of the SAME root)
  class           nocf: no common future in the slab; side: common future but every
                  global minimum-volume witness is side-unsafe; kept: otherwise
  t*(a, b)        (t_a + t_b + s) / 2, earliest continuum time in J+(a) & J+(b)
  gap             min over global minimum witnesses c of t_c - t* (kept and side pairs)
  t_c             min over global minimum witnesses c of t_c (kept and side pairs)
  future-safe(g)  t* + g <= T, for g in G = (1, 2, 3)
Counts per sprinkling for every R in RADII = (2, 3, 4, 5, 6) and s-bin [0,1), [1,2),
[2,3): n, nocf, side, kept, tstar_ge_T, fs[g], kept_and_fs[g].

Exact analytic control (Mecke formula; no fitted parameter), as in the PR #127 script:
    E[n_safe] = rho * int_0^{min(T, L/2)} (L - 2t)^2 exp(-rho pi t^3 / 3) dt.
Control PASS iff |mean(n_safe) - E| / (sd / sqrt(S)) < 3 in every configuration.
A FAIL means no other number in this script's output may be used.
Structural check: every witness gap must be > -1e-12 (2 t_c >= 2 t*), else abort.

Outputs (written to OUTDIR): rows.json (per-sprinkling counts and seeds; positions are
regenerated exactly from the seed with the recorded numpy version), summary.json,
manifest.json.

Usage:  python scripts/causal_set_gate1_central_restricted.py OUTDIR
        python scripts/causal_set_gate1_central_restricted.py OUTDIR --timing   # 2 reps, 999 namespace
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

CONFIGS = [
    {"name": "k0", "T": 3.5, "L": 17.0, "reps": 100},
    {"name": "k1", "T": 3.5, "L": 29.25, "reps": 100},
    {"name": "k2", "T": 3.5, "L": 53.5, "reps": 100},
    {"name": "k3", "T": 4.5, "L": 47.0, "reps": 100},
    {"name": "k4", "T": 5.5, "L": 42.5, "reps": 100},
]
RHO = 1.0
S_MAX = 3.0
BINS = [0.0, 1.0, 2.0, 3.0]
BIN_NAMES = ["s<1", "1<=s<2", "2<=s<3"]
RADII = [2.0, 3.0, 4.0, 5.0, 6.0]
GS = [1.0, 2.0, 3.0]
NAMESPACE = [20261210, 37, 3]
QS = [0.5, 0.9, 0.95, 0.99]


def expected_safe_minimal(T: float, L: float, rho: float = RHO) -> float:
    upper = min(T, L / 2.0)
    value, _err = integrate.quad(
        lambda t: (L - 2.0 * t) ** 2 * math.exp(-rho * math.pi * t ** 3 / 3.0),
        0.0, upper, epsabs=1e-12, epsrel=1e-12,
    )
    return rho * value


def _empty_counts() -> dict:
    c = {"n": 0, "nocf": 0, "side": 0, "kept": 0, "tstar_ge_T": 0}
    for g in GS:
        c[f"fs{g:g}"] = 0
        c[f"kept_fs{g:g}"] = 0
    return c


def rho_min(xy_a: np.ndarray, xy_b: np.ndarray, roots_xy: np.ndarray) -> np.ndarray:
    out = np.full(xy_a.shape[0], np.inf)
    if roots_xy.shape[0] == 0:
        return out
    for k0 in range(0, xy_a.shape[0], 1024):
        sl = slice(k0, k0 + 1024)
        da = np.hypot(xy_a[sl, None, 0] - roots_xy[None, :, 0], xy_a[sl, None, 1] - roots_xy[None, :, 1])
        db = np.hypot(xy_b[sl, None, 0] - roots_xy[None, :, 0], xy_b[sl, None, 1] - roots_xy[None, :, 1])
        out[sl] = np.maximum(da, db).min(axis=1)
    return out


def measure_one(points: np.ndarray, T: float, L: float) -> tuple[dict, dict]:
    rel = minkowski_slab_relation_packed(points)
    a = minimal_antichain_packed(rel)
    safe_all = side_safe_elements(points, time_extent=T, x_extent=L, y_extent=L)
    pa = points[a]
    t, xy = pa[:, 0], pa[:, 1:3]
    safe = safe_all[a]
    central = safe & (np.maximum(np.abs(xy[:, 0]), np.abs(xy[:, 1])) <= L / 4)
    roots_xy = xy[central]

    ij = cKDTree(xy).query_pairs(r=S_MAX, output_type="ndarray")
    if ij.size == 0:
        ij = np.zeros((0, 2), dtype=np.int64)
    s = np.hypot(xy[ij[:, 0], 0] - xy[ij[:, 1], 0], xy[ij[:, 0], 1] - xy[ij[:, 1], 1])
    keep = s < S_MAX
    ij, s = ij[keep], s[keep]
    rmin = rho_min(xy[ij[:, 0]], xy[ij[:, 1]], roots_xy)
    sel = rmin <= max(RADII)
    ij, s, rmin = ij[sel], s[sel], rmin[sel]

    vol = suspended_volumes_packed(rel, a)
    pairs = [(int(a[i]), int(a[j])) for i, j in ij]
    wit = minimum_common_future_witnesses_packed(rel, a, pairs=pairs, volumes=vol)

    counts = {f"R{R:g}": {b: _empty_counts() for b in BIN_NAMES} for R in RADII}
    gap_rec = {b: [] for b in BIN_NAMES}   # (gap, t_c, kept) at R = max(RADII)
    for k, (i, j) in enumerate(ij):
        b = BIN_NAMES[int(np.searchsorted(BINS, s[k], side="right")) - 1]
        tstar = 0.5 * (t[i] + t[j] + s[k])
        lo, hi = (int(a[i]), int(a[j])) if a[i] < a[j] else (int(a[j]), int(a[i]))
        w = wit[(lo, hi)]
        if not w:
            cls = "nocf"
        else:
            cls = "kept" if bool(np.any(safe_all[list(w)])) else "side"
            tc = float(min(points[c, 0] for c in w))
            gap = tc - tstar
            if not gap > -1e-12:
                raise AssertionError(f"negative witness gap {gap}")
            gap_rec[b].append((gap, tc, cls == "kept"))
        for R in RADII:
            if rmin[k] > R:
                continue
            c = counts[f"R{R:g}"][b]
            c["n"] += 1
            c[cls] += 1
            c["tstar_ge_T"] += int(tstar >= T)
            for g in GS:
                fs = tstar + g <= T
                c[f"fs{g:g}"] += int(fs)
                c[f"kept_fs{g:g}"] += int(fs and cls == "kept")
    row = {
        "N": int(points.shape[0]),
        "n_A": int(a.size),
        "n_safe": int(np.count_nonzero(safe)),
        "n_roots": int(np.count_nonzero(central)),
        "candidate_pairs_s_lt_3": int(keep.sum()),
        "witness_pairs": len(pairs),
        "exact_fallback_pairs": int(rel.exact_fallback_pairs),
        "counts": counts,
    }
    return row, gap_rec


def _q(v: np.ndarray) -> dict:
    return {f"q{int(q * 100)}": (float(np.quantile(v, q)) if v.size else None) for q in QS} | {
        "max": float(v.max()) if v.size else None, "n": int(v.size)}


def summarize(rows: list[dict], gaps: dict, cfg: dict) -> dict:
    ok = [r for r in rows if r.get("status") == "ok"]
    S = len(ok)
    n_safe = np.array([r["n_safe"] for r in ok], dtype=float)
    expect = expected_safe_minimal(cfg["T"], cfg["L"])
    sd = float(n_safe.std(ddof=1)) if S > 1 else float("nan")
    z = (float(n_safe.mean()) - expect) / (sd / math.sqrt(S)) if S > 1 and sd > 0 else float("nan")
    out = {
        "config": cfg, "poisson_mean": RHO * cfg["T"] * cfg["L"] ** 2, "S_ok": S,
        "S_refused": sum(r.get("status") == "refused" for r in rows),
        "N_mean": float(np.mean([r["N"] for r in ok])),
        "n_A_mean": float(np.mean([r["n_A"] for r in ok])),
        "n_safe_mean": float(n_safe.mean()), "n_safe_sd": sd, "n_safe_expected": expect,
        "control_z": z, "control_pass": bool(abs(z) < 3.0),
        "n_roots_mean": float(np.mean([r["n_roots"] for r in ok])),
        "n_roots_min": int(min(r["n_roots"] for r in ok)),
        "exact_fallback_pairs_total": int(sum(r["exact_fallback_pairs"] for r in ok)),
        "radii": {},
        "gaps_at_R6": {},
    }
    for R in RADII:
        key = f"R{R:g}"
        out["radii"][key] = {}
        for b in BIN_NAMES:
            tot = {k: sum(r["counts"][key][b][k] for r in ok) for k in _empty_counts()}
            n = tot["n"]
            entry = {"pairs": n, "sprinklings_with_pairs": sum(r["counts"][key][b]["n"] > 0 for r in ok)}
            for k in ("nocf", "side", "kept", "tstar_ge_T"):
                entry[f"frac_{k}"] = tot[k] / n if n else None
            for g in GS:
                entry[f"frac_fs{g:g}"] = tot[f"fs{g:g}"] / n if n else None
                entry[f"frac_kept_fs{g:g}"] = tot[f"kept_fs{g:g}"] / n if n else None
                per = np.array([r["counts"][key][b][f"kept_fs{g:g}"] / r["counts"][key][b]["n"]
                                for r in ok if r["counts"][key][b]["n"] > 0])
                entry[f"per_sprinkling_kept_fs{g:g}"] = {
                    "min": float(per.min()) if per.size else None,
                    "q05": float(np.quantile(per, 0.05)) if per.size else None,
                    "median": float(np.median(per)) if per.size else None,
                    "count_below_0.95": int(np.sum(per < 0.95)),
                }
            out["radii"][key][b] = entry
    for b in BIN_NAMES:
        arr = np.array(gaps[b], dtype=float).reshape(-1, 3)
        out["gaps_at_R6"][b] = {"gap": _q(arr[:, 0]), "t_c": _q(arr[:, 1]),
                                "gap_kept_only": _q(arr[arr[:, 2] > 0, 0])}
    return out


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("--timing", action="store_true")
    args = ap.parse_args()
    out = Path(args.outdir)
    out.mkdir(parents=True, exist_ok=True)
    root = Path(__file__).resolve().parents[1]
    t0 = time.time()
    all_rows: dict[str, list[dict]] = {}
    summaries = []
    for ci, cfg in enumerate(CONFIGS):
        rows: list[dict] = []
        gaps = {b: [] for b in BIN_NAMES}
        reps = 2 if args.timing else cfg["reps"]
        for rep in range(reps):
            ns = NAMESPACE + ([999] if args.timing else []) + [ci, rep]
            rng = np.random.default_rng(np.random.SeedSequence(ns))
            ts = time.time()
            try:
                pts = poisson_sprinkle_minkowski_slab_scalable(
                    rng, density=RHO, time_extent=cfg["T"], x_extent=cfg["L"], y_extent=cfg["L"])
            except PoissonDrawExceedsLimit as exc:
                rows.append({"rep": rep, "seed": ns, "status": "refused", "N": exc.sampled_count})
                continue
            r, g = measure_one(pts, cfg["T"], cfg["L"])
            for b in BIN_NAMES:
                gaps[b].extend(g[b])
            r.update({"rep": rep, "seed": ns, "status": "ok", "wall_s": time.time() - ts})
            rows.append(r)
        all_rows[cfg["name"]] = rows
        summaries.append(summarize(rows, gaps, cfg))
        print(json.dumps({k: v for k, v in summaries[-1].items() if k not in ("radii", "gaps_at_R6")}),
              "wall", round(time.time() - t0, 1), flush=True)
    rev = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True,
                         check=False).stdout.strip()
    (out / "rows.json").write_text(json.dumps(all_rows, indent=1, sort_keys=True))
    summary = {"timing_only": bool(args.timing),
               "control_pass_all": all(s["control_pass"] for s in summaries), "configs": summaries}
    (out / "summary.json").write_text(json.dumps(summary, indent=1, sort_keys=True))
    manifest = {
        "code_revision": rev,
        "script_sha256": sha256(Path(__file__).resolve()),
        "scalable_sha256": sha256(root / "src/emergence_lab/causal_set_scalable.py"),
        "slab_sha256": sha256(root / "src/emergence_lab/causal_set_slab.py"),
        "python": sys.version, "numpy": np.__version__, "scipy": __import__("scipy").__version__,
        "platform": platform.platform(),
        "seed_namespace": NAMESPACE + ([999] if args.timing else []),
        "wall_s_total": time.time() - t0,
        "peak_rss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0,
        "rows_sha256": sha256(out / "rows.json"),
        "summary_sha256": sha256(out / "summary.json"),
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1, sort_keys=True))
    print("control_pass_all", summary["control_pass_all"], "wall_s", round(manifest["wall_s_total"], 1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
