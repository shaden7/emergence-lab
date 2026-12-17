"""Third extrapolation test for Question A: which short-scale values does a family of ordinary random walks
with a continuously variable limit allow? Protocol: docs/QUESTION_A_CONTINUOUS_LIMIT_PREREG_20261217.md.

Model (n, truth, gamma): R^(4-n) x (a Z)^n in continuous time, averaged over g = 1/a^2 with density
g^(gamma-1) (1+g)^(-gamma-beta), beta = (4 - truth)/2 < n/2. Large-scale value 4, short-scale value truth.

    python scripts/ds_continuous_limit.py --controls
    python scripts/ds_continuous_limit.py --out DIR
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import platform
import subprocess
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.optimize import differential_evolution, minimize
from scipy.special import ive

_s = importlib.util.spec_from_file_location("ds_markov_ambiguity", Path(__file__).with_name("ds_markov_ambiguity.py"))
M = importlib.util.module_from_spec(_s)
_s.loader.exec_module(M)
X = M.X

TRUTHS = tuple(round(0.5 + 0.1 * k, 1) for k in range(26))      # 0.5 to 3.0
NS = (3, 4)
LG = (np.log(0.1), np.log(3.0))                                  # ln gamma
LT = (-14.0, 14.0)                                               # ln of the scaled time at the window start
INTERCEPT = {"W1": (1.80, 0.25), "W2": None}                     # published D_S(0) of the first form, 2005
NEAR = 0.25                                                      # |D(sigma = 1) - truth|
L = np.arange(-60.0, 130.0, 0.05)
H, S = M._h(np.exp(np.minimum(L, 700.0)))
LH = np.log(H)


def ds(n, truth, gamma, t):
    """D = 4 - 2 dln E[h(t g)^n]/dln t on a fixed grid in ln z, z = t g."""
    v = L[None, :] - np.log(np.atleast_1d(np.asarray(t, float)))[:, None]
    w = gamma * v - (gamma + (4 - truth) / 2) * np.logaddexp(0, v) + n * LH
    w = np.exp(w - w.max(1, keepdims=True))
    return 4 - 2 * n * (w @ S) / w.sum(1)


def ds_check(n, truth, gamma, t, step=1e-3):
    """Separate route: adaptive quadrature of E[h^n] and a five-point derivative."""
    beta = (4 - truth) / 2

    def lnk(y):
        def f(v):
            x = 2 * y * np.exp(v)
            h = np.sqrt(2 * np.pi * x) * ive(0, x) if x < 1e8 else 1.0
            return np.exp(gamma * v - (gamma + beta) * np.logaddexp(0, v)) * h**n
        c = -np.log(y)
        pts = sorted({-90.0, min(c, 0) - 8, min(c, 0), max(c, 0), max(c, 0) + 8, max(c, 0) + 70 / beta})
        return np.log(sum(quad(f, a, b, epsabs=0, epsrel=1e-12, limit=600)[0] for a, b in zip(pts, pts[1:])))
    g = [lnk(t * np.exp(j * step)) for j in (-2, -1, 1, 2)]
    return 4 - 2 * (g[0] - 8 * g[1] + 8 * g[2] - g[3]) / (12 * step)


def parts(n, truth, w, q, tau, coarse=False):
    """The conditions as ratios; a model is allowed if all are <= 1."""
    s = X.window_grid(w)
    use = np.linspace(0, len(s) - 1, 9).astype(int) if coarse else np.arange(len(s))
    y = ds(n, truth, np.exp(q[0]), np.exp(q[1]) * np.append(s[use], 1.0) / s[0])
    r = dict(distance=float(np.abs(y[:-1] - X.published(X.WINDOWS[w]["curve"], s[use])).max() / tau),
             near=float(abs(y[-1] - truth) / NEAR))
    if INTERCEPT[w] and not (coarse and max(r.values()) > 5):
        d0 = X.fit("rational", s[use], y[:-1])["d0"]
        r["intercept"] = 99.0 if d0 is None else float(abs(d0 - INTERCEPT[w][0]) / INTERCEPT[w][1])
    return r


def score(n, truth, w, q, tau, coarse=False):
    if not (LG[0] <= q[0] <= LG[1] and LT[0] <= q[1] <= LT[1]):
        return 100.0
    return max(parts(n, truth, w, q, tau, coarse).values())


def search(n, truth, w, tau):
    grid = sorted((score(n, truth, w, (a, b), tau, True), a, b)
                  for a in np.linspace(*LG, 24) for b in np.linspace(*LT, 85))
    best = None
    for _, a, b in grid[:5]:
        r = minimize(lambda q: score(n, truth, w, q, tau), (a, b), method="Nelder-Mead",
                     options=dict(xatol=1e-6, fatol=1e-7, maxiter=400))
        if best is None or r.fun < best.fun:
            best = r
    return best


def verdict(rows):
    """Frozen rule, W1 only: are 2 and 3/2 both allowed by at least one n?"""
    ok = sorted({r["truth"] for r in rows if r["allowed"]})
    v = {(True, True): "NOT-SEPARATED", (True, False): "ONLY-2", (False, True): "ONLY-3/2",
         (False, False): "NEITHER"}[(2.0 in ok, 1.5 in ok)]
    return dict(verdict=v, allowed_truths=ok)


def run():
    rows = []
    for w, c in X.WINDOWS.items():
        for label, tau in (("frozen", c["tau"]), ("half", c["tau"] / 2)):
            for n in NS:
                for truth in TRUTHS:
                    if (4 - truth) / 2 >= n / 2:
                        continue
                    b = search(n, truth, w, tau)
                    g, t0 = float(np.exp(b.x[0])), float(np.exp(b.x[1]))
                    s = X.window_grid(w)
                    probe = [1.0, 5.0, 10.0, 20.0, s[0], s[-1]]
                    rows.append(dict(window=w, tolerance=label, tau=tau, n=n, truth=truth, score=float(b.fun),
                                     allowed=bool(b.fun <= 1), parts=parts(n, truth, w, b.x, tau), gamma=g, t0=t0,
                                     curve={f"{p:g}": float(v) for p, v in
                                            zip(probe, ds(n, truth, g, t0 * np.array(probe) / s[0]))}))
                    print(w, label, n, truth, round(b.fun, 3), flush=True)
    dec = {f"{w}_{l}": verdict([r for r in rows if r["window"] == w and r["tolerance"] == l])
           for w in X.WINDOWS for l in ("frozen", "half")}
    chk = []
    for truth in (1.5, 2.0):                                     # second optimiser for the two decisive values
        for n in NS:
            r = differential_evolution(lambda q: score(n, truth, "W1", q, X.WINDOWS["W1"]["tau"]), [LG, LT],
                                       seed=1, popsize=15, tol=1e-6, maxiter=80, polish=False)
            chk.append(dict(n=n, truth=truth, score=float(r.fun)))
    return dict(decisions=dec, optimiser_check=chk, rows=rows)


def controls():
    d = [abs(ds(n, u, g, t)[0] - ds_check(n, u, g, t)) for n in NS for u in (1.2, 2.0, 3.0) for g in (0.1, 0.6, 3.0)
         for t in (1e-4, 0.3, 50.0)]
    return dict(max_route_difference=float(max(d)),
                limits=[[n, u, float(ds(n, u, 1.0, 1e-12)[0]), float(ds(n, u, 1.0, 1e12)[0])]
                        for n in NS for u in (1.5, 2.0, 2.5)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--controls", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.controls:
        print(json.dumps(controls(), indent=1))
        return
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=False)
    git = lambda *c: subprocess.run(["git", *c], capture_output=True, text=True).stdout.strip()
    man = dict(commit=git("rev-parse", "HEAD"), dirty=bool(git("status", "--porcelain", "-uno")),
               python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
               seeds="none in the model; fixed seed 1 in the second optimiser")
    r = run()
    r["controls"], r["manifest"] = controls(), man
    (out / "summary.json").write_text(json.dumps(r, indent=1) + "\n")
    print(json.dumps(r["decisions"], indent=1))


if __name__ == "__main__":
    main()
