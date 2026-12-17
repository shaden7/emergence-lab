import importlib.util
from pathlib import Path

import numpy as np
import pytest

spec = importlib.util.spec_from_file_location(
    "ds_continuous_limit", Path(__file__).parents[1] / "scripts" / "ds_continuous_limit.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)


def test_two_routes_and_limits():
    c = C.controls()
    assert c["max_route_difference"] < 1e-8
    for _, truth, small, large in c["limits"]:
        assert small == pytest.approx(truth, abs=0.01)
        assert large == pytest.approx(4, abs=0.01)


def test_verdict_rule():
    r = lambda t, a: dict(truth=t, allowed=a)
    assert C.verdict([r(2.0, True), r(1.5, True)])["verdict"] == "NOT-SEPARATED"
    assert C.verdict([r(2.0, True), r(1.5, False)])["verdict"] == "ONLY-2"
    assert C.verdict([r(1.5, False), r(1.5, True)])["verdict"] == "ONLY-3/2"
    assert C.verdict([r(2.0, False)])["verdict"] == "NEITHER"


def test_conditions_are_all_used():
    far = C.parts(4, 2.0, "W1", (0.0, -14.0), 0.04)          # window deep in the small-scale regime
    assert far["near"] < 0.1 and far["distance"] > 5 and "intercept" in far
    assert "intercept" not in C.parts(4, 2.0, "W2", (0.0, 0.0), 0.03)
    assert C.score(4, 2.0, "W1", (5.0, 0.0), 0.04) == 100.0


def test_posthoc_examples_meet_all_conditions():
    """Limits 2 and 3/2 both follow the 2005 curve with an intercept near 1.7 (note, section 7)."""
    import json
    rows = json.loads((Path(__file__).parents[1] / "docs/experiments/2026-12-17-ds-continuous-limit/posthoc.json").read_text())
    ok = [r for r in rows if r["window"] == "W1" and r["score"] <= 1]
    assert {1.5, 2.0} <= {r["truth"] for r in ok}
    s = C.X.window_grid("W1")
    for r in ok:
        v = C.L[None, :] - np.log(r["t0"] * np.append(s, 1.0) / s[0])[:, None]
        w = r["gamma"] * v - (r["gamma"] + 2 - r["truth"] / 2) * np.logaddexp(0, r["m"] * v) / r["m"] + r["n"] * C.LH
        w = np.exp(w - w.max(1, keepdims=True))
        y = 4 - 2 * r["n"] * (w @ C.S) / w.sum(1)
        assert np.abs(y[:-1] - C.X.published("2005", s)).max() <= 0.04
        assert abs(C.X.fit("rational", s, y[:-1])["d0"] - 1.80) <= 0.25
        assert abs(y[-1] - r["truth"]) <= 0.25


def _steps():
    s = importlib.util.spec_from_file_location(
        "ds_continuous_limit_steps", Path(__file__).parents[1] / "scripts" / "ds_continuous_limit_steps.py")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def test_step_returns_against_fourier_sum():
    """For fewer steps than grid points the Fourier sum over a uniform grid is exact."""
    T = _steps()
    e = np.cos(2 * np.pi * np.arange(20) / 20)
    for n in (3, 4):
        x = sum(np.meshgrid(*[e] * n, indexing="ij")) / n
        for s, p in ((2, 0.3), (17, 0.5), (18, 0.8)):
            assert T.lazy_return(n, s, p) == pytest.approx(((1 - p + p * x) ** s).mean(), rel=1e-12)


def test_walks_in_steps_do_not_separate_the_limits():
    """Review, section 9: step walks with limits 2 and 3/2 follow the 2005 curve; one post-hoc example does not survive."""
    import json
    T = _steps()
    d = json.loads((Path(__file__).parents[1] / "docs/experiments/2026-12-17-ds-continuous-limit/steps.json").read_text())
    ok = {}
    for r in d["examples"]:
        if r["window"] == "W1" and r["c"] == 0.5 and r["truth"] in (1.5, 2.0) and r["m"] in (2.0, 4.0) and r["n"] == 4:
            q = r["refitted"]
            p, _ = T.parts("W1", r["m"], 4, r["truth"], q["gamma"], q["t0"], 0.5, every=15)
            ok[r["m"], r["truth"]] = max(p["distance"], p["near"]) <= 1 and q["score"] <= 1
    assert ok == {(2.0, 1.5): True, (2.0, 2.0): True, (4.0, 2.0): False}
