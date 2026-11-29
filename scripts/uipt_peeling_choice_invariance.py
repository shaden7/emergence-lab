"""Later-pass control: peeling-edge-choice invariance of the local Type-II UIPT law.

Angel's spatial Markov property implies that the law of the explored
neighbourhood does not depend on which boundary edge is peeled, provided the
choice uses only explored information. This script samples B(2) with three
choice rules (first / last / uniformly random eligible boundary dart) and
compares the joint law of (root degree, |B(2)| // 5) by chi-square contingency
tests. A mutant that swaps the T1/T2 infinite-side assignment is a power
control: it is not a consistent peeling law and should break invariance.

Engineering control only; not an Issue #37 target measurement.

Usage: python scripts/uipt_peeling_choice_invariance.py [samples_per_arm]
"""
from __future__ import annotations

import collections
import json
import platform
import random
import subprocess
import sys

import numpy as np
from scipy.stats import chi2_contingency

from emergence_lab import uipt_peeling as U

RADIUS = 2
SEED_OFFSETS = {"first": 0, "last": 10**7, "random": 2 * 10**7,
                "mutant_first": 3 * 10**7, "mutant_last": 4 * 10**7}


def sample(seed: int, choose: str, swap: bool) -> U._CombinatorialMap:
    state = U._CombinatorialMap(max_vertices=20_000, max_total_peel_steps=100_000,
                                max_boundary_parameter=5_000)
    rng = random.Random(seed)
    while True:
        cycle = state.faces[state.boundary_face]
        eligible = [i for i, d in enumerate(cycle)
                    if state.distances[state.origin[d]] < RADIUS
                    or state.distances[state.target[d]] < RADIUS]
        if not eligible:
            break
        if choose == "first":
            chosen = eligible[0]
        elif choose == "last":
            chosen = eligible[-1]
        else:
            chosen = eligible[rng.randrange(len(eligible))]
        m = len(cycle) - 2
        state._count_step("uipt")
        state._set_face(state.boundary_face, cycle[chosen + 1:] + cycle[:chosen + 1], "boundary")
        outcome = U._draw_exact(rng, U.uipt_transition_probabilities(m))
        if outcome.kind == "new":
            state._add_triangle(state.boundary_face)
            continue
        t1, t2 = state._add_triangle(state.boundary_face, outcome.index)
        side = outcome.infinite_side
        if swap:
            side = "T2" if side == "T1" else "T1"
        infinite, finite = (t1, t2) if side == "T1" else (t2, t1)
        state.boundary_face = infinite
        state._fill_free_component(finite, rng)
    state._validate(RADIUS)
    return state


def table(arm: str, n: int) -> tuple[collections.Counter, int]:
    choose = arm.replace("mutant_", "")
    swap = arm.startswith("mutant_")
    counts: collections.Counter = collections.Counter()
    failures = 0
    for s in range(n):
        try:
            state = sample(SEED_OFFSETS[arm] + s, choose, swap)
        except U.UIPTSamplingLimitError:
            failures += 1
            continue
        degree = sum(1 for d, a in enumerate(state.active) if a and state.origin[d] == state.root)
        ball2 = int((np.asarray(state.distances) <= 2).sum())
        counts[(min(degree, 12), min(ball2 // 5, 12))] += 1
    return counts, failures


def compare(a: collections.Counter, b: collections.Counter) -> dict:
    keys = sorted(set(a) | set(b))
    matrix = np.array([[a[k] for k in keys], [b[k] for k in keys]])
    matrix = matrix[:, matrix.sum(0) >= 10]
    chi, p, dof, _ = chi2_contingency(matrix)
    return {"chi2": round(float(chi), 2), "dof": int(dof), "p": round(float(p), 4)}


def main() -> None:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 6_000
    tables = {}
    failures = {}
    for arm in SEED_OFFSETS:
        tables[arm], failures[arm] = table(arm, n)
    try:
        rev = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError:
        rev = None
    result = {
        "radius": RADIUS, "samples_per_arm": n, "seed_offsets": SEED_OFFSETS,
        "cap_failures": failures,
        "first_vs_last": compare(tables["first"], tables["last"]),
        "first_vs_random": compare(tables["first"], tables["random"]),
        "mutant_first_vs_mutant_last": compare(tables["mutant_first"], tables["mutant_last"]),
        "first_vs_mutant_first": compare(tables["first"], tables["mutant_first"]),
        "git_revision": rev, "python": platform.python_version(), "numpy": np.__version__,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
