import importlib.util
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("uipt_target_scale", ROOT / "scripts/uipt_target_scale.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def test_power_size_at_null_and_simulation():
    assert abs(m.power(50, 0.0, 1.0) - 0.05) < 1e-6
    x = np.random.default_rng(1).normal(-0.5, 1.0, (40000, 30))
    stat = x.mean(1) / (x.std(1, ddof=1) / np.sqrt(30))
    assert abs((stat < -m.t.ppf(0.95, 29)).mean() - m.power(30, 0.5, 1.0)) < 0.01


def test_maps_needed_is_minimal():
    n = m.maps_needed(0.1, 0.6)
    assert m.power(n, 0.1, 0.6) >= 0.95 > m.power(n - 1, 0.1, 0.6)


def test_offset_inverts():
    for r in (3.0, 10.0):
        assert abs(m.offset_from_dh(r, m.offset_dh(r, 2.1)) - 2.1) < 1e-9
    r = m.radius_within(0.2, 2.1)
    assert abs(m.offset_dh(r, 2.1) - 3.8) < 1e-9


def test_committed_output_reproduces(tmp_path):
    m.main(str(tmp_path / "o.json"))
    new = json.loads((tmp_path / "o.json").read_text())
    old = json.loads((ROOT / "docs/experiments/2026-12-15-uipt-target-scale/target_scale.json").read_text())
    assert new["maps_needed"] == old["maps_needed"]
    assert np.allclose(new["offset_a_by_r"], old["offset_a_by_r"])
