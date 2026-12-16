"""2D torus whose edges are random trees (Issue #37): a random model expected to reduce in transport but not in volume.

Model: M x M periodic square lattice. Every coarse edge is replaced by an independent uniform labelled tree on n = Lam^2
vertices, two of which (labels 0 and 1, uniform by exchangeability) are glued to the ends of the edge. All edges have
length 1 and conductance 1, so below Lam the path metric and the resistance metric are the same.
Design: docs/ISSUE37_TREE_BLOCKS_DESIGN_20261216.md. Estimators are those of scripts/tree_crossover.py.

Usage: python scripts/tree_blocks.py --pilot LAM M REP --out DIR         (pilot namespace only; there are no science seeds)
       python scripts/tree_blocks.py --summarize-pilot DIR > pilot.json
"""
from __future__ import annotations

import argparse
import json
import resource
import sys
import time
from pathlib import Path

import numpy as np

from emergence_lab.dimension_d2 import cayley_ball_mean, prufer_decode

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tree_crossover as base  # noqa: E402

NAMESPACE = [20261216, 37, 18, 998]             # pilot only
ROOTS, VECTORS = 512, 4
# windows: multiples of Lam (d_H, base radius) and of Lam^3 (d_s, base half-time)
R_MULT = (1 / 8, 1 / 4, 1 / 2, 1, 2, 4)
S_MULT = (1 / 64, 1 / 16, 1 / 4, 1, 4)


def build(lam: int, m: int, rng: np.random.Generator) -> np.ndarray:
    """Neighbour table padded with -1. Vertices 0 ... M^2 - 1 are the coarse ones."""
    n, coarse = lam * lam, np.arange(m * m)
    x, y = coarse % m, coarse // m
    ends = np.r_[np.c_[coarse, y * m + (x + 1) % m], np.c_[coarse, ((y + 1) % m) * m + x]]
    us, vs = [], []
    for k, (a, b) in enumerate(ends):
        label = np.r_[a, b, m * m + k * (n - 2) + np.arange(n - 2)]
        u, v = prufer_decode(rng.integers(0, n, size=n - 2))
        us.append(label[u])
        vs.append(label[v])
    u, v = np.concatenate(us), np.concatenate(vs)
    row, col = np.r_[u, v], np.r_[v, u]
    order = np.argsort(row, kind="stable")
    row, col = row[order], col[order]
    deg = np.bincount(row)
    table = np.full((len(deg), deg.max()), -1, dtype=np.int64)
    table[row, np.arange(len(row)) - np.repeat(np.cumsum(deg) - deg, deg)] = col
    return table


def run(lam: int, m: int, rep: int) -> dict:
    graph, pick, vec = (np.random.default_rng(s) for s in np.random.SeedSequence(NAMESPACE + [lam, m, rep]).spawn(3))
    start = time.time()
    table = build(lam, m, graph)
    wide = m >= 100                              # wide tori also show the return towards dimension 2
    r_max = (32 if wide else 8) * lam
    balls = base.mean_balls(table, pick.choice(len(table), ROOTS, replace=False), r_max)
    times = base.time_grid(int(np.log2((512 if wide else 8) * lam ** 3)))
    q = base.return_probabilities(table, times, vec, VECTORS)
    return {"meta": {"Lam": lam, "M": m, "rep": rep, "N": len(table), "seconds": round(time.time() - start, 1),
                     "peak_rss_mb": round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)},
            "balls": balls.tolist(), "times": times.tolist(), "q": q.tolist()}


def windows(lam: int, balls: np.ndarray, times: np.ndarray, q: np.ndarray) -> np.ndarray:
    pos = {int(t): i for i, t in enumerate(times)}
    d_h = [np.log2(balls[2 * int(lam * f)] / balls[int(lam * f)]) for f in R_MULT]
    d_s = [-2 * np.log2(q[pos[2 * int(lam ** 3 * f)]] / q[pos[int(lam ** 3 * f)]]) for f in S_MULT]
    return np.array(d_h + d_s)


def single_tree(lam: int) -> list[float]:
    """Exact d_H of one finite block, at the radii of R_MULT up to Lam/2."""
    b = cayley_ball_mean(lam * lam, range(2 * lam + 1))
    return [float(np.log2(b[2 * int(lam * f)] / b[int(lam * f)])) for f in R_MULT if f <= 1 / 2]


def summarize(root: Path) -> dict:
    groups = {}
    for p in sorted(root.rglob("pilot_*.json")):
        d = json.loads(p.read_text())
        groups.setdefault((d["meta"]["Lam"], d["meta"]["M"]), []).append(d)
    out = {"R_MULT": R_MULT, "S_MULT": S_MULT, "groups": []}
    for (lam, m), docs in sorted(groups.items()):
        balls, q = (np.array([d[k] for d in docs]) for k in ("balls", "q"))
        times, n = np.array(docs[0]["times"]), len(docs)
        full = windows(lam, balls.mean(0), times, q.mean(0))
        se = np.full(len(full), np.nan)
        if n > 1:
            loo = np.array([windows(lam, np.delete(balls, i, 0).mean(0), times, np.delete(q, i, 0).mean(0)) for i in range(n)])
            se = np.sqrt((n - 1) / n * ((loo - loo.mean(0)) ** 2).sum(0))
        k = len(R_MULT)
        grid = base.radius_grid(balls.shape[1] - 1)
        curves = base.slope_curve(grid, balls.mean(0)[grid], 1), base.slope_curve(times, q.mean(0), -2)
        out["groups"].append({"Lam": lam, "M": m, "instances": n, "seconds": [d["meta"]["seconds"] for d in docs],
                              "peak_rss_mb": max(d["meta"]["peak_rss_mb"] for d in docs), "N": docs[0]["meta"]["N"],
                              "d_H": full[:k].round(4).tolist(), "d_H_se": se[:k].round(4).tolist(),
                              "d_s": full[k:].round(4).tolist(), "d_s_se": se[k:].round(4).tolist(),
                              "d_H_single_tree_exact": np.round(single_tree(lam), 4).tolist(),
                              "curves": [[a.tolist(), b.round(4).tolist()] for a, b in curves]})
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", nargs=3, type=int, metavar=("LAM", "M", "REP"))
    ap.add_argument("--out", type=Path)
    ap.add_argument("--summarize-pilot", type=Path)
    a = ap.parse_args()
    if a.summarize_pilot:
        print(json.dumps(summarize(a.summarize_pilot), indent=1))
        return
    doc = run(*a.pilot)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "pilot_{}_{}_{:02d}.json".format(*a.pilot)).write_text(json.dumps(doc))
    print(json.dumps(doc["meta"]), flush=True)


if __name__ == "__main__":
    main()
