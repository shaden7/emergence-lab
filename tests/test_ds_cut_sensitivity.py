import importlib.util
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location("ds_cut_sensitivity", Path(__file__).parents[1] / "scripts" / "ds_cut_sensitivity.py")
Q = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Q)


def test_labels():
    assert Q.label([0.1, 0.02]) == "ALLOWED"
    assert Q.label([0.1, 0.05]) == "OPEN"
    assert Q.label([0.1, 0.07]) == "EXCLUDED"


def test_published_curves_and_parent():
    s = np.array([60.0, 200.0, 488.0])
    for a, b in (("exp", "2014-44-exp"), ("pow", "2014-44-pow")):
        assert np.allclose(Q.CURVES[f"4.4,0.6 {a}"](s), Q.T.C.X.published(b, s))
    start = [c(100.0) for c in Q.CURVES.values()]
    assert 1.92 < min(start) and max(start) < 1.98


def test_search_recovers_a_model_of_the_family():
    q = (np.log(0.6), -6.0, np.log(2.0))
    _, d = Q.search(4, 1.5, lambda s: Q.curve(4, 1.5, q, np.atleast_1d(s)), 100)
    assert d < 1e-3
