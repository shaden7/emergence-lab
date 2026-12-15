"""Issue #37 causal-set arm: post-hoc check of the inverted E6/E7 curve as a length calibration (NOT a test).

Calibration under proposal: d = G(s) = mu s + a s^(1-q) with the POW parameters frozen in the E7 preregistration,
inverted to d_cal = G^-1(d). Reads the extracted E6 and E7 release tarballs (all values already seen) and reports, per
arm and window of s, the replicate medians of d/s and of d_cal/s, plus the elasticity of G.

No neighbour count, slope, return probability or UV/IR contrast is computed here.

Usage: python scripts/causal_set_length_calibration.py <e6>/batch/chunks <e7>/batch/chunks > calibration.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

MU, A, Q = 0.780130, 0.853832, 0.732928          # FORMS["POW"] of scripts/causal_set_e7_longrange.py
XW, R_LO, R_W = 0.05, 0.5, 1e-4                  # histogram layout of E6/E7 (bin 0 underflow, last bin overflow)
ARMS = {"fit": (0, 24.0), "heldout": (0, 24.0), "transport": (0, 32.0), "long": (1, 16.0)}
WINDOWS = [(2.4, 4.8), (4.8, 7.2), (7.2, 9.6), (9.6, 14.4), (14.4, 19.2), (19.2, 24.0), (24.0, 48.0), (48.0, 72.0),
           (72.0, 96.0), (96.0, 120.0), (120.0, 144.0), (144.0, 168.0)]
S_MAX = {"fit": 96.0, "heldout": 96.0, "transport": 128.0, "long": 168.0}
BAND = (8.0, 16.0)                               # fixed D1(b) band of the gate-1 proposal


def forward(s):
    s = np.asarray(s, dtype=float)
    return MU * s + A * s ** (1.0 - Q)


def inverse(d: float) -> float:
    """Unique s > 0 with G(s) = d (G increases from 0), by bisection."""
    if d < 0:
        raise ValueError("negative distance")
    lo, hi = 0.0, d / MU
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if forward(mid) < d else (lo, mid)
    return 0.5 * (lo + hi)


def elasticity(s: float) -> float:
    """d ln G / d ln s. A count growing as s^D has local slope D / elasticity in the raw distance."""
    return float((MU + A * (1.0 - Q) * s ** -Q) / (MU + A * s ** -Q))


def fine_bins(lo: float, hi: float, ell: float) -> tuple[int, int]:
    """Whole fine bins inside [lo, hi)."""
    w = XW * ell
    return int(np.ceil(lo / w - 1e-9)), int(np.floor(hi / w + 1e-9))


def median(z: dict, i: int, j: int) -> float:
    """Lower median of d/s in the fine bins [i, j); unreachable pairs count as +inf."""
    h, n = z["hist"][i:j].sum(axis=0), int(z["n"][i:j].sum())
    b = int(np.searchsorted(np.cumsum(h), (n + 1) // 2))
    if b <= 0 or b >= h.size - 1:
        raise ValueError("median outside the histogram range")
    return R_LO + (b - 0.5) * R_W


def load(root: Path, arm: str) -> list[dict]:
    out = []
    for f in sorted(Path(root).rglob(f"hist_{arm}_*.npz")):
        with np.load(f) as z:
            out.append({"hist": z["vertex_hist"], "n": z["vertex_n"], "inv": z["vertex_sum_inv_x"]})
    return out


def cell(zs: list[dict], lo: float, hi: float, ell: float) -> dict | None:
    i, j = fine_bins(lo, hi, ell)
    if j <= i:
        return None
    s = ell * sum(int(z["n"][i:j].sum()) for z in zs) / sum(float(z["inv"][i:j].sum()) for z in zs)
    raw = [median(z, i, j) for z in zs]
    cum = np.cumsum(sum(z["hist"][i:j].sum(axis=0) for z in zs))
    n = sum(int(z["n"][i:j].sum()) for z in zs)
    bins = [int(np.searchsorted(cum, p * n)) for p in (0.05, 0.95)]      # None: outside the histogram range
    q05, q95 = (R_LO + (b - 0.5) * R_W if 0 < b < cum.size - 1 else None for b in bins)
    cal = [inverse(r * s) / s for r in raw]
    return {"s_lo": i * XW * ell, "s_hi": j * XW * ell, "s_eff": s, "raw_median": float(np.median(raw)), "raw_q05": q05, "raw_q95": q95,
            "cal_median": float(np.median(cal)), "cal_min": min(cal), "cal_max": max(cal)}


def main(argv: list[str]) -> None:
    roots = [Path(p) for p in argv]
    doc: dict = {"parameters": {"mu": MU, "a": A, "q": Q}, "arms": {},
                 "elasticity": {str(s): elasticity(s) for s in (2.0, 4.0, 5.0, 8.0, 16.0, 24.0, 64.0, 163.0)}}
    for arm, (k, ell) in ARMS.items():
        zs = load(roots[k], arm)
        rows = [cell(zs, lo, hi, ell) for lo, hi in WINDOWS if hi <= S_MAX[arm] + 1e-9]
        doc["arms"][arm] = {"ell": ell, "replicates": len(zs), "band_8_16": cell(zs, *BAND, ell),
                            "windows": [r for r in rows if r is not None]}
    print(json.dumps(doc, indent=1, sort_keys=True))


if __name__ == "__main__":
    main(sys.argv[1:])
