"""Crossover lengths and times of a 2D uniform spanning tree with sparse extra edges (Issue #37 successor question).

Model: uniform spanning tree of the L x L periodic square lattice (frozen D2 Wilson generator), plus each missing lattice
edge independently with probability eps = 1/Lam. Protocol: docs/ISSUE37_TREE_CROSSOVER_PREREG_20261216.md.

Per instance:
 B(r)  closed graph balls, r = 0 ... r_max, averaged over uniform random roots (exact BFS).
 Q(s)  (1/N) tr P^{2s}, Hutchinson estimate with +-1 vectors. P^{2s} is applied through its Chebyshev expansion, so one
       recursion gives all s. The truncated weight is below 1e-12.
d_H(r) = log2[B(2r)/B(r)]; d_s(s) = -2 log2[Q(2s)/Q(s)], both from instance means. The crossover scale of a channel is the
largest scale at which its slope is below the midpoint between the short- and the large-scale value.

Usage (batch chunk contract): python scripts/tree_crossover.py --chunk-index i --chunk-count n --out DIR [--timing]
       python scripts/tree_crossover.py --summarize DIR [DIR ...] > summary.json
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import resource
import sys
import time
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.special import gammaln
from scipy.stats import t as student

from emergence_lab.batch_spec import add_chunk_arguments, chunk_items
from emergence_lab.dimension_d2 import wilson_parents_torus

PREREGISTERED = False                           # science seeds are refused until a later-pass review sets this to True
NAMESPACE = [20261216, 37, 16]
TIMING_TAG = 999
REPS = 16
ROOTS = 256
VECTORS = 4
# arm: (Lam, L, r_max, log2 of the largest s). Arm 0 is descriptive.
# Arm 4 repeats Lam = 64 at half the side, i.e. at the ratio Lam/L of arm 3 (finite-size check).
ARMS = {0: (16, 1024, 496, 20), 1: (32, 1024, 496, 21), 2: (64, 2048, 1008, 23), 3: (128, 2048, 1008, 24),
        4: (64, 1024, 496, 23)}
PRIMARY = (1, 2, 3)
THRESHOLD = {"H": (8 / 5 + 2) / 2, "s": (16 / 13 + 2) / 2}


def build(side: int, eps: float, rng: np.random.Generator) -> tuple[np.ndarray, int]:
    """Neighbour table (N x 4, -1 where the edge is absent; columns -x, +x, -y, +y) and the number of extra edges."""
    parent, _ = wilson_parents_torus(side, rng)
    n = side * side
    v = np.arange(n)
    x, y = v % side, v // side
    right, up = y * side + (x + 1) % side, ((y + 1) % side) * side + x
    tree_right = (parent == right) | (parent[right] == v)
    tree_up = (parent == up) | (parent[up] == v)
    extra = rng.random((2, n)) < eps
    has_right, has_up = tree_right | extra[0], tree_up | extra[1]
    table = np.full((n, 4), -1, dtype=np.int64)
    table[has_right, 1] = right[has_right]
    table[right[has_right], 0] = v[has_right]
    table[has_up, 3] = up[has_up]
    table[up[has_up], 2] = v[has_up]
    return table, int(has_right.sum() + has_up.sum()) - (n - 1)


def mean_balls(table: np.ndarray, roots: np.ndarray, r_max: int) -> np.ndarray:
    seen = np.zeros(len(table) + 1, dtype=np.int64)     # the last entry absorbs the -1 neighbours
    total = np.zeros(r_max + 1)
    for stamp, root in enumerate(roots, 1):
        seen[root] = stamp
        seen[-1] = stamp
        front = np.array([root])
        size = 1
        total[0] += 1
        for r in range(1, r_max + 1):
            new = table[front].ravel()
            new = np.unique(new[seen[new] != stamp])
            seen[new] = stamp
            size += len(new)
            total[r] += size
            front = new
    return total / len(roots)


def chebyshev_weights(power: int, k_max: int) -> np.ndarray:
    """Weights of T_0, T_2, ..., T_{k_max} in x^power (power and k_max even); they are positive and sum to 1."""
    k = np.arange(0, min(k_max, power) + 1, 2)
    w = np.exp(gammaln(power + 1) - gammaln((power - k) / 2 + 1) - gammaln((power + k) / 2 + 1) + (1 - power) * np.log(2))
    w[0] /= 2
    return np.r_[w, np.zeros(k_max // 2 + 1 - len(w))]


def k_needed(power: int) -> int:
    """Even order beyond which the weights sum to less than 2 exp(-k^2 / (2 power)) < 1e-12."""
    k = int(np.ceil(np.sqrt(2 * power * np.log(2e12))))
    return min(power, k + k % 2)


def return_probabilities(table: np.ndarray, times: np.ndarray, rng: np.random.Generator, vectors: int) -> np.ndarray:
    """Hutchinson estimate of (1/N) tr P^{2s} for each s in `times`."""
    n = len(table)
    row, col = np.nonzero(table >= 0)
    deg = np.bincount(row, minlength=n)
    target = table[row, col]
    sym = csr_matrix((1 / np.sqrt(deg[row] * deg[target]), (row, target)), shape=(n, n))
    z = rng.integers(0, 2, size=(n, vectors)) * 2.0 - 1
    half = k_needed(2 * int(times.max())) // 2
    moments = np.empty(half + 1)                # normalised trace of T_{2k} = 2 T_k^2 - 1
    moments[0] = 1
    prev, cur = z, sym @ z
    for k in range(1, half + 1):
        moments[k] = 2 * np.vdot(cur, cur) / z.size - 1
        if k < half:
            nxt = sym @ cur
            nxt *= 2
            nxt -= prev
            prev, cur = cur, nxt
    return np.array([chebyshev_weights(2 * int(s), 2 * half) @ moments for s in times])


def time_grid(log2_max: int) -> np.ndarray:
    """Quarter-octave grid, closed under doubling from s = 16 on: round(2^(j/4)) is replaced by 2^i * round(16 * 2^(f/4))."""
    out = {2 ** i * round(16 * 2 ** (f / 4)) for i in range(log2_max - 4) for f in range(4)}
    return np.array(sorted(out | {1, 2, 4, 8, 2 ** log2_max}))


def run_instance(arm: int, rep: int, timing: bool) -> tuple[dict, dict]:
    lam, side, r_max, log2_s = ARMS[arm]
    seeds = np.random.SeedSequence(NAMESPACE + ([TIMING_TAG] if timing else []) + [arm, rep]).spawn(3)
    graph_rng, root_rng, vec_rng = (np.random.default_rng(s) for s in seeds)
    clock = [time.time()]
    table, extra = build(side, 1 / lam, graph_rng)
    clock.append(time.time())
    balls = mean_balls(table, root_rng.choice(side * side, ROOTS, replace=False), r_max)
    clock.append(time.time())
    times = time_grid(log2_s)
    q = return_probabilities(table, times, vec_rng, VECTORS)
    clock.append(time.time())
    meta = {"arm": arm, "rep": rep, "Lam": lam, "L": side, "extra_edges": extra, "timing": timing,
            "seconds": dict(zip(("graph", "balls", "returns"), np.diff(clock).round(1).tolist())),
            "peak_rss_mb": round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024),
            "host": {"nproc": os.cpu_count(), "machine": platform.machine(), "python": platform.python_version(),
                     "numpy": np.__version__}}
    return meta, {"balls": balls.tolist(), "times": times.tolist(), "q": q.tolist()}


# ------------------------------------------------------------------------------------------------------------- analysis
def slope_curve(x: np.ndarray, y: np.ndarray, sign: float) -> tuple[np.ndarray, np.ndarray]:
    """Dyadic slopes sign * log2[y(2x)/y(x)] wherever both x and 2x are on the grid."""
    where = {int(v): i for i, v in enumerate(x)}
    base = [int(v) for v in x if v > 0 and 2 * int(v) in where]
    return np.array(base, float), np.array([sign * np.log2(y[where[2 * b]] / y[where[b]]) for b in base])


def crossover(x: np.ndarray, slope: np.ndarray, level: float) -> float:
    """log2 of the largest scale where the slope crosses `level` upwards (linear in log2 x); nan if there is none."""
    below = np.flatnonzero(slope < level)
    if not len(below) or below[-1] == len(x) - 1:
        return float("nan")
    i = below[-1]
    f = (level - slope[i]) / (slope[i + 1] - slope[i])
    return float(np.log2(x[i]) + f * np.log2(x[i + 1] / x[i]))


def radius_grid(r_max: int) -> np.ndarray:
    """Radii used for d_H: 1, 2, 4, then a quarter-octave grid from 8, closed under doubling."""
    out = {2 ** i * round(8 * 2 ** (f / 4)) for i in range(12) for f in range(4)} | {1, 2, 4}
    return np.array(sorted(r for r in out if r <= r_max))


def arm_scales(balls: np.ndarray, times: np.ndarray, q: np.ndarray, level=THRESHOLD) -> tuple[float, float]:
    r = radius_grid(len(balls) - 1)
    return (crossover(*slope_curve(r, balls[r], 1), level["H"]), crossover(*slope_curve(times, q, -2), level["s"]))


def jackknife(balls: np.ndarray, times: np.ndarray, q: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Crossover scales (log2 r, log2 s) of the instance means and their 2 x 2 jackknife covariance."""
    n = len(balls)
    full = np.array(arm_scales(balls.mean(0), times, q.mean(0)))
    loo = np.array([arm_scales((balls.sum(0) - balls[i]) / (n - 1), times, (q.sum(0) - q[i]) / (n - 1)) for i in range(n)])
    dev = loo - loo.mean(0)
    return full, (n - 1) / n * dev.T @ dev


def verdict(lo: float, hi: float, target: float, tol: float) -> str:
    if not np.isfinite(lo + hi):
        return "INCONCLUSIVE"
    if target - tol <= lo and hi <= target + tol:
        return "PASS"
    return "FAIL" if hi < target - tol or lo > target + tol else "INCONCLUSIVE"


def exponents(scales: dict, cov: dict, df: int) -> dict:
    """p_r = d log r_x / d log Lam and p_s = d log s_x / d log Lam between the first and last primary arm (the least-squares
    slope of three equally spaced arms), with 95 % t intervals. z = p_s / p_r is descriptive."""
    a, b = PRIMARY[0], PRIMARY[-1]
    octaves = np.log2(ARMS[b][0] / ARMS[a][0])
    diff, c = scales[b] - scales[a], cov[a] + cov[b]
    p, half = diff / octaves, student.ppf(0.975, df) * np.sqrt(np.diag(c)) / octaves
    return {"p_r": [p[0], p[0] - half[0], p[0] + half[0]], "p_s": [p[1], p[1] - half[1], p[1] + half[1]], "z": p[1] / p[0]}


TOL = {"p_r": 0.15, "p_s": 0.20}
TARGET = {"p_r": 1.0, "p_s": 13 / 5}
ALTERNATIVE = {"p_r": 5 / 8, "p_s": 2.0}


def summarize(dirs: list[str]) -> dict:
    files = sorted(p for d in dirs for p in Path(d).rglob("instance_*.json"))
    rows = [json.loads(p.read_text()) for p in files]
    keys = [(r["meta"]["arm"], r["meta"]["rep"]) for r in rows]
    assert not any(r["meta"]["timing"] for r in rows), "timing output is not science data"
    doc = {"complete": sorted(keys) == [(a, i) for a in ARMS for i in range(REPS)], "n_instances": len(rows), "arms": {}}
    if not doc["complete"]:
        return doc | {"overall": "INCOMPLETE"}
    scales, cov = {}, {}
    for a in ARMS:
        sel = sorted((r for r in rows if r["meta"]["arm"] == a), key=lambda r: r["meta"]["rep"])
        times = np.array(sel[0]["data"]["times"])
        balls, q = (np.array([r["data"][k] for r in sel]) for k in ("balls", "q"))
        scales[a], cov[a] = jackknife(balls, times, q)
        r = radius_grid(balls.shape[1] - 1)
        curves = {"d_H": slope_curve(r, balls.mean(0)[r], 1), "d_s": slope_curve(times, q.mean(0), -2)}
        doc["arms"][str(a)] = {"Lam": ARMS[a][0], "L": ARMS[a][1], "log2_r_x": scales[a][0], "log2_s_x": scales[a][1],
                               "cov": cov[a].tolist(), **{k: [x.tolist(), y.tolist()] for k, (x, y) in curves.items()}}
    est = exponents(scales, cov, REPS - 1)
    doc["estimates"] = est
    doc["verdicts"] = {k: verdict(est[k][1], est[k][2], TARGET[k], TOL[k]) for k in TOL}
    doc["alternative_excluded"] = {k: bool(est[k][1] > ALTERNATIVE[k] or est[k][2] < ALTERNATIVE[k]) for k in TOL}
    shift = scales[4] - scales[2]
    half = student.ppf(0.975, REPS - 1) * np.sqrt(np.diag(cov[2] + cov[4]))
    doc["finite_size_shift_log2"] = {"r_x": [shift[0], half[0]], "s_x": [shift[1], half[1]]}
    doc["finite_size_ok"] = bool(np.all(np.abs(shift) + half <= FINITE_SIZE_TOL))
    v = set(doc["verdicts"].values())
    doc["overall"] = ("INCONCLUSIVE" if not doc["finite_size_ok"] or "INCONCLUSIVE" in v else
                      "ONE-LENGTH-CROSSOVER" if v == {"PASS"} else "NOT-AS-PREDICTED")
    return doc


FINITE_SIZE_TOL = np.array([0.15, 0.20])         # log2 units; the same shift in arm 3 alone moves p_r by 0.075, p_s by 0.1


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--summarize", nargs="+")
    ap.add_argument("--timing", action="store_true", help="timing namespace; writes sizes, times and memory only")
    ap.add_argument("--arm", type=int, choices=ARMS, help="timing only")
    if "--summarize" in sys.argv:
        print(json.dumps(summarize(ap.parse_args().summarize), indent=1, sort_keys=True))
        return
    add_chunk_arguments(ap)
    a = ap.parse_args()
    if not a.timing and not PREREGISTERED:
        raise SystemExit("refused: the preregistration is not frozen")
    items = [(a.arm if a.arm is not None else 3, 0)] if a.timing else [(arm, rep) for rep in range(REPS) for arm in ARMS]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for arm, rep in chunk_items(items, a.chunk_index, a.chunk_count):
        meta, data = run_instance(arm, rep, a.timing)
        doc = {"meta": meta} if a.timing else {"meta": meta, "data": data}
        (out / f"instance_{arm}_{rep:02d}.json").write_text(json.dumps(doc))
        print(json.dumps(meta), flush=True)


if __name__ == "__main__":
    main()
