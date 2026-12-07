import importlib.util
from pathlib import Path

import numpy as np

_PATH = Path(__file__).resolve().parents[1] / "scripts" / "uipt_return_prob_partb_sizing.py"
_spec = importlib.util.spec_from_file_location("_qtpartb", _PATH)
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)


def _data(rng, n, shift=0.0):
    z = rng.standard_normal((n, 1)) + rng.standard_normal((n, len(S.OBS))) * 0.3
    return np.exp(z * 0.5) + shift


def test_statistics_detect_common_shift_and_stay_in_unit_interval():
    rng = np.random.default_rng(1)
    x, y = _data(rng, 300), _data(rng, 300, shift=0.4)
    for fn in S.STATS.values():
        p = fn(x, y)
        assert 0.0 <= p <= 1.0
        assert p < 1e-3


def test_null_halves_are_not_rejected_much():
    rng = np.random.default_rng(2)
    x = _data(rng, 1200)
    rates = S.type_one(x, 300, rng, b=60)
    assert all(v <= 0.1 for v in rates.values())


def test_power_uses_subsampling_without_replacement():
    rng = np.random.default_rng(3)
    x, y = _data(rng, 50), _data(rng, 50)
    try:
        S.power(x, y, 50, rng, b=1)
    except AssertionError:
        return
    raise AssertionError("n == N must be refused")


def test_inputs_exist_and_counts():
    a = S.arms()
    assert len(a["full12"]) == 1245 and len(a["lazy12"]) == 1250 and len(a["no_fill"]) == 1250
    assert all(len(a[k]) <= 240 for k in a if k.startswith("p119_"))
    assert a["full12"].shape[1] == len(S.OBS) == 15
