"""Second review of PR #154: does the projection that sets the p_r tolerance depend on four tree instances or on its ansatz?

More plain trees (eps = 0, balls only, seeds of the variance pilot's "tree" case, so reps 0-3 repeat it), three ansaetze for
combining the tree slope with one function of x / Lam^p, and the projected estimate as a function of the true exponent.
Planning only: the projection assumes the exponent.
Usage: PYTHONPATH=src python scripts/tree_crossover_projection_check.py run FIRST LAST OUT_DIR
       PYTHONPATH=src python scripts/tree_crossover_projection_check.py summarize OUT_DIR > projection_check.json
"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("tree_crossover", Path(__file__).with_name("tree_crossover.py"))
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
PILOT = ROOT / "docs/experiments/2026-12-16-tree-crossover/variance_pilot.json"
R_MAX = 512
ANSATZ = {"sum": (lambda y, t, top: y - t, lambda g, t, top: t + g),
          "product": (lambda y, t, top: y / t, lambda g, t, top: t * g),
          "interpolation": (lambda y, t, top: (y - t) / (top - t), lambda g, t, top: t + g * (top - t))}


def run(rep: int) -> dict:
    graph, roots = (np.random.default_rng(s) for s in np.random.SeedSequence([20261216, 37, 16, 998, 3, rep]).spawn(2))
    table, _ = m.build(2048, 0.0, graph)
    return {"rep": rep, "balls": m.mean_balls(table, roots.choice(2048 ** 2, 1024, replace=False), R_MAX).tolist()}


def projected(curve, tree_x, tree_y, level: float, limit: float, p: float, name: str) -> float:
    """Exponent estimate between Lam = 128 and 512 if the true exponent is p; the scaling function is read at Lam = 32."""
    x, y = map(np.array, curve)
    stop = np.argmax(y) + 1
    base, y = np.log2(x[:stop]), y[:stop]
    far, tree = np.r_[np.log2(tree_x), np.log2(tree_x[-1]) + 1], np.r_[tree_y, limit]
    top = y.max() + 1e-3
    split, join = ANSATZ[name]
    g = split(y, np.interp(base, far, tree), top)
    z = np.arange(2, 26, 0.001)
    t = np.interp(z, far, tree)
    cross = [z[np.flatnonzero(join(np.interp(z - p * k, base, g), t, top) < level)[-1]] for k in (2, 4)]
    return round(float(cross[1] - cross[0]) / 2, 3)


def summarize(out: str) -> dict:
    pilot = json.loads(PILOT.read_text())
    rows = [json.loads(p.read_text()) for p in sorted(Path(out).glob("tree*.json"))]
    balls = np.array([r["balls"] for r in rows])
    r = m.radius_grid(R_MAX)
    x, d_h = m.slope_curve(r, balls.mean(0)[r], 1)
    se = np.std([m.slope_curve(r, b[r], 1)[1] for b in balls], axis=0, ddof=1) / np.sqrt(len(balls))
    s, d_s = map(np.array, pilot["tree"]["d_s"])
    rng = np.random.default_rng(1)
    boot = [projected(pilot["ratio16"]["d_H"], x, m.slope_curve(r, balls[rng.integers(0, len(balls), len(balls))].mean(0)[r], 1)[1],
                      1.8, 1.6, 1, "product") for _ in range(200)]
    return {"n_trees": len(rows), "reps": [q["rep"] for q in rows],
            "tree_d_H": [x.tolist(), d_h.round(4).tolist(), se.round(4).tolist()],
            "p_r": {a: {f"{p:.3f}": projected(pilot["ratio16"]["d_H"], x, d_h, m.THRESHOLD["H"], 1.6, p, a)
                        for p in (0.625, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4)} for a in ANSATZ},
            "p_s": {a: {f"{p:.1f}": projected(pilot["ratio16"]["d_s"], s, d_s, m.THRESHOLD["s"], 16 / 13, p, a)
                        for p in (2.0, 2.2, 2.4, 2.6, 2.8, 3.0)} for a in ANSATZ},
            "p_r_product_bootstrap_sd": round(float(np.std(boot)), 4)}


if __name__ == "__main__":
    if sys.argv[1] == "run":
        Path(sys.argv[4]).mkdir(parents=True, exist_ok=True)
        for k in range(int(sys.argv[2]), int(sys.argv[3])):
            (Path(sys.argv[4]) / f"tree_{k:02d}.json").write_text(json.dumps(run(k)))
    else:
        print(json.dumps(summarize(sys.argv[2]), indent=1))
