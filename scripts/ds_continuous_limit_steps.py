"""Review check for ds_continuous_limit_posthoc.py (seen data): do its examples survive when the walk moves in steps?

One unit of sigma is k lazy nearest-neighbour steps on (a Z)^n with k the smallest number that keeps the chance
to move per step at or below c; the other 4-n directions take Gaussian steps. Return probabilities are exact
for k <= KMAX; above that the correction to continuous time is scaled as 1/(k sigma).
D is the difference quotient over sigma +- 2, and over 1 and 3 for D(2), which replaces D(1) in the third condition.

    python scripts/ds_continuous_limit_steps.py POSTHOC.json OUT.json
"""
import importlib.util
import json
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln, ive

_s = importlib.util.spec_from_file_location("ds_continuous_limit", Path(__file__).with_name("ds_continuous_limit.py"))
C = importlib.util.module_from_spec(_s)
_s.loader.exec_module(C)
KMAX = 4
Y = np.arange(-60.0, 100.0, 0.02)                                # ln of the jump rate per unit of sigma


@lru_cache
def simple_returns(n, N=2000):
    """Return probability of the simple walk on Z^n after 0..N steps, by binomial convolution."""
    k = np.arange(N + 1)
    lg = gammaln(k + 1)
    if n == 1:
        return np.where(k % 2 == 0, np.exp(lg - 2 * gammaln(k / 2 + 1) - k * np.log(2)), 0)
    a, b, f = simple_returns(n - 1, N), simple_returns(1, N), (n - 1) / n
    return np.array([(np.exp(lg[s] - lg[:s + 1] - lg[s::-1] + k[:s + 1] * np.log(f) + k[s::-1] * np.log(1 - f))
                      * a[:s + 1] * b[s::-1]).sum() for s in k])


def lazy_return(n, s, p):
    """The same after s steps when the walk moves with chance p per step."""
    i = np.arange(s + 1)
    lg = gammaln(i + 1)
    return float((np.exp(lg[s] - lg - lg[::-1] + i * np.log(p) + (s - i) * np.log1p(-p)) * simple_returns(n)[:s + 1]).sum())


@lru_cache(maxsize=None)
def log_ratio(n, sigma, c, kmax=KMAX):
    """ln(return in steps / return in continuous time) on the grid Y."""
    out = np.zeros(len(Y))
    for j in np.nonzero((Y > -25) & (Y < 25))[0]:
        rate = np.exp(Y[j])
        k = max(1, int(np.ceil(rate / c - 1e-12)))
        q, u = rate / k, min(k, kmax) * sigma
        out[j] = (np.log(lazy_return(n, u, q)) - n * np.log(ive(0, q * u / n))) * u / (k * sigma)
    return out


@lru_cache(maxsize=None)
def _base(n, sigma):
    return n * np.log(C.M._h(np.exp(np.minimum(Y + np.log(sigma / (2 * n)), 700.0)))[0])


def ln_return(m, n, truth, gamma, t1, sigma, c, kmax=KMAX):
    """ln of the averaged return density; t1 is the time of one unit of sigma, c = None is continuous time."""
    v = Y - np.log(2 * n * t1)
    w = gamma * v - (gamma + (4 - truth) / 2) * np.logaddexp(0, m * v) / m + _base(n, sigma)
    if c is not None:
        w = w + log_ratio(n, sigma, c, kmax)
    return -2 * np.log(sigma) + np.logaddexp.reduce(w)


def d_steps(m, n, truth, gamma, t1, sigma, c, h=2, kmax=KMAX):
    a, b = (ln_return(m, n, truth, gamma, t1, sigma + e, c, kmax) for e in (-h, h))
    return -2 * (b - a) / np.log((sigma + h) / (sigma - h))


def parts(w, m, n, truth, gamma, t0, c, every=1):
    s = C.X.window_grid(w)
    use, t1, tau = s[::every], t0 / s[0], C.X.WINDOWS[w]["tau"]
    y = np.array([d_steps(m, n, truth, gamma, t1, int(q), c) for q in use])
    r = dict(distance=float(np.abs(y - C.X.published(C.X.WINDOWS[w]["curve"], use)).max() / tau),
             near=float(abs(d_steps(m, n, truth, gamma, t1, 2, c, h=1) - truth) / C.NEAR))
    d0 = C.X.fit("rational", use, y)["d0"]
    if C.INTERCEPT[w]:
        r["intercept"] = 99.0 if d0 is None else float(abs(d0 - C.INTERCEPT[w][0]) / C.INTERCEPT[w][1])
    return r, d0


def refit(w, m, n, truth, start, c):
    def f(q):
        if not (C.LG[0] <= q[0] <= C.LG[1] and C.LT[0] <= q[1] <= C.LT[1]):
            return 100.0
        return max(parts(w, m, n, truth, np.exp(q[0]), np.exp(q[1]), c, 6)[0].values())
    runs = [minimize(f, np.log(start) + np.array(d), method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-6, maxiter=250))
            for d in ((0, 0), (0.4, -0.2), (-0.4, 0.2))]
    return np.exp(min(runs, key=lambda r: r.fun).x)


def extreme(n, truth, sign, c, starts):
    """Smallest (sign = 1) or largest (-1) first-form D(0) with the curve within tau and D near the limit; W1, free m."""
    def f(q):
        if not (C.LG[0] <= q[0] <= C.LG[1] and C.LT[0] <= q[1] <= C.LT[1] and np.log(0.5) <= q[2] <= np.log(32)):
            return 100.0
        r, d0 = parts("W1", float(np.exp(q[2])), n, truth, np.exp(q[0]), np.exp(q[1]), c, 6)
        over = max(r["distance"], r["near"]) - 1
        return 20 + over if over > 0 or d0 is None else sign * d0
    best = None
    for g, t0, m in starts:
        q = np.log([g, t0, m])
        for _ in range(3):                                       # restarts, because the edge of the region stalls the simplex
            r = minimize(f, q, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-6, maxiter=400,
                         initial_simplex=q + np.vstack([np.zeros(3), 0.15 * np.eye(3)])))
            q = r.x
        if best is None or r.fun < best.fun:
            best = r
    g, t0, m = (float(x) for x in np.exp(best.x))
    p, d0 = parts("W1", m, n, truth, g, t0, c)                   # full window
    return dict(n=n, truth=truth, end="min" if sign > 0 else "max", c=c, found=bool(best.fun < 10), gamma=g, t0=t0, m=m,
                first_form_d0=d0, parts=p)


def main():
    seen = [r for r in json.loads(Path(sys.argv[1]).read_text()) if r["window"] == "W1" and r["score"] <= 1.3]
    ranges = []
    for c in (None, 0.5):
        for n, truth in ((4, 2.0), (3, 2.0), (4, 1.5), (3, 1.5)):
            st = [(r["gamma"], r["t0"], r["m"]) for r in seen if (r["n"], r["truth"]) == (n, truth)]
            for sign in (1, -1):
                ranges.append(extreme(n, truth, sign, c, st))
                print(ranges[-1], flush=True)
    rows = []
    for r in json.loads(Path(sys.argv[1]).read_text()):
        if r["score"] > 1.3:                                     # the five examples and the near misses
            continue
        a = (r["window"], r["m"], r["n"], r["truth"])
        for c in (0.5, 0.8):
            row = dict(zip(("window", "m", "n", "truth"), a), c=c)
            for name, (g, t0) in (("same_parameters", (r["gamma"], r["t0"])),
                                  ("refitted", refit(*a, (r["gamma"], r["t0"]), c))):
                p, d0 = parts(*a, g, t0, c)
                row[name] = dict(gamma=float(g), t0=float(t0), score=max(p.values()), parts=p, first_form_d0=d0,
                                 curve={s: float(d_steps(*a[1:], g, t0 / C.X.window_grid(a[0])[0], s, c, h=1 if s < 4 else 2))
                                        for s in (2, 5, 10, 20, 40)})
            rows.append(row)
            print(a, c, round(row["same_parameters"]["score"], 3), round(row["refitted"]["score"], 3),
                  row["refitted"]["first_form_d0"], flush=True)
    Path(sys.argv[2]).write_text(json.dumps(dict(examples=rows, intercept_ranges=ranges), indent=1) + "\n")


if __name__ == "__main__":
    main()
