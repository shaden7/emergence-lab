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


def test_duplicate_face_rejected():
    # review addition (2026-12-19): tetra 0 lists one neighbour twice, and that
    # neighbour lists tetra 0 twice; symmetric counts and a shared face, but two
    # of tetra 0's neighbour slots sit on the same face.
    from emergence_lab.cdt3d_spectral import CDT3DGeometry, validate_geometry

    g = read_cdt3d_geometry(SAMPLE)
    tn = g.tetra_neighbours.copy()
    u = int(tn[0, 0])
    tn[0, 1] = u
    j = int(np.flatnonzero(tn[u] != 0)[0])
    tn[u, j] = 0
    bad = CDT3DGeometry(g.vertex_time, g.tetra_vertices, tn)
    with pytest.raises(ValueError, match="same face"):
        validate_geometry(bad)


def _diamond_adjacency(L: int) -> sparse.csr_matrix:
    # periodic diamond lattice (FCC, two-site basis): 3D, 4-regular, bipartite,
    # the same degree as the dual graph of a 3D triangulation
    cell = np.arange(L**3).reshape(L, L, L)
    a_site, b_site = 2 * cell, 2 * cell + 1
    rows, cols = [], []
    for shift in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]:
        b = np.roll(b_site, shift, axis=(0, 1, 2))
        rows += [a_site.ravel(), b.ravel()]
        cols += [b.ravel(), a_site.ravel()]
    r, c = np.concatenate(rows), np.concatenate(cols)
    n = 2 * L**3
    return sparse.csr_matrix((np.ones(r.size), (r, c)), shape=(n, n))


def _diamond_fourier(L: int, sigma_max: int, chi: float = BH_CHI) -> np.ndarray:
    k = 2.0 * np.pi * np.arange(L) / L
    k1, k2, k3 = np.meshgrid(k, k, k, indexing="ij")
    f = np.abs(1 + np.exp(-1j * k1) + np.exp(-1j * k2) + np.exp(-1j * k3)) / 4
    lp, lm = 1 - chi + chi * f, 1 - chi - chi * f
    return np.array([np.mean((lp**s + lm**s) / 2) for s in range(sigma_max + 1)])


def test_exact_diamond_control_3d():
    # review addition (2026-12-19): an exact 3D, 4-regular control
    L = 6
    p = lazy_return_probabilities(_diamond_adjacency(L), 0, 60)
    exact = _diamond_fourier(L, 60)
    assert np.max(np.abs(p - exact) / exact) < 1e-12
    big = _diamond_fourier(60, 302)
    d = spectral_dimension_curve(big, [20, 100, 300])
    assert abs(d[20] - 3.0) < 0.04 and abs(d[100] - 3.0) < 0.015 and abs(d[300] - 3.0) < 0.005


# --- stem rule of 0911.0401 §4 and walk boundary options (2026-12-19) ---

from emergence_lab.cdt3d_spectral import (  # noqa: E402
    WALK_BOUNDARIES,
    bh_bulk_slabs,
    bh_bulk_tetrahedra,
    restricted_return_probabilities,
    slab_volumes,
)


def test_bh_bulk_slabs_basic_and_wraparound():
    v = [5, 30, 40, 5, 25, 25, 5]
    assert bh_bulk_slabs(v, 20).tolist() == [0, 1, 1, 0, 0, 0, 0]
    # range between small slabs without the maximum is stem; arc wraps around the circle
    v = [50, 60, 5, 30, 5, 21]
    assert bh_bulk_slabs(v, 20).tolist() == [1, 1, 0, 0, 0, 1]
    # no small slab: everything is bulk
    assert bh_bulk_slabs([20, 21, 22], 20).all()
    with pytest.raises(ValueError, match="no bulk"):
        bh_bulk_slabs([1, 2, 3], 20)


def test_bh_bulk_slabs_tie_break():
    # maximum 40 in two arcs: larger total volume wins
    assert bh_bulk_slabs([40, 5, 40, 30, 5], 20).tolist() == [0, 0, 1, 1, 0]
    # equal totals: arc with the lowest first index
    assert bh_bulk_slabs([5, 40, 5, 40, 5], 20).tolist() == [0, 1, 0, 0, 0]


def test_bh_rule_on_sample_counts_tetrahedra():
    g = read_cdt3d_geometry(SAMPLE)
    vols = slab_volumes(g)
    assert vols.sum() == g.n3 and vols.tolist() == [18, 18, 18]
    # 18 tetrahedra per slab: small under the paper's threshold 20 (counted in tetrahedra)
    with pytest.raises(ValueError, match="no bulk"):
        bh_bulk_tetrahedra(g)
    assert bh_bulk_tetrahedra(g, min_slab=18).all()
    # triangles (legacy) vs tetrahedra (bh) differ: at threshold 7 legacy has no start, bh keeps all
    assert eligible_starts(g, min_slice=7).size == 0
    assert bh_bulk_tetrahedra(g, min_slab=7).all()


def _torus_adj(lx: int, ly: int) -> sparse.csr_matrix:
    idx = np.arange(lx * ly).reshape(lx, ly)
    rows, cols = [], []
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        rows.append(idx.ravel())
        cols.append(np.roll(np.roll(idx, -dx, axis=0), -dy, axis=1).ravel())
    r, c = np.concatenate(rows), np.concatenate(cols)
    a = sparse.csr_matrix((np.ones(r.size), (r, c)), shape=(lx * ly, lx * ly))
    a.sum_duplicates()
    return a


def _strip_exact(width: int, ly: int, x0: int, sigma: int, kind: str, chi: float = BH_CHI) -> float:
    m = np.arange(ly)
    lam_y = np.cos(2 * np.pi * m / ly)
    if kind == "stay":  # Neumann: path with self-loop at the ends
        k = np.arange(width)
        lam_x = np.cos(np.pi * k / width)
        phi2 = np.where(k == 0, 1.0 / width, 2.0 / width * np.cos(np.pi * k * (x0 + 0.5) / width) ** 2)
    else:  # absorb: Dirichlet
        k = np.arange(1, width + 1)
        lam_x = np.cos(np.pi * k / (width + 1))
        phi2 = 2.0 / (width + 1) * np.sin(np.pi * k * (x0 + 1) / (width + 1)) ** 2
    lam = (1 - chi) + 0.5 * chi * (lam_x[:, None] + lam_y[None, :])
    return float(np.sum(phi2[:, None] * lam**sigma) / ly)


@pytest.mark.parametrize("kind", ["stay", "absorb"])
def test_strip_exact_boundary_controls(kind):
    lx, ly, width = 30, 12, 9
    a = _torus_adj(lx, ly)
    keep = (np.arange(lx * ly) // ly) < width
    for x0 in (0, 4):
        start = x0 * ly + 3
        p = restricted_return_probabilities(a, keep, start, 200, boundary=kind)
        for s in (1, 7, 50, 200):
            assert p[s] == pytest.approx(_strip_exact(width, ly, x0, s, kind), rel=1e-11, abs=1e-15)


def test_renormalise_matches_dense_matrix_power():
    lx, ly, width = 8, 5, 4
    a = _torus_adj(lx, ly).toarray()
    keep = (np.arange(lx * ly) // ly) < width
    idx = np.flatnonzero(keep)
    sub = a[np.ix_(idx, idx)]
    m = (1 - BH_CHI) * np.eye(idx.size) + BH_CHI * sub / sub.sum(axis=1, keepdims=True)
    start = 2
    p = restricted_return_probabilities(sparse.csr_matrix(a), keep, start, 40, boundary="renormalise")
    for s in (1, 5, 40):
        assert p[s] == pytest.approx(np.linalg.matrix_power(m, s)[start, start], rel=1e-12)


def test_boundary_full_and_all_kept_agree_and_order():
    g = read_cdt3d_geometry(SAMPLE)
    adj = dual_adjacency(g)
    ref = lazy_return_probabilities(adj, 3, 60)
    keep_all = np.ones(g.n3, dtype=bool)
    for b in WALK_BOUNDARIES:
        assert np.allclose(restricted_return_probabilities(adj, keep_all, 3, 60, boundary=b), ref, rtol=1e-13)
    # with a real cut: absorb <= stay pointwise (killed mass only lowers return), all in (0, 1]
    slab, _ = tetra_slab(g)
    keep = slab != 2
    pa = restricted_return_probabilities(adj, keep, 3 if keep[3] else int(np.flatnonzero(keep)[0]), 60, boundary="absorb")
    ps = restricted_return_probabilities(adj, keep, 3 if keep[3] else int(np.flatnonzero(keep)[0]), 60, boundary="stay")
    assert np.all(pa <= ps + 1e-15) and np.all(pa > 0) and np.all(ps <= 1)
    with pytest.raises(ValueError, match="kept node"):
        restricted_return_probabilities(adj, keep, int(np.flatnonzero(~keep)[0]), 5, boundary="stay")
    with pytest.raises(ValueError, match="boundary"):
        restricted_return_probabilities(adj, keep, 0, 5, boundary="reflect")


def test_averaged_bh_rule_and_cli(tmp_path):
    g = read_cdt3d_geometry(SAMPLE)
    p, starts = averaged_return_probability(
        g, n_starts=4, sigma_max=30, seed=3, min_slice=18, stem_rule="bh", boundary="stay"
    )
    assert starts.size == 4 and p[0] == 1.0
    import json
    import runpy

    mod = runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "cdt3d_ds.py"))
    out = tmp_path / "ds.json"
    rc = mod["main"]([str(SAMPLE), "--seed", "1", "--starts", "3", "--sigma-max", "30", "--sigmas", "20",
                      "--min-slice", "18", "--stem-rule", "bh", "--boundary", "absorb", "--out", str(out)])
    assert rc == 0
    man = json.loads(out.read_text())
    assert (man["stem_rule"], man["boundary"]) == ("bh", "absorb")
    rec = man["records"][0]
    assert rec["slab_volumes"] == [18, 18, 18] and rec["bh_bulk_tetrahedra"] == 54
