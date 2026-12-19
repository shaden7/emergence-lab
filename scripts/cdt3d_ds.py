"""Spectral dimension of 3d-cdt geometry files (Question A, 3D option; feasibility tooling).

Usage:
    python scripts/cdt3d_ds.py GEOM.cdt [GEOM2.cdt ...] --starts 20 --sigma-max 300 \
        --seed 1 --sigmas 20 60 100 300 --out ds.json

Reads geometry files written by JorenB/3d-cdt (exportGeometry); it does not run
that code. Writes one JSON record per file with its SHA-256, sizes, slice
sizes, starts used, mean P(sigma) and D(sigma) at the requested sigmas.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import scipy

from emergence_lab.cdt3d_spectral import (
    BH_CHI,
    BH_STEM_MIN_SLICE,
    WALK_BOUNDARIES,
    averaged_return_probability,
    bh_bulk_tetrahedra,
    parse_cdt3d_geometry,
    slab_volumes,
    slice_sizes,
    spectral_dimension_curve,
)


def _git_rev() -> str | None:
    try:
        return subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True,
            cwd=Path(__file__).resolve().parent,
        ).stdout.strip()
    except Exception:  # noqa: BLE001
        return None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("geometry", nargs="+")
    ap.add_argument("--starts", type=int, default=20)
    ap.add_argument("--sigma-max", type=int, default=300)
    ap.add_argument("--sigmas", type=int, nargs="+", default=[20, 60, 100])
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--chi", type=float, default=BH_CHI)
    ap.add_argument("--min-slice", type=int, default=BH_STEM_MIN_SLICE)
    ap.add_argument("--stem-rule", choices=["legacy", "bh"], default="legacy",
                    help="legacy: PR #169 rule; bh: 0911.0401 §4 reading (tetrahedra per slab, max-slab arc)")
    ap.add_argument("--boundary", choices=list(WALK_BOUNDARIES), default="full",
                    help="walk rule at the stem; the paper does not state one")
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    if max(args.sigmas) + 1 > args.sigma_max:
        ap.error("--sigma-max must exceed every requested sigma by at least 1")

    records = []
    for i, path in enumerate(args.geometry):
        raw = Path(path).read_bytes()
        t0 = time.perf_counter()
        geom = parse_cdt3d_geometry(raw.decode())
        p, starts = averaged_return_probability(
            geom, n_starts=args.starts, sigma_max=args.sigma_max,
            seed=args.seed + i, chi=args.chi, min_slice=args.min_slice,
            stem_rule=args.stem_rule, boundary=args.boundary,
        )
        d = spectral_dimension_curve(p, args.sigmas)
        records.append({
            "file": str(path),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "n0": geom.n0, "n3": geom.n3, "T": geom.n_slices,
            "slice_sizes": slice_sizes(geom).tolist(),
            "slab_volumes": slab_volumes(geom).tolist(),
            "bh_bulk_tetrahedra": int(bh_bulk_tetrahedra(geom, args.min_slice).sum())
            if (slab_volumes(geom) >= args.min_slice).any() else 0,
            "seed": args.seed + i,
            "starts": starts.tolist(),
            "P": p.tolist(),
            "D": {str(k): v for k, v in d.items()},
            "seconds": time.perf_counter() - t0,
        })
    manifest = {
        "tool": "scripts/cdt3d_ds.py",
        "code_revision": _git_rev(),
        "argv": sys.argv[1:] if argv is None else argv,
        "chi": args.chi, "min_slice": args.min_slice,
        "stem_rule": args.stem_rule, "boundary": args.boundary,
        "python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
        "host": {"platform": platform.platform(), "machine": platform.machine()},
        "records": records,
    }
    Path(args.out).write_text(json.dumps(manifest, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
