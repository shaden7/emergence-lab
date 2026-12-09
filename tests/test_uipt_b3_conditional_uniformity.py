"""Fast checks of the preregistered B3 conditional-uniformity control script.

Smoke runs use the already-used engineering namespace k = 99, never the frozen
k = 67-69 namespaces of the preregistered run.
"""
from collections import Counter
from fractions import Fraction
import importlib.util
from pathlib import Path

import pytest

import emergence_lab.uipt_peeling as up

_SPEC = importlib.util.spec_from_file_location(
    "uipt_b3_conditional_uniformity",
    Path(__file__).resolve().parents[1] / "scripts" / "uipt_b3_conditional_uniformity.py",
)
b3 = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(b3)


def test_phi_matches_independent_control_values():
    assert [b3.phi(n, 1) for n in range(4)] == [1, 4, 24, 176]
    assert [b3.phi(n, 2) for n in range(3)] == [2, 15, 120]
    assert [b3.phi(n, 3) for n in range(2)] == [5, 56]


@pytest.mark.parametrize("m", range(0, 9))
def test_null_free_kernel_is_mirror_symmetric(m):
    split = {o.index: o.probability for o in up.free_transition_probabilities(m) if o.kind == "split"}
    for i, p in split.items():
        assert split[m + 1 - i] == p


def _piece_law(table, m):
    """Law of the step outcome up to swapping the two pieces (volume-relevant content)."""
    law: Counter = Counter()
    for o in table:
        if o.kind == "split":
            law[("split", tuple(sorted((o.index - 1, m - o.index))))] += o.probability
        else:
            law[(o.kind,)] += o.probability
    return law


@pytest.mark.parametrize("f", [Fraction(1, 4), Fraction(1, 20)])
@pytest.mark.parametrize("m", range(0, 9))
def test_mutant_preserves_piece_size_law_and_normalisation(m, f):
    null = up.free_transition_probabilities(m)
    mutant = b3.mutant_table(m, f)
    assert sum(o.probability for o in mutant) == 1
    assert all(o.probability >= 0 for o in mutant)
    assert _piece_law(mutant, m) == _piece_law(null, m)
    if m >= 2:
        assert mutant != null  # the mutant is not the identity


def test_kernel_context_restores_module_function():
    original = up.free_transition_probabilities
    with b3.kernel(Fraction(1, 4)):
        assert up.free_transition_probabilities is not original
        assert up.free_transition_probabilities(2)[1].probability == Fraction(1, 4)
    assert up.free_transition_probabilities is original


@pytest.mark.parametrize("m", [1, 2, 3])
def test_polygon_construction(m):
    state = b3.build_polygon(m)
    assert len(state.faces[state.boundary_face]) == m + 2
    assert state.n_vertices == m + 2
    assert state.triangles == m


def test_two_diagonals_of_square_give_two_distinct_codes():
    codes = set()
    for seed in range(200):
        n, code = b3.sample_one(2, 99 * 10**12 + 7 * 10**9 + seed)
        if n == 0:
            codes.add(code)
    assert len(codes) == 2


def test_smoke_run_structure(tmp_path):
    b3.CHUNK = 100
    res = b3.run(tmp_path, 300, 1, k_override=99)
    assert res["verdict"] in {"PASS", "FAIL", "UNINFORMATIVE"}
    assert res["k_override"] == 99
    for arm in b3.ARMS:
        a = res["arms"][arm]
        assert a["support_ok"]
        assert len(a["tests"]) == b3.K_TESTS
        assert sum(a["size_counts"][1].values()) + a["caps"][1] == 300
    assert (tmp_path / "results.json").exists()
