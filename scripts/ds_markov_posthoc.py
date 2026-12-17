"""Post-hoc checks for ds_markov_ambiguity.py (written after its result was seen).

1. W1: among models within tau of the 2005 curve, how close can the first fit form come to the published
   D_S(0)? 2. W2: does a wider range of gamma change the result?

    python scripts/ds_markov_posthoc.py OUT.json
"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

_s = importlib.util.spec_from_file_location("ds_markov_ambiguity", Path(__file__).with_name("ds_markov_ambiguity.py"))
M = importlib.util.module_from_spec(_s)
_s.loader.exec_module(M)
X = M.X
PUB = 4.02 - 119 / 54


def valley(n, w="W1"):
    """Parameter grid: all (gamma, t0) with distance <= tau, and the fitted D_S(0) of forms 1 and 3 there."""
    s = X.window_grid(w)
    y, tau = X.published(X.WINDOWS[w]["curve"], s), X.WINDOWS[w]["tau"]
    _, g0, t0 = M.match(n, w)
    got = []
    for lg in np.linspace(-0.4, 0.4, 41):
        for lt in np.linspace(-1.0, 1.0, 81):
            g, t = g0 * np.exp(lg), t0 * np.exp(lt)
            c = M.ds(n, g, t * s[::12] / s[0])
            if np.abs(c - y[::12]).max() > tau:
                continue
            c = M.ds(n, g, t * s / s[0])
            d = float(np.abs(c - y).max())
            if d <= tau:
                got.append((X.fit("rational", s, c)["d0"], d, g, t))
    d0 = [q[0] for q in got]
    best = min(got, key=lambda q: abs(q[0] - PUB))
    return dict(truth=4 - n, matching_grid_points=len(got), rational_d0_range=[min(d0), max(d0)],
                closest_to_published=dict(zip(("d0", "distance", "gamma", "t0"), best)),
                power_d0_there=X.fit("power", s, M.ds(n, best[2], best[3] * s / s[0]))["d0"])


out = dict(published_d0=PUB, W1=[valley(n) for n in (2, 3, 4)])
M.GAMMA = (0.01, 3.0)
out["W2_wide_gamma"] = [dict(truth=4 - n, **dict(zip(("distance", "gamma", "t0"), M.match(n, "W2")))) for n in (2, 3, 4)]
Path(sys.argv[1]).write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
