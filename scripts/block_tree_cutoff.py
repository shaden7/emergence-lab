"""Exact check for the Issue #37 closing memo, section 6: block tree of block-weighted planar maps.

Deterministic, no sampling and no map geometry. For weight u <= 9/5 per block, the offspring law is
P(2j children) = u b_j (4/27)^j / (1 + u/3), b_j = number of rooted non-separable maps with j edges.
Reports the mean m(u) and h^2 P(height >= h). The sum over j is truncated at J; the lost mean is O(J^-1/2).
"""
import json
from math import lgamma, log

import numpy as np

U_CRITICAL = 9 / 5


def offspring(u, J=400_000):
    """Number of children 2j and its probability for j >= 1."""
    if not 0 < u <= U_CRITICAL:
        raise ValueError("only 0 < u <= 9/5 is covered")
    j = np.arange(1, J + 1)
    log_b = np.array([log(2) + lgamma(3 * k - 2) - lgamma(k + 1) - lgamma(2 * k) for k in j])
    return 2 * j, u * np.exp(log_b + j * log(4 / 27)) / (1 + u / 3)


def mean_exact(u):
    return 8 * u / (3 * (3 + u))


def survival(children, p, heights):
    """P(height >= h) of the Galton-Watson tree for each h in heights."""
    q, out = 1.0, {}
    for h in range(1, max(heights) + 1):
        q = float(p.sum() if h == 1 else -(p * np.expm1(children * np.log1p(-q))).sum())
        if h in heights:
            out[h] = q
    return out


def main():
    rows = []
    for u in (1.7, 1.75, 1.775, 1.79, 1.8):
        children, p = offspring(u)
        m = mean_exact(u)
        surv = survival(children, p, (10, 20, 50, 100, 200, 400))
        rows.append({
            "u": u, "mean_exact": round(m, 6), "mean_truncated_sum": round(float((children * p).sum()), 6),
            "cutoff_1_over_1_minus_m": round(1 / (1 - m), 2) if u < U_CRITICAL else None,
            "h2_survival": {str(h): round(h * h * q, 4) for h, q in surv.items()},
        })
    print(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main()
