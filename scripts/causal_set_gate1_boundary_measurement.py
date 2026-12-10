"""Issue #37 causal-set gate 1: non-gated N <= 256 boundary measurement.

FROZEN before execution (see docs/ISSUE37_CAUSAL_SET_GATE1_FINITE_REGION_20261210.md).
Non-gated, non-confirmatory engineering measurement on the project-defined flat 2+1
Minkowski slab M(T, L, L) = [0, T) x [-L/2, L/2)^2 with density rho = 1 (lengths in
units of rho^(-1/3)). It draws NO Issue-37 target seeds; it measures how strongly the
finite region's side and future boundaries affect the initial antichain and the
pair-level ESV witness structure, using only the existing dense exact APIs
(src/emergence_lab/causal_set_slab.py, causal_set_spatial.py), which are unchanged.

Seed namespace (fresh; excluded from any Issue-37 gated inventory):
    rng = numpy.random.default_rng(SeedSequence([20261210, 37, 1, config_index, rep]))
Configurations (rho = 1, square cross-section, Poisson means 180.5, 180.2, 175.8 << 256):
    c0: T = 2.0,  L = 9.5      c1: T = 3.0,  L = 7.75      c2: T = 4.5, L = 6.25
S = 400 sprinklings per configuration. A Poisson draw above 256 is recorded as a
refusal (expected never: P(N > 256 | mean 181) < 1e-7) and not redrawn.

Per sprinkling (A = all minimal elements, the initial antichain; for p = (t, x, y),
m(p) = distance of (x, y) to the nearest side):
  n_A, n_safe = #{p in A : m(p) >= t_p} (whole past cone inside the slab),
  n_exposed = n_A - n_safe, n_central = #{p in A : m(p) >= t_p and max(|x|,|y|) <= L/4}.
  For each unordered pair (a, b) of A with spatial separation s = |x_a - x_b|:
    class  nocf     no common future in the finite slab (future-boundary censored, +inf)
           side     common future, but every global minimum-volume witness is side-unsafe
                    (side_boundary_censor_mask false)
           kept     otherwise
    t*(a, b) = (t_a + t_b + s) / 2   earliest continuum time in J+(a) & J+(b)
    gap      = min over global minimum witnesses c of t_c - t*  (kept and side pairs)
  Pairs are binned by s in [0,1), [1,2), [2,3), [3,inf).

Exact analytic control (Mecke formula; no fitted parameter):
    E[n_safe] = rho * int_0^{min(T, L/2)} (L - 2t)^2 exp(-rho pi t^3 / 3) dt,
because a side-safe point's past cone within the slab is the full cone of volume
pi t^3 / 3. Control PASS iff |mean(n_safe) - E| / (sd / sqrt(S)) < 3 in every config.
A FAIL means the measurement pipeline (or sampler) is wrong; then no other number in
this script's output may be used.

Outputs (written to the output directory): rows.json (per sprinkling), summary.json,
manifest.json (code revision, hashes, versions, wall time).

Usage:  python scripts/causal_set_gate1_boundary_measurement.py OUTDIR
        python scripts/causal_set_gate1_boundary_measurement.py OUTDIR --reps 2   # timing only
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from scipy import integrate

from emergence_lab.causal_set_slab import (
    PoissonDrawExceedsLimit,
    minkowski_slab_causal_relation,
    poisson_sprinkle_minkowski_slab,
    side_boundary_censor_mask,
)
from emergence_lab.causal_set_spatial import (
    minimal_antichain,
    minimum_common_future_witnesses,
)

CONFIGS = [
    {"name": "c0", "T": 2.0, "L": 9.5},
    {"name": "c1", "T": 3.0, "L": 7.75},
    {"name": "c2", "T": 4.5, "L": 6.25},
]
RHO = 1.0
REPS = 400
BINS = [0.0, 1.0, 2.0, 3.0, math.inf]
BIN_NAMES = ["s<1", "1<=s<2", "2<=s<3", "s>=3"]
NAMESPACE = [20261210, 37, 1]


def expected_safe_minimal(T: float, L: float, rho: float = RHO) -> float:
    upper = min(T, L / 2.0)
    value, _err = integrate.quad(
        lambda t: (L - 2.0 * t) ** 2 * math.exp(-rho * math.pi * t ** 3 / 3.0),
        0.0,
        upper,
        epsabs=1e-12,
        epsrel=1e-12,
    )
    return rho * value


def measure_one(points: np.ndarray, T: float, L: float) -> dict:
    prec = minkowski_slab_causal_relation(points)
    a = minimal_antichain(prec)
    pts = points[a]
    t, x, y = pts[:, 0], pts[:, 1], pts[:, 2]
    margin = np.minimum.reduce([x + L / 2, L / 2 - x, y + L / 2, L / 2 - y])
    safe = margin >= t
    central = safe & (np.maximum(np.abs(x), np.abs(y)) <= L / 4)

    witnesses = minimum_common_future_witnesses(prec, a)
    mask = side_boundary_censor_mask(
        points, prec, a, time_extent=T, x_extent=L, y_extent=L
    )
    counts = {b: {"nocf": 0, "side": 0, "kept": 0, "tstar_ge_T": 0} for b in BIN_NAMES}
    gaps = {b: [] for b in BIN_NAMES}
    for i in range(a.size):
        for j in range(i + 1, a.size):
            s = float(math.hypot(x[i] - x[j], y[i] - y[j]))
            b = BIN_NAMES[int(np.searchsorted(BINS, s, side="right")) - 1]
            tstar = 0.5 * (t[i] + t[j] + s)
            if tstar >= T:
                counts[b]["tstar_ge_T"] += 1
            w = witnesses[(int(a[i]), int(a[j]))]
            if not w:
                counts[b]["nocf"] += 1
                continue
            counts[b]["kept" if mask[i, j] else "side"] += 1
            gap = float(min(points[c, 0] for c in w) - tstar)
            # Structural check: 2 t_c > t_a + t_b + |x_c-x_a| + |x_c-x_b| >= 2 t*.
            if not gap > -1e-12:
                raise AssertionError(f"negative witness gap {gap}")
            gaps[b].append(gap)
    return {
        "N": int(points.shape[0]),
        "n_A": int(a.size),
        "n_safe": int(np.count_nonzero(safe)),
        "n_exposed": int(a.size - np.count_nonzero(safe)),
        "n_central": int(np.count_nonzero(central)),
        "pairs": counts,
        "gaps": gaps,
    }


def summarize(rows: list[dict], cfg: dict) -> dict:
    ok = [r for r in rows if r.get("status") == "ok"]
    S = len(ok)
    n_safe = np.array([r["n_safe"] for r in ok], dtype=float)
    expect = expected_safe_minimal(cfg["T"], cfg["L"])
    sd = float(n_safe.std(ddof=1)) if S > 1 else float("nan")
    z = (float(n_safe.mean()) - expect) / (sd / math.sqrt(S)) if S > 1 and sd > 0 else float("nan")
    n_a = np.array([r["n_A"] for r in ok], dtype=float)
    n_exp = np.array([r["n_exposed"] for r in ok], dtype=float)
    out = {
        "config": cfg,
        "poisson_mean": RHO * cfg["T"] * cfg["L"] ** 2,
        "S_ok": S,
        "S_refused": sum(r.get("status") == "refused" for r in rows),
        "N_mean": float(np.mean([r["N"] for r in ok])),
        "n_A_mean": float(n_a.mean()),
        "n_safe_mean": float(n_safe.mean()),
        "n_safe_sd": sd,
        "n_safe_expected": expect,
        "control_z": z,
        "control_pass": bool(abs(z) < 3.0),
        "exposed_fraction_pooled": float(n_exp.sum() / n_a.sum()),
        "n_central_mean": float(np.mean([r["n_central"] for r in ok])),
        "n_central_min": int(min(r["n_central"] for r in ok)),
        "bins": {},
    }
    for b in BIN_NAMES:
        tot = {k: sum(r["pairs"][b][k] for r in ok) for k in ("nocf", "side", "kept", "tstar_ge_T")}
        n = tot["nocf"] + tot["side"] + tot["kept"]
        g = np.array([v for r in ok for v in r["gaps"][b]], dtype=float)
        out["bins"][b] = {
            "pairs": n,
            "frac_nocf": tot["nocf"] / n if n else None,
            "frac_side": tot["side"] / n if n else None,
            "frac_kept": tot["kept"] / n if n else None,
            "frac_tstar_ge_T": tot["tstar_ge_T"] / n if n else None,
            "gap_q50": float(np.quantile(g, 0.5)) if g.size else None,
            "gap_q90": float(np.quantile(g, 0.9)) if g.size else None,
            "gap_q99": float(np.quantile(g, 0.99)) if g.size else None,
            "gap_max": float(g.max()) if g.size else None,
        }
    return out


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("--reps", type=int, default=REPS)
    args = ap.parse_args()
    out = Path(args.outdir)
    out.mkdir(parents=True, exist_ok=True)
    timing_only = args.reps != REPS
    root = Path(__file__).resolve().parents[1]

    t0 = time.time()
    all_rows: dict[str, list[dict]] = {}
    summaries = []
    for ci, cfg in enumerate(CONFIGS):
        rows = []
        for rep in range(args.reps):
            # Timing runs use a distinct namespace so no frozen seed is consumed early.
            ns = NAMESPACE + ([999] if timing_only else []) + [ci, rep]
            rng = np.random.default_rng(np.random.SeedSequence(ns))
            ts = time.time()
            try:
                pts = poisson_sprinkle_minkowski_slab(
                    rng, density=RHO, time_extent=cfg["T"], x_extent=cfg["L"], y_extent=cfg["L"]
                )
            except PoissonDrawExceedsLimit as exc:
                rows.append({"rep": rep, "status": "refused", "N": exc.sampled_count})
                continue
            r = measure_one(pts, cfg["T"], cfg["L"])
            r.update({"rep": rep, "status": "ok", "wall_s": time.time() - ts})
            rows.append(r)
        all_rows[cfg["name"]] = rows
        summaries.append(summarize(rows, cfg))
        print(json.dumps({k: v for k, v in summaries[-1].items() if k != "bins"}), flush=True)

    rev = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True, check=False).stdout.strip()
    (out / "rows.json").write_text(json.dumps(all_rows, indent=1, sort_keys=True))
    summary = {
        "timing_only": timing_only,
        "control_pass_all": all(s["control_pass"] for s in summaries),
        "configs": summaries,
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=1, sort_keys=True))
    manifest = {
        "code_revision": rev,
        "script_sha256": sha256(Path(__file__).resolve()),
        "slab_sha256": sha256(root / "src/emergence_lab/causal_set_slab.py"),
        "spatial_sha256": sha256(root / "src/emergence_lab/causal_set_spatial.py"),
        "python": sys.version,
        "numpy": np.__version__,
        "scipy": __import__("scipy").__version__,
        "platform": platform.platform(),
        "seed_namespace": NAMESPACE + ([999] if timing_only else []),
        "reps": args.reps,
        "wall_s_total": time.time() - t0,
        "rows_sha256": sha256(out / "rows.json"),
        "summary_sha256": sha256(out / "summary.json"),
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1, sort_keys=True))
    print("control_pass_all", summary["control_pass_all"], "wall_s", round(manifest["wall_s_total"], 1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
