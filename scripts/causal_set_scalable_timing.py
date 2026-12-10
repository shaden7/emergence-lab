"""Issue #37 causal-set gate 1: timing/resource benchmark of the packed path (non-gated).

Engineering measurement only: wall time and peak RSS of the packed relation,
minimal antichain, suspended volumes, all-pairs minimum witnesses and side censor
on rho = 1 slab sprinklings with T = 3.5 (the P3 height the PR #127 review
suggested) and L chosen for Poisson means of about 10^3, 3x10^3 and 10^4. It
reports no physics observable and draws only from the engineering namespace
SeedSequence([20261210, 37, 2, 999, size_index, rep]), disjoint from every
Issue-37 gated or measurement namespace.

Usage: python scripts/causal_set_scalable_timing.py OUTDIR [--max-n 10000] [--reps 2]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import resource
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

from emergence_lab.causal_set_scalable import (
    minimal_antichain_packed,
    minimum_common_future_witnesses_packed,
    minkowski_slab_relation_packed,
    poisson_sprinkle_minkowski_slab_scalable,
    side_boundary_censor_mask_packed,
    suspended_volumes_packed,
)

T = 3.5
SIZES = [(1000, 17.0), (3000, 29.25), (10000, 53.5)]  # (nominal N, L); mean = T L^2


def rss_mb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("--max-n", type=int, default=10000)
    ap.add_argument("--reps", type=int, default=2)
    args = ap.parse_args()
    out = Path(args.outdir)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for si, (nominal, L) in enumerate(SIZES):
        if nominal > args.max_n:
            continue
        for rep in range(args.reps):
            rng = np.random.default_rng(np.random.SeedSequence([20261210, 37, 2, 999, si, rep]))
            pts = poisson_sprinkle_minkowski_slab_scalable(
                rng, density=1.0, time_extent=T, x_extent=L, y_extent=L
            )
            tm = {}
            t0 = time.perf_counter()
            rel = minkowski_slab_relation_packed(pts)
            tm["relation_s"] = time.perf_counter() - t0
            t0 = time.perf_counter()
            a = minimal_antichain_packed(rel)
            tm["antichain_s"] = time.perf_counter() - t0
            t0 = time.perf_counter()
            vol = suspended_volumes_packed(rel, a)
            tm["volumes_s"] = time.perf_counter() - t0
            t0 = time.perf_counter()
            w = minimum_common_future_witnesses_packed(rel, a, volumes=vol)
            tm["witnesses_all_pairs_s"] = time.perf_counter() - t0
            t0 = time.perf_counter()
            side_boundary_censor_mask_packed(
                pts, rel, a, time_extent=T, x_extent=L, y_extent=L, witnesses=w
            )
            tm["side_mask_s"] = time.perf_counter() - t0
            row = {
                "nominal_N": nominal, "L": L, "rep": rep, "N": int(pts.shape[0]),
                "n_A": int(a.size), "pairs": len(w),
                "exact_fallback_pairs": rel.exact_fallback_pairs,
                "packed_bytes": int(rel.rows.nbytes), "peak_rss_mb": rss_mb(), **tm,
            }
            rows.append(row)
            print(json.dumps(row), flush=True)
    root = Path(__file__).resolve().parents[1]
    rev = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True,
                         text=True, check=False).stdout.strip()
    (out / "timing.json").write_text(json.dumps(rows, indent=1, sort_keys=True))
    manifest = {
        "code_revision": rev,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "module_sha256": hashlib.sha256(
            (root / "src/emergence_lab/causal_set_scalable.py").read_bytes()).hexdigest(),
        "python": sys.version, "numpy": np.__version__, "platform": platform.platform(),
        "cpu_count": __import__("os").cpu_count(),
        "seed_namespace": [20261210, 37, 2, 999], "reps": args.reps, "max_n": args.max_n,
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
