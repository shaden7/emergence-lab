"""Per-m exact transition-table cache: cost-only change, byte-identical samples."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from emergence_lab import uipt_peeling as U

PILOT_DIR = (
    Path(__file__).resolve().parents[1]
    / "docs" / "experiments" / "2026-11-30-uipt-resource-pilot"
)


def _fingerprint(sample) -> str:
    h = hashlib.sha256()
    for array in (sample.distances, sample.dart_origin, sample.dart_target, sample.dart_twin):
        h.update(array.dtype.str.encode())
        h.update(array.tobytes())
    h.update(repr((
        sample.root, sample.root_edge, sample.root_edge_dart, sample.radius, sample.seed,
        sample.face_cycles, sample.face_kinds, sample.rotation_system,
        sample.boundary_face_index, sample.boundary_vertices, sample.boundary_edges,
        sample.peel_steps, sample.free_fill_steps, sample.total_peel_steps,
        sample.vertices_added, sample.n_triangles, sorted(sample.stats.items()),
        sample.n_vertices, sample.n_edges,
    )).encode())
    return h.hexdigest()


def _uncached(monkeypatch):
    """Restore the pre-cache code path: fresh plain tuples, cumulative rebuilt per draw."""
    monkeypatch.setattr(U, "uipt_transition_probabilities", U._build_uipt_transition_probabilities)
    monkeypatch.setattr(U, "free_transition_probabilities", U._build_free_transition_probabilities)


CASES = [(radius, seed) for radius in (1, 2, 3, 4) for seed in range(12)] + [
    (6, 10**12 + 6 * 10**6 + i) for i in range(4)
]


def test_cached_and_uncached_samples_are_byte_identical(monkeypatch):
    U.clear_transition_table_cache()
    cached = [_fingerprint(U.sample_uipt_neighborhood(r, s)) for r, s in CASES]
    assert U.transition_table_cache_info()["hits"] > 0
    with monkeypatch.context() as patch:
        _uncached(patch)
        reference = [_fingerprint(U.sample_uipt_neighborhood(r, s)) for r, s in CASES]
    assert cached == reference


def test_cache_reproduces_frozen_pilot_records():
    """Seeds from the merged 2026-11-30 pilot (PR #103) give the recorded structure."""
    for radius, count in ((4, 16), (6, 8)):
        rows = json.loads((PILOT_DIR / f"radius_{radius:02d}.json").read_text())["rows"][:count]
        for row in rows:
            assert row["outcome"] == "ok"
            sample = U.sample_uipt_neighborhood(radius, row["seed"])
            assert (sample.n_vertices, sample.n_edges, sample.n_triangles,
                    sample.peel_steps, sample.free_fill_steps) == (
                row["n_vertices"], row["n_edges"], row["n_triangles"],
                row["peel_steps"], row["free_fill_steps"])


@pytest.mark.parametrize("kind", ["uipt", "free"])
def test_cached_table_equals_fresh_build_and_is_reused(kind):
    public = getattr(U, f"{kind}_transition_probabilities")
    build = getattr(U, f"_build_{kind}_transition_probabilities")
    U.clear_transition_table_cache()
    for m in (0, 1, 2, 7, 60):
        first = public(m)
        assert tuple(first) == build(m)
        assert public(m) is first
        assert first._cumulative[-1] == 1
        assert list(first._cumulative) == U._cumulative_boundaries(build(m))


def test_byte_budget_evicts_lru_and_skips_oversize_tables():
    cache = U._ByteBudgetLRU(100)
    a, b, c = (U._ExactTable((i,)) for i in range(3))
    cache.put(("x", 0), a, 40)
    cache.put(("x", 1), b, 40)
    assert cache.get(("x", 0)) is a  # refresh 0 -> 1 is now least recent
    cache.put(("x", 2), c, 40)
    assert cache.get(("x", 1)) is None
    assert cache.get(("x", 0)) is a and cache.get(("x", 2)) is c
    assert cache.info()["bytes"] == 80
    cache.put(("x", 3), U._ExactTable((3,)), 101)
    assert cache.get(("x", 3)) is None
    assert cache.info()["bytes"] <= cache.max_bytes


def test_global_cache_stays_within_budget():
    U.clear_transition_table_cache()
    for m in range(0, 400, 3):
        U.uipt_transition_probabilities(m)
        U.free_transition_probabilities(m)
    info = U.transition_table_cache_info()
    assert 0 < info["bytes"] <= info["max_bytes"] == U.TRANSITION_TABLE_CACHE_MAX_BYTES
