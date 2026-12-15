"""Exact controls for the Issue #37 scale-separation criterion. Deterministic: no random numbers, no target model.

Three graphs or operators with known answers, all built on Z^2:
 Z2   simple random walk on Z^2. One length (the lattice spacing).
 SUB  Z^2 with every edge replaced by a path of `ell` edges. Second length `ell`; 1-dimensional below it, 2-dimensional above.
 LIF  operator w + lam^2 w^2 on Z^2 (w = 1 - cos average). Second length `lam`; changes transport only, the graph is Z^2.
      For lam > 0 it is not a Markov generator (wrong sign at two steps); Q is a heat trace, not a return probability.

Conventions (design memo 1.2): d_s(s) = -2 log2[Q(2s)/Q(s)], Q(s) = P^{2s}(x,x) averaged over vertices, or the heat trace at
time s for LIF; d_H(r) = log2[B(2r)/B(r)], with B the closed graph ball averaged over vertices.

Usage: python scripts/scale_separation_controls.py > controls.json
"""
from __future__ import annotations

import json
from math import lgamma, log

import numpy as np

S_OVER = (1 / 64, 1 / 16, 1 / 4, 1, 4, 16)      # times in units of the squared second length
R_OVER = (1 / 8, 1 / 4, 1 / 2, 1, 2, 4)         # radii in units of the second length
LENGTHS = (8, 16, 32, 64)
NK = 1024


def mu_grid(nk: int, shift: float = 0.5) -> np.ndarray:
    """Eigenvalues (cos k1 + cos k2)/2 on an nk x nk momentum grid (shift 0: torus, 1/2: midpoint rule)."""
    c = np.cos(2 * np.pi * (np.arange(nk) + shift) / nk)
    return ((c[:, None] + c[None, :]) / 2).ravel()


def q_z2(s: int) -> float:
    """Exact P^{2s}(0,0) on Z^2: (binom(2s, s) / 4^s)^2."""
    return float(np.exp(2 * (lgamma(2 * s + 1) - 2 * lgamma(s + 1) - 2 * s * log(2))))


def q_sub(s: int, ell: int, mu: np.ndarray) -> float:
    """Vertex-averaged P^{2s} on the subdivided lattice. Spectrum: cos(theta) with cos(ell theta) = mu (ell values per
    momentum) and ell - 1 modes cos(pi j / ell) that vanish on the original vertices."""
    a = np.arccos(np.clip(mu, -1, 1))
    tot = sum(float(np.mean(np.cos((a + 2 * np.pi * j) / ell) ** (2 * s))) for j in range(ell))
    tot += float(np.sum(np.cos(np.pi * np.arange(1, ell) / ell) ** (2 * s)))
    return tot / (2 * ell - 1)


def q_lif(t: float, lam: float, mu: np.ndarray) -> float:
    w = 1 - mu
    return float(np.mean(np.exp(-t * (w + lam * lam * w * w))))


def ball_z2(r: int) -> int:
    return 2 * r * r + 2 * r + 1


def ball_sub(r: int, ell: int) -> float:
    """Vertex-averaged closed ball of radius r on the infinite subdivided lattice, by exact counting."""
    n = r // ell + 3
    g = np.arange(-n, n + 2)
    total = 0
    for x in range(ell):                         # root at distance x from (0,0) on the edge to (1,0); x = 0 is a junction
        d0 = x + ell * (np.abs(g)[:, None] + np.abs(g)[None, :])
        d1 = (ell - x) + ell * (np.abs(g - 1)[:, None] + np.abs(g)[None, :])
        d = np.minimum(d0, d1)
        count = int(np.sum(d <= r))
        for a, b, horizontal in ((d[:-1, :], d[1:, :], True), (d[:, :-1], d[:, 1:], False)):
            left, right = np.maximum(r - a, 0), np.maximum(r - b, 0)
            inner = np.minimum(left + right, ell - 1)
            if horizontal and x > 0:             # the root's own edge is entered from the root, not only from its ends
                i, j = n, n
                y = np.arange(1, ell)
                near = np.minimum(np.abs(y - x), np.minimum(a[i, j] + y, b[i, j] + ell - y))
                inner[i, j] = int(np.sum(near <= r))
            count += int(inner.sum())
        total += count * (1 if x == 0 else 2)    # horizontal and vertical edges are equivalent
    return total / (2 * ell - 1)


def slope_s(q, s) -> float:
    return float(-2 * np.log2(q(2 * s) / q(s)))


def slope_h(b, r) -> float:
    return float(np.log2(b(2 * r) / b(r)))


def main(lengths=LENGTHS) -> None:
    mu = mu_grid(NK)
    doc = {"Z2": {"d_s": {str(s): slope_s(q_z2, s) for s in (1, 2, 4, 8, 16, 64, 256, 1024)},
                  "d_H": {str(r): slope_h(ball_z2, r) for r in (1, 2, 4, 8, 16, 64, 256)}},
           "SUB": {}, "LIF": {}, "s_over_length_squared": S_OVER, "r_over_length": R_OVER}
    for n in lengths:
        doc["SUB"][str(n)] = {
            "d_s": [slope_s(lambda s: q_sub(int(s), n, mu), c * n * n) for c in S_OVER],
            "d_H": [slope_h(lambda r: ball_sub(int(r), n), c * n) for c in R_OVER]}
        doc["LIF"][str(n)] = {
            "d_s": [slope_s(lambda t: q_lif(t, n, mu), c * n * n) for c in S_OVER],
            "d_H": [slope_h(ball_z2, int(c * n)) for c in R_OVER]}
    print(json.dumps(doc, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
