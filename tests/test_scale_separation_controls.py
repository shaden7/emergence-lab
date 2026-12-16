import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("_scale_sep", ROOT / "scripts/scale_separation_controls.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def subdivided_torus(n, ell):
    """Dense adjacency of the n x n torus with every edge replaced by a path of ell edges."""
    size = n * n * (2 * ell - 1)
    adj = np.zeros((size, size))
    new = n * n
    for i in range(n):
        for j in range(n):
            for di, dj in ((1, 0), (0, 1)):
                path = [i * n + j, *range(new, new + ell - 1), ((i + di) % n) * n + (j + dj) % n]
                new += ell - 1
                for a, b in zip(path, path[1:]):
                    adj[a, b] = adj[b, a] = 1
    assert new == size
    return adj


@pytest.mark.parametrize("ell", [2, 3, 4])
def test_subdivided_return_probability_matches_dense_matrix(ell):
    n = 5
    adj = subdivided_torus(n, ell)
    p = adj / adj.sum(1, keepdims=True)
    for s in (1, 2, 5, 9):                       # torus momentum grid against the finite torus itself, wrapping included
        assert m.q_sub(s, ell, m.mu_grid(n, 0.0)) == pytest.approx(np.trace(np.linalg.matrix_power(p, 2 * s)) / len(p), rel=1e-10)


def test_midpoint_grid_matches_closed_form_z2():
    mu = m.mu_grid(m.NK)
    for s in (1, 7, 200):
        assert np.mean(mu ** (2 * s)) == pytest.approx(m.q_z2(s), rel=1e-9)


@pytest.mark.parametrize("ell", [2, 3, 4])
def test_subdivided_ball_matches_bfs(ell):
    n = 7
    adj = csr_matrix(subdivided_torus(n, ell))
    dist = shortest_path(adj, unweighted=True)
    for r in range(0, (n * ell) // 2 - ell):     # below wrapping
        assert m.ball_sub(r, ell) == pytest.approx((dist <= r).sum() / len(dist), rel=1e-12)


def test_z2_ball_is_the_unsubdivided_case():
    assert [m.ball_sub(r, 1) for r in range(6)] == [m.ball_z2(r) for r in range(6)]


@pytest.mark.parametrize("cells,level", [(5, 1), (4, 2), (3, 3)])
def test_gasket_spectrum_matches_dense_matrix(cells, level):
    adj = m.gasket_lattice(cells, level)[0].toarray()
    z, w, vertices = m.gasket_spectrum(cells, level, 0.0)
    assert len(adj) == vertices * cells ** 2 and w.sum() == pytest.approx(1)
    p = adj / adj.sum(1, keepdims=True)
    for t in (2, 3, 10, 51):
        assert np.sum(w * (1 - z) ** t) == pytest.approx(np.trace(np.linalg.matrix_power(p, t)) / len(p), rel=1e-9)


def test_gasket_balls_match_all_vertex_average():
    adj, _ = m.gasket_lattice(9, 2)
    dist = shortest_path(adj, unweighted=True)
    balls = m.balls_gasket(2)
    for r in range(16):                          # below wrapping on the 9-cell torus
        assert balls[r] == pytest.approx((dist <= r).sum() / len(dist), rel=1e-12)


def test_lifshitz_grid_is_converged_at_the_largest_time():
    q = [m.slope_s(lambda t: m.q_lif(t, 64, mu), 16 * 64 ** 2) for mu in (m.mu_grid(m.NK_LIF), m.mu_grid(1536, 0.3))]
    assert q[0] == pytest.approx(q[1], abs=1e-5)


def test_committed_output_reproduces(capsys):
    m.main((8, 16), (3, 4))                             # the larger lengths take about a minute
    new = json.loads(capsys.readouterr().out)
    old = json.loads((ROOT / "docs/experiments/2026-12-15-scale-separation-controls/controls.json").read_text())
    assert all(
        new["Z2"][c][x] == pytest.approx(old["Z2"][c][x]) for c in ("d_s", "d_H") for x in old["Z2"][c])
    for k in ("SUB", "LIF"):
        for n in new[k]:
            for c in ("d_s", "d_H"):
                assert np.allclose(new[k][n][c], old[k][n][c], rtol=1e-9)
    for n in new["GAS"]:
        for c in new["GAS"][n]:
            assert np.allclose(new["GAS"][n][c], old["GAS"][n][c], rtol=1e-9)
