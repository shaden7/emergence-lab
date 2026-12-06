"""Mechanics tests for scripts/uipt_free_filling_law.py (no law comparison here)."""
import importlib.util
import random
from fractions import Fraction
from pathlib import Path

import numpy as np

from emergence_lab import uipt_peeling as U

_P = Path(__file__).resolve().parents[1] / "scripts" / "uipt_free_filling_law.py"
_spec = importlib.util.spec_from_file_location("free_filling_law", _P)
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)


def test_exact_law_matches_known_three_gon_values():
    # m = 1: P(0) = 1 / Z_1 = 16/27 and P(1) = 4 * (2/27) * 16/27 (tests/test_uipt_peeling_independent.py).
    p = F.exact_law(1, 50)
    assert abs(p[0] - 16 / 27) < 1e-12
    assert abs(p[1] - 4 * (2 / 27) * 16 / 27) < 1e-12
    assert abs(p.sum() - 1.0) < 1e-12 and p[-1] > 0


def test_exact_law_normalisation_uses_sampler_partition_function():
    # The head mass must approach one from below as the cutoff grows (tail ~ n^-1/2 decay of P(n >= x)).
    for m in (6, 30):
        small, big = F.exact_law(m, 2_000)[-1], F.exact_law(m, 200_000)[-1]
        assert 0 < big < small < 1


def test_polygon_initial_state_is_simple_polygon():
    for m in (0, 1, 6):
        s = F._make_state(m)
        cycle = s.faces[s.boundary_face]
        assert len(cycle) == m + 2
        assert len({s.origin[d] for d in cycle}) == m + 2
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            assert s.target[a] == s.origin[b]


def test_hexagon_fill_paths_produce_closed_triangulations():
    for path in ("full", "lazy0", "lazyrnd", "mut"):
        for i in range(30):
            F.NAMESPACE, saved = 98 * 10**12, F.NAMESPACE
            try:
                r = F.sample_one(path, 6, i)
            finally:
                F.NAMESPACE = saved
            assert r["outcome"] in {"ok", "tail"}
    assert U.free_transition_probabilities is not F._mutant_table


def test_mutant_table_is_a_distribution_and_differs():
    for m in (0, 1, 6, 30):
        mt = F._mutant_table(m)
        base = U.free_transition_probabilities(m)
        assert sum(o.probability for o in mt) == 1
        assert mt[0].probability == base[0].probability * Fraction(97, 100)


def test_bins_have_expected_count_at_least_ten_and_cover_tail():
    for m in F.M_VALUES:
        e = F.expected(m)
        assert e.min() >= 10 - 1e-9
        assert abs(e.sum() - F.N[m]) < 1e-6
        rows = [{"outcome": "tail", "n": None}, {"outcome": "ok", "n": 0}]
        c = F.counts(rows, m)
        assert c[-1] == 1 and c[0] == 1


def test_analyze_incomplete_without_rows(tmp_path):
    assert F.analyze(str(tmp_path))["verdict"] == "INCOMPLETE"


def test_seed_determinism():
    F.NAMESPACE, saved = 97 * 10**12, F.NAMESPACE
    try:
        a = [F.sample_one("lazyrnd", 30, i) for i in range(3)]
        b = [F.sample_one("lazyrnd", 30, i) for i in range(3)]
    finally:
        F.NAMESPACE = saved
    assert a == b
