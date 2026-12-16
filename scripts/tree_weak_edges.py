"""2D uniform spanning tree with weak extra edges (Issue #37): do the two channels need two different lengths?

Model: uniform spanning tree of the L x L periodic square lattice with conductance 1 on tree edges and conductance 1/ell on
every other lattice edge. Edge length = 1/conductance, so a tree edge has length 1 and any other edge length ell.
Protocol: docs/ISSUE37_WEAK_EDGE_PREREG_20261216.md.

 B(r)  closed balls of the weighted path metric, averaged over uniform random roots (exact).
 Q(s)  (1/N) tr P^{2s} of the walk with P(x, y) proportional to the conductance (Hutchinson, Chebyshev).
Estimators, crossover rule and intervals are those of scripts/tree_crossover.py.

Usage (batch chunk contract): python scripts/tree_weak_edges.py --chunk-index i --chunk-count n --out DIR
       python scripts/tree_weak_edges.py --pilot FIRST LAST --out DIR        (own namespace)
       python scripts/tree_weak_edges.py --summarize-pilot DIR
       python scripts/tree_weak_edges.py --summarize DIR [DIR ...] > summary.json
"""
from __future__ import annotations

import argparse
import json
import os
import resource
import sys
import time
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.stats import t as student

from emergence_lab.batch_spec import add_chunk_arguments, chunk_items

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tree_crossover as base  # noqa: E402


def lattice_neighbours(side: int) -> np.ndarray:
    """N x 4 table, columns -x, +x, -y, +y, as in tree_crossover.build."""
    v = np.arange(side * side)
    x, y = v % side, v // side
    return np.stack([y * side + (x - 1) % side, y * side + (x + 1) % side, ((y - 1) % side) * side + x,
                     ((y + 1) % side) * side + x], 1)


def build(side: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Lattice neighbour table and the mask of its tree edges."""
    table, extra = base.build(side, 0.0, rng)
    assert extra == 0
    return lattice_neighbours(side), table >= 0


def mean_balls(near: np.ndarray, tree: np.ndarray, roots: np.ndarray, ell: int, r_max: int) -> np.ndarray:
    """Mean size of the closed balls r = 0 ... r_max; ell >= 1 is an integer, so distances are integers."""
    strong = np.where(tree, near, -1)
    weak = np.where(tree, -1, near)
    seen = np.zeros(len(near) + 1, dtype=np.int64)       # the last entry absorbs -1
    total = np.zeros(r_max + 1)
    for stamp, root in enumerate(roots, 1):
        seen[root] = seen[-1] = stamp
        fronts = [np.array([root])]
        size = 1
        total[0] += 1
        for r in range(1, r_max + 1):
            new = strong[fronts[r - 1]].ravel()
            if r >= ell:
                new = np.r_[new, weak[fronts[r - ell]].ravel()]
                if r > ell:
                    fronts[r - ell - 1] = None           # no longer needed
            new = np.unique(new[seen[new] != stamp])
            seen[new] = stamp
            size += len(new)
            total[r] += size
            fronts.append(new)
    return total / len(roots)


def return_probabilities(near: np.ndarray, tree: np.ndarray, ell: int, times: np.ndarray, rng: np.random.Generator,
                         vectors: int) -> np.ndarray:
    n = len(near)
    weight = np.where(tree, 1.0, 1 / ell)
    total = weight.sum(1)
    row = np.repeat(np.arange(n), 4)
    sym = csr_matrix((weight.ravel() / np.sqrt(total[row] * total[near.ravel()]), (row, near.ravel())), shape=(n, n))
    z = rng.integers(0, 2, size=(n, vectors)) * 2.0 - 1
    half = base.k_needed(2 * int(times.max())) // 2
    moments = np.empty(half + 1)
    moments[0] = 1
    prev, cur = z, sym @ z
    for k in range(1, half + 1):
        moments[k] = 2 * np.vdot(cur, cur) / z.size - 1
        if k < half:
            nxt = sym @ cur
            nxt *= 2
            nxt -= prev
            prev, cur = cur, nxt
    return np.array([base.chebyshev_weights(2 * int(s), 2 * half) @ moments for s in times])


# arm: (channel, ell, L, r_max or log2 of the largest s, instances). Transport length: Lam_t = sqrt(ell).
ARMS = {0: ("H", 64, 2048, 1008, 32), 1: ("H", 128, 2048, 1008, 32), 2: ("H", 256, 2048, 1008, 32), 3: ("H", 64, 672, 320, 32),
        4: ("s", 2 ** 12, 1024, 19, 32), 5: ("s", 2 ** 14, 2048, 21, 32), 6: ("s", 2 ** 16, 2048, 22, 32),
        7: ("s", 2 ** 18, 2048, 23, 32), 8: ("s", 2 ** 14, 672, 19, 64)}
PRIMARY = {"H": (0, 1, 2), "s": (5, 6, 7)}
FINITE_SIZE_PAIR = {"H": (3, 0), "s": (8, 5)}
PREDICTION = {"H": 1.0, "s": 13 / 10}
TOL = {"H": 0.10, "s": 0.10}
ALTERNATIVE = {"H": {"cable length 1/2": 0.5}, "s": {"first weak step 1": 1.0, "one length 13/5": 13 / 5}}
FINITE_SIZE_TOL = {"H": 0.10, "s": 0.20}                  # log2 units; moves the exponents by at most 0.05
PREREGISTERED = False                                     # set by the later-pass review that freezes the protocol
NAMESPACE = [20261216, 37, 17]
PILOT_TAG = 998
PILOT_ARMS = {0: ("H", 64, 512, 248, 8), 1: ("s", 2 ** 12, 512, 17, 16)}
ROOTS = {"H": 1024, "s": 0}
VECTORS = 4
# five items per chunk for 64 chunks, one or two of them heavy
ITEMS = [x for k in range(32) for x in ((7, k), (4, k), (8, 2 * k), (3, k), (0, k), (6, k), (5, k), (8, 2 * k + 1), (1, k), (2, k))]


def run_instance(arms: dict, namespace: list[int], arm: int, rep: int) -> dict:
    channel, ell, side, top, _ = arms[arm]
    graph_rng, other = (np.random.default_rng(s) for s in np.random.SeedSequence(namespace + [arm, rep]).spawn(2))
    start = time.time()
    near, tree = build(side, graph_rng)
    meta = {"arm": arm, "rep": rep, "channel": channel, "ell": ell, "L": side}
    if channel == "H":
        grid = base.radius_grid(top)
        value = mean_balls(near, tree, other.choice(side * side, ROOTS["H"], replace=False), ell, top)[grid]
    else:
        grid = base.time_grid(top)
        value = return_probabilities(near, tree, ell, grid, other, VECTORS)
    meta |= {"seconds": round(time.time() - start, 1), "numpy": np.__version__, "nproc": os.cpu_count(),
             "peak_rss_mb": round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)}
    return {"meta": meta, "grid": grid.tolist(), "value": value.tolist()}


def scale(channel: str, grid: np.ndarray, mean: np.ndarray) -> float:
    return base.crossover(*base.slope_curve(grid, mean, 1 if channel == "H" else -2), base.THRESHOLD[channel])


def jackknife(channel: str, grid: np.ndarray, values: np.ndarray) -> tuple[float, float]:
    """log2 of the crossover scale of the instance mean and its delete-one jackknife variance."""
    n = len(values)
    loo = np.array([scale(channel, grid, (values.sum(0) - v) / (n - 1)) for v in values])
    return scale(channel, grid, values.mean(0)), float((n - 1) / n * ((loo - loo.mean()) ** 2).sum())


def read(dirs: list[str], arms: dict) -> tuple[dict, bool]:
    rows = {}
    for d in dirs:
        for p in sorted(Path(d).rglob("instance_*.json")):
            doc = json.loads(p.read_text())
            key = doc["meta"]["arm"], doc["meta"]["rep"]
            assert key not in rows, f"duplicate {key}"
            assert (doc["meta"]["ell"], doc["meta"]["L"]) == arms[key[0]][1:3], f"not from this design: {p}"
            rows[key] = doc
    return rows, set(rows) == {(a, k) for a in arms for k in range(arms[a][4])}


def summarize(dirs: list[str], arms: dict = ARMS) -> dict:
    rows, complete = read(dirs, arms)
    doc = {"complete": complete, "n_instances": len(rows), "arms": {}}
    if not complete:
        return doc | {"overall": "INCOMPLETE"}
    est = {}
    for a, (channel, ell, side, _, reps) in arms.items():
        grid = np.array(rows[a, 0]["grid"])
        values = np.array([rows[a, k]["value"] for k in range(reps)])
        est[a] = jackknife(channel, grid, values)
        x, y = base.slope_curve(grid, values.mean(0), 1 if channel == "H" else -2)
        doc["arms"][str(a)] = {"channel": channel, "ell": ell, "L": side, "log2_scale": est[a][0], "se": est[a][1] ** 0.5,
                               "slope": [x.tolist(), y.tolist()]}
    if arms is not ARMS:
        return doc
    doc["channels"] = {}
    for c in "Hs":
        first, _, last = PRIMARY[c]
        small, large = FINITE_SIZE_PAIR[c]
        df = min(arms[a][4] for a in PRIMARY[c]) - 1
        octaves = np.log2(arms[last][1] / arms[first][1])
        q = student.ppf(0.975, df)
        p = (est[last][0] - est[first][0]) / octaves
        half = q * np.sqrt(est[last][1] + est[first][1]) / octaves
        shift, shift_half = est[small][0] - est[large][0], q * np.sqrt(est[small][1] + est[large][1])
        doc["channels"][c] = {"exponent": [p, p - half, p + half], "verdict": base.verdict(p - half, p + half, PREDICTION[c], TOL[c]),
                              "alternative_excluded": {k: bool(abs(p - v) > half) for k, v in ALTERNATIVE[c].items()},
                              "finite_size_shift_log2": [shift, shift_half],
                              "finite_size_ok": bool(abs(shift) + shift_half <= FINITE_SIZE_TOL[c])}
    ch = doc["channels"].values()
    v = {x["verdict"] for x in ch}
    doc["overall"] = ("INCONCLUSIVE" if "INCONCLUSIVE" in v or not all(x["finite_size_ok"] for x in ch) else
                      "TWO-LENGTHS" if v == {"PASS"} else "NOT-AS-PREDICTED")
    return doc


def main() -> None:
    if "--summarize" in sys.argv or "--summarize-pilot" in sys.argv:
        pilot = "--summarize-pilot" in sys.argv
        print(json.dumps(summarize(sys.argv[2:], PILOT_ARMS if pilot else ARMS), indent=1, sort_keys=True))
        return
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", nargs=2, type=int, metavar=("FIRST", "LAST"), help="half-open range of pilot items")
    if "--pilot" in sys.argv:
        ap.add_argument("--out", required=True)
        a = ap.parse_args()
        arms, namespace = PILOT_ARMS, NAMESPACE + [PILOT_TAG]
        items = [(x, k) for x in arms for k in range(arms[x][4])][slice(*a.pilot)]
    else:
        add_chunk_arguments(ap)
        a = ap.parse_args()
        if not PREREGISTERED:
            raise SystemExit("refused: the preregistration is not frozen")
        arms, namespace, items = ARMS, NAMESPACE, chunk_items(ITEMS, a.chunk_index, a.chunk_count)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for arm, rep in items:
        doc = run_instance(arms, namespace, arm, rep)
        (out / f"instance_{arm}_{rep:03d}.json").write_text(json.dumps(doc))
        print(json.dumps(doc["meta"]), flush=True)


if __name__ == "__main__":
    main()
