"""Post-hoc check for ds_continuous_limit.py (written after seeing that most of its W1 scores exceed 1).

Is the frozen averaging law too smooth? Replace (1+g)^(-gamma-beta) by (1+g^m)^(-(gamma+beta)/m), m = 1 being
the frozen law, and repeat the search for a few short-scale values: W1 with n = 2 to 4, W2 with n = 4.

    python scripts/ds_continuous_limit_posthoc.py OUT.json
"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

_s = importlib.util.spec_from_file_location("ds_continuous_limit", Path(__file__).with_name("ds_continuous_limit.py"))
C = importlib.util.module_from_spec(_s)
_s.loader.exec_module(C)


def law(m):
    def ds(n, truth, gamma, t):
        v = C.L[None, :] - np.log(np.atleast_1d(np.asarray(t, float)))[:, None]
        w = gamma * v - (gamma + (4 - truth) / 2) * np.logaddexp(0, m * v) / m + n * C.LH
        w = np.exp(w - w.max(1, keepdims=True))
        return 4 - 2 * n * (w @ C.S) / w.sum(1)
    return ds


W1 = [(m, n, u) for m in (2.0, 4.0, 16.0)
      for n, u in ((4, 1.0), (4, 1.2), (4, 1.5), (4, 1.8), (4, 2.0), (3, 1.5), (3, 2.0), (2, 2.2))]
W2 = [(m, 4, u) for m in (0.5, 0.7, 1.5, 2.0) for u in (0.5, 1.0, 1.5, 2.0)]
out = []
for w, cases in (("W1", W1), ("W2", W2)):
    tau = C.X.WINDOWS[w]["tau"]
    for m, n, truth in cases:
        C.ds = law(m)
        b = C.search(n, truth, w, tau)
        out.append(dict(window=w, m=m, n=n, truth=truth, score=float(b.fun), parts=C.parts(n, truth, w, b.x, tau),
                        gamma=float(np.exp(b.x[0])), t0=float(np.exp(b.x[1]))))
        print(w, m, n, truth, round(b.fun, 3), flush=True)
Path(sys.argv[1]).write_text(json.dumps(out, indent=1) + "\n")
