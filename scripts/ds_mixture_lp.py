"""Post-hoc check for ds_cut_sensitivity.py: is limit 2 ruled out by the data or only by the averaging law?

Every positive mixture of the step walks on R^(4-n) x (a Z)^n, n = 0 to 4, any spacing, is allowed. The condition
"D within delta of the target" is linear in the weights, so the smallest delta is found by linear programs and
bisection; no averaging law and no local search. Two short-scale conditions for a value L:
  end    D(2) and D(3) within 0.1 of L;
  floor  in addition D >= L - 0.05 at every sigma from 2 to 488 (no dip below L).

    python scripts/ds_mixture_lp.py OUT.json
"""
import importlib.util
import json
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

_s = importlib.util.spec_from_file_location("ds_cut_sensitivity", Path(__file__).with_name("ds_cut_sensitivity.py"))
Q = importlib.util.module_from_spec(_s)
_s.loader.exec_module(Q)
T = Q.T
IDX = np.arange(np.searchsorted(T.Y, -14.0), np.searchsorted(T.Y, 12.0), 10)     # ln jump rate, spacing 0.2
LOW = (2, 3, 5, 7, 10, 14, 20, 28, 40, 60, 80)


@lru_cache(maxsize=None)
def returns(sigma):
    """Return density of every component at sigma: column 0 is R^4, then n = 1..4 for each rate."""
    cols = [np.array([0.0])] + [(T._base(n, sigma) + T.log_ratio(n, sigma, Q.STEP_C, max(T.KMAX, 200 // sigma)))[IDX] for n in (1, 2, 3, 4)]
    return np.exp(np.concatenate(cols) - 2 * np.log(sigma))


def quotient(w, s):
    h = 1 if s < 4 else 2
    return -2 * np.log(returns(s + h) @ w / (returns(s - h) @ w)) / np.log((s + h) / (s - h))


def rows(s, lo, hi):
    """Linear form of lo <= D(s) <= hi."""
    h = 1 if s < 4 else 2
    a, b, r = returns(s - h), returns(s + h), np.log((s + h) / (s - h)) / 2
    out = []
    if hi is not None:
        out.append(a - b * np.exp(hi * r))
    if lo is not None:
        out.append(b * np.exp(lo * r) - a)
    return out


def solve(target, start, limit, kind, delta):
    win = np.append(Q.window(start, 4), Q.END) if start >= 60 else np.arange(40, 401, 12)
    A = []
    for s in win:
        s = int(s)
        A += rows(s, float(target(s)) - delta, float(target(s)) + delta)
    for s in (2, 3):
        A += rows(s, limit - 0.1, limit + 0.1)
    if kind == "floor":
        for s in sorted({int(x) for x in win} | {x for x in LOW}):
            A += rows(s, limit - 0.05, None)
    A = np.array(A)
    col = returns(40)                                            # weights in units of the return density at 40
    A = A / col
    A = A / np.abs(A).max(1, keepdims=True)
    r = linprog(np.zeros(len(col)), A_ub=A, b_ub=np.zeros(len(A)), A_eq=np.ones((1, len(col))), b_eq=[1], method="highs")
    return (r.x / col, win) if r.status == 0 else (None, win)


def describe(w):
    """[n, ln jump rate, weight] of every component used; n = 0 is R^4."""
    key = [(0, 0.0)] + [(n, float(y)) for n in (1, 2, 3, 4) for y in T.Y[IDX]]
    return [[n, round(y, 4), float(v)] for (n, y), v in zip(key, w) if v > 0]


def smallest(target, start, limit, kind, hi=1.0):
    lo, best = 0.0, None
    for _ in range(11):
        mid = (lo + hi) / 2
        w, win = solve(target, start, limit, kind, mid)
        if w is None:
            lo = mid
        else:
            hi, best = mid, w
    if best is None:
        return dict(delta=None)
    full = Q.window(start) if start >= 60 else np.arange(40, 401, 4)
    return dict(delta=hi, distance_full_window=float(max(abs(quotient(best, int(s)) - target(s)) for s in full)),
                components=describe(best),
                D={s: float(quotient(best, s)) for s in LOW + (100, 200, 400)})


def main():
    out = []
    cases = [(f"{k} from {s}", f, s) for s in Q.STARTS for k, f in Q.CURVES.items()]
    cases.append(("2005 from 40", lambda s: 4.02 - 119 / (54 + s), 40))
    for name, f, start in cases:
        for limit in (2.0, 1.5):
            for kind in ("end", "floor"):
                out.append(dict(case=name, limit=limit, kind=kind, **smallest(f, start, limit, kind)))
                r = out[-1]
                print(name, limit, kind, r["delta"], r.get("distance_full_window"), {k: round(v, 2) for k, v in r.get("D", {}).items()}, flush=True)
    Path(sys.argv[1]).write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
