"""Markov follow-up to ds_extrapolation_test.py: can reversible diffusions with different short-scale
dimension follow the published curves? Protocol: docs/QUESTION_A_MARKOV_PREREG_20261217.md.

Model (n, gamma): R^(4-n) x (a Z)^n in continuous time, return density averaged over the lattice spacing a,
with 1/a^2 = g ~ Gamma(gamma, 1). Large-scale value 4, short-scale value 4 - n.

    python scripts/ds_markov_ambiguity.py --controls
    python scripts/ds_markov_ambiguity.py --out DIR
"""
from __future__ import annotations

import argparse
import json
import platform
import subprocess
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.optimize import minimize
from scipy.special import ive

import importlib.util

_s = importlib.util.spec_from_file_location("ds_extrapolation_test", Path(__file__).with_name("ds_extrapolation_test.py"))
X = importlib.util.module_from_spec(_s)
_s.loader.exec_module(X)

NS = (1, 2, 3, 4)
GAMMA = (0.1, 3.0)
LNT = (np.log(1e-6), np.log(1e6))         # scaled time of the first sigma of a window


def _h(z):
    """h = sqrt(4 pi z) exp(-2z) I0(2z) (tends to 1) and dln h/dln z."""
    x = 2 * z
    big = x > 1e4
    with np.errstate(invalid="ignore"):
        h = np.where(big, 1 + 1 / (8 * x) + 9 / (128 * x * x), np.sqrt(2 * np.pi * x) * ive(0, x))
        s = 0.5 - np.where(big, 0.5 + 1 / (8 * x) + 1 / (8 * x * x), x * (1 - ive(1, x) / ive(0, x)))
    return h, s


def ds(n, gamma, t):
    """D = 4 - 2 dln E[h(t g)^n]/dln t, trapezoid rule in ln z with z = t g."""
    out = []
    for y in np.atleast_1d(np.asarray(t, float)):
        L = np.linspace(-60.0, np.log(y) + 5.0, 1501)
        z = np.exp(L)
        h, s = _h(z)
        w = np.exp(gamma * L - z / y) * h**n
        out.append(4 - 2 * n * (w * s).sum() / w.sum())
    return np.array(out)


def ds_check(n, gamma, t, step=1e-3):
    """Separate route: adaptive quadrature of E[h^n] and a five-point derivative."""
    def lnk(y):
        f = lambda v: np.exp(gamma * v - np.exp(v)) * (np.sqrt(4 * np.pi * y * np.exp(v)) * ive(0, 2 * y * np.exp(v)))**n
        mid = -np.log(y)
        pts = sorted({-60 + min(mid, 0), min(mid, 0) - 5, mid, 0.0, max(mid, 0) + 0.5, 5.0})
        pts = [p for p in pts if p <= 5.0]
        return np.log(sum(quad(f, a, b, epsabs=0, epsrel=1e-12, limit=400)[0] for a, b in zip(pts, pts[1:])))
    g = [lnk(t * np.exp(j * step)) for j in (-2, -1, 1, 2)]
    return 4 - 2 * (g[0] - 8 * g[1] + 8 * g[2] - g[3]) / (12 * step)


def match(n, w):
    """Smallest sup-distance to the published curve over gamma and the time scale."""
    s = X.window_grid(w)
    y = X.published(X.WINDOWS[w]["curve"], s)
    r = s / s[0]

    def cost(q):
        if not (GAMMA[0] <= np.exp(q[0]) <= GAMMA[1] and LNT[0] <= q[1] <= LNT[1]):
            return 10.0
        return float(np.abs(ds(n, np.exp(q[0]), np.exp(q[1]) * r) - y).max())

    coarse = np.linspace(0, len(s) - 1, 9).astype(int)
    grid = []
    for lg in np.linspace(np.log(GAMMA[0]), np.log(GAMMA[1]), 18):
        for lt in np.linspace(*LNT, 56):
            grid.append((np.abs(ds(n, np.exp(lg), np.exp(lt) * r[coarse]) - y[coarse]).max(), lg, lt))
    grid.sort()
    best = None
    for _, lg, lt in grid[:4]:
        q = minimize(cost, (lg, lt), method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-9, maxiter=600))
        if best is None or q.fun < best.fun:
            best = q
    return float(best.fun), float(np.exp(best.x[0])), float(np.exp(best.x[1]))


def verdict(rows, w):
    hit = sorted({r["truth"] for r in rows if r["window"] == w and r["match"]})
    return dict(verdict="AMBIGUOUS" if len(hit) >= 2 else ("SINGLE" if hit else "NONE"), matching_truths=hit)


def run():
    rows = []
    for w, c in X.WINDOWS.items():
        s = X.window_grid(w)
        for n in NS:
            dist, gamma, t0 = match(n, w)
            truth = 4 - n
            row = dict(window=w, n=n, truth=truth, distance=dist, gamma=gamma, t0=t0, tau=c["tau"],
                       match=dist <= c["tau"],
                       gamma_at_bound=bool(min(np.log(gamma / GAMMA[0]), np.log(GAMMA[1] / gamma)) < 1e-3))
            y = ds(n, gamma, t0 * s / s[0])
            row["monotone_in_window"] = bool((np.diff(y) > 0).all())
            probe = [1.0, 2.0, 5.0, 10.0, 20.0, s[0], s[-1], 1e3, 1e4, 1e5]
            row["curve"] = {f"{q:g}": float(v) for q, v in zip(probe, ds(n, gamma, t0 * np.array(probe) / s[0]))}
            q = np.logspace(-14, np.log10(s[0]), 1200)
            near = np.abs(ds(n, gamma, t0 * q / s[0]) - truth) <= 0.1
            row["sigma_within_0.1_of_truth"] = float(q[near][-1]) if near.any() else None
            row["fits"] = []
            for form in X.FORMS:
                f, k = X.fit(form, s, y), X.fit_check(form, s, y)
                row["fits"].append(dict(form=form, d0=f["d0"], d0_check=k["d0"], maxres=f["maxres"], status=f["status"],
                                        admissible=X.admissible(f, c["tau"]),
                                        error=None if f["d0"] is None else f["d0"] - truth))
            rows.append(row)
    return dict(decisions={w: verdict(rows, w) for w in X.WINDOWS}, rows=rows)


def controls():
    d = [abs(ds(n, g, t)[0] - ds_check(n, g, t)) for n in NS for g in (0.1, 0.5, 1.5) for t in (1e-3, 0.5, 30.0)]
    return dict(max_route_difference=float(max(d)),
                limits=[[n, float(ds(n, 0.5, 1e-9)[0]), float(ds(n, 0.5, 1e12)[0])] for n in NS])


# ------------------------------------------------ one-sided bound for periodic reversible walks
def periodic_walk(c_x, c_y, m, theta):
    """Bloch generator of a walk on Z^2 with an N x N cell: conductances c_x, c_y, vertex masses m,
    written as a Hermitian matrix. theta is the phase per cell."""
    N = m.shape[0]
    H = np.zeros((N * N, N * N), complex)
    idx = lambda i, j: (i % N) * N + j % N
    for i in range(N):
        for j in range(N):
            for (a, b), c, th, wrap in (((i + 1, j), c_x[i, j], theta[0], i == N - 1),
                                        ((i, j + 1), c_y[i, j], theta[1], j == N - 1)):
                u, v = idx(i, j), idx(a, b)
                ph = np.exp(1j * th) if wrap else 1.0
                H[u, u] += c
                H[v, v] += c
                H[u, v] -= c * ph
                H[v, u] -= c * np.conj(ph)
    q = 1 / np.sqrt(m.ravel())
    return H * q[:, None] * q[None, :]


def effective_matrix(c_x, c_y, m):
    """A with lambda_0(theta) = theta.A theta + O(theta^4), from the corrector problem."""
    N = m.shape[0]
    idx = lambda i, j: (i % N) * N + j % N
    edges = [(idx(i, j), idx(i + 1, j), c_x[i, j], (float(i == N - 1), 0.0)) for i in range(N) for j in range(N)]
    edges += [(idx(i, j), idx(i, j + 1), c_y[i, j], (0.0, float(j == N - 1))) for i in range(N) for j in range(N)]
    B = np.zeros((len(edges), N * N))
    s = np.zeros((len(edges), 2))
    c = np.zeros(len(edges))
    for k, (u, v, w, sh) in enumerate(edges):
        B[k, u] -= 1
        B[k, v] += 1
        s[k], c[k] = sh, w
    chi = -np.linalg.lstsq(B.T @ (c[:, None] * B), B.T @ (c[:, None] * s), rcond=None)[0]
    g = s + B @ chi
    return g.T @ (c[:, None] * g) / m.sum()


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
    r = run()
    r["controls"] = controls()
    r["manifest"] = dict(commit=git("rev-parse", "HEAD"), dirty=bool(git("status", "--porcelain", "-uno")),
                         python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                         seeds="none (deterministic)", gamma_range=GAMMA, windows=X.WINDOWS)
    (out / "summary.json").write_text(json.dumps(r, indent=1) + "\n")
    print(json.dumps(r["decisions"], indent=1))


if __name__ == "__main__":
    main()
