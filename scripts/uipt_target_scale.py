"""Issue #37 UIPT arm: target-scale arithmetic (WORKFLOW_POLICY 3a item 1). Draws no map seeds.

Reads the committed non-gated pilot (k = 70, 200 maps, R = 20) and reports
 - maps needed for 95 % marginal power of the one-sided t test at margin delta, for an excess decline e beyond delta;
 - the offset a in B(r) ~ c (r + a)^4 that matches each pilot mean d_H(r) (with a map bootstrap), and the radius at which that
   form comes within a given distance of the asymptotic value 4.
The offset form is a planning assumption, not a fitted law. No UV-IR contrast is read.

Usage: python scripts/uipt_target_scale.py OUT.json
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.stats import nct, t

PILOT = Path(__file__).resolve().parents[1] / "docs/experiments/2026-12-09-uipt-nongated-pilot/results.json"
D_INF = 4.0


def power(n: int, excess: float, sd: float, alpha: float = 0.05) -> float:
    """P(reject H0: Delta >= -delta) when Delta = -delta - excess, n independent Gaussian maps."""
    return float(nct.cdf(-t.ppf(1 - alpha, n - 1), n - 1, -excess * math.sqrt(n) / sd))


def maps_needed(excess: float, sd: float, target: float = 0.95) -> int:
    lo, hi = 3, 10**7
    while lo < hi:
        mid = (lo + hi) // 2
        if power(mid, excess, sd) >= target:
            hi = mid
        else:
            lo = mid + 1
    return lo


def offset_dh(r: float, a: float) -> float:
    return D_INF * math.log2((2 * r + a) / (r + a))


def offset_from_dh(r: float, dh: float) -> float:
    f = 2 ** (dh / D_INF)
    return (2 * r - f * r) / (f - 1)


def radius_within(eps: float, a: float) -> float:
    """Smallest r with offset_dh(r, a) >= 4 - eps (closed form)."""
    f = 2 ** ((D_INF - eps) / D_INF)
    return a * (f - 1) / (2 - f)


def main(out: str) -> None:
    res = json.loads(PILOT.read_text())
    doc: dict = {"pilot": str(PILOT.relative_to(PILOT.parents[3])), "maps_needed": {}}
    for grid in ("primary", "extension"):
        for ch in ("ds", "dH"):
            sd = sorted(w["sigma_U"] for w in res["grids"][grid][ch]["windows"] if w["admissible"])
            q = {"min": sd[0], "median": float(np.median(sd)), "max": sd[-1]}
            doc["maps_needed"][f"{grid}/{ch}"] = {
                k: {"sigma_U": v, **{f"e={e}": maps_needed(e, v) for e in (0.05, 0.1, 0.2)}} for k, v in q.items()}
    b = np.array([m["B"] for m in res["per_map"]], dtype=float)
    dh = np.log2(b[:, 2:21:2] / b[:, 1:11]).mean(axis=0)
    a = [offset_from_dh(r, d) for r, d in zip(range(1, 11), dh)]
    doc["offset_a_by_r"] = a
    rng = np.random.default_rng(20261215)          # resamples committed pilot maps; draws no map seed
    logs = np.log2(b[:, 2:21:2] / b[:, 1:11])
    boot = np.array([[offset_from_dh(r, d) for r, d in zip(range(1, 11), logs[rng.integers(0, len(logs), len(logs))].mean(0))]
                     for _ in range(2000)])
    doc["offset_a_boot95"] = np.percentile(boot, [2.5, 97.5], axis=0).T.tolist()
    v20 = float(b[:, 20].mean())
    doc["dH_target"] = []
    for eps in (0.3, 0.2, 0.1):
        for aa in (min(a[3:]), max(a[3:])):
            r = radius_within(eps, aa)
            doc["dH_target"].append({"eps": eps, "a": aa, "r": r, "R": 2 * r,
                                     "mean_ball_volume": v20 * ((2 * r + aa) / (20 + aa)) ** 4,
                                     "boundary_scale_vs_R20": (2 * r / 20) ** 2})
    doc["mean_B20"] = v20
    Path(out).write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
