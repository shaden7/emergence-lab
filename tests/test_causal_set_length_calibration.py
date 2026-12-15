import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m = _load("_length_calibration", "scripts/causal_set_length_calibration.py")


def test_parameters_are_the_frozen_e7_ones():
    e7 = _load("_e7_for_calibration", "scripts/causal_set_e7_longrange.py")
    assert (m.MU, m.A, m.Q) == e7.FORMS["POW"]


def test_inverse_round_trip_and_monotone():
    s = np.geomspace(0.01, 500.0, 60)
    d = m.forward(s)
    assert np.all(np.diff(d) > 0)
    assert np.allclose([m.inverse(x) for x in d], s, rtol=1e-10)
    assert m.inverse(0.0) == pytest.approx(0.0, abs=1e-12)
    with pytest.raises(ValueError):
        m.inverse(-1.0)


def test_elasticity_matches_numerical_derivative():
    for s in (2.0, 8.0, 100.0):
        h = 1e-6
        num = (np.log(m.forward(s * (1 + h))) - np.log(m.forward(s * (1 - h)))) / (2 * h)
        assert m.elasticity(s) == pytest.approx(num, rel=1e-6)


def test_cell_recovers_unit_ratio_on_exact_curve_and_flags_an_offset():
    ell, nx, nr = 16.0, 91, 10002
    s = (np.arange(nx) + 0.5) * m.XW * ell
    for factor, expect in ((1.0, 1.0), (1.1, None)):
        r = m.forward(s) / s * factor
        hist = np.zeros((nx, nr), dtype=np.int64)
        ok = (r > 0.5) & (r < 1.5)
        hist[np.arange(nx)[ok], (np.floor((r[ok] - m.R_LO) / m.R_W) + 1).astype(int)] = 100
        z = {"hist": hist, "n": hist.sum(1), "inv": hist.sum(1) * ell / s}
        c = m.cell([z, z], 24.0, 48.0, ell)
        assert (abs(c["cal_median"] - 1.0) < 0.01) is (expect is not None)


def test_committed_output_supports_the_stated_ranges():
    d = json.loads((ROOT / "docs/experiments/2026-12-15-causal-set-length-calibration/calibration.json").read_text())
    for arm in d["arms"].values():
        assert abs(arm["band_8_16"]["raw_median"] - 1.0) > 0.05 > abs(arm["band_8_16"]["cal_median"] - 1.0)
        for w in arm["windows"]:
            assert abs(w["cal_median"] - 1.0) < (0.011 if w["s_lo"] >= 4.79 else 0.036)
