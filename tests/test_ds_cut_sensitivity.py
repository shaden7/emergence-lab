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


def test_listed_mixtures_reach_both_values():
    """Post-hoc, section 6: positive mixtures with D near 2 and near 3/2 at two steps follow the same published curve."""
    import json
    s = importlib.util.spec_from_file_location("ds_mixture_lp", Path(__file__).parents[1] / "scripts" / "ds_mixture_lp.py")
    P = importlib.util.module_from_spec(s)
    s.loader.exec_module(P)
    key = [(0, 0.0)] + [(n, round(float(y), 4)) for n in (1, 2, 3, 4) for y in P.T.Y[P.IDX]]
    rows = json.loads((Path(__file__).parents[1] / "docs/experiments/2026-12-17-ds-cut-sensitivity/mixtures.json").read_text())
    f = Q.CURVES["4.4,0.6 pow"]
    for limit in (2.0, 1.5):
        r = next(r for r in rows if (r["case"], r["limit"], r["kind"]) == ("4.4,0.6 pow from 60", limit, "end"))
        w = np.zeros(len(key))
        for n, y, v in r["components"]:
            assert v > 0
            w[key.index((n, y))] = v
        assert abs(P.quotient(w, 2) - limit) < 0.101
        assert max(abs(P.quotient(w, k) - f(k)) for k in (60, 100, 240, 488)) < 0.001


def test_review_exact_route_agrees_with_listed_mixture():
    """Later-pass review: closed-walk counts from I0(x)^n, no shared code, reproduce the listed D values."""
    import json
    s = importlib.util.spec_from_file_location("review_exact", Path(__file__).parents[1] / "scripts" / "ds_cut_sensitivity_review_exact.py")
    E = importlib.util.module_from_spec(s)
    s.loader.exec_module(E)
    rows = json.loads((Path(__file__).parents[1] / "docs/experiments/2026-12-17-ds-cut-sensitivity/mixtures.json").read_text())
    r = next(r for r in rows if (r["case"], r["limit"], r["kind"]) == ("4.4,0.6 pow from 60", 2.0, "end"))
    for k in (2, 3, 60, 400):
        assert abs(E.D(r["components"], k) - r["D"][str(k)]) < 1e-5
