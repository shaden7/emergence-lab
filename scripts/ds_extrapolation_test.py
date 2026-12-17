"""Does the published extrapolation of the spectral dimension to zero diffusion time work?

Exact, noise-free curves with known short-scale value ("truth") are fitted with the three forms used
for four-dimensional causal triangulations. Protocol: docs/QUESTION_A_EXTRAPOLATION_PREREG_20261217.md.

    python scripts/ds_extrapolation_test.py --controls   # fitter and curve controls only
    python scripts/ds_extrapolation_test.py --out DIR    # frozen run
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
from scipy.optimize import brentq, least_squares, minimize_scalar
from scipy.special import ive

FORMS = ("rational", "exponential", "power")


def published(name, s):
    s = np.asarray(s, float)
    return {
        "2005": lambda: 4.02 - 119 / (54 + s),
        "2014-44-exp": lambda: 3.83 - 2.18 * np.exp(-0.0016 * s),
        "2014-44-pow": lambda: 3.99 - (1213.56 / (586.11 + s)) ** 1.24,
        "2014-44-mid": lambda: (published("2014-44-exp", s) + published("2014-44-pow", s)) / 2,
        "2014-22-exp": lambda: 3.74 - 1.73 * np.exp(-0.013 * s),
        "2014-22-pow": lambda: 4.20 - (108.17 / (21.69 + s)) ** 0.62,
    }[name]()


WINDOWS = {
    "W1": dict(lo=40.0, hi=400.0, target=2.754, tau=0.04, curve="2005"),
    "W2": dict(lo=60.0, hi=488.0, target=1.828, tau=0.03, curve="2014-44-mid"),
}


def window_grid(w):
    return np.arange(WINDOWS[w]["lo"], WINDOWS[w]["hi"] + 1e-9, 4.0)


# ---------------------------------------------------------------- models
def op(k, m):
    """f(p) = p^2 (1 + p^(2m))^((k-1)/m): p^2 at small p, p^(2k) at large p; truth 4/k."""
    return lambda p: p**2 * (1 + p ** (2 * m)) ** ((k - 1) / m)


def hidden(p, M=10.0):
    return p**2 * (1 + p**4) / (1 + p**2 / M**2)


def models():
    out = []
    for k, truth in ((2.0, 2.0), (8 / 3, 1.5), (3.0, 4 / 3)):
        for m in (0.5, 1.0, 2.0):
            out.append(dict(name=f"op_k{k:.3g}_m{m:g}", kind="op", f=op(k, m), truth=truth, role="primary"))
    out.append(dict(name="layered_2", kind="layered", n=2, truth=2.0, role="primary"))
    out.append(dict(name="op_k4_m1", kind="op", f=op(4.0, 1.0), truth=1.0, role="secondary"))
    out.append(dict(name="layered_3", kind="layered", n=3, truth=1.0, role="secondary"))
    out.append(dict(name="hidden_plateau", kind="op", f=hidden, truth=2.0, role="secondary"))
    return out


def ds_exact(model, x):
    """D_S = -2 dlnP/dlnx at scaled time x, P = int d^4p exp(-x f), or layered: R^(4-n) x Z^n."""
    x = np.atleast_1d(np.asarray(x, float))
    if model["kind"] == "layered":
        z = 2 * x
        return (4 - model["n"]) + model["n"] * 2 * z * (1 - ive(1, z) / ive(0, z))
    u = np.arange(-25.0, 4.0, 0.005)
    p = np.exp(u[None, :] - 0.5 * np.log(x)[:, None])
    xf = x[:, None] * model["f"](p)
    w = np.exp(4 * u[None, :] - xf)
    return 2 * (w * xf).sum(1) / w.sum(1)


def ds_check(model, x, h=1e-3):
    """Separate route: adaptive quadrature of P and a five-point logarithmic derivative."""
    def lnp(y):
        if model["kind"] == "layered":
            v = quad(lambda t: np.exp(-2 * y * (1 - np.cos(t))), 0, np.pi, epsabs=0, epsrel=1e-12,
                     points=[min(1.0, 3 / np.sqrt(y + 1))], limit=400)[0]
            return model["n"] * np.log(v) - 0.5 * (4 - model["n"]) * np.log(y)
        r = y**-0.5
        v = quad(lambda q: q**3 * np.exp(-y * model["f"](q * r)), 0, 30, epsabs=0, epsrel=1e-12,
                 points=[1e-2, 1e-1, 0.5, 1, 2, 4], limit=800)[0]
        return np.log(v) - 2 * np.log(y)
    L = np.log(x)
    g = [lnp(np.exp(L + j * h)) for j in (-2, -1, 1, 2)]
    return -2 * (g[0] - 8 * g[1] + 8 * g[2] - g[3]) / (12 * h)


def place(model, w):
    """Largest x0 with D_S(x0) = target, so that sigma = lo sits at x0. None if never reached."""
    xs = np.logspace(5, -7, 2401)
    d = ds_exact(model, xs) - WINDOWS[w]["target"]
    hit = np.nonzero((d[:-1] > 0) & (d[1:] <= 0))[0]
    if len(hit) == 0:
        return None
    i = hit[0]
    g = lambda L: ds_exact(model, np.exp(L))[0] - WINDOWS[w]["target"]
    return float(np.exp(brentq(g, np.log(xs[i + 1]), np.log(xs[i]), xtol=1e-12)))


# ---------------------------------------------------------------- fits
def _linear(phi, y, w):
    """Weighted least squares y = a - B phi. Returns a, B, sum of squares."""
    sw = w.sum()
    pm, ym = (w * phi).sum() / sw, (w * y).sum() / sw
    v = (w * (phi - pm) ** 2).sum()
    if v <= 1e-300:
        return ym, 0.0, float((w * (y - ym) ** 2).sum())
    B = -(w * (phi - pm) * (y - ym)).sum() / v
    a = ym + B * pm
    return a, B, float((w * (y - a + B * phi) ** 2).sum())


def _phi(form, s, q):
    lo = s[0]
    if form == "exponential":
        return np.exp(-np.exp(q[0]) * (s - lo) / lo)
    c = np.exp(q[0]) * lo - lo                      # c + lo = lo * exp(q0)
    return ((c + lo) / (c + s)) ** (1.0 if form == "rational" else np.exp(q[1]))


QB = {"rational": (-6.0, 12.0), "exponential": (-9.0, 6.0), "power": (-6.0, 12.0)}
DB = (np.log(0.05), np.log(50.0))


def _finish(form, s, y, w, q):
    phi = _phi(form, s, q)
    a, B, sse = _linear(phi, y, w)
    lo = s[0]
    edge = min(q[0] - QB[form][0], QB[form][1] - q[0]) < 1e-3
    pars = dict(a=float(a))
    if form == "exponential":
        c = np.exp(q[0]) / lo
        pars.update(b=float(B * np.exp(c * lo)), c=float(c))
        d0 = a - pars["b"]
    else:
        c = np.exp(q[0]) * lo - lo
        d = 1.0 if form == "rational" else float(np.exp(q[1]))
        pars.update(c=float(c), d=d, B_at_lo=float(B))
        d0 = a - B * ((c + lo) / c) ** d if c > 0 else np.nan
        if form == "power":
            edge = edge or min(q[1] - DB[0], DB[1] - q[1]) < 1e-3
    status = "INVALID" if not np.isfinite(d0) else ("DEGENERATE" if edge else "OK")
    return dict(form=form, d0=None if not np.isfinite(d0) else float(d0), status=status,
                maxres=float(np.abs(y - a + B * phi).max()), sse=sse, params=pars)


def fit(form, s, y, w=None):
    """Variable projection: a and b are linear; scan the rest, then refine."""
    w = np.ones_like(s) if w is None else w
    cost = lambda q: _linear(_phi(form, s, q), y, w)[2]
    q0 = np.linspace(*QB[form], 361)
    if form != "power":
        j = int(np.argmin([cost((q,)) for q in q0]))
        r = minimize_scalar(lambda q: cost((q,)), bounds=(q0[max(j - 1, 0)], q0[min(j + 1, 360)]),
                            method="bounded", options=dict(xatol=1e-12))
        return _finish(form, s, y, w, (float(r.x),))
    # power form: outer variable ln d, inner variable ln(c + lo)
    def inner(ld):
        j = int(np.argmin([cost((q, ld)) for q in q0[::6]])) * 6
        r = minimize_scalar(lambda q: cost((q, ld)), bounds=(q0[max(j - 6, 0)], q0[min(j + 6, 360)]),
                            method="bounded", options=dict(xatol=1e-11))
        return r.fun, float(r.x)
    lds = np.linspace(*DB, 61)
    v = [inner(t)[0] for t in lds]
    j = int(np.argmin(v))
    r = minimize_scalar(lambda t: inner(t)[0], bounds=(lds[max(j - 1, 0)], lds[min(j + 1, 60)]),
                        method="bounded", options=dict(xatol=1e-9))
    return _finish(form, s, y, w, (inner(float(r.x))[1], float(r.x)))


def fit_check(form, s, y, w=None):
    """Separate fitter: trust-region least squares in the published parameters, many starts."""
    w = np.ones_like(s) if w is None else w
    rw, lo = np.sqrt(w), s[0]
    if form == "exponential":
        g = lambda t: t[0] - t[1] * np.exp(-np.exp(t[2]) * s / lo)
        starts = [(4, 2, c) for c in (-4, -2, -1, 0, 1)]
        zero = lambda t: t[0] - t[1]
    elif form == "rational":
        g = lambda t: t[0] - t[1] * lo / (t[2] * lo + s)
        starts = [(4, b, c) for b in (1, 5, 20) for c in (-0.5, 0.5, 2, 10)]
        zero = lambda t: t[0] - t[1] / t[2] if t[2] > 0 else np.nan
    else:
        # amplitude at s = lo as parameter, to remove the degeneracy between b and d
        g = lambda t: t[0] - t[1] * ((t[2] + 1) * lo / (t[2] * lo + s)) ** np.exp(t[3])
        starts = [(4, 1.5, c, d) for c in (-0.5, 0.5, 2, 10, 50) for d in (-0.5, 0, 0.7, 1.5)]
        zero = lambda t: t[0] - t[1] * ((t[2] + 1) / t[2]) ** np.exp(t[3]) if t[2] > 0 else np.nan
    best = None
    lower = [-np.inf, -np.inf, -0.999 if form != "exponential" else -12] + ([DB[0]] if form == "power" else [])
    upper = [np.inf, np.inf, 2e5 if form != "exponential" else 8] + ([DB[1]] if form == "power" else [])
    for st in starts:
        r = least_squares(lambda t: rw * (g(t) - y), st, bounds=(lower, upper), x_scale="jac",
                          xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=4000)
        if best is None or r.cost < best.cost:
            best = r
    d0 = zero(best.x)
    return dict(d0=float(d0) if np.isfinite(d0) else None, sse=float(2 * best.cost))


def lookalike(model, w):
    """Smallest sup-distance to the published curve over one free scale."""
    s, y = window_grid(w), published(WINDOWS[w]["curve"], window_grid(w))
    g = lambda L: float(np.abs(ds_exact(model, np.exp(L) * s / s[0]) - y).max())
    Ls = np.linspace(np.log(1e-6), np.log(1e4), 471)
    v = [g(L) for L in Ls]
    j = int(np.argmin(v))
    r = minimize_scalar(g, bounds=(Ls[max(j - 1, 0)], Ls[min(j + 1, 470)]), method="bounded",
                        options=dict(xatol=1e-10))
    return min(float(r.fun), v[j])


def admissible(f, tau):
    """Accepted fit: interior optimum, close to the curve, and a possible dimension at zero."""
    return f["status"] == "OK" and f["maxres"] <= tau and 0 <= f["d0"] <= 4


def decide(rows, w, weight="equal", tau=None):
    """Frozen rule: equal weights, frozen tau, primary models. Other arguments are for sensitivity."""
    tau = WINDOWS[w]["tau"] if tau is None else tau
    use = [r for r in rows if r["window"] == w and r["role"] == "primary" and r["weight"] == weight
           and r["status"] != "NOT-REACHED" and admissible(r, tau)]
    truths = sorted({round(r["truth"], 6) for r in use})
    if len(use) < 4 or len(truths) < 2:
        return dict(verdict="UNINFORMATIVE", pairs=len(use), truths=truths)
    E = max(abs(r["error"]) for r in use)
    v = "CREDIBLE" if E <= 0.25 else ("NOT-CREDIBLE" if E >= 0.5 else "INTERMEDIATE")
    hull = {str(t): [min(r["d0"] for r in use if round(r["truth"], 6) == t),
                     max(r["d0"] for r in use if round(r["truth"], 6) == t)] for t in truths}
    sep = None
    if "2.0" in hull and "1.5" in hull:
        sep = "SEPARATED" if hull["1.5"][1] < hull["2.0"][0] else "OVERLAP"
    return dict(verdict=v, pairs=len(use), truths=truths, max_error=E, d0_range=hull, two_vs_three_halves=sep)


def controls():
    res = {"curves": [], "self": [], "cross": []}
    for m in models():
        xs = np.logspace(-4, 3, 8)
        res["curves"].append(dict(model=m["name"], max_diff=float(
            max(abs(ds_exact(m, x)[0] - ds_check(m, x)) for x in xs)),
            small=float(ds_exact(m, 1e-14)[0]), large=float(ds_exact(m, 1e8)[0]), truth=m["truth"]))
    for nm, form, lo, hi, d0 in (("2005", "rational", 40, 400, 4.02 - 119 / 54),
                                 ("2014-44-exp", "exponential", 60, 488, 1.65),
                                 ("2014-44-pow", "power", 60, 488, 3.99 - (1213.56 / 586.11) ** 1.24),
                                 ("2014-22-pow", "power", 50, 490, 4.20 - (108.17 / 21.69) ** 0.62)):
        s = np.arange(lo, hi + 1e-9, 4.0)
        f = fit(form, s, published(nm, s))
        res["self"].append(dict(curve=nm, form=form, truth=d0, d0=f["d0"], status=f["status"]))
    for nm, lo, hi, tab in (("2014-22-exp", 50, 490, 1.970), ("2014-22-pow", 50, 490, 1.970),
                            ("2014-44-exp", 60, 488, 1.534), ("2014-44-pow", 60, 488, 1.534)):
        s = np.arange(lo, hi + 1e-9, 4.0)
        f = fit("rational", s, published(nm, s))
        res["cross"].append(dict(curve=nm, form="rational", published_d0=tab, d0=f["d0"], maxres=f["maxres"]))
    return res


def run():
    rows, looks = [], []
    for w in WINDOWS:
        s, tau = window_grid(w), WINDOWS[w]["tau"]
        for m in models():
            looks.append(dict(window=w, model=m["name"], truth=m["truth"], role=m["role"],
                              distance=lookalike(m, w), tau=tau))
            x0 = place(m, w)
            if x0 is None:
                rows.append(dict(window=w, model=m["name"], truth=m["truth"], role=m["role"], form=None,
                                 weight="equal", status="NOT-REACHED", admissible=False))
                continue
            y = ds_exact(m, x0 * s / s[0])
            for wname, wt in (("equal", None), ("log", 1 / s)):
                for form in FORMS:
                    f = fit(form, s, y, wt)
                    c = fit_check(form, s, y, wt)
                    ok = admissible(f, tau)
                    rows.append(dict(window=w, model=m["name"], truth=m["truth"], role=m["role"], form=form,
                                     weight=wname, x0=x0, slope_hi=float(y[-1]), status=f["status"], d0=f["d0"],
                                     maxres=f["maxres"], admissible=ok, params=f["params"], sse=f["sse"],
                                     error=None if f["d0"] is None else f["d0"] - m["truth"],
                                     d0_check=c["d0"], sse_check=c["sse"]))
    sens = {w: {"log_weight": decide(rows, w, "log"), "tau_0.01": decide(rows, w, tau=0.01)} for w in WINDOWS}
    return dict(decisions={w: decide(rows, w) for w in WINDOWS}, sensitivity=sens, rows=rows, lookalikes=looks)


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
    r = run()
    git = lambda *c: subprocess.run(["git", *c], capture_output=True, text=True).stdout.strip()
    r["manifest"] = dict(commit=git("rev-parse", "HEAD"), dirty=bool(git("status", "--porcelain", "-uno")),
                         python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                         seeds="none (deterministic)", windows=WINDOWS)
    r["controls"] = controls()
    (out / "summary.json").write_text(json.dumps(r, indent=1) + "\n")
    print(json.dumps(r["decisions"], indent=1))


if __name__ == "__main__":
    main()
