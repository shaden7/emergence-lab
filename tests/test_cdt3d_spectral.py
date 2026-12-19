from pathlib import Path

import numpy as np
import pytest
from scipy import sparse

from emergence_lab.cdt3d_spectral import (
    BH_CHI,
    dual_adjacency,
    eligible_starts,
    lazy_return_probabilities,
    parse_cdt3d_geometry,
    read_cdt3d_geometry,
    slice_sizes,
    spectral_dimension_curve,
    averaged_return_probability,
    tetra_slab,
    torus2d_lazy_return,
)

SAMPLE = Path(__file__).parent / "data" / "3dcdt" / "sample-g0-T3.cdt"


def _sample_text() -> str:
    return SAMPLE.read_text()


def _tokens() -> list[str]:
    return _sample_text().split()


def test_sample_geometry_counts_and_slices():
    g = read_cdt3d_geometry(SAMPLE)
    assert (g.n0, g.n3, g.n_slices) == (15, 54, 3)
    sizes = slice_sizes(g)
    assert sizes.tolist() == [6, 6, 6]
    _, n_lower = tetra_slab(g)
    # equal numbers of (3,1) and (1,3); one per spatial triangle each
    assert np.count_nonzero(n_lower == 3) == np.count_nonzero(n_lower == 1) == sizes.sum()
    # each slice is a triangulated 2-sphere: V = 2 + F/2 (Euler)
    verts_per_slice = np.bincount(g.vertex_time)
    assert np.all(verts_per_slice == 2 + sizes // 2)
    assert np.all(dual_adjacency(g).sum(axis=1) == 4)


def test_stem_rule():
    g = read_cdt3d_geometry(SAMPLE)
    assert eligible_starts(g, min_slice=1).size == g.n3
    assert eligible_starts(g).size == 0  # every slice < 20 triangles


@pytest.mark.parametrize(
    "mutate, message",
    [
        (lambda t: t.__setitem__(1 + 1 + 15, "16"), "trailer"),
        (lambda t: t.__setitem__(-1, "53"), "trailer"),
        (lambda t: t.append("7"), "trailing"),
        (lambda t: t.__setitem__(0, "2"), "ordered flag"),
    ],
)
def test_malformed_headers_rejected(mutate, message):
    toks = _tokens()
    mutate(toks)
    with pytest.raises(ValueError, match=message):
        parse_cdt3d_geometry(" ".join(toks))


def test_asymmetric_or_faceless_neighbour_rejected():
    toks = _tokens()
    base = 1 + 1 + 15 + 1 + 1  # first tetrahedron's record
    nbr0 = base + 4
    # point tetra 0's first neighbour somewhere else
    toks[nbr0] = str((int(toks[nbr0]) + 1) % 54 or 2)
    with pytest.raises(ValueError):
        parse_cdt3d_geometry(" ".join(toks))


def test_relabelling_invariance():
    g = read_cdt3d_geometry(SAMPLE)
    rng = np.random.default_rng(3)
    perm = rng.permutation(g.n3)
    inv = np.argsort(perm)
    # new id of old tetra i is inv[i]
    tv = g.tetra_vertices[perm]
    tn = inv[g.tetra_neighbours[perm]]
    lines = ["1", str(g.n0), *map(str, g.vertex_time), str(g.n0), str(g.n3)]
    for i in range(g.n3):
        lines += [*map(str, tv[i]), *map(str, tn[i])]
    lines.append(str(g.n3))
    h = parse_cdt3d_geometry("\n".join(lines))
    p_old = lazy_return_probabilities(dual_adjacency(g), 5, 40)
    p_new = lazy_return_probabilities(dual_adjacency(h), int(inv[5]), 40)
    assert np.allclose(p_old, p_new, rtol=0, atol=1e-15)


def test_first_steps_analytic():
    g = read_cdt3d_geometry(SAMPLE)
    p = lazy_return_probabilities(dual_adjacency(g), 0, 3)
    assert p[0] == 1.0
    assert p[1] == pytest.approx(1 - BH_CHI)
    # two steps: stay twice, or out and straight back (simple dual graph)
    assert p[2] == pytest.approx((1 - BH_CHI) ** 2 + BH_CHI**2 / 4)


def test_stationary_limit():
    g = read_cdt3d_geometry(SAMPLE)
    adj = dual_adjacency(g)
    # long-time limit of the return probability on a connected regular graph is 1/n
    p = lazy_return_probabilities(adj, 7, 400)
    assert p[-1] == pytest.approx(1 / g.n3, rel=1e-9)  # stationary, regular graph


def _torus_adjacency(L: int) -> sparse.csr_matrix:
    idx = np.arange(L * L).reshape(L, L)
    rows, cols = [], []
    for shift in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        rows.append(idx.ravel())
        cols.append(np.roll(idx, shift, axis=(0, 1)).ravel())
    r, c = np.concatenate(rows), np.concatenate(cols)
    return sparse.csr_matrix((np.ones(r.size), (r, c)), shape=(L * L, L * L))


def test_exact_torus_control():
    L = 24
    p = lazy_return_probabilities(_torus_adjacency(L), 0, 120)
    exact = np.array([torus2d_lazy_return(L, s) for s in range(121)])
    assert np.max(np.abs(p - exact)) < 1e-13
    # on a large torus D(sigma) at moderate sigma is close to 2
    big = np.array([torus2d_lazy_return(400, s) for s in range(202)])
    d = spectral_dimension_curve(big, [50, 200])
    assert abs(d[50] - 2.0) < 0.05 and abs(d[200] - 2.0) < 0.02


def test_spectral_dimension_curve_power_law():
    s = np.arange(1, 400, dtype=float)
    p = np.concatenate([[1.0], s ** (-1.5)])  # D = 3 exactly
    d = spectral_dimension_curve(p, [10, 100, 300])
    assert all(abs(v - 3.0) < 1e-3 for v in d.values())
    with pytest.raises(ValueError):
        spectral_dimension_curve(p, [1])


def test_averaged_is_deterministic():
    g = read_cdt3d_geometry(SAMPLE)
    a, sa = averaged_return_probability(g, n_starts=5, sigma_max=20, seed=11, min_slice=1)
    b, sb = averaged_return_probability(g, n_starts=5, sigma_max=20, seed=11, min_slice=1)
    assert np.array_equal(sa, sb) and np.array_equal(a, b)
    with pytest.raises(ValueError, match="no eligible"):
        averaged_return_probability(g, n_starts=5, sigma_max=20, seed=11)


def test_operation_budget():
    g = read_cdt3d_geometry(SAMPLE)
    with pytest.raises(ValueError, match="budget"):
        lazy_return_probabilities(dual_adjacency(g), 0, 1000, max_transition_ops=100)


def test_cli_smoke(tmp_path):
    import json
    import runpy

    mod = runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "cdt3d_ds.py"))
    out = tmp_path / "ds.json"
    rc = mod["main"]([str(SAMPLE), "--seed", "1", "--starts", "3", "--sigma-max", "30",
                      "--sigmas", "5", "20", "--min-slice", "1", "--out", str(out)])
    assert rc == 0
    rec = json.loads(out.read_text())["records"][0]
    assert rec["n3"] == 54 and len(rec["P"]) == 31 and set(rec["D"]) == {"5", "20"}
