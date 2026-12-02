"""Opt-in lazy finite-hole filling (Issue #37 engineering): structural checks.

Law equivalence with fill="full" is a hypothesis checked distributionally by
scripts/uipt_lazy_holes_equivalence.py, not by these unit tests.
"""
from __future__ import annotations

import numpy as np
import pytest

from emergence_lab import uipt_peeling as U


def test_invalid_fill_rejected():
    with pytest.raises(ValueError):
        U.sample_uipt_neighborhood(2, 0, fill="partial")


def test_default_is_full_and_leaves_no_holes():
    sample = U.sample_uipt_neighborhood(3, 5)
    assert sample.fill == "full"
    assert sample.open_hole_face_indices == ()


@pytest.mark.parametrize("radius", [1, 2, 3, 4, 5])
def test_lazy_samples_validate_and_holes_lie_outside_open_ball(radius):
    for seed in range(15):
        sample = U.sample_uipt_neighborhood(radius, seed, fill="lazy")
        assert sample.fill == "lazy"
        d = np.asarray(sample.distances)
        for index in sample.open_hole_face_indices:
            assert sample.face_kinds[index] == "boundary"
            assert index != sample.boundary_face_index
            assert all(d[sample.dart_origin[dart]] >= radius for dart in sample.face_cycles[index])
        # every vertex at distance < radius is interior: all incident faces are triangles
        inner = set(np.flatnonzero(d < radius).tolist())
        for index, cycle in enumerate(sample.face_cycles):
            if sample.face_kinds[index] == "boundary":
                assert not inner & {int(sample.dart_origin[dart]) for dart in cycle}


def test_lazy_respects_vertex_cap_fail_closed():
    with pytest.raises(U.UIPTSamplingLimitError):
        U.sample_uipt_neighborhood(6, 0, fill="lazy", max_vertices=50)
