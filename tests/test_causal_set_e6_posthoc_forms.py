"""Tests for the E6 post-hoc form comparison (descriptive script, scripts/causal_set_e6_posthoc_forms.py)."""
import importlib.util
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location(
    "e6_posthoc", Path(__file__).resolve().parents[1] / "scripts" / "causal_set_e6_posthoc_forms.py")
ph = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ph)

NX, NR, NBC = 91, 10002, 4


def test_lower_median_rank_and_edges():
    h = np.zeros(NR, dtype=np.int64)
    h[3001] = 2      # bin centre 0.5 + 3000.5e-4 = 0.80005
    h[4001] = 3
    assert abs(ph.lower_median(h) - (0.5 + 4000.5e-4)) < 1e-12      # rank ceil(5/2) = 3
    assert abs(ph.lower_median(h, unreachable=0) - ph.lower_median(h)) < 1e-15
    assert ph.lower_median(h, unreachable=10) == float("inf")
    u = np.zeros(NR, dtype=np.int64)
    u[0] = 5
    assert ph.lower_median(u) == float("-inf")
    assert np.isnan(ph.lower_median(np.zeros(NR, dtype=np.int64)))


def _arm(ell: float, mu: float, a: float, c: float) -> dict:
    """One replicate dict with a point mass per fine x bin at mu + a/s + c*ell/s (shared across reps)."""
    n = np.zeros(NX, dtype=np.int64)
    inv = np.zeros(NX)
    hist = np.zeros((NX, NR), dtype=np.int32)
    bh = np.zeros((NX, NBC, NR), dtype=np.int16)
    for i in range(10, 80):                       # x in [0.5, 4)
        xc = (i + 0.5) * ph.XW
        r = mu + a / (xc * ell) + c / xc
        j = int((r - ph.R_LO) / ph.R_W) + 1
        n[i] = 100
        inv[i] = 100 / xc
        hist[i, j] = 100
        bh[i, i % 3, j] = 100
    return {"vertex_n": n, "vertex_unreachable": np.zeros(NX, dtype=np.int64), "vertex_sum_inv_x": inv,
            "vertex_hist": hist, "vertex_bclass_hist": bh}


def _data(a: float, c: float) -> dict:
    out = {}
    for arm, ell in ph.ARMS.items():
        z = _arm(ell, 0.80, a, c)
        out[arm] = [(r, z) for r in range(10)]
    return out


def test_planted_absolute_form_prefers_absolute():
    res = ph.analyse(_data(a=1.6, c=0.0))
    fits = res["joint_fits"]
    assert fits["absolute"]["rms"] < 0.002
    assert fits["absolute"]["rms"] < 0.5 * fits["scale_free"]["rms"]
    assert abs(fits["absolute"]["params"][1] - 1.6) < 0.15
    # scale-free contrast would be ell-independent; absolute shrinks as 24/32
    dh = res["arms"]["heldout"]["delta_median"]
    dt = res["arms"]["transport"]["delta_median"]
    assert abs(dt / dh - 24 / 32) < 0.06


def test_planted_scale_free_form_prefers_scale_free():
    res = ph.analyse(_data(a=0.0, c=0.06))
    fits = res["joint_fits"]
    assert fits["scale_free"]["rms"] < 0.002
    assert fits["scale_free"]["rms"] < 0.5 * fits["absolute"]["rms"]
    assert abs(res["cross_ell_delta"]["heldout-transport"]["diff_of_medians"]) < 0.001
