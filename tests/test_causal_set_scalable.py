"""Exact-equality validation of the packed causal-set path against the dense N <= 256 oracle.

Engineering seeds only: SeedSequence([20261210, 37, 2, case, rep]) is a fresh
validation namespace, disjoint from every Issue-37 gated or measurement namespace.
"""
import numpy as np
import pytest

from emergence_lab.causal_set_mm import check_partial_order
from emergence_lab.causal_set_scalable import (
    SCALABLE_HARD_MAX_ELEMENTS,
    SCALABLE_MAX_ELEMENTS,
    PackedRelation,
    minimal_antichain_packed,
    minimum_common_future_witnesses_packed,
    minkowski_slab_relation_packed,
    packed_memory_bytes,
    poisson_sprinkle_minkowski_slab_scalable,
    side_boundary_censor_mask_packed,
    suspended_volumes_packed,
)
from emergence_lab.causal_set_slab import (
    PoissonDrawExceedsLimit,
    minkowski_slab_causal_relation,
    poisson_sprinkle_minkowski_slab,
    side_boundary_censor_mask,
)
from emergence_lab.causal_set_spatial import (
    minimal_antichain,
    minimum_common_future_witnesses,
    suspended_volumes,
)

# Gate-1 configurations (rho = 1) plus a tall/narrow and a wide/flat slab.
CASES = [
    (2.0, 9.5), (3.0, 7.75), (4.5, 6.25), (8.0, 4.5), (1.0, 14.0),
]
REPS = 6


def _rng(case, rep):
    return np.random.default_rng(np.random.SeedSequence([20261210, 37, 2, case, rep]))


def _assert_full_equality(points, T, L):
    dense = minkowski_slab_causal_relation(points)
    packed = minkowski_slab_relation_packed(points)
    assert np.array_equal(packed.to_dense(), dense)
    a_dense = minimal_antichain(dense)
    a_packed = minimal_antichain_packed(packed)
    assert np.array_equal(a_dense, a_packed)
    vol_dense = suspended_volumes(dense, a_dense)
    vol_packed = suspended_volumes_packed(packed, a_packed)
    assert np.array_equal(vol_dense, vol_packed)
    w_dense = minimum_common_future_witnesses(dense, a_dense)
    w_packed = minimum_common_future_witnesses_packed(packed, a_packed)
    assert w_dense == w_packed
    m_dense = side_boundary_censor_mask(
        points, dense, a_dense, time_extent=T, x_extent=L, y_extent=L
    )
    m_packed = side_boundary_censor_mask_packed(
        points, packed, a_packed, time_extent=T, x_extent=L, y_extent=L
    )
    assert np.array_equal(m_dense, m_packed)
    return packed, w_packed


@pytest.mark.parametrize("case", range(len(CASES)))
def test_packed_path_equals_dense_oracle_on_fixed_sprinklings(case):
    T, L = CASES[case]
    for rep in range(REPS):
        pts = poisson_sprinkle_minkowski_slab(
            _rng(case, rep), density=1.0, time_extent=T, x_extent=L, y_extent=L
        )
        pts2 = poisson_sprinkle_minkowski_slab_scalable(
            _rng(case, rep), density=1.0, time_extent=T, x_extent=L, y_extent=L
        )
        # Same random-number call sequence => bit-identical sample.
        assert pts.tobytes() == pts2.tobytes()
        assert pts.shape[0] <= 256
        _assert_full_equality(pts, T, L)


def test_integer_lattice_with_many_exactly_null_pairs():
    # Integer (t, x, y) points: many 3-4-5 and axis-aligned null pairs, which a
    # naive float comparison of dt^2 > r^2 gets right only if exact; the filter
    # must route them all to the rational fallback.
    g = np.array(
        [(t, x, y) for t in range(0, 6) for x in range(-3, 3) for y in range(-3, 3)],
        dtype=np.float64,
    )
    T, L = 6.0, 6.0
    packed, _ = _assert_full_equality(g, T, L)
    assert packed.exact_fallback_pairs > 0


def test_near_null_pairs_one_ulp_either_side():
    base = [(0.0, 0.0, 0.0)]
    pts = list(base)
    for scale in (1.0, 3.0, 1e-3, 1e3):
        dt = 5.0 * scale
        for tt in (np.nextafter(dt, 0.0), dt, np.nextafter(dt, np.inf)):
            pts.append((tt, 3.0 * scale, 4.0 * scale))
    pts = np.array(pts, dtype=np.float64)
    pts[:, 1:] -= 0.0
    dense = minkowski_slab_causal_relation(pts)
    packed = minkowski_slab_relation_packed(pts)
    assert np.array_equal(packed.to_dense(), dense)
    # Origin precedes exactly the strictly-timelike points (one ulp above null).
    assert dense[0].sum() == 4
    assert packed.exact_fallback_pairs >= 8


def test_equal_times_and_coincident_points_are_unrelated():
    pts = np.array([(1.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 2.0, 0.0), (0.0, 0.0, 0.0)])
    packed = minkowski_slab_relation_packed(pts)
    d = packed.to_dense()
    assert np.array_equal(d, minkowski_slab_causal_relation(pts))
    assert not d[0, 1] and not d[1, 0] and not d[0, 2]


def test_restricted_pairs_match_full_witness_dict():
    T, L = 3.0, 7.75
    pts = poisson_sprinkle_minkowski_slab_scalable(
        _rng(10, 0), density=1.0, time_extent=T, x_extent=L, y_extent=L
    )
    packed = minkowski_slab_relation_packed(pts)
    a = minimal_antichain_packed(packed)
    full = minimum_common_future_witnesses_packed(packed, a)
    chosen = [(int(a[j]), int(a[i])) for i in range(0, a.size, 3) for j in range(i + 1, a.size, 5)]
    sub = minimum_common_future_witnesses_packed(packed, a, pairs=chosen)
    assert sub == {(min(p), max(p)): full[(min(p), max(p))] for p in chosen}


def test_larger_sprinkling_is_a_strict_partial_order_with_geometric_minimal_set():
    # N ~ 600 > dense cap: structural checks only (no oracle exists here).
    T, L = 3.0, 14.0
    pts = poisson_sprinkle_minkowski_slab_scalable(
        _rng(11, 0), density=1.0, time_extent=T, x_extent=L, y_extent=L
    )
    assert pts.shape[0] > 256
    with pytest.raises(PoissonDrawExceedsLimit):
        poisson_sprinkle_minkowski_slab(
            _rng(11, 0), density=1.0, time_extent=T, x_extent=L, y_extent=L
        )
    packed = minkowski_slab_relation_packed(pts)
    dense = packed.to_dense()
    check_partial_order(dense)
    t, x, y = pts.T
    # Geometric spot check on random pairs (float interval far from null).
    rng = np.random.default_rng(0)
    for i, j in rng.integers(0, pts.shape[0], size=(2000, 2)):
        dt = t[j] - t[i]
        q = dt * dt - (x[j] - x[i]) ** 2 - (y[j] - y[i]) ** 2
        if abs(q) > 1e-9:
            assert dense[i, j] == (dt > 0 and q > 0)
    a = minimal_antichain_packed(packed)
    assert np.array_equal(a, np.flatnonzero(~dense.any(axis=0)))
    vol = suspended_volumes_packed(packed, a)
    fut = dense[a].any(axis=0)
    assert np.array_equal(vol, dense[fut].sum(axis=0))


def test_antichain_validation_and_guards():
    pts = np.array([(0.0, 0.0, 0.0), (0.0, 3.0, 0.0), (1.0, 0.0, 0.0), (1.0, 3.0, 0.0)])
    packed = minkowski_slab_relation_packed(pts)
    assert list(minimal_antichain_packed(packed)) == [0, 1]
    with pytest.raises(ValueError, match="not an antichain"):
        suspended_volumes_packed(packed, [0, 2])
    with pytest.raises(ValueError, match="not initial"):
        suspended_volumes_packed(packed, [0])
    with pytest.raises(ValueError, match="pairs"):
        minimum_common_future_witnesses_packed(packed, pairs=[(0, 0)])
    with pytest.raises(ValueError, match="overflow"):
        minkowski_slab_relation_packed(np.array([(0.0, 0.0, 2.0 ** 501)]))
    with pytest.raises(ValueError):
        minkowski_slab_relation_packed(np.zeros((3, 3)), max_elements=2)
    with pytest.raises(ValueError, match="half-open"):
        side_boundary_censor_mask_packed(
            pts, packed, time_extent=1.0, x_extent=4.0, y_extent=4.0
        )
    with pytest.raises(TypeError):
        minimal_antichain_packed(np.zeros((2, 2), dtype=bool))
    with pytest.raises(ValueError):
        poisson_sprinkle_minkowski_slab_scalable(
            np.random.default_rng(0), density=1.0, time_extent=1.0, x_extent=1.0,
            y_extent=1.0, max_elements=SCALABLE_HARD_MAX_ELEMENTS + 1,
        )
    assert packed_memory_bytes(20000) == 20000 * 2500
    assert isinstance(packed, PackedRelation)


def test_explicit_guard_above_default_and_default_unchanged():
    """Default guard stays 20000; an explicit guard up to the hard ceiling works
    and leaves the random-number call sequence unchanged (same points)."""
    from emergence_lab.causal_set_slab import PoissonDrawExceedsLimit

    kw = dict(density=1.0, time_extent=2.0, x_extent=110.0, y_extent=110.0)  # mean 24200
    with pytest.raises(PoissonDrawExceedsLimit):
        poisson_sprinkle_minkowski_slab_scalable(np.random.default_rng(5), **kw)
    big = poisson_sprinkle_minkowski_slab_scalable(
        np.random.default_rng(5), max_elements=30000, **kw
    )
    assert SCALABLE_MAX_ELEMENTS < big.shape[0] <= 30000
    small_kw = dict(density=1.0, time_extent=1.0, x_extent=10.0, y_extent=10.0)
    a = poisson_sprinkle_minkowski_slab_scalable(np.random.default_rng(9), **small_kw)
    b = poisson_sprinkle_minkowski_slab_scalable(
        np.random.default_rng(9), max_elements=SCALABLE_HARD_MAX_ELEMENTS, **small_kw
    )
    assert np.array_equal(a, b)
    # No relation is built here: a packed relation above 20000 elements would
    # raise this process's peak RSS and trip later RSS-budget tests (ru_maxrss
    # is monotone per process).


def test_max_elements_for_memory():
    from emergence_lab.causal_set_scalable import (
        PEAK_RSS_FACTOR,
        max_elements_for_memory,
    )

    assert max_elements_for_memory(0) == 0
    n = max_elements_for_memory(8 * 2**30)  # 8 GiB sandbox host
    budget = 0.75 * 8 * 2**30 / PEAK_RSS_FACTOR
    assert packed_memory_bytes(n) <= budget < packed_memory_bytes(n + 1)
    assert 72191 < n < SCALABLE_HARD_MAX_ELEMENTS
    # hosted ubuntu-latest (16 GiB) is clipped at the hard ceiling
    assert max_elements_for_memory(16 * 2**30) == SCALABLE_HARD_MAX_ELEMENTS
    assert max_elements_for_memory(10**15) == SCALABLE_HARD_MAX_ELEMENTS
    with pytest.raises(ValueError):
        max_elements_for_memory(-1)
    with pytest.raises(ValueError):
        max_elements_for_memory(10, headroom=1.0)
    with pytest.raises(TypeError):
        max_elements_for_memory(True)
