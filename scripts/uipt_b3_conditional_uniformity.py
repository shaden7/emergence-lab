"""Preregistered B3 control: conditional uniformity of free Type-II polygon fillings.

FROZEN before execution (see docs/ISSUE37_UIPT_B3_UNIFORMITY_PREREG_20261209.md).
Issue #37 engineering control of the shared free-filling code path
(`free_transition_probabilities`, `_add_triangle`, `_close_empty_digon`,
`_fill_free_component`) of src/emergence_lab/uipt_peeling.py. The module is NOT changed;
mutants are installed by temporarily replacing the module-level
`free_transition_probabilities` that `_fill_free_component` looks up.

Cited mathematics (not used by the sampler): a free Boltzmann Type-II triangulation of
an (m+2)-gon has P(map) = alpha^(-n) / Z_m for each rooted map with n inner vertices, so
given n it is uniform over the phi(n, m) rooted maps (Angel--Schramm enumeration),
    phi(n, m) = 2^(n+1) (2m+1)! (2m+3n)! / (m!^2 n! (2m+2n+2)!).

Polygon construction: the root triangle gives a 3-gon boundary (m = 1). For m = 2, 3 one
deterministic `_add_triangle(boundary_face)` new-vertex step per extra edge is applied
before filling; the free filling of the resulting (m+2)-gon is then sampled. The fixed
part is a disk reachable from the root dart through its own internal edges, so the rooted
code of the whole map determines the filling (see prereg record, section 2.2).

Arms (fresh namespaces, never used before; seed = k*10**12 + m*10**9 + i, i < N):
  null     k = 67   unmodified kernel                                 -> PRIMARY
  mut25    k = 68   mirrored split-mass shift f = 1/4 for every m >= 2 -> GATE
  mut05    k = 69   same shift with f = 1/20                          -> descriptive only
  m in {1, 2, 3}, N = 400000 per (arm, m).
  Mutant kernel for m >= 2: p'(split 1) = (1 - f) p(split 1),
                            p'(split m) = p(split m) + f p(split 1).
  Splits at i and m+1-i give the same pair of piece sizes, so the inner-vertex law is
  exactly preserved; only the conditional law given n changes.

Tests per arm (Bonferroni family K = 15, alpha_family = 0.01, per-test alpha = 0.01/15):
  U(m, n): chi^2 goodness of fit of rooted-map counts against uniform over phi(n, m) maps,
           conditional on the observed count c_n (expected c_n/phi each, dof phi - 1;
           unobserved maps contribute their expected count). Cells (predicted expected
           count per map >= 5, phi > 1): m=1: n=1..4; m=2: n=0..3; m=3: n=0..3 (12 tests).
  S(m):    Z-free size-law chi^2: counts of n = 0..29, conditional on n < 30, against
           probabilities proportional to phi(n, m) alpha^(-n) (dof 29; 3 tests).
  Support: in every arm and every n <= 5, #distinct rooted codes <= phi(n, m) (hard check);
           coverage cells (predicted per-map expected count >= 15: m=1: n<=3; m=2: n<=3;
           m=3: n<=2): every one of the phi(n, m) maps observed.
Verdict:
  UNINFORMATIVE  if no U test of mut25 has p < alpha/K (gate not rejected);
  FAIL           else if any null test has p < alpha/K, a support-size violation or a
                 missing map in a coverage cell, or a structural check fails;
  PASS           otherwise.
  Cap failures (vertex budget, n > max_vertices - (m+2)) are recorded; they lie far
  beyond the tested n and cannot affect the tests. > 5 % caps in a null arm is reported.
Seeds in namespaces 67e12-69e12 are excluded from any Issue #37 gated inventory.

Usage:
  python scripts/uipt_b3_conditional_uniformity.py plan
  python scripts/uipt_b3_conditional_uniformity.py run <out_dir> [--n N] [--workers W]
"""
from __future__ import annotations

import hashlib
import json
import math
import platform
import random
import subprocess
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from contextlib import contextmanager
from fractions import Fraction
from pathlib import Path

from scipy.stats import chi2

import emergence_lab.uipt_peeling as up

N_DEFAULT = 400_000
ARMS = {"null": (67, None), "mut25": (68, Fraction(1, 4)), "mut05": (69, Fraction(1, 20))}
M_VALUES = (1, 2, 3)
UNIFORMITY_CELLS = {1: (1, 2, 3, 4), 2: (0, 1, 2, 3), 3: (0, 1, 2, 3)}
COVERAGE_CELLS = {1: (0, 1, 2, 3), 2: (0, 1, 2, 3), 3: (0, 1, 2)}
CODE_MAX_N = 5
SIZE_LAW_T = 30
ALPHA_FAMILY = 0.01
K_TESTS = sum(len(v) for v in UNIFORMITY_CELLS.values()) + len(M_VALUES)
MAX_VERTICES = 5000
MAX_STEPS = 1_000_000
MAX_BOUNDARY = 10_000
CHUNK = 20_000


def phi(n: int, m: int) -> int:
    value = Fraction(
        2 ** (n + 1) * math.factorial(2 * m + 1) * math.factorial(2 * m + 3 * n),
        math.factorial(m) ** 2 * math.factorial(n) * math.factorial(2 * m + 2 * n + 2),
    )
    assert value.denominator == 1
    return int(value)


def size_weights(m: int, t: int = SIZE_LAW_T) -> list[Fraction]:
    """Z-free unnormalised size law phi(n, m) alpha^(-n), n < t."""
    return [phi(n, m) * (1 / up.ALPHA) ** n for n in range(t)]


def predicted_per_map(m: int, n: int, n_samples: int) -> float:
    z_values, _ = up._ensure_partition_values(m)
    return float(n_samples * (1 / up.ALPHA) ** n / z_values[m])


def mutant_table(m: int, f: Fraction):
    base = up._build_free_transition_probabilities(m)
    if m < 2:
        return base
    p1 = next(o.probability for o in base if o.kind == "split" and o.index == 1)
    out = []
    for o in base:
        p = o.probability
        if o.kind == "split" and o.index == 1:
            p = (1 - f) * p
        elif o.kind == "split" and o.index == m:
            p = p + f * p1
        out.append(up.FreeTransition(o.kind, o.index, p))
    return up._validated_table(out, "mutant free probabilities do not sum to one")


@contextmanager
def kernel(f: Fraction | None):
    if f is None:
        yield
        return
    original = up.free_transition_probabilities
    cache: dict[int, tuple] = {}

    def patched(m: int):
        if m not in cache:
            cache[m] = mutant_table(m, f)
        return cache[m]

    up.free_transition_probabilities = patched
    try:
        yield
    finally:
        up.free_transition_probabilities = original


def rooted_code(state) -> tuple:
    """Canonical rooted-map code: BFS over (sigma, twin) from the root dart.

    Identical construction to tests/test_uipt_peeling_independent.py::_rooted_code.
    """
    active = [d for d, a in enumerate(state.active) if a]
    previous = {}
    for cycle in state.faces.values():
        for index, dart in enumerate(cycle):
            previous[dart] = cycle[index - 1]
    sigma = {d: state.twin[previous[d]] for d in active}
    labels = {state.root_edge_dart: 0}
    order = [state.root_edge_dart]
    pos = 0
    while pos < len(order):
        d = order[pos]
        pos += 1
        for nb in (sigma[d], state.twin[d]):
            if nb not in labels:
                labels[nb] = len(order)
                order.append(nb)
    if len(order) != len(active):
        raise AssertionError("rooted code does not reach every dart")
    return tuple((labels[sigma[d]], labels[state.twin[d]]) for d in order)


def build_polygon(m: int):
    state = up._CombinatorialMap(
        max_vertices=MAX_VERTICES,
        max_total_peel_steps=MAX_STEPS,
        max_boundary_parameter=MAX_BOUNDARY,
    )
    for _ in range(m - 1):
        state._add_triangle(state.boundary_face)
    assert len(state.faces[state.boundary_face]) == m + 2
    assert state.n_vertices == m + 2
    return state


def sample_one(m: int, seed: int):
    state = build_polygon(m)
    try:
        state._fill_free_component(state.boundary_face, random.Random(seed))
    except up.UIPTSamplingLimitError:
        return None, None
    # Structural checks: closed spherical Type-II triangulation.
    if set(state.face_kind.values()) != {"triangle"}:
        raise AssertionError(f"non-triangle face, seed {seed}")
    n_edges = sum(state.active) // 2
    if state.n_vertices - n_edges + len(state.faces) != 2 or 3 * len(state.faces) != 2 * n_edges:
        raise AssertionError(f"Euler/face count violated, seed {seed}")
    n = state.n_vertices - (m + 2)
    code = None
    if n <= CODE_MAX_N:
        state.distances = state._full_distances()
        state._rotation_system()
        code = hashlib.sha256(repr(rooted_code(state)).encode()).hexdigest()
    return n, code


def run_chunk(arm: str, m: int, start: int, stop: int, k_override: int | None = None):
    k, f = ARMS[arm]
    if k_override is not None:
        k = k_override
    sizes: Counter[int] = Counter()
    codes: dict[int, Counter] = defaultdict(Counter)
    caps = 0
    t0 = time.time()
    with kernel(f):
        for i in range(start, stop):
            n, code = sample_one(m, k * 10**12 + m * 10**9 + i)
            if n is None:
                caps += 1
                continue
            sizes[n] += 1
            if code is not None:
                codes[n][code] += 1
    return arm, m, dict(sizes), {n: dict(c) for n, c in codes.items()}, caps, time.time() - t0


def uniformity_test(counter: dict, n_maps: int) -> dict:
    total = sum(counter.values())
    expected = total / n_maps
    observed = list(counter.values())
    stat = sum((o - expected) ** 2 / expected for o in observed) + (n_maps - len(observed)) * expected
    dof = n_maps - 1
    return {"total": total, "distinct": len(observed), "phi": n_maps, "expected_per_map": expected,
            "chi2": stat, "dof": dof, "p": float(chi2.sf(stat, dof))}


def size_law_test(sizes: dict, m: int) -> dict:
    w = size_weights(m)
    wsum = sum(w)
    obs = [sizes.get(n, 0) for n in range(SIZE_LAW_T)]
    total = sum(obs)
    exp = [total * float(x / wsum) for x in w]
    stat = sum((o - e) ** 2 / e for o, e in zip(obs, exp))
    dof = SIZE_LAW_T - 1
    return {"total_n_lt_T": total, "chi2": stat, "dof": dof, "p": float(chi2.sf(stat, dof)),
            "min_expected": min(exp)}


def analyse_arm(arm_data: dict, n_samples: int) -> dict:
    out = {"tests": {}, "support": {}, "coverage": {}, "caps": {}, "tail_descriptive": {}}
    for m in M_VALUES:
        d = arm_data[m]
        out["caps"][m] = d["caps"]
        for n in UNIFORMITY_CELLS[m]:
            out["tests"][f"U(m={m},n={n})"] = uniformity_test(d["codes"].get(n, {}), phi(n, m))
        out["tests"][f"S(m={m})"] = size_law_test(d["sizes"], m)
        for n in range(CODE_MAX_N + 1):
            distinct = len(d["codes"].get(n, {}))
            out["support"][f"m={m},n={n}"] = {"distinct": distinct, "phi": phi(n, m), "ok": distinct <= phi(n, m)}
        for n in COVERAGE_CELLS[m]:
            distinct = len(d["codes"].get(n, {}))
            out["coverage"][f"m={m},n={n}"] = {"distinct": distinct, "phi": phi(n, m), "complete": distinct == phi(n, m)}
        # Descriptive: tail mass n >= T versus the code's Z_m (uses the module's Z; not a test).
        z_values, _ = up._ensure_partition_values(m)
        p_lt = float(sum(size_weights(m)) / z_values[m])
        obs_ge = n_samples - sum(d["sizes"].get(n, 0) for n in range(SIZE_LAW_T))
        sd = math.sqrt(n_samples * p_lt * (1 - p_lt))
        out["tail_descriptive"][m] = {"observed_n_ge_T_incl_caps": obs_ge,
                                      "expected": n_samples * (1 - p_lt),
                                      "z": (obs_ge - n_samples * (1 - p_lt)) / sd}
    per_test = ALPHA_FAMILY / K_TESTS
    out["min_p"] = min(t["p"] for t in out["tests"].values())
    out["rejected"] = sorted(name for name, t in out["tests"].items() if t["p"] < per_test)
    out["rejected_uniformity"] = [r for r in out["rejected"] if r.startswith("U(")]
    out["support_ok"] = all(v["ok"] for v in out["support"].values())
    out["coverage_complete"] = all(v["complete"] for v in out["coverage"].values())
    return out


def plan(n_samples: int) -> dict:
    cells = {}
    for m in M_VALUES:
        for n in range(CODE_MAX_N + 1):
            cells[f"m={m},n={n}"] = {"phi": phi(n, m), "expected_per_map": predicted_per_map(m, n, n_samples)}
    size_min = {m: min(n_samples * float(w / up._ensure_partition_values(m)[0][m]) for w in size_weights(m))
                for m in M_VALUES}
    return {"N": n_samples, "K": K_TESTS, "per_test_alpha": ALPHA_FAMILY / K_TESTS, "cells": cells,
            "size_law_min_expected_unconditional": size_min,
            "mutant_tables": {str(f): {m: [(o.kind, o.index, str(o.probability)) for o in mutant_table(m, f)]
                                       for m in (2, 3, 4)} for _, (_, f) in ARMS.items() if f is not None}}


def manifest() -> dict:
    module = Path(up.__file__).read_bytes()
    try:
        rev = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    except Exception:  # pragma: no cover
        rev = None
    return {"git_rev": rev, "module_sha256": hashlib.sha256(module).hexdigest(),
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "python": platform.python_version(), "platform": platform.platform(),
            "caps": {"max_vertices": MAX_VERTICES, "max_total_peel_steps": MAX_STEPS,
                     "max_boundary_parameter": MAX_BOUNDARY}}


def run(out_dir: Path, n_samples: int, workers: int, k_override: int | None = None) -> dict:
    """k_override (smoke tests only) replaces every arm namespace, e.g. by the used k = 99."""
    out_dir.mkdir(parents=True, exist_ok=True)
    jobs = [(arm, m, s, min(s + CHUNK, n_samples), k_override) for arm in ARMS for m in M_VALUES
            for s in range(0, n_samples, CHUNK)]
    data = {arm: {m: {"sizes": Counter(), "codes": defaultdict(Counter), "caps": 0, "wall_s": 0.0}
                  for m in M_VALUES} for arm in ARMS}
    t0 = time.time()
    if workers > 1:
        pool = ProcessPoolExecutor(max_workers=workers)
        outputs = pool.map(run_chunk, *zip(*jobs))
    else:
        pool = None
        outputs = map(run_chunk, *zip(*jobs))
    for arm, m, sizes, codes, caps, wall in outputs:
        d = data[arm][m]
        d["sizes"].update(sizes)
        for n, c in codes.items():
            d["codes"][n].update(c)
        d["caps"] += caps
        d["wall_s"] += wall
    if pool is not None:
        pool.shutdown()
    results = {"manifest": manifest(), "plan": plan(n_samples), "k_override": k_override, "wall_s_total": time.time() - t0, "arms": {}}
    for arm in ARMS:
        results["arms"][arm] = analyse_arm(data[arm], n_samples)
        results["arms"][arm]["wall_s"] = {m: data[arm][m]["wall_s"] for m in M_VALUES}
        results["arms"][arm]["size_counts"] = {m: dict(sorted(data[arm][m]["sizes"].items()))
                                               for m in M_VALUES}
    null, gate = results["arms"]["null"], results["arms"]["mut25"]
    if not gate["rejected_uniformity"]:
        verdict = "UNINFORMATIVE"
    elif null["rejected"] or not null["support_ok"] or not null["coverage_complete"]:
        verdict = "FAIL"
    else:
        verdict = "PASS"
    results["verdict"] = verdict
    results["null_caps_fraction_max"] = max(null["caps"][m] / n_samples for m in M_VALUES)
    (out_dir / "results.json").write_text(json.dumps(results, indent=1, sort_keys=True, default=str) + "\n")
    return results


def main(argv: list[str]) -> None:
    if argv[:1] == ["plan"]:
        print(json.dumps(plan(N_DEFAULT), indent=1, default=str))
        return
    if argv[:1] == ["run"] and len(argv) >= 2:
        n = N_DEFAULT
        workers = 2
        if "--n" in argv:
            n = int(argv[argv.index("--n") + 1])
        if "--workers" in argv:
            workers = int(argv[argv.index("--workers") + 1])
        res = run(Path(argv[1]), n, workers)
        print(json.dumps({"verdict": res["verdict"], "wall_s_total": res["wall_s_total"]}))
        return
    print(__doc__)
    sys.exit(2)


if __name__ == "__main__":
    main(sys.argv[1:])
