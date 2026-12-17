import importlib.util
from pathlib import Path

import numpy as np
import pytest

spec = importlib.util.spec_from_file_location(
    "ds_markov_ambiguity", Path(__file__).parents[1] / "scripts" / "ds_markov_ambiguity.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)


def test_curve_two_routes_and_limits():
    c = M.controls()
    assert c["max_route_difference"] < 1e-8
    for n, small, large in c["limits"]:
        assert small == pytest.approx(4 - n, abs=0.01)
        assert large == pytest.approx(4, abs=0.01)


def test_verdict_rule():
    r = lambda t, m: dict(window="W1", truth=t, match=m)
    assert M.verdict([r(2, True), r(1, True)], "W1")["verdict"] == "AMBIGUOUS"
    assert M.verdict([r(2, True), r(1, False)], "W1")["verdict"] == "SINGLE"
    assert M.verdict([r(2, False)], "W1")["verdict"] == "NONE"


@pytest.mark.parametrize("seed", range(4))
def test_periodic_walks_respect_the_one_sided_bound(seed):
    rng = np.random.default_rng(seed)
    N = 3
    cx, cy = np.exp(rng.normal(0, 1.5, (2, N, N)))
    m = np.exp(rng.normal(0, 1.0, (N, N)))
    A = M.effective_matrix(cx, cy, m)
    eps = np.array([1e-3, 2e-3])
    assert np.linalg.eigvalsh(M.periodic_walk(cx, cy, m, eps))[0] == pytest.approx(eps @ A @ eps, rel=1e-4)
    K = 24
    th = -np.pi + 2 * np.pi * (np.arange(K) + 0.5) / K
    lam = np.array([[np.linalg.eigvalsh(M.periodic_walk(cx, cy, m, (a, b))) for b in th] for a in th])
    quad_form = np.array([[np.array((a, b)) @ A @ np.array((a, b)) for b in th] for a in th])
    assert (lam[..., 0] <= quad_form + 1e-12).all()
    for t in (0.1, 1.0, 10.0):                       # trace bound used in the note
        assert np.exp(-t * lam).sum(-1).mean() >= np.exp(-t * quad_form).mean()



def test_walks_in_steps_need_the_extra_term():
    """Discrete time: D < d by an algebraic amount is possible, within d(d+2)/(4t) (note, section 2)."""
    from scipy.special import gammaln
    t = np.array([10.0, 40.0, 200.0])                # lazy walk on Z: return probability C(2t, t)/4^t
    ratio = np.sqrt(np.pi * t) * np.exp(gammaln(2 * t + 1) - 2 * gammaln(t + 1) - 2 * t * np.log(2))
    assert (ratio < 1 - 0.1 / t).all()               # the continuous-time bound (epsilon tiny here) fails
    assert (ratio >= 1 - 3 / (4 * t)).all()
    rng = np.random.default_rng(5)
    cx, cy = np.exp(rng.normal(0, 1.2, (2, 3, 3)))
    deg = cx + np.roll(cx, 1, 0) + cy + np.roll(cy, 1, 1)
    A = M.effective_matrix(cx, cy, deg)
    th = -np.pi + 2 * np.pi * (np.arange(40) + 0.5) / 40
    mu = np.array([[1 - np.linalg.eigvalsh(M.periodic_walk(cx, cy, deg, (a, b))) for b in th] for a in th])
    q = np.array([[np.array((a, b)) @ A @ np.array((a, b)) for b in th] for a in th])
    for n in (2, 10, 40):
        assert (mu**n).sum(-1).mean() >= (np.exp(-n * q) * (1 - n * q**2)).mean()
