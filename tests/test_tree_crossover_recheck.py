import importlib.util
import json
import math
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs/experiments/2026-12-16-tree-crossover"
spec = importlib.util.spec_from_file_location("_recheck", ROOT / "scripts/tree_crossover_recheck.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def test_crossing_uses_the_last_upward_passage_before_the_maximum():
    x = np.arange(6.0)
    assert m.crossing(x, np.array([1.0, 2.0, 1.0, 2.0, 3.0, 0.0]), 1.5) == pytest.approx(2.5)
    assert math.isnan(m.crossing(x, np.full(6, 1.0), 1.5))
    assert math.isnan(m.crossing(x, np.array([3.0, 2, 1, 1, 1, 1]), 1.5))


def test_channels_return_the_exponent_of_power_laws():
    r, times = np.arange(101.0), np.array([1, 2, 4, 8])
    balls = np.tile(np.maximum(r, 1) ** 1.6, (3, 1))
    q = np.tile(times ** -0.65, (3, 1))
    for name, value in (("H", 1.6), ("s", 1.3)):
        _, pair = m.channel((balls, times, q), name)
        assert m.slope(pair.mean(0), name) == pytest.approx(value)


def test_committed_recheck_agrees_with_the_frozen_summary():
    new, old = (json.loads((DATA / f).read_text()) for f in ("recheck.json", "summary.json"))
    f = new["frozen_quantities"]
    assert old["overall"] == "ONE-LENGTH-CROSSOVER" and old["n_instances"] == 288
    for a, arm in old["arms"].items():
        assert f["log2_r_x"][a][0] == pytest.approx(arm["log2_r_x"], abs=1e-4)
        assert f["log2_s_x"][a][0] == pytest.approx(arm["log2_s_x"], abs=1e-4)
    for p in ("p_r", "p_s"):
        assert f[p] == pytest.approx(old["estimates"][p], abs=0.01)
