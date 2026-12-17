import importlib.util
from pathlib import Path

import numpy as np
import pytest

SPEC = importlib.util.spec_from_file_location(
    "block_tree_cutoff", Path(__file__).resolve().parents[1] / "scripts" / "block_tree_cutoff.py")
btc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(btc)


def test_law_matches_known_counts_and_mean():
    children, p = btc.offspring(1.0, J=100_000)
    counts = p * (1 + 1 / 3) / (4 / 27) ** (children / 2)
    assert np.allclose(counts[:6], [2, 1, 2, 6, 22, 91])
    assert p.sum() * (4 / 3) == pytest.approx(1 / 3, abs=1e-6)  # B(4/27) = 4/3
    assert (children * p).sum() == pytest.approx(btc.mean_exact(1.0), abs=2e-3)
    assert btc.mean_exact(9 / 5) == pytest.approx(1)


def test_first_generations_by_hand():
    children, p = btc.offspring(1.5, J=2000)
    s = btc.survival(children, p, (1, 2))
    p0 = 1 - p.sum()
    assert s[1] == pytest.approx(p.sum())
    assert s[2] == pytest.approx(1 - p0 - (p * p0 ** children).sum())


def test_height_is_cut_off_only_below_critical_weight():
    cut = btc.survival(*btc.offspring(1.7, J=50_000), (20, 200))
    crit = btc.survival(*btc.offspring(1.8, J=50_000), (20, 200))
    assert 200**2 * cut[200] < 0.1 * 20**2 * cut[20]
    assert 200**2 * crit[200] > 20**2 * crit[20]


def test_rejects_supercritical_weight():
    with pytest.raises(ValueError):
        btc.offspring(1.9)
