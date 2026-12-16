"""Finite-size bias of the crossover estimator of tree_crossover.py on two exact controls (no sampling).

GAS: p_r = 1, p_s = log 5/log 2. SUB: p_r = 1, p_s = 2. Prints log2 crossover scales and their steps per octave of the length.
Usage: PYTHONPATH=src python scripts/tree_crossover_calibration.py > calibration.json
"""
import importlib.util
import json
from pathlib import Path

import numpy as np


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main() -> None:
    m, c = load("tree_crossover"), load("scale_separation_controls")
    doc = {}
    lev = {"H": (np.log2(3) + 2) / 2, "s": (2 * np.log(3) / np.log(5) + 2) / 2}
    t = m.time_grid(21)
    rows = {}
    for n in (3, 4, 5, 6):
        z, w, _ = c.gasket_spectrum(64, n)
        base = np.log(np.abs(1 - z))
        rows[2 ** n] = m.arm_scales(c.balls_gasket(n), t, np.array([np.sum(w * np.exp(2 * s * base)) for s in t]), lev)
    doc["GAS"] = rows
    rows, t, mu = {}, m.time_grid(16), c.mu_grid(256)
    for ell in (8, 16, 32, 64):
        r = m.radius_grid(8 * ell)
        balls = np.zeros(8 * ell + 1)
        balls[r] = [c.ball_sub(int(v), ell) for v in r]
        rows[ell] = m.arm_scales(balls, t, np.array([c.q_sub(int(s), ell, mu) for s in t]), {"H": 1.5, "s": 1.5})
    doc["SUB"] = rows
    out = {k: {"length": list(v), "log2_r_x": [x[0] for x in v.values()], "log2_s_x": [x[1] for x in v.values()],
               "steps": np.diff(np.array(list(v.values())), axis=0).tolist()} for k, v in doc.items()}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
