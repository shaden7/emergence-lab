import importlib.util
from pathlib import Path

import numpy as np
import pytest

spec = importlib.util.spec_from_file_location(
    "ds_extrapolation_test", Path(__file__).parents[1] / "scripts" / "ds_extrapolation_test.py")
X = importlib.util.module_from_spec(spec)
spec.loader.exec_module(X)


@pytest.mark.parametrize("m", X.models(), ids=lambda m: m["name"])
def test_curve_two_routes_and_limits(m):
    for x in (1e-3, 0.3, 50.0):
        assert X.ds_exact(m, x)[0] == pytest.approx(X.ds_check(m, x), abs=1e-8)
    assert X.ds_exact(m, 1e-16)[0] == pytest.approx(m["truth"], abs=0.02)
    assert X.ds_exact(m, 1e8)[0] == pytest.approx(4, abs=0.002)


def test_pure_power_operator_is_constant():
    m = dict(kind="op", f=lambda p: p**6)
    assert X.ds_exact(m, [0.01, 1.0, 100.0]) == pytest.approx([4 / 3] * 3, abs=1e-8)


@pytest.mark.parametrize("form,pars", [("rational", (4.0, 100.0, 50.0)), ("exponential", (3.8, 2.0, 0.004)),
                                       ("power", (4.0, 300.0, 250.0, 1.5))])
def test_both_fitters_recover_planted_curve(form, pars):
    s = np.arange(40.0, 401.0, 4.0)
    a, b, c = pars[:3]
    if form == "exponential":
        y, d0 = a - b * np.exp(-c * s), a - b
    else:
        d = pars[3] if form == "power" else 1.0
        y, d0 = a - (b / (c + s)) ** d, a - (b / c) ** d
    assert X.fit(form, s, y)["d0"] == pytest.approx(d0, abs=1e-4)
    assert X.fit_check(form, s, y)["d0"] == pytest.approx(d0, abs=1e-4)


def _row(truth, d0, **k):
    return dict(dict(window="W1", role="primary", weight="equal", status="OK", truth=truth, d0=d0,
                     error=d0 - truth, maxres=0.0), **k)


def test_decision_rule():
    good = [_row(2.0, 2.1), _row(2.0, 1.9), _row(1.5, 1.6), _row(1.5, 1.4)]
    d = X.decide(good, "W1")
    assert (d["verdict"], d["two_vs_three_halves"]) == ("CREDIBLE", "SEPARATED")
    d = X.decide(good + [_row(1.5, 2.0)], "W1")
    assert (d["verdict"], d["two_vs_three_halves"]) == ("NOT-CREDIBLE", "OVERLAP")
    assert X.decide(good + [_row(1.5, 1.8)], "W1")["verdict"] == "INTERMEDIATE"
    # bad fits, impossible values, secondary models and other weights never count
    for k in (dict(maxres=0.05), dict(status="INVALID", d0=None), dict(role="secondary"), dict(weight="log")):
        r = _row(1.5, 3.0)
        r.update(k)
        assert X.decide(good + [r], "W1")["verdict"] == "CREDIBLE"
    assert X.decide(good + [_row(1.5, -4.0)], "W1")["verdict"] == "CREDIBLE"
    assert X.decide(good[:3], "W1")["verdict"] == "UNINFORMATIVE"
    assert X.decide([_row(1.5, 1.5)] * 5, "W1")["verdict"] == "UNINFORMATIVE"
