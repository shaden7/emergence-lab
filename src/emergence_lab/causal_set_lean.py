"""Memory-lean exact witness inputs for the 2+1 Minkowski slab (Issue #37, E6 option A).

Engineering module. It computes the same objects that the E4/E5 measurement
pipeline derives from the full packed relation (``causal_set_scalable``), without
storing the N x N relation:

* ``lean_relation_inputs`` - the minimal antichain A, the packed relation rows of A
  only (n_A * ceil(N/8) bytes), and the suspended volumes
  N(c) = |Fut(A) ∩ Past(c)| for every element;
* ``fused_pair_minima_lean`` - per antichain pair and column group, the minimum
  suspended volume over the common future (same output as the frozen
  ``fused_pair_minima`` of scripts/causal_set_e4_path_selection.py), optionally
  restricted to pairs whose spatial separation can admit a common future.

Why the results are identical to the dense path (each point is also tested):

1. Relation entries. Every entry is computed elementwise with the same binary64
   formula, floating-point filter and exact rational fallback as
   ``minkowski_slab_relation_packed``; block shapes and column subsets do not
   change an element's value. Columns with t_j <= min t_i of a row block are
   skipped in the in-degree pass because dt > 0 is required for any relation.
2. Minimal antichain: elements of in-degree zero (dense: no bit set in any row).
3. Volumes. The dense path sums the relation rows of Fut(A). In a finite strict
   order every non-minimal element lies above some minimal element, so
   Fut(A) is the complement of A; this is asserted at run time from the rows of
   A. Hence N(c) = indeg(c) - #{a in A : a < c}.
4. Pair minima. The common future of p and q is a subset of Fut(p), so the
   minimum over all N columns equals the minimum over the columns of Fut(p).
5. Optional pair restriction (``max_separation``). If c lies in the common future
   of p and q, with 0 <= t_p, t_q and t_c < T, then
   s(p, q) <= |x_c - x_p| + |x_c - x_q| < (t_c - t_p) + (t_c - t_q) < 2T. Pairs with
   s >= 2T therefore have an empty common future and minima BIG in the dense path.
   The caller passes 2T; the comparison keeps a relative margin of 1e-9.

No physics claim is made here and no Issue-37 seed namespace is drawn.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .causal_set_scalable import (
    _FILTER_ABS,
    _FILTER_REL,
    _exact_timelike_future,
    _validated_points,
    poisson_sprinkle_minkowski_slab_scalable,
)

BIG = np.iinfo(np.int32).max
LEAN_HARD_MAX_ELEMENTS = 800000
_ROW_BLOCK = 64
_PAIR_BLOCK = 256
_SEP_MARGIN = 1e-9
CELL_SLACK = 1.01
_MAX_CELLS_PER_AXIS = 64


def poisson_sprinkle_lean(rng: np.random.Generator, *, density: float, time_extent: float,
                          x_extent: float, y_extent: float, max_elements: int) -> np.ndarray:
    """The scalable slab sampler (same random-number sequence) with the lean ceiling."""
    return poisson_sprinkle_minkowski_slab_scalable(
        rng, density=density, time_extent=time_extent, x_extent=x_extent, y_extent=y_extent,
        max_elements=max_elements, hard_max=LEAN_HARD_MAX_ELEMENTS)


def _forward_block(coords: np.ndarray, rows: np.ndarray, cols: np.ndarray) -> tuple[np.ndarray, int]:
    """Boolean block [i, j] = rows[i] strictly precedes cols[j]; same arithmetic as the dense path."""
    t, x, y = coords[:, 0], coords[:, 1], coords[:, 2]
    dt = t[cols][None, :] - t[rows][:, None]
    dx = x[cols][None, :] - x[rows][:, None]
    dy = y[cols][None, :] - y[rows][:, None]
    dt2 = dt * dt
    r2 = dx * dx + dy * dy
    q = dt2 - r2
    s = dt2 + r2
    forward = dt > 0
    block = forward & (q > 0)
    uncertain = forward & ((np.abs(q) <= _FILTER_REL * s) | (s < _FILTER_ABS))
    fallback = 0
    if np.any(uncertain):
        for bi, bj in zip(*np.nonzero(uncertain)):
            block[bi, bj] = _exact_timelike_future(coords[int(rows[bi])], coords[int(cols[bj])])
            fallback += 1
    return block, fallback


@dataclass(frozen=True)
class LeanInputs:
    """Witness inputs without the full relation.

    ``a``: sorted indices of the minimal antichain. ``rows_a``: uint8 array of shape
    (n_A, ceil(n/8)), the packed relation rows of ``a`` (little bit order), equal
    to ``rel.rows[a]`` of the dense path. ``volumes``: int64 N(c) for all c.
    ``indegree``: int64 number of strict predecessors of each element.
    """

    n: int
    a: np.ndarray
    rows_a: np.ndarray
    volumes: np.ndarray
    indegree: np.ndarray
    exact_fallback_pairs: int


def relation_indegree_unculled(coords: np.ndarray, *, row_block: int = _ROW_BLOCK) -> tuple[np.ndarray, int]:
    """Reference implementation: number of strict predecessors, streamed in time order, all columns."""
    n = coords.shape[0]
    order = np.argsort(coords[:, 0], kind="stable")
    ts = coords[order, 0]
    indeg = np.zeros(n, dtype=np.int64)
    fallback = 0
    for k0 in range(0, n, row_block):
        rows = order[k0:k0 + row_block]
        c0 = int(np.searchsorted(ts, ts[k0], side="right"))
        if c0 >= n:
            continue
        cols = order[c0:]
        blk, fb = _forward_block(coords, rows, cols)
        fallback += fb
        indeg[cols] += blk.sum(axis=0, dtype=np.int64)
    return indeg, fallback


def relation_indegree(coords: np.ndarray, *, row_block: int = _ROW_BLOCK) -> tuple[np.ndarray, int]:
    """Number of strict predecessors of every element, with exact spatial culling.

    Same result and fallback count as ``relation_indegree_unculled`` (tested). Elements are
    binned into square cells of side w >= CELL_SLACK * (t_max - t_min) + 1e-9 (at most
    64 cells per axis). A related pair
    has |dx|, |dy| <= r < dt <= t_max - t_min < w, so in exact arithmetic its cell indices
    differ by at most one per axis; the slack (1 %) absorbs the rounding of the cell index,
    whose relative error is about 1e-15. Each row is processed in its own cell against the
    3 x 3 neighbourhood, time-sorted, so every candidate pair is evaluated exactly once. A
    culled pair has |dx| or |dy| > w - (rounding) > dt, so q = dt^2 - r^2 < -0.02 dt^2 and it
    is never in the uncertain (fallback) set either.
    """
    n = coords.shape[0]
    t = coords[:, 0]
    span = float(t.max() - t.min()) if n else 0.0
    x, y = coords[:, 1], coords[:, 2]
    extent = float(max(x.max() - x.min(), y.max() - y.min())) if n else 0.0
    w = max(CELL_SLACK * span + 1e-9, extent / _MAX_CELLS_PER_AXIS)   # larger w is always exact
    cx = np.floor((x - x.min()) / w).astype(np.int64)
    cy = np.floor((y - y.min()) / w).astype(np.int64)
    ny = int(cy.max()) + 1 if n else 1
    cell = cx * ny + cy
    order = np.lexsort((t, cell))          # by cell, then by time (stable)
    cell_sorted = cell[order]
    nx = int(cx.max()) + 1 if n else 1
    starts = np.searchsorted(cell_sorted, np.arange(nx * ny + 1))
    indeg = np.zeros(n, dtype=np.int64)
    fallback = 0
    for a in range(nx):
        for b in range(ny):
            c = a * ny + b
            rows_all = order[starts[c]:starts[c + 1]]
            if rows_all.size == 0:
                continue
            nb = [order[starts[(a + da) * ny + (b + db)]:starts[(a + da) * ny + (b + db) + 1]]
                  for da in (-1, 0, 1) for db in (-1, 0, 1)
                  if 0 <= a + da < nx and 0 <= b + db < ny]
            cols_all = np.concatenate(nb)
            cols_all = cols_all[np.argsort(t[cols_all], kind="stable")]
            tc = t[cols_all]
            for k0 in range(0, rows_all.size, row_block):
                rows = rows_all[k0:k0 + row_block]
                c0 = int(np.searchsorted(tc, t[rows].min(), side="right"))
                if c0 >= cols_all.size:
                    continue
                cols = cols_all[c0:]
                blk, fb = _forward_block(coords, rows, cols)
                fallback += fb
                indeg[cols] += blk.sum(axis=0, dtype=np.int64)
    return indeg, fallback


def packed_rows(coords: np.ndarray, idx: np.ndarray, *, row_block: int = _ROW_BLOCK) -> tuple[np.ndarray, int]:
    """Packed relation rows (little bit order) of the elements ``idx``, full column width."""
    n = coords.shape[0]
    cols = np.arange(n)
    out = np.zeros((idx.size, (n + 7) // 8), dtype=np.uint8)
    fallback = 0
    for k0 in range(0, idx.size, row_block):
        blk, fb = _forward_block(coords, idx[k0:k0 + row_block], cols)
        fallback += fb
        out[k0:k0 + blk.shape[0]] = np.packbits(blk, axis=1, bitorder="little")
    return out, fallback


def lean_relation_inputs(points: np.ndarray, *, max_elements: int) -> LeanInputs:
    """Minimal antichain, its packed rows and the suspended volumes (see module docstring)."""
    if int(max_elements) > LEAN_HARD_MAX_ELEMENTS:
        raise ValueError(f"max_elements above LEAN_HARD_MAX_ELEMENTS = {LEAN_HARD_MAX_ELEMENTS}")
    coords = _validated_points(points, int(max_elements))
    n = coords.shape[0]
    if n < 1:
        raise ValueError("causal set must contain at least one element")
    indeg, fb1 = relation_indegree(coords)
    a = np.flatnonzero(indeg == 0).astype(np.int64)
    if a.size == 0:
        raise ValueError("causal set has no minimal elements")
    rows_a, _ = packed_rows(coords, a)
    fut = np.unpackbits(np.bitwise_or.reduce(rows_a, axis=0), count=n, bitorder="little").astype(np.bool_)
    in_a = np.zeros(n, dtype=np.bool_)
    in_a[a] = True
    if not np.array_equal(fut, ~in_a):
        raise AssertionError("Fut(A) is not the complement of A; volume identity fails")
    below_a = np.zeros(n, dtype=np.int64)
    for k0 in range(0, a.size, _PAIR_BLOCK):
        below_a += np.unpackbits(rows_a[k0:k0 + _PAIR_BLOCK], axis=1, count=n,
                                 bitorder="little").sum(axis=0, dtype=np.int64)
    volumes = indeg - below_a
    volumes[a] = 0
    return LeanInputs(n=n, a=a, rows_a=rows_a, volumes=volumes, indegree=indeg,
                      exact_fallback_pairs=fb1)


def _gather_bits(rows: np.ndarray, cols: np.ndarray) -> np.ndarray:
    """rows[:, cols] as booleans from packed little-order rows."""
    return ((rows[:, cols >> 3] >> (cols & 7).astype(np.uint8)) & 1).astype(np.bool_)


def fused_pair_minima_lean(inputs: LeanInputs, vols: list[np.ndarray], bounds: np.ndarray, *,
                           xy: np.ndarray | None = None, max_separation: float | None = None):
    """Per antichain pair (positions i < j) and group: minimum volume over the common future.

    Without ``max_separation`` the output (ii, jj, mins) equals the frozen
    ``fused_pair_minima(rel, a, vols, bounds)`` exactly, in the same pair order.
    With ``max_separation`` (pass 2T) and ``xy`` (spatial coordinates of the
    antichain, positions aligned with ``inputs.a``), only pairs with
    s < max_separation * (1 + 1e-9) are returned; the others have minima BIG in
    the dense path (module docstring, point 5). Returns (ii, jj, mins, n_skipped).
    """
    rows_a, n = inputs.rows_a, inputs.n
    na = inputs.a.size
    v32 = [np.asarray(v, dtype=np.int32) for v in vols]
    if (max_separation is None) != (xy is None):
        raise ValueError("pass xy and max_separation together")
    if xy is not None:
        xy = np.asarray(xy, dtype=np.float64)
        if xy.shape != (na, 2):
            raise ValueError("xy must have shape (n_A, 2)")
        lim = float(max_separation) * (1.0 + _SEP_MARGIN)
    ii_parts, jj_parts, m_parts = [], [], []
    n_skipped = 0
    for i in range(na - 1):
        fut = np.flatnonzero(np.unpackbits(rows_a[i], count=n, bitorder="little"))
        gb = np.searchsorted(fut, bounds)
        vf = [v[fut][None, :] for v in v32]
        js_all = np.arange(i + 1, na)
        if xy is not None:
            d = xy[js_all] - xy[i]
            keep = np.hypot(d[:, 0], d[:, 1]) < lim
            n_skipped += int(js_all.size - np.count_nonzero(keep))
            js_all = js_all[keep]
        for k0 in range(0, js_all.size, _PAIR_BLOCK):
            js = js_all[k0:k0 + _PAIR_BLOCK]
            m = js.size
            mins = np.full((m, len(vols), 4), BIG, dtype=np.int32)
            if fut.size:
                common = _gather_bits(rows_a[js], fut)
                for c, v in enumerate(vf):
                    w = np.where(common, v, BIG)
                    for g in range(4):
                        lo, hi = gb[g], gb[g + 1]
                        if hi > lo:
                            mins[:, c, g] = w[:, lo:hi].min(axis=1)
            ii_parts.append(np.full(m, i, dtype=np.int32))
            jj_parts.append(js.astype(np.int32))
            m_parts.append(mins)
    if ii_parts:
        ii = np.concatenate(ii_parts)
        jj = np.concatenate(jj_parts)
        mins = np.concatenate(m_parts)
    else:
        ii = np.empty(0, dtype=np.int32)
        jj = np.empty(0, dtype=np.int32)
        mins = np.full((0, len(vols), 4), BIG, dtype=np.int32)
    return ii, jj, mins, n_skipped
