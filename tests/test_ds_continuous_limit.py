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
