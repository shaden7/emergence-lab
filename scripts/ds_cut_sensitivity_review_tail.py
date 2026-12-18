"""Later-pass review of PR #165, variant: ds_mixture_lp 'end' with TOL, plus D within 0.15 of the published form (extrapolated) for sigma 600..1e5,
continuous time there (step correction O(1/(k sigma))).

    python scripts/ds_cut_sensitivity_review_tail.py 0.03 OUT.json      # tolerance at sigma = 2 and 3
"""
import json, sys
from pathlib import Path
import numpy as np
REPO = Path(__file__).parent
src = (REPO / "ds_mixture_lp.py").read_text()
src = src.replace("A += rows(s, limit - 0.1, limit + 0.1)", "A += rows(s, limit - TOL, limit + TOL)\n    for s in TAIL:\n        A += rows_tail(s, float(target(s)) - 0.15, float(target(s)) + 0.15)")
src = src.replace('Path(__file__).with_name("ds_cut_sensitivity.py")', 'Path(r"%s")' % (REPO / "ds_cut_sensitivity.py"))
ns = {"__name__": "mixvar"}
exec(compile(src, "mixvar", "exec"), ns)
T = ns["T"]; IDX = ns["IDX"]
def ret_cont(s):
    cols = [np.array([0.0])] + [T._base(n, s)[IDX] for n in (1, 2, 3, 4)]
    return np.exp(np.concatenate(cols) - 2 * np.log(s))
def rows_tail(s, lo, hi):
    h = 0.02 * s
    a, b, r = ret_cont(s - h), ret_cont(s + h), np.log((s + h) / (s - h)) / 2
    return [a - b * np.exp(hi * r), b * np.exp(lo * r) - a]
ns["rows_tail"] = rows_tail
ns["TOL"] = float(sys.argv[1])
ns["TAIL"] = [int(x) for x in np.geomspace(600, 1e5, 15)]
Q = ns["Q"]
cases = [(f"{k} from {s}", f, s) for s in (60, 100) for k, f in Q.CURVES.items()]
cases.append(("2005 from 40", lambda s: 4.02 - 119 / (54 + s), 40))
out = []
for name, f, start in cases:
    for limit in (2.0, 1.5):
        r = ns["smallest"](f, start, limit, "end")
        out.append(dict(case=name, limit=limit, **r))
        print(name, limit, r["delta"], None if r["delta"] is None else {k: round(v, 2) for k, v in r["D"].items() if k in (2, 3, 10, 20, 40)}, flush=True)
json.dump(out, open(sys.argv[2], "w"), indent=1)
