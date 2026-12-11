#!/usr/bin/env python3
"""Issue #37 causal-set gate 1: d_m / d_c envelope arithmetic (design aid only).

No random numbers, no sprinklings, no seeds. Every quantity is either an exact
integral (Mecke formula) or a labelled continuum / diffusive *planning
heuristic*. Nothing here is a measurement or a frozen choice; see
docs/ISSUE37_CAUSAL_SET_DM_DC_PROPOSAL_20261211.md.

Usage: python scripts/causal_set_dm_dc_envelope.py [--out PATH]
"""

from __future__ import annotations

import argparse
import json
import math

from scipy.integrate import quad

# Units: rho = 1, lengths in rho^(-1/3).
SCALABLE_MAX_ELEMENTS = 20000  # src/emergence_lab/causal_set_scalable.py (PR #128)
PR129_R_MAX = 6.0  # largest root radius measured in PR #129
PR129_S_MAX = 3.0  # largest pair separation measured in PR #129


def side_safe_minimal_area_density() -> float:
    """Exact: density per unit spatial area of side-safe minimal elements.

    A side-safe point at height t is minimal iff its past cone (volume
    pi t^3 / 3) is empty, so the density is int_0^inf exp(-pi t^3/3) dt
    (T -> infinity limit; the integrand is < 1e-30 beyond t = 6).
    """
    val, _ = quad(lambda t: math.exp(-math.pi * t**3 / 3.0), 0.0, math.inf)
    return val


def continuum_neighbour_count(lam: float, d: float) -> float:
    """Heuristic: self-inclusive count if path distance equalled Euclidean s."""
    return 1.0 + lam * math.pi * d * d


def isolation_probability(lam: float, d: float) -> float:
    """Heuristic: Poisson-disc probability of no other antichain point within d."""
    return math.exp(-lam * math.pi * d * d)


def diffusive_return(lam: float, d_c: float, sigma: int) -> float:
    """Heuristic: 2D diffusive return probability after sigma steps.

    Step = uniform choice among the self-inclusive disc neighbours, so the
    per-step mean squared displacement is (d_c^2 / 2) * n / (n + 1) with
    n = lam * pi * d_c^2 off-diagonal neighbours. Local CLT:
    Q ~ 1 / (lam * pi * sigma * msd).
    """
    n = lam * math.pi * d_c * d_c
    msd = 0.5 * d_c * d_c * n / (n + 1.0)
    return 1.0 / (lam * math.pi * sigma * msd)


def diffusive_escape(lam: float, d_c: float, sigma: int, radius: float) -> float:
    """Heuristic: Gaussian tail P(|X_sigma| > radius) for the same walk."""
    n = lam * math.pi * d_c * d_c
    msd = 0.5 * d_c * d_c * n / (n + 1.0)
    return math.exp(-radius * radius / (sigma * msd))


def max_l_at_cap(t_slab: float) -> float:
    """Largest square side L with Poisson mean T L^2 equal to the scalable cap."""
    return math.sqrt(SCALABLE_MAX_ELEMENTS / t_slab)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    lam = side_safe_minimal_area_density()
    out: dict = {
        "units": "rho=1, lengths in rho^(-1/3)",
        "lambda_side_safe_minimal_per_area_exact": lam,
        "neighbour_counts_heuristic": {},
        "geometry_radius": {},
        "transport": {},
        "cap_geometry": {},
    }
    for d in (0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 8.0, 16.0):
        out["neighbour_counts_heuristic"][str(d)] = {
            "n_bar": continuum_neighbour_count(lam, d),
            "p_isolated": isolation_probability(lam, d),
        }
    # Geometry channel: slope log2(n(2 d_c)/n(d_c)) needs radius 2 * d_c_max.
    for dcmax in (1.5, 2.0, 4.0, 8.0):
        out["geometry_radius"][str(dcmax)] = {
            "R_H": 2 * dcmax,
            "fits_PR129_envelope_with_s_e_2": 2 * dcmax + 2.0 <= PR129_R_MAX,
        }
    # Transport channel: radius at which the heuristic escape mass is <= 1 % of Q(2 sigma).
    for d_c in (1.5, 2.0, 3.0):
        rows = {}
        for sigma in (1, 2, 4, 8, 16, 32):
            two_sigma = 2 * sigma  # the dyadic slope also needs Q(2 sigma)
            q = diffusive_return(lam, d_c, two_sigma)
            radius = 0.0
            while diffusive_escape(lam, d_c, two_sigma, radius) > 0.01 * q:
                radius += 0.5
            rows[str(sigma)] = {
                "Q_2sigma_heuristic": q,
                "R_s_heuristic_1pct": radius,
                # Exact: a closed walk of m steps reaches hop floor(m/2); that vertex needs its own
                # neighbour count, so Q(m) depends only on the path-metric ball of radius
                # (floor(m/2) + 1) * d_c (d is a metric). For m = 2 sigma: (sigma + 1) * d_c.
                "exact_support_radius": (two_sigma // 2 + 1) * d_c,
            }
        out["transport"][str(d_c)] = rows
    # Cap geometry: L <= sqrt(cap / T); roots in a central disc of radius r_root need
    # r_root + R_an + s_e + h <= L/2 with h a side margin for witnesses (t_c q99 ~ 3, PR #127 review).
    for t_slab in (4.5, 5.5):
        lmax = max_l_at_cap(t_slab)
        out["cap_geometry"][str(t_slab)] = {
            "L_max": lmax,
            "R_an_max_for_r_root_5_s_e_3_h_3": lmax / 2 - 5 - 3 - 3,
            "packed_relation_MiB_at_cap": SCALABLE_MAX_ELEMENTS * math.ceil(SCALABLE_MAX_ELEMENTS / 8) / 2**20,
        }
    text = json.dumps(out, indent=2, sort_keys=True)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
