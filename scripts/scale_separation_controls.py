"""Exact controls for the Issue #37 scale-separation criterion. Deterministic: no random numbers, no target model.

Four graphs or operators with known answers:
 Z2   simple random walk on Z^2. One length (the lattice spacing).
 SUB  Z^2 with every edge replaced by a path of `ell` edges. Second length `ell`; 1-dimensional below it, 2-dimensional above.
 LIF  operator w + lam^2 w^2 on Z^2 (w = 1 - cos average). Second length `lam`; changes transport only, the graph is Z^2.
      For lam > 0 it is not a Markov generator (wrong sign at two steps); Q is a heat trace, not a return probability.
 GAS  triangular lattice with every up-triangle replaced by a Sierpinski gasket of side `ell` = 2^n. Short scales:
      d_H = log 3/log 2, walk dimension log 5/log 2 (not 2), d_s = 2 log 3/log 5. Large scales: 2-dimensional. Its crossover
      time is 5^n = ell^2.32, so it tests whether time windows may be fixed in units of ell^2.

Conventions (design memo 1.2): d_s(s) = -2 log2[Q(2s)/Q(s)], Q(s) = P^{2s}(x,x) averaged over vertices, or the heat trace at
time s for LIF; d_H(r) = log2[B(2r)/B(r)], with B the closed graph ball averaged over vertices.

Usage: python scripts/scale_separation_controls.py > controls.json
"""
from __future__ import annotations

import json
from math import lgamma, log

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

S_OVER = (1 / 64, 1 / 16, 1 / 4, 1, 4, 16)      # times in units of the squared second length
R_OVER = (1 / 8, 1 / 4, 1 / 2, 1, 2, 4)         # radii in units of the second length
LENGTHS = (8, 16, 32, 64)
NK = 1024
NK_LIF = 2048                                   # at lam = 64 and s = 16 lam^2 a 1024 grid is off by 0.001 in d_s
NK_GAS = 128
GAS_DS_LEVELS = range(3, 10)                    # ell = 8 ... 512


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


def gasket_spectrum(nk: int, level: int, shift: float = 0.5) -> tuple[np.ndarray, np.ndarray, int]:
    """Eigenvalues z of 1 - P with weights (sum 1) and vertices per cell, by spectral decimation: z' (5 - 4 z') = z.

    Every eigenvalue lifts to both roots, except 3/2, which lifts to 3/4 only. New modes: 3/2 once per old vertex, and 5/4
    for the remaining dimension. The start is the triangular lattice on an nk x nk momentum grid."""
    k = 2 * np.pi * (np.arange(nk) + shift) / nk
    z = (1 - (np.cos(k)[:, None] + np.cos(k)[None, :] + np.cos(k[:, None] - k[None, :])) / 3).ravel()
    w = np.ones(z.size) / z.size
    vertices, triangles = 1, 1
    for step in range(level):
        both = np.ones(z.size, bool) if step == 0 else np.abs(z - 1.5) > 1e-9
        root = np.sqrt(np.maximum(25 - 16 * z, 0))
        lifted = np.r_[w, w[both]]
        new = vertices + 3 * triangles
        z = np.r_[(5 + root) / 8, ((5 - root) / 8)[both], 1.5, 1.25]
        w = np.r_[lifted, vertices, new - lifted.sum() - vertices]
        vertices, triangles = new, 3 * triangles
    return z, w / vertices, vertices


def gasket_lattice(cells: int, level: int) -> tuple[csr_matrix, np.ndarray]:
    """Adjacency and lattice coordinates of the cells x cells torus of level-`level` gaskets."""
    ell = 2 ** level
    side = cells * ell
    tri = np.array([[(i, j), (i + 1, j), (i, j + 1)] for i in range(cells) for j in range(cells)]) * ell
    for _ in range(level):
        a, b, c = tri[:, 0], tri[:, 1], tri[:, 2]
        ab, bc, ca = (a + b) // 2, (b + c) // 2, (c + a) // 2
        tri = np.concatenate([np.stack(t, 1) for t in ((a, ab, ca), (ab, b, bc), (ca, bc, c))])
    tri %= side
    code = tri[..., 0] * side + tri[..., 1]
    ids, inv = np.unique(code, return_inverse=True)
    inv = inv.reshape(code.shape)
    u, v = np.r_[inv[:, 0], inv[:, 1], inv[:, 2]], np.r_[inv[:, 1], inv[:, 2], inv[:, 0]]
    adj = csr_matrix((np.ones(2 * len(u)), (np.r_[u, v], np.r_[v, u])), shape=(len(ids), len(ids)))
    return adj, np.stack([ids // side, ids % side], 1)


def balls_gasket(level: int, cells: int = 17) -> np.ndarray:
    """Closed ball volumes for r = 0 ... 8 ell, averaged over all vertices of one cell (BFS; 17 cells exclude wrapping)."""
    ell = 2 ** level
    adj, xy = gasket_lattice(cells, level)
    x, y = (xy - cells // 2 * ell).T
    roots = np.flatnonzero((x >= 0) & (y >= 0) & (x + y <= ell) & (x < ell) & (y < ell))
    counts = np.zeros(8 * ell + 1)
    for part in np.array_split(roots, max(1, len(roots) // 40)):
        d = shortest_path(adj, unweighted=True, indices=part)
        counts += np.bincount(d[d <= 8 * ell].astype(int), minlength=8 * ell + 1)
    return np.cumsum(counts) / len(roots)


def slope_s(q, s) -> float:
    return float(-2 * np.log2(q(2 * s) / q(s)))


def slope_h(b, r) -> float:
    return float(np.log2(b(2 * r) / b(r)))


def main(lengths=LENGTHS, gas_levels=GAS_DS_LEVELS) -> None:
    mu, mu_lif = mu_grid(NK), mu_grid(NK_LIF)
    doc = {"Z2": {"d_s": {str(s): slope_s(q_z2, s) for s in (1, 2, 4, 8, 16, 64, 256, 1024)},
                  "d_H": {str(r): slope_h(ball_z2, r) for r in (1, 2, 4, 8, 16, 64, 256)}},
           "SUB": {}, "LIF": {}, "GAS": {}, "s_over_length_squared": S_OVER, "r_over_length": R_OVER}
    for n in lengths:
        doc["SUB"][str(n)] = {
            "d_s": [slope_s(lambda s: q_sub(int(s), n, mu), c * n * n) for c in S_OVER],
            "d_H": [slope_h(lambda r: ball_sub(int(r), n), c * n) for c in R_OVER]}
        doc["LIF"][str(n)] = {
            "d_s": [slope_s(lambda t: q_lif(t, n, mu_lif), c * n * n) for c in S_OVER],
            "d_H": [slope_h(ball_z2, int(c * n)) for c in R_OVER]}
        balls = balls_gasket(n.bit_length() - 1)
        doc["GAS"][str(n)] = {"d_H": [slope_h(lambda r: balls[int(r)], c * n) for c in R_OVER]}
    for level in gas_levels:
        z, w, _ = gasket_spectrum(NK_GAS, level)
        base = np.abs(1 - z)

        def q_gas(s: int) -> float:
            return float(np.sum(w * base ** (2 * s)))

        row = doc["GAS"].setdefault(str(2 ** level), {})
        for name, unit in (("d_s_units_ell_squared", 4 ** level), ("d_s_units_crossover_time", 5 ** level)):
            row[name] = [slope_s(q_gas, max(1, round(c * unit))) for c in S_OVER]
    print(json.dumps(doc, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
