"""Issue #37 E6 post-hoc look no. 2 (NOT a test): is d/s a function of s alone, and of which form?

Added by the later-pass review of PR #149. Reads the extracted E6 release tarball. Windows have a
common absolute width of 4.8 (rho = 1), which is a whole number of fine x bins at ell = 24 (4 bins)
and ell = 32 (3 bins), so the two cutoffs are compared at matched s without any fit. Then:

  * mean hop length s/H per window (what the geodesics actually use, versus the cutoff ell);
  * forms d/s = mu + a/s (ABS), mu + a s^(-2/3) (KPZ: first-passage percolation with chi = 1/3),
    mu + a s^(-q) (POW), fitted to the pooled window medians, with a replicate bootstrap;
  * the width of d at fixed s, as an effective fluctuation exponent;
  * the predictions of each form for the proposed E7 contrast.

Everything was chosen after seeing E6. Descriptive only; no verdict. Output: JSON on stdout.
Usage: python scripts/causal_set_e6_posthoc_collapse.py <extracted>/batch/chunks > collapse.json
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

_spec = importlib.util.spec_from_file_location(
    "_e6_posthoc_forms", Path(__file__).resolve().parent / "causal_set_e6_posthoc_forms.py")
ph = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ph)

SW = 4.8                                    # window width in s
K_COMMON = range(3, 20)                     # s in [14.4, 96): covered by both cutoffs (x < 4 at ell = 24)
K_NEAR, K_FAR = range(8, 13), range(24, 34)  # proposed E7 bands: s in [38.4, 62.4) and [115.2, 163.2)
BOOT = 400


def window(z: dict, ell: float, k: int, xw: float = ph.XW) -> dict:
    """Median d/s, effective s = 1/mean(1/s) and mean hop count of the pairs with s in [k, k+1) SW."""
    w = SW / (xw * ell)
    if abs(w - round(w)) > 1e-9:
        raise ValueError("window is not a whole number of fine bins")
    a, b = k * round(w), (k + 1) * round(w)
    n = z["vertex_n"][a:b].sum()
    hh = z["vertex_hop_hist"][a:b].sum(0)
    h = z["vertex_hist"][a:b].sum(0)
    s_eff = float(ell * n / z["vertex_sum_inv_x"][a:b].sum())
    c = np.cumsum(h)
    q16, q84 = (ph.R_LO + (int(np.searchsorted(c, p * c[-1])) - 0.5) * ph.R_W for p in (0.1587, 0.8413))
    return {"m": ph.lower_median(h, z["vertex_unreachable"][a:b].sum()), "s": s_eff,
            "hops": float((hh * np.arange(hh.size)).sum() / hh.sum()), "half_width_d": (q84 - q16) / 2 * s_eff}


def fit_power(m: np.ndarray, s: np.ndarray, q: float | None) -> dict:
    """Least squares m = mu + a s^-q; q fixed, or optimised on [0.2, 2] when q is None."""
    def lin(e):
        p, r = ph.lsq([np.ones_like(s), s ** -e], m)
        return p, r
    if q is None:
        q = float(minimize_scalar(lambda e: float(np.sum(lin(e)[1] ** 2)), bounds=(0.2, 2.0), method="bounded",
                                  options={"xatol": 1e-6}).x)
    p, r = lin(q)
    return {"mu": float(p[0]), "a": float(p[1]), "q": q, "rms": float(np.sqrt(np.mean(r ** 2))),
            "max_abs_resid": float(np.max(np.abs(r)))}


FORMS = {"ABS": 1.0, "KPZ": 2.0 / 3.0, "POW": None}


def contrast_pred(f: dict) -> float:
    def g(ks):
        return float(np.mean([f["a"] * ((k + 0.5) * SW) ** -f["q"] for k in ks]))
    return g(K_FAR) - g(K_NEAR)


def analyse(data: dict, boot: int = BOOT) -> dict:
    reps = [(ph.ARMS[a], [window(z, ph.ARMS[a], k) for k in K_COMMON]) for a in ph.ARMS for _, z in data[a]]
    ell = np.array([e for e, _ in reps])
    m = np.array([[w["m"] for w in ws] for _, ws in reps])
    s = np.array([[w["s"] for w in ws] for _, ws in reps]).mean(0)
    hops = np.array([[w["hops"] for w in ws] for _, ws in reps])
    wid = np.array([[w["half_width_d"] for w in ws] for _, ws in reps])
    out: dict = {"label": "post hoc on seen E6 data; descriptive only; no verdict", "windows": []}
    i24, i32 = ell == 24.0, ell == 32.0
    for j, k in enumerate(K_COMMON):
        out["windows"].append({
            "s_range": [round(k * SW, 1), round((k + 1) * SW, 1)], "s_eff": float(s[j]),
            "median_24": float(np.median(m[i24, j])), "median_32": float(np.median(m[i32, j])),
            "mean_diff_32_24": float(m[i32, j].mean() - m[i24, j].mean()),
            "sem_diff": float(np.hypot(m[i32, j].std(ddof=1) / i32.sum() ** 0.5, m[i24, j].std(ddof=1) / i24.sum() ** 0.5)),
            "hop_length_24": float(s[j] / hops[i24, j].mean()), "hop_length_32": float(s[j] / hops[i32, j].mean())})
    rng = np.random.default_rng(20261215)
    groups = [np.flatnonzero(i24), np.flatnonzero(i32)]
    draws = [np.concatenate([rng.choice(g, g.size) for g in groups]) for _ in range(boot)]
    out["forms"] = {}
    for lo in (3, 5, 8):                      # sensitivity to the smallest s kept in the fit
        js = [j for j, k in enumerate(K_COMMON) if k >= lo]
        res = {}
        for name, q in FORMS.items():
            f = fit_power(m[:, js].mean(0), s[js], q)
            f["e7_contrast_pred"] = contrast_pred(f)
            bs = [fit_power(m[d][:, js].mean(0), s[js], q) for d in draws]
            for key, v in (("mu", [b["mu"] for b in bs]), ("q", [b["q"] for b in bs]),
                           ("e7_contrast_pred", [contrast_pred(b) for b in bs])):
                f[key + "_boot95"] = [float(x) for x in np.percentile(v, [2.5, 97.5])]
            res[name] = f
        out["forms"][f"s>={lo * SW:.1f}"] = res
    out["width_exponent"] = {}
    for name, idx in (("24", i24), ("32", i32)):
        for a, b in ((5, 10), (10, 20)):
            js = [j for j, k in enumerate(K_COMMON) if a <= k < b]
            out["width_exponent"][f"ell={name}, s in [{a * SW:.0f}, {b * SW:.0f})"] = float(
                np.polyfit(np.log(s[js]), np.log(wid[idx][:, js].mean(0)), 1)[0])
    return out


if __name__ == "__main__":
    print(json.dumps(analyse(ph.load(sys.argv[1])), indent=1, sort_keys=True))
