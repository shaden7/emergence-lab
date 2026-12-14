"""Byte-identity tests: memory-lean witness inputs vs the dense packed-relation path.

The dense reference is the pipeline used by the frozen E4/E5 measurement
(scripts/causal_set_e4_path_selection.py): side_safe_elements -> group_order ->
minkowski_slab_relation_packed -> minimal_antichain_packed -> suspended_volumes_packed
-> fused_pair_minima. Seeds here are engineering seeds, not Issue-37 namespaces.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest

from emergence_lab.causal_set_lean import (
    BIG,
    _gather_bits,
    fused_pair_minima_lean,
    lean_relation_inputs,
    relation_indegree,
)
from emergence_lab.causal_set_scalable import (
    minimal_antichain_packed,
    minkowski_slab_relation_packed,
    poisson_sprinkle_minkowski_slab_scalable,
    side_safe_elements,
    suspended_volumes_packed,
)

ROOT = Path(__file__).resolve().parents[1]
if "e4" not in sys.modules:
    _spec = importlib.util.spec_from_file_location("e4", ROOT / "scripts/causal_set_e4_path_selection.py")
    _e4 = importlib.util.module_from_spec(_spec)
    sys.modules["e4"] = _e4
    _spec.loader.exec_module(_e4)
e4 = sys.modules["e4"]

ENGINEERING_SEED = 20261214


def _prepared(T, L, seed, max_elements=20000):
    rng = np.random.default_rng([ENGINEERING_SEED, seed])
    pts = poisson_sprinkle_minkowski_slab_scalable(rng, density=1.0, time_extent=T, x_extent=L, y_extent=L,
                                                   max_elements=max_elements)
    safe = side_safe_elements(pts, time_extent=T, x_extent=L, y_extent=L, max_elements=max_elements)
    perm, bounds = e4.group_order(pts, safe, T - 4.0)
    return pts[perm], bounds


@pytest.mark.parametrize("T,L,seed", [(6.0, 16.0, 1), (8.0, 14.0, 2), (5.0, 22.0, 3)])
def test_lean_inputs_and_minima_match_dense(T, L, seed):
    pts, bounds = _prepared(T, L, seed)
    rel = minkowski_slab_relation_packed(pts, max_elements=20000)
    a = minimal_antichain_packed(rel)
    vol = suspended_volumes_packed(rel, a)
    lean = lean_relation_inputs(pts, max_elements=20000)
    assert np.array_equal(lean.a, a)
    assert np.array_equal(lean.rows_a, rel.rows[a])
    assert lean.volumes.dtype == vol.dtype and np.array_equal(lean.volumes, vol)
    dense_indeg = rel.to_dense().sum(axis=0)
    assert np.array_equal(lean.indegree, dense_indeg)
    ii, jj, mins = e4.fused_pair_minima(rel, a, [vol], bounds)
    li, lj, lm, skipped = fused_pair_minima_lean(lean, [lean.volumes], bounds)
    assert skipped == 0
    assert np.array_equal(li, ii) and np.array_equal(lj, jj)
    assert lm.dtype == mins.dtype and np.array_equal(lm, mins)
    # pair restriction at 2T: kept pairs identical, skipped pairs are BIG in the dense path
    xy = pts[a][:, 1:3]
    ri, rj, rm, rskip = fused_pair_minima_lean(lean, [lean.volumes], bounds, xy=xy, max_separation=2 * T)
    key = ii.astype(np.int64) * a.size + jj
    rkey = ri.astype(np.int64) * a.size + rj
    pos = np.searchsorted(key, rkey)
    assert np.array_equal(key[pos], rkey)
    assert np.array_equal(mins[pos], rm)
    dropped = np.ones(key.size, dtype=bool)
    dropped[pos] = False
    assert rskip == int(dropped.sum())
    assert np.all(mins[dropped] == BIG)
    if T * 2 < L:
        assert rskip > 0


def test_fallback_count_matches_dense_on_lattice_null_pairs():
    # integer lattice points: many exactly null-separated pairs force the exact fallback
    g = np.arange(4, dtype=np.float64)
    pts = np.array([(t, x, y) for t in g for x in g for y in g if not (t == x == y == 0)])
    rel = minkowski_slab_relation_packed(pts, max_elements=1000)
    indeg, fb = relation_indegree(np.ascontiguousarray(pts))
    assert fb > 0 and fb == rel.exact_fallback_pairs
    assert np.array_equal(indeg, rel.to_dense().sum(axis=0))


def test_gather_bits():
    rng = np.random.default_rng(5)
    dense = rng.random((7, 37)) < 0.4
    packed = np.packbits(dense, axis=1, bitorder="little")
    cols = np.array([0, 3, 8, 9, 17, 36])
    assert np.array_equal(_gather_bits(packed, cols), dense[:, cols])


def test_guards():
    pts, bounds = _prepared(4.0, 8.0, 4)
    with pytest.raises(ValueError):
        lean_relation_inputs(pts, max_elements=10 ** 6)
    lean = lean_relation_inputs(pts, max_elements=20000)
    with pytest.raises(ValueError):
        fused_pair_minima_lean(lean, [lean.volumes], bounds, max_separation=8.0)


def test_probe_script_is_value_blind_and_dense_identical(tmp_path):
    spec = importlib.util.spec_from_file_location("lean_probe", ROOT / "scripts/causal_set_lean_probe.py")
    probe = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(probe)
    assert probe.main(["--T", "5", "--L", "14", "--seeds", "1,2", "--out", str(tmp_path), "--compare-dense",
                       "--chunk-index", "0", "--chunk-count", "2"]) == 0
    files = sorted(tmp_path.glob("probe_*.json"))
    assert [f.name for f in files] == ["probe_T5_L14_s1.json"]
    import json
    row = json.loads(files[0].read_text())
    assert row["dense_byte_identical"] is True
    allowed = {"probe", "namespace", "T", "L", "max_elements", "host", "N", "n_A", "rows_a_mb",
               "wall_inputs_s", "rss_after_inputs_mb", "wall_witness_s", "rss_after_witness_mb",
               "pairs_total", "pairs_computed", "pairs_skipped", "wall_dense_s", "rss_after_dense_mb",
               "dense_byte_identical"}
    assert set(row) <= allowed


def test_lean_sampler_same_draws_and_ceilings():
    from emergence_lab.causal_set_lean import LEAN_HARD_MAX_ELEMENTS, poisson_sprinkle_lean
    from emergence_lab.causal_set_scalable import SCALABLE_HARD_MAX_ELEMENTS
    kw = dict(density=1.0, time_extent=5.0, x_extent=12.0, y_extent=12.0)
    a = poisson_sprinkle_minkowski_slab_scalable(np.random.default_rng(9), max_elements=2000, **kw)
    b = poisson_sprinkle_lean(np.random.default_rng(9), max_elements=2000, **kw)
    assert np.array_equal(a, b)
    # the dense sampler keeps its ceiling; the lean sampler accepts up to its own
    with pytest.raises(ValueError):
        poisson_sprinkle_minkowski_slab_scalable(np.random.default_rng(9), max_elements=SCALABLE_HARD_MAX_ELEMENTS + 1, **kw)
    c = poisson_sprinkle_lean(np.random.default_rng(9), max_elements=SCALABLE_HARD_MAX_ELEMENTS + 1, **kw)
    assert np.array_equal(a, c)
    with pytest.raises(ValueError):
        poisson_sprinkle_lean(np.random.default_rng(9), max_elements=LEAN_HARD_MAX_ELEMENTS + 1, **kw)


@pytest.mark.parametrize("T,L,seed", [(4.0, 40.0, 1), (2.0, 30.0, 2), (6.0, 10.0, 3), (1.0, 60.0, 4)])
def test_culled_indegree_equals_unculled(T, L, seed):
    from emergence_lab.causal_set_lean import relation_indegree_unculled
    rng = np.random.default_rng([4242, seed])
    n = rng.poisson(T * L * L)
    pts = np.ascontiguousarray(rng.random((n, 3)) * [T, L, L] - [0.0, L / 2, L / 2])
    a, fa = relation_indegree(pts)
    b, fb = relation_indegree_unculled(pts)
    assert np.array_equal(a, b) and fa == fb


def test_culled_indegree_on_lattice_and_degenerate_times():
    from emergence_lab.causal_set_lean import relation_indegree_unculled
    g = np.stack(np.meshgrid(np.arange(5), np.arange(-6, 7), np.arange(-6, 7), indexing="ij"),
                 -1).reshape(-1, 3).astype(float)
    a, fa = relation_indegree(g)
    b, fb = relation_indegree_unculled(g)
    assert np.array_equal(a, b) and fa == fb and fa > 0
    flat = np.zeros((50, 3))
    flat[:, 1:] = np.random.default_rng(1).random((50, 2)) * 100
    a, _ = relation_indegree(flat)
    assert not a.any()
