import importlib.util
from pathlib import Path

import numpy as np
import pytest
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components, shortest_path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("_blocks", ROOT / "scripts/tree_blocks.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def matrix(table):
    row, col = np.nonzero(table >= 0)
    return csr_matrix((np.ones(len(row)), (row, table[row, col])), shape=(len(table),) * 2)


def test_graph_has_the_right_size_is_symmetric_connected_and_has_the_expected_cycles():
    lam, side = 4, 5
    a = matrix(m.build(lam, side, np.random.default_rng(0)))
    n = lam * lam
    assert a.shape[0] == side ** 2 + 2 * side ** 2 * (n - 2)
    assert (a != a.T).nnz == 0 and a.max() == 1 and a.diagonal().sum() == 0
    assert a.nnz // 2 == 2 * side ** 2 * (n - 1)
    assert connected_components(a)[0] == 1


def test_balls_and_returns_against_dense_matrices():
    table = m.build(3, 4, np.random.default_rng(1))
    n = len(table)
    a = matrix(table).toarray()
    dist = shortest_path(a, unweighted=True)
    assert m.base.mean_balls(table, np.arange(n), 12) == pytest.approx([(dist <= r).sum() / n for r in range(13)])
    p = a / a.sum(1, keepdims=True)
    times = np.array([1, 4, 32])
    exact = [np.trace(np.linalg.matrix_power(p, 2 * s)) / n for s in times]
    est = np.array([m.base.return_probabilities(table, times, np.random.default_rng(i), 64) for i in range(40)])
    assert np.all(np.abs(est.mean(0) - exact) < 4.5 * est.std(0, ddof=1) / np.sqrt(len(est)) + 1e-12)


def test_single_tree_reference_approaches_two():
    values = [m.single_tree(lam)[0] for lam in (16, 64, 256)]
    assert values == sorted(values) and 1.9 < values[-1] < 2
