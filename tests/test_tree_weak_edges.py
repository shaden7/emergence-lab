import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("_weak", ROOT / "scripts/tree_weak_edges.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def dense(near, weight):
    return csr_matrix((weight.ravel(), (np.repeat(np.arange(len(near)), 4), near.ravel())), shape=(len(near),) * 2)


@pytest.mark.parametrize("ell", [1, 3, 7])
def test_balls_and_returns_against_dijkstra_and_dense_powers(ell):
    near, tree = m.build(12, np.random.default_rng(3))
    n = len(near)
    assert tree.sum() == 2 * (n - 1)
    dist = dijkstra(dense(near, np.where(tree, 1.0, ell)))
    assert np.array_equal(dist, dist.T)
    assert m.mean_balls(near, tree, np.arange(n), ell, 30) == pytest.approx([(dist <= r).sum() / n for r in range(31)])
    cond = dense(near, np.where(tree, 1.0, 1 / ell)).toarray()
    p = cond / cond.sum(1, keepdims=True)
    times = np.array([1, 4, 32])
    exact = [np.trace(np.linalg.matrix_power(p, 2 * s)) / n for s in times]
    est = np.array([m.return_probabilities(near, tree, ell, times, np.random.default_rng(i), 64) for i in range(40)])
    assert np.all(np.abs(est.mean(0) - exact) < 4.5 * est.std(0, ddof=1) / np.sqrt(len(est)) + 1e-12)


def test_balls_below_ell_are_tree_balls():
    near, tree = m.build(32, np.random.default_rng(4))
    roots = np.arange(0, 1024, 50)
    table = np.where(tree, near, -1)
    weak, plain = m.mean_balls(near, tree, roots, 12, 20), m.base.mean_balls(table, roots, 20)
    assert np.array_equal(weak[:12], plain[:12]) and weak[12] > plain[12]


def test_design_is_consistent_and_frozen_guard_holds(monkeypatch, tmp_path):
    assert sorted(m.ITEMS) == sorted((a, k) for a in m.ARMS for k in range(m.ARMS[a][4]))
    for channel, _, side, top, _ in m.ARMS.values():
        assert channel == "s" or 2 * 2 * top < 2 * side       # balls up to r_max < L/2 cannot wrap
    monkeypatch.setattr(m, "PREREGISTERED", False)
    monkeypatch.setattr("sys.argv", ["x", "--chunk-index", "0", "--chunk-count", "64", "--out", str(tmp_path)])
    with pytest.raises(SystemExit, match="not frozen"):
        m.main()


def synthetic(root, p_s):
    """Noisy curves whose slope rises from 1.2 to 2.2 around a crossover scale that grows as ell^p."""
    rng = np.random.default_rng(0)
    for a, (c, ell, side, top, reps) in m.ARMS.items():
        grid = m.base.radius_grid(top) if c == "H" else m.base.time_grid(top)
        u = np.log2(grid) - (np.log2(ell) if c == "H" else p_s * np.log2(ell) - 5)
        log = (1.7 * u + 0.5 * np.logaddexp(u, -u)) * (1 if c == "H" else -0.5)
        for k in range(reps):
            value = 2 ** (log + 0.001 * rng.standard_normal(len(grid)))
            (root / f"instance_{a}_{k:03d}.json").write_text(json.dumps(
                {"meta": {"arm": a, "rep": k, "ell": ell, "L": side}, "grid": grid.tolist(), "value": value.tolist()}))


@pytest.mark.parametrize("p_s, overall", [(1.3, "TWO-LENGTHS"), (1.0, "NOT-AS-PREDICTED")])
def test_summary_recovers_planted_exponents(tmp_path, p_s, overall):
    synthetic(tmp_path, p_s)
    doc = m.summarize([str(tmp_path)])
    assert doc["overall"] == overall
    assert doc["channels"]["H"]["exponent"][0] == pytest.approx(1, abs=0.02)
    assert doc["channels"]["s"]["exponent"][0] == pytest.approx(p_s, abs=0.02)
    next(tmp_path.glob("instance_7_*.json")).unlink()
    assert m.summarize([str(tmp_path)])["overall"] == "INCOMPLETE"
