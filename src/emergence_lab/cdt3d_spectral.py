"""Spectral-dimension observable for 3D CDT geometries (Question A, 3D option).

Feasibility tooling, not a result. It reads the plain-text geometry format
written by the public JorenB/3d-cdt code (``Universe::exportGeometry`` at
commit 5720c0b) with an independent parser, builds the dual graph of
tetrahedra, and computes the exact return probability of the lazy walk used
by Benedetti & Henson (arXiv:0911.0401, eq. 4.1): stay with probability
1 - chi, otherwise move to one of the face neighbours uniformly.

Conventions that are *our* choices (not taken from the paper) are marked as
such in the docstrings. No function here executes downloaded code.

File format (all whitespace-separated integers)::

    ordered_flag
    n0
    time(v) for v in 0..n0-1
    n0                      # trailer, must repeat n0
    n3
    4 vertex ids, 4 neighbour tetra ids   (for each tetrahedron)
    n3                      # trailer, must repeat n3
"""
from __future__ import annotations

import math
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import connected_components

BH_CHI = 0.8  # 0911.0401 §4: stay weight 0.2
BH_STEM_MIN_SLICE = 20  # 0911.0401 §4: "small" slices have "< 20 simplices" (unit not further specified)
MAX_TRANSITION_OPS = 2_000_000_000


@dataclass(frozen=True)
class CDT3DGeometry:
    vertex_time: np.ndarray  # (n0,) int64
    tetra_vertices: np.ndarray  # (n3, 4) int64
    tetra_neighbours: np.ndarray  # (n3, 4) int64

    @property
    def n0(self) -> int:
        return int(self.vertex_time.shape[0])

    @property
    def n3(self) -> int:
        return int(self.tetra_vertices.shape[0])

    @property
    def n_slices(self) -> int:
        return int(self.vertex_time.max()) + 1


def parse_cdt3d_geometry(text: str) -> CDT3DGeometry:
    """Parse and validate a 3d-cdt geometry file's contents."""
    try:
        tokens = [int(tok) for tok in text.split()]
    except ValueError as exc:
        raise ValueError("geometry file must contain integers only") from exc
    pos = 0

    def take(count: int) -> list[int]:
        nonlocal pos
        if count < 0 or pos + count > len(tokens):
            raise ValueError("geometry file truncated")
        out = tokens[pos : pos + count]
        pos += count
        return out

    (ordered,) = take(1)
    if ordered not in (0, 1):
        raise ValueError("first token must be the ordered flag 0 or 1")
    (n0,) = take(1)
    if n0 < 1:
        raise ValueError("n0 must be positive")
    times = np.asarray(take(n0), dtype=np.int64)
    (trailer0,) = take(1)
    if trailer0 != n0:
        raise ValueError("vertex trailer does not repeat n0")
    (n3,) = take(1)
    if n3 < 2:
        raise ValueError("n3 must be at least 2")
    body = np.asarray(take(8 * n3), dtype=np.int64).reshape(n3, 8)
    (trailer3,) = take(1)
    if trailer3 != n3:
        raise ValueError("tetrahedron trailer does not repeat n3")
    if pos != len(tokens):
        raise ValueError("trailing tokens after geometry")
    geom = CDT3DGeometry(times, body[:, :4].copy(), body[:, 4:].copy())
    validate_geometry(geom)
    return geom


def read_cdt3d_geometry(path: str | Path) -> CDT3DGeometry:
    return parse_cdt3d_geometry(Path(path).read_text())


def validate_geometry(geom: CDT3DGeometry) -> None:
    """Check combinatorial consistency of a geometry.

    Checks: ids in range; times in 0..T-1 with every time used and T >= 3;
    four distinct vertices per tetrahedron spanning two consecutive times
    (periodic); neighbour relation symmetric and loop-free; every neighbour
    pair shares exactly three vertices (a face) and the four neighbours of a
    tetrahedron sit on its four distinct faces; dual graph connected.
    """
    times, tv, tn = geom.vertex_time, geom.tetra_vertices, geom.tetra_neighbours
    n0, n3 = geom.n0, geom.n3
    if times.min() < 0:
        raise ValueError("negative vertex time")
    n_t = int(times.max()) + 1
    if n_t < 3:
        raise ValueError("need at least 3 time slices")
    if len(np.unique(times)) != n_t:
        raise ValueError("some time slice has no vertex")
    if tv.min() < 0 or tv.max() >= n0:
        raise ValueError("tetrahedron vertex id out of range")
    if tn.min() < 0 or tn.max() >= n3:
        raise ValueError("neighbour id out of range")
    if np.any(np.sort(tv, axis=1)[:, 1:] == np.sort(tv, axis=1)[:, :-1]):
        raise ValueError("tetrahedron with repeated vertex")
    tetra_slab(geom)  # raises on non-consecutive times
    own = np.arange(n3)[:, None]
    if np.any(tn == own):
        raise ValueError("tetrahedron is its own neighbour")
    for t in range(n3):
        vt = set(tv[t].tolist())
        opposite = set()
        for u in tn[t]:
            if np.count_nonzero(tn[u] == t) != np.count_nonzero(tn[t] == u):
                raise ValueError(f"asymmetric neighbour relation at tetrahedron {t}")
            shared = vt.intersection(tv[u].tolist())
            if len(shared) != 3:
                raise ValueError(f"neighbours {t},{u} do not share a face")
            opposite.add(next(iter(vt - shared)))
        if len(opposite) != 4:
            raise ValueError(f"tetrahedron {t}: two neighbours glued to the same face")
    adj = dual_adjacency(geom)
    if connected_components(adj, directed=False, return_labels=False) != 1:
        raise ValueError("dual graph not connected")


def tetra_slab(geom: CDT3DGeometry) -> tuple[np.ndarray, np.ndarray]:
    """Return (slab, n_lower) per tetrahedron.

    slab is the lower time a of the slab [a, a+1 mod T]; n_lower is the number
    of vertices at time a (3 for a (3,1) tetrahedron, 2 for (2,2), 1 for (1,3)).
    """
    n_t = geom.n_slices
    vt = geom.vertex_time[geom.tetra_vertices]  # (n3, 4)
    slab = np.empty(geom.n3, dtype=np.int64)
    n_lower = np.empty(geom.n3, dtype=np.int64)
    for i, row in enumerate(vt):
        uniq = sorted(set(row.tolist()))
        if len(uniq) != 2:
            raise ValueError(f"tetrahedron {i} does not span exactly two times")
        a, b = uniq
        if b == a + 1:
            lower = a
        elif a == 0 and b == n_t - 1:
            lower = n_t - 1
        else:
            raise ValueError(f"tetrahedron {i} spans non-consecutive times")
        slab[i] = lower
        n_lower[i] = int(np.count_nonzero(row == lower))
    return slab, n_lower


def slice_sizes(geom: CDT3DGeometry) -> np.ndarray:
    """Triangles per spatial slice = number of (3,1) tetrahedra based there."""
    slab, n_lower = tetra_slab(geom)
    return np.bincount(slab[n_lower == 3], minlength=geom.n_slices)


def eligible_starts(geom: CDT3DGeometry, min_slice: int = BH_STEM_MIN_SLICE) -> np.ndarray:
    """Tetrahedra outside the stem.

    *Our operationalisation* of 0911.0401 §4: a tetrahedron in slab [a, a+1]
    is eligible when both bounding slices a and a+1 have at least
    ``min_slice`` triangles.

    Known differences from the paper (later-pass review, 2026-12-19, checked
    against the arXiv PDF, §4): (i) the paper's stem also contains "slices in
    ranges that lie between two small slices, but do not include the maximal
    slice"; this rule ignores such ranges; (ii) the paper counts "simplices"
    per slice, we count triangles of the spatial slice; (iii) the paper says
    "The diffusion process was carried out with the stem excluded", whereas
    :func:`lazy_return_probabilities` walks on the full dual graph and only
    the starts are restricted. How the paper treats the stem boundary in the
    walk is not stated. All three must be settled before a design run.

    Settled as options (2026-12-19, afternoon): (i) and (ii) by
    :func:`bh_bulk_tetrahedra`; (iii) by ``boundary`` in
    :func:`restricted_return_probabilities`. This function is kept as the
    ``"legacy"`` rule for comparison.
    """
    sizes = slice_sizes(geom)
    slab, _ = tetra_slab(geom)
    upper = (slab + 1) % geom.n_slices
    ok = (sizes[slab] >= min_slice) & (sizes[upper] >= min_slice)
    return np.flatnonzero(ok)


def slab_volumes(geom: CDT3DGeometry) -> np.ndarray:
    """Tetrahedra per slab [t, t+1] (all of (3,1), (2,2) and (1,3) types)."""
    slab, _ = tetra_slab(geom)
    return np.bincount(slab, minlength=geom.n_slices)


def bh_bulk_slabs(volumes: Sequence[int], min_slab: int = BH_STEM_MIN_SLICE) -> np.ndarray:
    """Boolean mask of the non-stem ("universe") slabs, 0911.0401 §4 reading.

    Paper (§4, arXiv PDF, quoted by a fetch agent 2026-12-19): "The stem here
    is defined as including all simplices in "small" slices (< 20 simplices),
    and slices in ranges that lie between two small slices, but do not include
    the maximal slice".

    *Our reading:* a "slice" is the slab of tetrahedra between two consecutive
    times (the stem is a set of simplices, so a slice must contain
    tetrahedra), and "simplices" are tetrahedra. Small slabs have
    ``volume < min_slab``. The small slabs cut the periodic time circle into
    arcs of non-small slabs; the bulk is the arc that contains the maximal
    slab, everything else is stem. If no slab is small, every slab is bulk.
    *Our tie-break* (not in the paper): if the maximal volume occurs in
    several arcs, take the arc with the largest total volume, then the one
    whose first slab has the lowest index.
    """
    v = np.asarray(volumes, dtype=np.int64)
    n_t = v.shape[0]
    if n_t < 1:
        raise ValueError("need at least one slab")
    small = v < min_slab
    if not small.any():
        return np.ones(n_t, dtype=bool)
    if small.all():
        raise ValueError("every slab is small: no bulk")
    # walk the circle starting just after a small slab, collecting arcs
    first = int(np.flatnonzero(small)[0])
    arcs: list[list[int]] = []
    current: list[int] = []
    for k in range(1, n_t + 1):
        idx = (first + k) % n_t
        if small[idx]:
            if current:
                arcs.append(current)
                current = []
        else:
            current.append(idx)
    vmax = int(v[~small].max())
    candidates = [arc for arc in arcs if int(v[arc].max()) == vmax]
    best = max(candidates, key=lambda arc: (int(v[arc].sum()), -min(arc)))
    mask = np.zeros(n_t, dtype=bool)
    mask[best] = True
    return mask


def bh_bulk_tetrahedra(geom: CDT3DGeometry, min_slab: int = BH_STEM_MIN_SLICE) -> np.ndarray:
    """Boolean mask over tetrahedra: True outside the stem (see :func:`bh_bulk_slabs`)."""
    slab, _ = tetra_slab(geom)
    return bh_bulk_slabs(slab_volumes(geom), min_slab)[slab]


WALK_BOUNDARIES = ("full", "stay", "renormalise", "absorb")


def dual_adjacency(geom: CDT3DGeometry) -> sparse.csr_matrix:
    """Dual graph (tetrahedra, shared faces) as a CSR matrix with multiplicities."""
    n3 = geom.n3
    rows = np.repeat(np.arange(n3), 4)
    cols = geom.tetra_neighbours.reshape(-1)
    a = sparse.csr_matrix((np.ones(rows.shape[0]), (rows, cols)), shape=(n3, n3))
    a.sum_duplicates()
    return a


def lazy_return_probabilities(
    adjacency: sparse.spmatrix,
    start: int,
    sigma_max: int,
    *,
    chi: float = BH_CHI,
    max_transition_ops: int = MAX_TRANSITION_OPS,
) -> np.ndarray:
    """Exact P(sigma) for sigma = 0..sigma_max of the lazy walk from ``start``.

    Step: stay with probability 1 - chi, else move along a uniformly chosen
    incident edge (multiplicities count). Computed by propagating the full
    distribution with sparse products; returns an array of length sigma_max+1.
    """
    a = sparse.csr_matrix(adjacency, dtype=np.float64)
    n = a.shape[0]
    if a.shape != (n, n) or n < 2:
        raise ValueError("adjacency must be square with n >= 2")
    if not 0 <= start < n:
        raise ValueError("invalid start")
    if not 0.0 < chi <= 1.0:
        raise ValueError("chi must be in (0, 1]")
    if sigma_max < 0:
        raise ValueError("sigma_max must be non-negative")
    if a.diagonal().any() or (a != a.T).nnz:
        raise ValueError("adjacency must be symmetric and loop-free")
    deg = np.asarray(a.sum(axis=1)).ravel()
    if np.any(deg <= 0):
        raise ValueError("isolated vertex")
    if sigma_max * a.nnz > max_transition_ops:
        raise ValueError("transition operation budget exceeded")
    # Row vector p_{s+1} = p_s M with M = (1-chi) I + chi D^-1 A; use q = p/deg
    # so that the update is q' = (1-chi) q + chi (A q) / deg (A symmetric).
    p = np.zeros(n)
    p[start] = 1.0
    out = np.empty(sigma_max + 1)
    out[0] = 1.0
    inv_deg = 1.0 / deg
    for s in range(1, sigma_max + 1):
        p = (1.0 - chi) * p + chi * (a @ (p * inv_deg))
        out[s] = p[start]
    return out


def restricted_return_probabilities(
    adjacency: sparse.spmatrix,
    keep: np.ndarray,
    start: int,
    sigma_max: int,
    *,
    boundary: str,
    chi: float = BH_CHI,
    max_transition_ops: int = MAX_TRANSITION_OPS,
) -> np.ndarray:
    """Exact P(sigma) of the lazy walk with the nodes ``~keep`` (the stem) excluded.

    0911.0401 §4 says only "The diffusion process was carried out with the stem
    excluded"; what the walker does at the stem boundary is not stated. The
    boundary rules below are *our* candidate readings. With full degree d(x)
    (multiplicities count) and d_b(x) the number of incident edges into kept
    nodes, a step from a kept node x is:

    - ``"stay"``: stay with 1 - chi; each incident edge with chi/d(x); an edge
      into the stem is rejected (the walker stays). Eq. (4.1) restricted to
      the bulk with rejected moves; stochastic, uniform stationary law when d
      is constant.
    - ``"renormalise"``: stay with 1 - chi, else a uniform edge among the d_b(x)
      edges into kept nodes (walk on the induced subgraph).
    - ``"absorb"``: as "stay", but a move into the stem removes the walker
      (sub-stochastic; eq. (4.1) with the sum restricted to the bulk).
    - ``"full"``: no restriction; identical to :func:`lazy_return_probabilities`.
    """
    if boundary not in WALK_BOUNDARIES:
        raise ValueError(f"boundary must be one of {WALK_BOUNDARIES}")
    a = sparse.csr_matrix(adjacency, dtype=np.float64)
    n = a.shape[0]
    keep = np.asarray(keep, dtype=bool)
    if keep.shape != (n,):
        raise ValueError("keep mask has the wrong shape")
    if not 0 <= start < n or not keep[start]:
        raise ValueError("start must be a kept node")
    if boundary == "full":
        return lazy_return_probabilities(a, start, sigma_max, chi=chi, max_transition_ops=max_transition_ops)
    if not 0.0 < chi <= 1.0:
        raise ValueError("chi must be in (0, 1]")
    if sigma_max < 0:
        raise ValueError("sigma_max must be non-negative")
    if a.diagonal().any() or (a != a.T).nnz:
        raise ValueError("adjacency must be symmetric and loop-free")
    idx = np.flatnonzero(keep)
    sub = a[idx][:, idx].tocsr()
    deg_full = np.asarray(a.sum(axis=1)).ravel()[idx]
    deg_b = np.asarray(sub.sum(axis=1)).ravel()
    if np.any(deg_full <= 0):
        raise ValueError("isolated vertex")
    if sigma_max * sub.nnz > max_transition_ops:
        raise ValueError("transition operation budget exceeded")
    if boundary == "renormalise":
        if np.any(deg_b <= 0):
            raise ValueError("a kept node has no kept neighbour")
        move_w = 1.0 / deg_b
        stay = np.full(idx.shape[0], 1.0 - chi)
    else:
        move_w = 1.0 / deg_full
        rejected = (deg_full - deg_b) / deg_full
        stay = (1.0 - chi) + (chi * rejected if boundary == "stay" else 0.0)
    s0 = int(np.searchsorted(idx, start))
    p = np.zeros(idx.shape[0])
    p[s0] = 1.0
    out = np.empty(sigma_max + 1)
    out[0] = 1.0
    for s in range(1, sigma_max + 1):
        # row-vector update p' = p M, sub symmetric: (p M)_j = stay_j p_j + chi sum_i p_i w_i sub_ij
        p = stay * p + chi * (sub @ (p * move_w))
        out[s] = p[s0]
    return out


def spectral_dimension_curve(p: Sequence[float], sigmas: Iterable[int]) -> dict[int, float]:
    """D(sigma) = -2 dlnP/dln sigma by a central difference.

    *Our convention:* D(s) = -2 [ln P(s+1) - ln P(s-1)] / [ln(s+1) - ln(s-1)],
    for 2 <= s <= len(p) - 2.
    """
    p = np.asarray(p, dtype=np.float64)
    out: dict[int, float] = {}
    for s in sigmas:
        s = int(s)
        if s < 2 or s + 1 >= p.shape[0]:
            raise ValueError(f"sigma {s} outside 2..{p.shape[0] - 2}")
        if p[s + 1] <= 0 or p[s - 1] <= 0:
            raise ValueError("non-positive return probability")
        out[s] = -2.0 * (math.log(p[s + 1]) - math.log(p[s - 1])) / (math.log(s + 1) - math.log(s - 1))
    return out


def averaged_return_probability(
    geom: CDT3DGeometry,
    *,
    n_starts: int,
    sigma_max: int,
    seed: int,
    chi: float = BH_CHI,
    min_slice: int = BH_STEM_MIN_SLICE,
    stem_rule: str = "legacy",
    boundary: str = "full",
) -> tuple[np.ndarray, np.ndarray]:
    """Mean P(sigma) over ``n_starts`` start tetrahedra drawn uniformly
    (without replacement when possible) from the non-stem tetrahedra.

    ``stem_rule="legacy"``: :func:`eligible_starts` (triangles per bounding
    slice; the PR #169 rule). ``stem_rule="bh"``: :func:`bh_bulk_tetrahedra`
    (tetrahedra per slab, ranges between small slabs, maximal-slab arc).
    ``boundary`` selects the walk rule at the stem (see
    :func:`restricted_return_probabilities`); ``"full"`` walks on the whole
    dual graph. Returns (mean P, starts used). Deterministic for a given seed.
    """
    if stem_rule == "legacy":
        keep = np.zeros(geom.n3, dtype=bool)
        keep[eligible_starts(geom, min_slice)] = True
    elif stem_rule == "bh":
        keep = bh_bulk_tetrahedra(geom, min_slice)
    else:
        raise ValueError("stem_rule must be 'legacy' or 'bh'")
    pool = np.flatnonzero(keep)
    if pool.size == 0:
        raise ValueError("no eligible start tetrahedra")
    rng = np.random.default_rng(seed)
    replace = n_starts > pool.size
    starts = rng.choice(pool, size=n_starts, replace=replace)
    adj = dual_adjacency(geom)
    acc = np.zeros(sigma_max + 1)
    for s0 in starts:
        acc += restricted_return_probabilities(adj, keep, int(s0), sigma_max, boundary=boundary, chi=chi)
    return acc / n_starts, starts


def torus2d_lazy_return(L: int, sigma: int, chi: float = BH_CHI) -> float:
    """Exact control: lazy walk on the L x L periodic square lattice (Fourier)."""
    k = 2.0 * np.pi * np.arange(L) / L
    lam = (1.0 - chi) + 0.5 * chi * (np.cos(k)[:, None] + np.cos(k)[None, :])
    return float(np.mean(lam**sigma))
