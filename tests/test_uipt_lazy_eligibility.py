"""Incremental hole-eligibility index for fill="lazy" (Issue #37 engineering, cost-only).

The index must select exactly the same peeling steps as the PR #105 full rescan
(smallest eligible face id, then first eligible dart). These fingerprints were
computed with the pre-index implementation on main 79b3e91 and pin
byte-identical lazy samples on a fresh seed namespace (20e12 + R*1e6 + i).
"""
from __future__ import annotations

import hashlib

import pytest

from emergence_lab import uipt_peeling as U

PINNED = [
    (3, 0, "3caf620501b45f767296cf672bdd299de861f103de3593c2c5e9bbdd0bb7e73d"),
    (3, 1, "9c55498fcc4d9b8300576c3fb4c20095a1a655878e0c0f551704ecb6fcdb4963"),
    (3, 2, "50648b80a21ddaa31b427f453c55e8995507e993d2dd7bbb41ca609eb7c37f8b"),
    (5, 0, "919144538066ee8ff6a4f789a16ff3864c3d2224e05722cc66293f4c89e07fd6"),
    (5, 1, "5ae5d4a178ae9bf4cb6e9d444d133f0ef28d0327fe8cfc492363de694aefa76f"),
    (5, 2, "e716360aad0c21dd773a6796873025ee1a53a72a040f65c30042bb97f2538698"),
    (7, 0, "de4f4a1fc0bdee151d0b285924650e96d6dc79421346d198841104d5f5977211"),
    (7, 1, "cf3f69ccbbd3a451d169db4f71abb1d050d79b9ad176d5f4188b64981b7258b0"),
    (7, 2, "e6aec715380d916cfa79dc6bb97ce3ab96a797bbe1dd858748e69919a9e4c902"),
]


def _fingerprint(sample) -> str:
    payload = (
        sample.distances.tolist(),
        sample.dart_origin.tolist(),
        sample.dart_target.tolist(),
        sample.dart_twin.tolist(),
        sample.open_hole_face_indices,
    )
    return hashlib.sha256(repr(payload).encode()).hexdigest()


@pytest.mark.parametrize("radius,index,expected", PINNED)
def test_lazy_samples_match_pre_index_rescan(radius, index, expected):
    seed = 20 * 10**12 + radius * 10**6 + index
    assert _fingerprint(U.sample_uipt_neighborhood(radius, seed, fill="lazy")) == expected


def test_full_mode_does_not_record_distance_decreases():
    state_seen = []
    original = U._CombinatorialMap._relax_edges

    def spy(self, edges):
        state_seen.append(self._decreased)
        return original(self, edges)

    U._CombinatorialMap._relax_edges = spy
    try:
        U.sample_uipt_neighborhood(3, 7)
    finally:
        U._CombinatorialMap._relax_edges = original
    assert state_seen and all(value is None for value in state_seen)


def test_eligibility_predicate_override_is_respected():
    """Power controls patch _first_inner_dart; the index must use it as the predicate."""
    original_first = U._CombinatorialMap._first_inner_dart
    original_validate = U._CombinatorialMap._validate
    U._CombinatorialMap._first_inner_dart = lambda self, face_id, radius: None
    U._CombinatorialMap._validate = lambda self, radius: None
    try:
        sample = U.sample_uipt_neighborhood(3, 11, fill="lazy")
    finally:
        U._CombinatorialMap._first_inner_dart = original_first
        U._CombinatorialMap._validate = original_validate
    assert sample.stats["free_new_vertex_steps"] == 0
    assert sample.stats["free_splits"] == 0
    assert sample.stats["free_empty_digon_closures"] == 0
