"""Later-pass independent controls for the Type-II peeling sampler.

The free Boltzmann filling of a 3-gon is compared with the closed-form
Angel--Schramm enumeration of Type-II triangulations of an (m+2)-gon,

    phi(n, m) = 2^(n+1) (2m+1)! (2m+3n)! / (m!^2 n! (2m+2n+2)!),

which is not used anywhere in the sampler. Each rooted map with n inner
vertices must have probability alpha^(-n) / Z_1, so all phi(n, 1) distinct
rooted maps must occur and be equally likely. These are engineering controls,
not Issue #37 target measurements.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from math import factorial
import random

from emergence_lab.uipt_peeling import UIPTSamplingLimitError, _CombinatorialMap


def _phi(n: int, m: int) -> int:
    value = Fraction(
        2 ** (n + 1) * factorial(2 * m + 1) * factorial(2 * m + 3 * n),
        factorial(m) ** 2 * factorial(n) * factorial(2 * m + 2 * n + 2),
    )
    assert value.denominator == 1
    return int(value)


def _rooted_code(state: _CombinatorialMap) -> tuple:
    """Canonical code of a rooted map: BFS over (sigma, twin) from the root dart."""
    active = [dart for dart, is_active in enumerate(state.active) if is_active]
    previous = {}
    for cycle in state.faces.values():
        for index, dart in enumerate(cycle):
            previous[dart] = cycle[index - 1]
    sigma = {dart: state.twin[previous[dart]] for dart in active}
    labels = {state.root_edge_dart: 0}
    order = [state.root_edge_dart]
    position = 0
    while position < len(order):
        dart = order[position]
        position += 1
        for neighbour in (sigma[dart], state.twin[dart]):
            if neighbour not in labels:
                labels[neighbour] = len(order)
                order.append(neighbour)
    assert len(order) == len(active)
    return tuple((labels[sigma[dart]], labels[state.twin[dart]]) for dart in order)


def test_enumeration_formula_small_values():
    # phi(n+1, 0) == phi(n, 1): the first peel of a 2-gon always adds a vertex.
    assert [_phi(n, 0) for n in range(4)] == [1, 1, 4, 24]
    assert [_phi(n, 1) for n in range(4)] == [1, 4, 24, 176]


def test_free_three_gon_fill_matches_angel_schramm_enumeration():
    n_samples = 6_000
    alpha_inv = Fraction(2, 27)
    z1 = Fraction(27, 16)
    inner_counts: Counter[int] = Counter()
    maps_by_size: defaultdict[int, Counter] = defaultdict(Counter)
    for seed in range(n_samples):
        state = _CombinatorialMap(
            max_vertices=400,
            max_total_peel_steps=1_000_000,
            max_boundary_parameter=10_000,
        )
        try:
            state._fill_free_component(state.boundary_face, random.Random(seed))
        except UIPTSamplingLimitError:
            inner_counts[-1] += 1
            continue
        # The filled map is a closed spherical Type-II triangulation.
        assert set(state.face_kind.values()) == {"triangle"}
        n_edges = sum(state.active) // 2
        assert state.n_vertices - n_edges + len(state.faces) == 2
        assert 3 * len(state.faces) == 2 * n_edges
        state.distances = state._full_distances()
        state._rotation_system()
        inner = state.n_vertices - 3
        inner_counts[inner] += 1
        if inner <= 2:
            maps_by_size[inner][_rooted_code(state)] += 1

    # Every distinct rooted map with n <= 2 inner vertices occurs.
    assert len(maps_by_size[0]) == _phi(0, 1)
    assert len(maps_by_size[1]) == _phi(1, 1)
    assert len(maps_by_size[2]) == _phi(2, 1)

    # Inner-vertex law within five binomial standard deviations.
    for inner in range(4):
        p = float(_phi(inner, 1) * alpha_inv**inner / z1)
        expected = n_samples * p
        sd = (n_samples * p * (1 - p)) ** 0.5
        assert abs(inner_counts[inner] - expected) < 5 * sd

    # Equal probability of the four one-inner-vertex maps (loose 5-sigma band).
    one_vertex = list(maps_by_size[1].values())
    mean = sum(one_vertex) / len(one_vertex)
    assert all(abs(count - mean) < 5 * mean**0.5 for count in one_vertex)
