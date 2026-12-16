"""Variance and bias pilot for tree_crossover.py (review of PR #154, prereg section 8 item 3). One finite length only
(Lam = 32), so no crossover exponent can be estimated from it. Own namespace, never a science draw.

Cases: "ratio16" Lam = 32, L = 512; "small" Lam = 32, L = 224, the ratio of L to the Euclidean crossover scale Lam^(4/5) of
Lam = 512 on L = 2048; "tree" eps = 0, L = 2048, the lattice-scale corrections of the plain tree. Roots and vectors are
stored in groups, so trace-estimator noise and instance noise can be separated.
Usage: PYTHONPATH=src python scripts/tree_crossover_variance_pilot.py run CASE FIRST LAST OUT_DIR
       PYTHONPATH=src python scripts/tree_crossover_variance_pilot.py summarize OUT_DIR > variance_pilot.json
"""
import importlib.util
import json
import sys
import time
from pathlib import Path

import numpy as np

_spec = importlib.util.spec_from_file_location("tree_crossover", Path(__file__).with_name("tree_crossover.py"))
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

NAMESPACE = [20261216, 37, 16, 998]
LAM = 32
# case: (index, eps, L, r_max, log2 of the largest s, roots, vector groups). Index 1 was dropped before any draw.
CASES = {"ratio16": (0, 1 / LAM, 512, 248, 20, 1024, 4), "small": (2, 1 / LAM, 224, 104, 17, 1024, 4),
         "tree": (3, 0.0, 2048, 1008, 20, 1024, 1)}


def run(case: str, rep: int) -> dict:
    index, eps, side, r_max, log2_s, roots, groups = CASES[case]
    g, r, *v = (np.random.default_rng(s) for s in np.random.SeedSequence(NAMESPACE + [index, rep]).spawn(2 + groups))
    t0 = time.time()
    table, _ = m.build(side, eps, g)
    root = r.choice(side * side, roots, replace=False)
    balls = [m.mean_balls(table, part, r_max).tolist() for part in np.split(root, 4)]      # groups of 256 roots
    times = m.time_grid(log2_s)
    q = [m.return_probabilities(table, times, rng, 4).tolist() for rng in v]
    return {"case": case, "rep": rep, "balls": balls, "times": times.tolist(), "q": q, "seconds": round(time.time() - t0, 1)}


def scales(balls: np.ndarray, times: np.ndarray, q: np.ndarray) -> dict:
    s, c = m.jackknife(balls, times, q)
    return {"log2_r_x": s[0], "log2_s_x": s[1], "se_r": float(np.sqrt(c[0, 0])), "se_s": float(np.sqrt(c[1, 1]))}


def project(doc: dict, key: str, level: float, limit: float, power: float, product: bool) -> list[float]:
    """Crossover scales (log2) at Lam = 32 ... 512 if the slope is the measured tree curve combined (sum or product) with one
    function of the scaled variable x / Lam^power, taken from the Lam = 32 case. A planning projection that assumes the
    exponent; it shows only the bias from the lattice-scale corrections of the tree. Above the grid: the limit value."""
    x, y = map(np.array, doc["ratio16"][key])
    tx, ty = map(np.array, doc["tree"][key])
    top = np.argmax(y) + 1                                          # drop the finite-size fall of d_s
    base, y = np.log2(x[:top]), y[:top]
    far, curve = np.r_[np.log2(tx), np.log2(tx[-1]) + 1], np.r_[ty, limit]
    tree = np.interp(base, far, curve)
    ratio = y / tree if product else y - tree
    z = np.arange(2, 24, 0.001)
    out = []
    for lam in (32, 64, 128, 256, 512):
        g = np.interp(z - power * np.log2(lam / LAM), base, ratio)
        s = np.interp(z, far, curve)
        s = s * g if product else s + g
        out.append(round(float(z[np.flatnonzero(s < level)[-1]]), 3))
    return out


def summarize(out: str) -> dict:
    doc = {}
    for case in CASES:
        rows = [json.loads(p.read_text()) for p in sorted(Path(out).glob(case + "_*.json"))]
        if not rows:
            continue
        assert len(rows) > 1
        times = np.array(rows[0]["times"])
        balls, q = (np.array([r[k] for r in rows]) for k in ("balls", "q"))             # rep x group x grid
        r = m.radius_grid(balls.shape[2] - 1)
        x, d_h = m.slope_curve(r, balls.mean((0, 1))[r], 1)
        s, d_s = m.slope_curve(times, q.mean((0, 1)), -2)
        doc[case] = {"n": len(rows), "d_H": [x.tolist(), d_h.round(4).tolist()], "d_s": [s.tolist(), d_s.round(4).tolist()],
                     "one_group": [scales(balls[:, i], times, q[:, i % q.shape[1]]) for i in range(4)],
                     "all_groups": scales(balls.mean(1), times, q.mean(1)),
                     "mean_seconds": float(np.mean([r["seconds"] for r in rows]))}
    if {"ratio16", "tree"} <= set(doc):
        doc["tree"] = {k: doc["tree"][k] for k in ("n", "d_H", "d_s", "mean_seconds")}              # the tree has no crossover
        doc["projection_log2"] = {
            f"{name}, power {p:g}, {'product' if prod else 'sum'}": project(doc, key, m.THRESHOLD[ch], lim, p, prod)
            for name, key, ch, lim, powers in (("r_x", "d_H", "H", 8 / 5, (1, 5 / 8)), ("s_x", "d_s", "s", 16 / 13, (13 / 5, 2)))
            for p in powers for prod in (False, True)}
    return doc


if __name__ == "__main__":
    if sys.argv[1] == "run":
        for rep in range(int(sys.argv[3]), int(sys.argv[4])):
            Path(sys.argv[5]).mkdir(parents=True, exist_ok=True)
            (Path(sys.argv[5]) / f"{sys.argv[2]}_{rep:02d}.json").write_text(json.dumps(run(sys.argv[2], rep)))
    else:
        print(json.dumps(summarize(sys.argv[2]), indent=1))
