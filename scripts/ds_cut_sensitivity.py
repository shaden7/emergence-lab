"""How far are averaged walks in steps with limit 2 or 3/2 from the finest 2014 curves, if the window starts later?
Protocol: docs/QUESTION_A_CUT_SENSITIVITY_20261217.md.

    python scripts/ds_cut_sensitivity.py OUT.json
"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

_s = importlib.util.spec_from_file_location("ds_continuous_limit_steps", Path(__file__).with_name("ds_continuous_limit_steps.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

# published fits, arXiv 1411.7712, Table 4
CURVES = {
    "4.4,0.6 exp": lambda s: 3.83 - 2.18 * np.exp(-0.0016 * s),
    "4.4,0.6 pow": lambda s: 3.99 - (1213.56 / (586.11 + s)) ** 1.24,
    "4.4,2.0 exp": lambda s: 4.12 - 2.46 * np.exp(-0.0013 * s),
    "4.4,2.0 pow": lambda s: 4.00 - (1337.74 / (648.10 + s)) ** 1.25,
}
STARTS, END, TAU, LOOSE, STEP_C = (60, 80, 100), 488, 0.03, 0.06, 0.5
MODELS = ((4, 2.0), (3, 2.0), (4, 1.5))


def window(lo, every=1):
    return np.arange(lo, END + 1, 4)[::every]


def curve(n, truth, q, s):
    g, t1, m = np.exp(q)
    return np.array([T.d_steps(m, n, truth, g, t1, int(x), STEP_C) for x in s])


def inside(q):
    return np.log(0.1) <= q[0] <= np.log(3) and -18 <= q[1] <= 8 and np.log(0.5) <= q[2] <= np.log(32)


def search(n, truth, target, lo):
    s = np.append(window(lo, 12), END)
    f = lambda q: float(np.abs(curve(n, truth, q, s) - target(s)).max()) if inside(q) else 100.0
    grid = sorted((f((a, b, c)), a, b, c) for a in np.log([0.15, 0.5, 1.5, 2.9]) for b in np.arange(-14, 1.0, 0.5)
                  for c in np.log([1, 2, 5, 20]))
    best = None
    for start in grid[:4]:
        q = np.array(start[1:])
        for _ in range(2):
            r = minimize(f, q, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-7, maxiter=400,
                         initial_simplex=q + np.vstack([np.zeros(3), 0.1 * np.eye(3)])))
            q = r.x
        if best is None or r.fun < best.fun:
            best = r
    s = window(lo)
    return best.x, float(np.abs(curve(n, truth, best.x, s) - target(s)).max())


def label(distances):
    d = min(distances)
    return "ALLOWED" if d <= TAU else ("OPEN" if d <= LOOSE else "EXCLUDED")


def main():
    rows = []
    for lo in STARTS:
        for name, target in CURVES.items():
            for n, truth in MODELS:
                q, d = search(n, truth, target, lo)
                g, t1, m = (float(x) for x in np.exp(q))
                rows.append(dict(start=lo, curve=name, n=n, truth=truth, distance=d, gamma=g, t1=t1, m=m,
                                 bound=float(max(0, truth - target(lo))),
                                 D={k: float(T.d_steps(m, n, truth, g, t1, k, STEP_C, h=1 if k < 4 else 2)) for k in (2, 10, 60, 100)}))
                print(lo, name, n, truth, round(d, 4), flush=True)
    dec = {f"{lo}": {f"{u}": label([r["distance"] for r in rows if r["start"] == lo and r["truth"] == u]) for u in (2.0, 1.5)}
           for lo in STARTS}
    Path(sys.argv[1]).write_text(json.dumps(dict(decisions=dec, rows=rows), indent=1) + "\n")
    print(json.dumps(dec))


if __name__ == "__main__":
    main()
