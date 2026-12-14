"""Scalable packed-bitset causal-set path for the flat 2+1 Minkowski slab (Issue #37).

Engineering module for causal-set gate 1 (memo §5; audit §5 item 3). It provides
the same objects as the dense exact oracle in ``causal_set_slab`` and
``causal_set_spatial`` (capped at N <= 256), but stores the strict order as
packed bit rows (N * ceil(N/8) bytes) so that N of order 10^3-10^4 fits in memory:

* ``poisson_sprinkle_minkowski_slab_scalable`` - the same random-number call
  sequence as the dense sampler, with a larger explicit allocation guard;
* ``minkowski_slab_relation_packed`` - the exact strict Minkowski order of the
  binary64 inputs, using a floating-point filter with exact rational fallback;
* ``minimal_antichain_packed``, ``suspended_volumes_packed``,
  ``minimum_common_future_witnesses_packed`` and
  ``side_boundary_censor_mask_packed`` - same definitions as the oracle.

Exactness of the relation. For a pair with float differences dt, dx, dy, the
sign of dt is exact (binary64 subtraction is correctly rounded and monotone, and
x - y == 0 iff x == y). The interval q = dt^2 - dx^2 - dy^2 is evaluated in
binary64; with S = dt^2 + dx^2 + dy^2 its absolute rounding error is below
about 6 u S (u = 2^-53) when no overflow/underflow occurs. Every pair with
|q| <= 2^-49 S = 16 u S (about 2.7x margin over 6 u S) or with S < 2^-900 is
recomputed exactly from the rational values of the inputs, as the oracle does
for every pair. Inputs with
an absolute coordinate above 2^500 are rejected (overflow guard); the slab
sampler never produces them.

Validation status: these routines are claimed equal to the dense oracle only
where tests check them (fixed seeds at N <= 256, adversarial null/near-null
fixtures). This module makes no physics claim and draws no Issue-37 seeds.
"""
from __future__ import annotations

import math
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from fractions import Fraction

import numpy as np

from .causal_set_slab import (
    PoissonDrawExceedsLimit,
    _positive_finite,
    _real_binary64_coordinates,
    expected_poisson_count,
)

# Memory guard: the packed relation needs N * ceil(N / 8) bytes (50 MB at 20000).
# SCALABLE_MAX_ELEMENTS is the *default* allocation guard; every frozen caller
# written before 2026-12-12 relies on it and its behaviour is unchanged.
SCALABLE_MAX_ELEMENTS = 20000
# Hard ceiling for an *explicit* max_elements (WORKFLOW_POLICY.md section 3a:
# caps follow the executing host). The packed relation is 2.8 GB at 150000 (3.6 GB at 170000); the
# observed peak RSS of the full pipeline was about 3.2x the relation at N = 72191
# (non-gated probe, 2026-12-12). Callers above the default must size their own
# max_elements from the host's RAM with >= 25 % headroom (see
# docs/ISSUE37_CAUSAL_SET_TARGET_SCALE_20261212.md). Raised from 150000 to 170000 on
# 2026-12-13 (PR #143, E5 transport arm: expected N = 153600): 170000 is the largest round
# value not above max_elements_for_memory(16 GiB) = 171.6k, i.e. a hosted runner keeps >= 25 %
# headroom at the projected PEAK_RSS_FACTOR. Explicit callers <= 150000 are unaffected.
SCALABLE_HARD_MAX_ELEMENTS = 170000
_FILTER_REL = 2.0 ** -49
_FILTER_ABS = 2.0 ** -900
_COORD_LIMIT = 2.0 ** 500
_BLOCK = 256


@dataclass(frozen=True)
class PackedRelation:
    """Strict order as packed rows: bit c of row i is set iff i strictly precedes c.

    ``rows`` has dtype uint8, shape (n, ceil(n / 8)), little bit order.
    ``exact_fallback_pairs`` counts unordered pairs resolved with exact
    rational arithmetic because the floating-point filter was inconclusive.
    """

    n: int
    rows: np.ndarray
    exact_fallback_pairs: int = 0

    def unpack_rows(self, indices: np.ndarray | Sequence[int] | slice) -> np.ndarray:
        return np.unpackbits(
            self.rows[indices], axis=-1, count=self.n, bitorder="little"
        ).astype(np.bool_)

    def to_dense(self) -> np.ndarray:
        """Dense boolean matrix (for validation; O(N^2) bytes)."""
        return self.unpack_rows(slice(None))


def _validated_points(points: np.ndarray, max_elements: int) -> np.ndarray:
    if isinstance(points, np.ndarray) and points.ndim == 2 and points.shape[0] > max_elements:
        raise ValueError(f"scalable slab relation is limited to N <= {max_elements}")
    coordinates = _real_binary64_coordinates(points)
    if coordinates.ndim != 2 or coordinates.shape[1] != 3:
        raise ValueError("points must have shape (N, 3) in (t, x, y) order")
    if not np.all(np.isfinite(coordinates)):
        raise ValueError("points must contain only finite coordinates")
    if coordinates.shape[0] > max_elements:
        raise ValueError(f"scalable slab relation is limited to N <= {max_elements}")
    if coordinates.size and float(np.max(np.abs(coordinates))) > _COORD_LIMIT:
        raise ValueError("coordinates must satisfy |value| <= 2**500 (overflow guard)")
    return np.ascontiguousarray(coordinates, dtype=np.float64)


def poisson_sprinkle_minkowski_slab_scalable(
    rng: np.random.Generator,
    *,
    density: float,
    time_extent: float,
    x_extent: float,
    y_extent: float,
    max_elements: int = SCALABLE_MAX_ELEMENTS,
    hard_max: int = SCALABLE_HARD_MAX_ELEMENTS,
) -> np.ndarray:
    """Unconditioned Poisson sprinkling into the half-open slab.

    ``hard_max`` is the allocation ceiling for ``max_elements``. Callers of the dense
    relation keep the default SCALABLE_HARD_MAX_ELEMENTS; only the memory-lean path
    (``causal_set_lean``, which never builds the N x N relation) passes a higher one.

    Identical random-number call sequence and coordinate post-processing as
    ``causal_set_slab.poisson_sprinkle_minkowski_slab`` (one Poisson count
    draw, then one (N, 3) uniform draw); only the allocation guard differs.
    A count above the guard raises PoissonDrawExceedsLimit without
    truncation or redraw.
    """
    if not isinstance(rng, np.random.Generator):
        raise TypeError("rng must be a numpy.random.Generator")
    if (
        not isinstance(max_elements, (int, np.integer))
        or isinstance(max_elements, (bool, np.bool_))
        or max_elements < 0
        or max_elements > hard_max
    ):
        raise ValueError(
            "max_elements must be a nonnegative integer no greater than "
            f"{hard_max}"
        )
    t = _positive_finite("time_extent", time_extent)
    lx = _positive_finite("x_extent", x_extent)
    ly = _positive_finite("y_extent", y_extent)
    half_x = lx / 2.0
    half_y = ly / 2.0
    if (
        Fraction.from_float(half_x) != Fraction.from_float(lx) / 2
        or Fraction.from_float(half_y) != Fraction.from_float(ly) / 2
    ):
        raise ValueError(
            "x_extent and y_extent must have exactly representable positive half-extents"
        )
    if np.nextafter(t, 0.0) == 0.0:
        raise ValueError(
            "time_extent must have a representable positive coordinate below its upper bound"
        )
    rho = _positive_finite("density", density)
    mean = expected_poisson_count(density=rho, time_extent=t, x_extent=lx, y_extent=ly)
    count = int(rng.poisson(mean))
    if count > int(max_elements):
        raise PoissonDrawExceedsLimit(
            sampled_count=count, max_elements=int(max_elements), expected_count=mean
        )
    unit = rng.random((count, 3), dtype=np.float64)
    scale = np.array([t, lx, ly], dtype=np.float64)
    offset = np.array([0.0, -half_x, -half_y], dtype=np.float64)
    coordinates = unit * scale + offset
    coordinates[:, 0] = np.minimum(coordinates[:, 0], np.nextafter(t, 0.0))
    coordinates[:, 1] = np.minimum(coordinates[:, 1], np.nextafter(half_x, -np.inf))
    coordinates[:, 2] = np.minimum(coordinates[:, 2], np.nextafter(half_y, -np.inf))
    return coordinates


def _exact_timelike_future(p: np.ndarray, q: np.ndarray) -> bool:
    """Exact test that q is strictly in the chronological future of p."""
    tp, xp, yp = (Fraction.from_float(float(v)) for v in p)
    tq, xq, yq = (Fraction.from_float(float(v)) for v in q)
    dt = tq - tp
    if dt <= 0:
        return False
    dx = xq - xp
    dy = yq - yp
    return dt * dt > dx * dx + dy * dy


def minkowski_slab_relation_packed(
    points: np.ndarray, *, max_elements: int = SCALABLE_MAX_ELEMENTS
) -> PackedRelation:
    """Exact strict 2+1 Minkowski order of binary64 (t, x, y) points, packed."""
    coords = _validated_points(points, max_elements)
    n = coords.shape[0]
    width = (n + 7) // 8
    rows = np.zeros((n, width), dtype=np.uint8)
    t, x, y = coords[:, 0], coords[:, 1], coords[:, 2]
    fallback = 0
    for i0 in range(0, n, _BLOCK):
        i1 = min(n, i0 + _BLOCK)
        dt = t[None, :] - t[i0:i1, None]
        dx = x[None, :] - x[i0:i1, None]
        dy = y[None, :] - y[i0:i1, None]
        dt2 = dt * dt
        r2 = dx * dx + dy * dy
        q = dt2 - r2
        s = dt2 + r2
        forward = dt > 0
        block = forward & (q > 0)
        uncertain = forward & ((np.abs(q) <= _FILTER_REL * s) | (s < _FILTER_ABS))
        if np.any(uncertain):
            for bi, j in zip(*np.nonzero(uncertain)):
                i = i0 + int(bi)
                block[bi, j] = _exact_timelike_future(coords[i], coords[int(j)])
                fallback += 1
        rows[i0:i1] = np.packbits(block, axis=1, bitorder="little")
    return PackedRelation(n=n, rows=rows, exact_fallback_pairs=fallback)


def _check_relation(rel: PackedRelation) -> PackedRelation:
    if not isinstance(rel, PackedRelation):
        raise TypeError("rel must be a PackedRelation")
    if rel.n < 1:
        raise ValueError("causal set must contain at least one element")
    return rel


def minimal_antichain_packed(rel: PackedRelation) -> np.ndarray:
    """All minimal elements (sorted indices): the oracle's initial antichain."""
    rel = _check_relation(rel)
    has_pred_packed = np.bitwise_or.reduce(rel.rows, axis=0)
    has_pred = np.unpackbits(has_pred_packed, count=rel.n, bitorder="little").astype(np.bool_)
    indices = np.flatnonzero(~has_pred).astype(np.int64)
    if indices.size == 0:
        raise ValueError("causal set has no minimal elements")
    return indices


def _antichain(rel: PackedRelation, antichain: Iterable[int] | None) -> np.ndarray:
    if antichain is None:
        return minimal_antichain_packed(rel)
    raw = np.asarray(list(antichain))
    if (raw.ndim != 1 or raw.size == 0 or not np.issubdtype(raw.dtype, np.integer)
            or np.issubdtype(raw.dtype, np.bool_)):
        raise ValueError("antichain must contain integer indices")
    a = np.sort(raw.astype(np.int64))
    if np.any(a < 0) or np.any(a >= rel.n) or np.unique(a).size != a.size:
        raise ValueError("antichain indices must be unique and in range")
    sub = rel.unpack_rows(a)
    if np.any(sub[:, a]):
        raise ValueError("selected elements are not an antichain")
    covered = np.zeros(rel.n, dtype=np.bool_)
    covered[a] = True
    covered |= np.any(sub, axis=0)
    if not np.all(covered):
        raise ValueError(
            "selected antichain is not initial: every outside element must be strictly to its future"
        )
    return a


def suspended_volumes_packed(
    rel: PackedRelation, antichain: Iterable[int] | None = None
) -> np.ndarray:
    """N(c) = |Fut(A) ∩ Past(c)| (exclusive future/past), as in the oracle."""
    rel = _check_relation(rel)
    a = _antichain(rel, antichain)
    fut_packed = np.bitwise_or.reduce(rel.rows[a], axis=0)
    future_of_a = np.flatnonzero(
        np.unpackbits(fut_packed, count=rel.n, bitorder="little")
    )
    volumes = np.zeros(rel.n, dtype=np.int64)
    for k0 in range(0, future_of_a.size, _BLOCK):
        volumes += rel.unpack_rows(future_of_a[k0:k0 + _BLOCK]).sum(axis=0, dtype=np.int64)
    return volumes


def minimum_common_future_witnesses_packed(
    rel: PackedRelation,
    antichain: Iterable[int] | None = None,
    *,
    pairs: Iterable[tuple[int, int]] | None = None,
    volumes: np.ndarray | None = None,
) -> dict[tuple[int, int], tuple[int, ...]]:
    """All common-future elements attaining each pair's minimum suspended volume.

    Same keys/values as the oracle's ``minimum_common_future_witnesses``: keys
    are (a_i, a_j) with a_i < a_j original indices; an empty tuple means no
    common future. With ``pairs`` given, only those antichain pairs (in either
    order, normalized to ascending) are computed - for central-restricted
    measurements; otherwise all pairs.
    """
    rel = _check_relation(rel)
    a = _antichain(rel, antichain)
    if volumes is None:
        volumes = suspended_volumes_packed(rel, a)
    volumes = np.asarray(volumes, dtype=np.int64)
    if volumes.shape != (rel.n,):
        raise ValueError("volumes must have shape (n,)")
    big = np.iinfo(np.int64).max

    if pairs is None:
        partners = {int(a[i]): a[i + 1:] for i in range(a.size)}
    else:
        aset = set(int(v) for v in a)
        tmp: dict[int, list[int]] = {}
        for p, q in pairs:
            p, q = int(p), int(q)
            if p == q or p not in aset or q not in aset:
                raise ValueError("pairs must be distinct antichain elements")
            lo, hi = min(p, q), max(p, q)
            tmp.setdefault(lo, []).append(hi)
        partners = {k: np.unique(np.asarray(v, dtype=np.int64)) for k, v in sorted(tmp.items())}

    result: dict[tuple[int, int], tuple[int, ...]] = {}
    for p, all_others in partners.items():
        # Chunk partners so temporaries stay O(_BLOCK * n) (bounded memory).
        for k0 in range(0, all_others.size, _BLOCK):
            others = all_others[k0:k0 + _BLOCK]
            common = np.unpackbits(
                rel.rows[others] & rel.rows[p], axis=1, count=rel.n, bitorder="little"
            ).astype(np.bool_)
            vmin = np.where(common, volumes[None, :], big).min(axis=1)
            rr, cc = np.nonzero(common & (volumes[None, :] == vmin[:, None]))
            splits = np.split(cc, np.searchsorted(rr, np.arange(1, others.size)))
            for k, q in enumerate(others):
                result[(p, int(q))] = tuple(int(c) for c in splits[k])
    return result


def side_safe_elements(
    points: np.ndarray, *, time_extent: float, x_extent: float, y_extent: float,
    max_elements: int = SCALABLE_MAX_ELEMENTS,
) -> np.ndarray:
    """Exact per-element flag: whole past cone down to t=0 lies inside the rectangle.

    min(x + Lx/2, Lx/2 - x, y + Ly/2, Ly/2 - y) >= t, evaluated on the exact
    rational values of the inputs; points must lie in the half-open slab.
    """
    coords = _validated_points(points, max_elements)
    t_bound = Fraction.from_float(_positive_finite("time_extent", time_extent))
    x_bound = Fraction.from_float(_positive_finite("x_extent", x_extent)) / 2
    y_bound = Fraction.from_float(_positive_finite("y_extent", y_extent)) / 2
    safe = np.zeros(coords.shape[0], dtype=np.bool_)
    for k, row in enumerate(coords):
        t, x, y = (Fraction.from_float(float(v)) for v in row)
        if not (0 <= t < t_bound and -x_bound <= x < x_bound and -y_bound <= y < y_bound):
            raise ValueError("points must lie within the declared half-open slab")
        safe[k] = min(x + x_bound, x_bound - x, y + y_bound, y_bound - y) >= t
    return safe


def side_boundary_censor_mask_packed(
    points: np.ndarray,
    rel: PackedRelation,
    antichain: Iterable[int] | None = None,
    *,
    time_extent: float,
    x_extent: float,
    y_extent: float,
    witnesses: dict[tuple[int, int], tuple[int, ...]] | None = None,
) -> np.ndarray:
    """Pair-level side-boundary validity, same definition as the oracle.

    Indexed by the sorted antichain; diagonal true; a distinct pair is true iff
    at least one global minimum-volume witness is side-safe. ``rel`` must be
    the packed relation of ``points`` (checked only by size here; build it
    with ``minkowski_slab_relation_packed``). Pairs absent from a supplied
    ``witnesses`` dict are left false.
    """
    rel = _check_relation(rel)
    safe = side_safe_elements(
        points, time_extent=time_extent, x_extent=x_extent, y_extent=y_extent,
        max_elements=max(rel.n, 1),
    )
    if safe.size != rel.n:
        raise ValueError("rel must match the number of embedded points")
    a = _antichain(rel, antichain)
    if witnesses is None:
        witnesses = minimum_common_future_witnesses_packed(rel, a)
    pos = {int(v): k for k, v in enumerate(a)}
    mask = np.eye(a.size, dtype=np.bool_)
    for (p, q), w in witnesses.items():
        if w and bool(np.any(safe[list(w)])):
            i, j = pos[p], pos[q]
            mask[i, j] = mask[j, i] = True
    return mask


def packed_memory_bytes(n: int) -> int:
    """Bytes of the packed relation for n elements (planning aid)."""
    return int(n) * math.ceil(int(n) / 8)


# Planning factor: observed peak RSS / packed-relation bytes at N = 72191
# (2.06 GB / 0.652 GB, non-gated probe 2026-12-12), rounded up.
PEAK_RSS_FACTOR = 3.5


def max_elements_for_memory(available_bytes: int, *, headroom: float = 0.25) -> int:
    """Largest N whose projected peak RSS fits ``(1 - headroom) * available_bytes``.

    Projection: PEAK_RSS_FACTOR * packed_memory_bytes(N). A planning aid for
    choosing an explicit ``max_elements``; the result is clipped to
    SCALABLE_HARD_MAX_ELEMENTS. It is not a guarantee: record the host's RAM
    and the measured peak RSS in the run manifest.
    """
    if isinstance(available_bytes, bool) or not isinstance(available_bytes, (int, np.integer)):
        raise TypeError("available_bytes must be an integer")
    if available_bytes < 0:
        raise ValueError("available_bytes must be nonnegative")
    if not (0.0 <= float(headroom) < 1.0):
        raise ValueError("headroom must lie in [0, 1)")
    budget = (1.0 - float(headroom)) * int(available_bytes) / PEAK_RSS_FACTOR
    lo, hi = 0, SCALABLE_HARD_MAX_ELEMENTS
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if packed_memory_bytes(mid) <= budget:
            lo = mid
        else:
            hi = mid - 1
    return lo
