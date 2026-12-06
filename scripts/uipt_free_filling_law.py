"""Preregistered non-reference-free check of the free Boltzmann filling law (Issue #37 engineering).

FROZEN before execution (see docs/ISSUE37_UIPT_FREE_FILLING_LAW_20261206.md).

Why: fill="full" and fill="lazy" both draw from `free_transition_probabilities`
and build triangles with `_add_triangle`. Every full/lazy and reference-free
lazy radius comparison so far (PRs #105, #114, #115, #116) is therefore blind to
an error in the free filling law. The existing independent control
(tests/test_uipt_peeling_independent.py) covers only the 3-gon (m = 1) at small n.

Check: build a simple (m+2)-gon (sampler unchanged; `_PolygonMap` only replaces
the initial root triangle by a polygon), fill it with the PRODUCTION code paths
and compare the law of the number n of inner vertices with the exact
Angel--Schramm law P(n) = phi(n, m) alpha^(-n) / Z_m, which the sampler never uses.

Paths (fill code under test):
  full     state._fill_free_component(face)            (full-mode filling)
  lazy0    repeated state._peel_hole_step(face, 0)      (lazy-mode hole step,
           chosen dart index 0 of the current cycle)
  lazyrnd  repeated state._peel_hole_step(face, k), k uniform over the cycle
           (from a separate RNG stream; spatial-Markov invariance)
  mut      NEGATIVE CONTROL (gate): `full` with a mutant kernel whose p_new is
           multiplied by 0.97 and whose split probabilities are rescaled to
           sum to one. Not a valid sampler.
m values: 6, 30, 98 (boundary lengths 8, 32, 100).
Bins: built from the EXACT law only (before sampling); consecutive n merged
until each bin has expected count >= 10 under N; final bin n >= cutoff_m.
Caps: max_vertices = (m+2) + cutoff_m - 1, so a vertex-cap failure is exactly
the event n >= cutoff_m and is counted in the final bin (no conditioning).
Other caps are effectively disabled; if any other cap fires the cell is INVALID.
Test: chi-square goodness of fit per (path, m); primary = 3 valid paths x 3 m = 9
tests, Bonferroni family alpha 0.01 -> 1.11e-3. Gate: `mut` at m = 30 must be
rejected at the same threshold, otherwise UNINFORMATIVE.
Seeds: namespace 51e12 + path_index * 1e9 + m * 1e6 + i; RNG = random.Random(seed);
lazyrnd edge choice uses random.Random(seed + 5 * 10**11).
"""
from __future__ import annotations

import hashlib
import json
import platform
import random
import subprocess
import sys
import time
from fractions import Fraction
from math import exp, lgamma, log
from pathlib import Path

import numpy as np
from scipy.stats import chi2 as chi2_dist

from emergence_lab import uipt_peeling as U

NAMESPACE = 51 * 10**12
PATHS = ("full", "lazy0", "lazyrnd", "mut")
M_VALUES = (6, 30, 98)
N = {6: 20000, 30: 4000, 98: 600}
CUTOFF = {6: 1400, 30: 5600, 98: 20000}
FAMILY_ALPHA = 0.01
GATE = ("mut", 30)
MUT_FACTOR = Fraction(97, 100)


def log_phi(n: int, m: int) -> float:
    return ((n + 1) * log(2) + lgamma(2 * m + 2) + lgamma(2 * m + 3 * n + 1)
            - 2 * lgamma(m + 1) - lgamma(n + 1) - lgamma(2 * m + 2 * n + 3))


def exact_law(m: int, cutoff: int) -> np.ndarray:
    """P(n) for n < cutoff and P(n >= cutoff) as the last entry (normalised by the exact Z_m)."""
    z_values, _ = U._ensure_partition_values(m)
    log_z = log(float(z_values[m])) if z_values[m] < 10**300 else _log_fraction(z_values[m])
    la = log(13.5)
    head = np.array([exp(log_phi(n, m) - n * la - log_z) for n in range(cutoff)])
    return np.append(head, 1.0 - head.sum())


def _log_fraction(x: Fraction) -> float:
    return log(x.numerator) - log(x.denominator)


def bins_for(m: int) -> list[int]:
    """Left edges of bins: [e0=0, e1, ...]; the last bin is [last edge, cutoff) merged with n >= cutoff."""
    p = exact_law(m, CUTOFF[m])
    need = 10.0 / N[m]
    edges, acc = [0], 0.0
    for n in range(CUTOFF[m]):
        acc += p[n]
        if acc >= need and n + 1 < CUTOFF[m]:
            edges.append(n + 1)
            acc = 0.0
    if acc + p[-1] < need:
        edges.pop()
    return edges


class _PolygonMap(U._CombinatorialMap):
    """Combinatorial map whose initial state is a simple (m+2)-gon instead of the root triangle."""

    polygon = 3

    def _init_root_triangle(self) -> None:  # noqa: D401 - override of the sampler's initialiser
        k = self.polygon
        for _ in range(k):
            self._new_vertex()
        fwd, back = [], []
        for i in range(k):
            a, b = self._add_edge(i, (i + 1) % k)
            fwd.append(a)
            back.append(b)
        self.root_edge_dart = fwd[0]
        self._new_face(fwd, "outer")
        self.boundary_face = self._new_face([back[0]] + back[:0:-1], "boundary")
        self.distances = self._full_distances()


def _make_state(m: int) -> _PolygonMap:
    cls = type("_P", (_PolygonMap,), {"polygon": m + 2})
    return cls(max_vertices=(m + 2) + CUTOFF.get(m, 1000) - 1, max_total_peel_steps=10**9,
               max_boundary_parameter=10**7)


def _mutant_table(m: int):
    base = U._build_free_transition_probabilities(m)
    p_new = base[0].probability * MUT_FACTOR
    rest = sum(o.probability for o in base[1:])
    scale = (1 - p_new) / rest
    outs = [U.FreeTransition(base[0].kind, base[0].index, p_new)]
    outs += [U.FreeTransition(o.kind, o.index, o.probability * scale) for o in base[1:]]
    return U._validated_table(outs, "mutant table does not sum to one")


def sample_one(path: str, m: int, i: int) -> dict:
    seed = NAMESPACE + PATHS.index(path) * 10**9 + m * 10**6 + i
    rng = random.Random(seed)
    state = _make_state(m)
    face = state.boundary_face
    original = U.free_transition_probabilities
    if path == "mut":
        U.free_transition_probabilities = _mutant_table
    try:
        if path in ("full", "mut"):
            state._fill_free_component(face, rng)
        else:
            pick = random.Random(seed + 5 * 10**11)
            open_faces = [face]
            while open_faces:
                f = open_faces.pop()
                k = 0 if path == "lazy0" else pick.randrange(len(state.faces[f]))
                open_faces.extend(state._peel_hole_step(f, k, rng))
        outcome, n = "ok", state.n_vertices - (m + 2)
        assert set(state.face_kind.values()) == {"triangle", "outer"}
        n_edges = sum(state.active) // 2
        assert state.n_vertices - n_edges + len(state.faces) == 2
    except U.UIPTSamplingLimitError as exc:
        msg = str(exc)
        outcome, n = ("tail" if msg.startswith("vertex budget") else "invalid_cap"), None
    finally:
        U.free_transition_probabilities = original
    return {"path": path, "m": m, "i": i, "seed": seed, "outcome": outcome, "n": n}


def counts(rows: list[dict], m: int) -> np.ndarray:
    edges = bins_for(m)
    c = np.zeros(len(edges), dtype=int)
    for r in rows:
        n = CUTOFF[m] if r["outcome"] == "tail" else r["n"]
        c[np.searchsorted(edges, n, side="right") - 1] += 1
    return c


def expected(m: int) -> np.ndarray:
    edges = bins_for(m)
    p = exact_law(m, CUTOFF[m])
    bounds = edges[1:] + [CUTOFF[m] + 1]
    probs = [p[a:b].sum() for a, b in zip(edges, bounds)]
    return np.array(probs) * N[m]


def gof(rows: list[dict], m: int) -> dict:
    obs, exp_ = counts(rows, m), expected(m)
    stat = float(((obs - exp_) ** 2 / exp_).sum())
    dof = len(obs) - 1
    return {"chi2": stat, "dof": dof, "p": float(chi2_dist.sf(stat, dof)), "n_bins": len(obs),
            "tail_obs": int(obs[-1]), "tail_exp": float(exp_[-1])}


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def run(out_dir: str, worker: int, n_workers: int) -> None:
    d = Path(out_dir)
    d.mkdir(parents=True, exist_ok=True)
    jobs = [(path, m) for m in M_VALUES for path in PATHS]
    for k, (path, m) in enumerate(jobs):
        if k % n_workers != worker:
            continue
        out = d / f"rows_{path}_m{m}.json"
        if out.exists():
            continue
        t = time.time()
        rows = [sample_one(path, m, i) for i in range(N[m])]
        rec = {"path": path, "m": m, "rows": rows, "wall_s": round(time.time() - t, 1),
               "script_sha256": _sha(Path(__file__).resolve()), "sampler_sha256": _sha(Path(U.__file__)),
               "git_head": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True,
                                          cwd=Path(__file__).parent).stdout.strip(),
               "python": sys.version.split()[0], "numpy": np.__version__, "platform": platform.platform()}
        tmp = out.with_suffix(".tmp")
        tmp.write_text(json.dumps(rec, sort_keys=True))
        tmp.replace(out)
        print(json.dumps({"path": path, "m": m, "wall_s": rec["wall_s"]}), flush=True)


def analyze(out_dir: str) -> dict:
    d = Path(out_dir)
    missing = [f"{p}_m{m}" for m in M_VALUES for p in PATHS if not (d / f"rows_{p}_m{m}.json").exists()]
    if missing:
        return {"verdict": "INCOMPLETE", "missing": missing}
    res = {"cells": {}, "family_alpha": FAMILY_ALPHA}
    threshold = FAMILY_ALPHA / (3 * len(M_VALUES))
    res["threshold"] = threshold
    invalid = []
    for m in M_VALUES:
        for p in PATHS:
            rec = json.loads((d / f"rows_{p}_m{m}.json").read_text())
            if rec["script_sha256"] != _sha(Path(__file__).resolve()) or rec["sampler_sha256"] != _sha(Path(U.__file__)):
                raise ValueError(f"{p} m={m}: hash differs from the frozen code")
            rows = rec["rows"]
            assert [r["i"] for r in rows] == list(range(N[m]))
            if any(r["outcome"] == "invalid_cap" for r in rows):
                invalid.append(f"{p}_m{m}")
            res["cells"][f"{p}_m{m}"] = gof(rows, m)
    primary = {k: v["p"] for k, v in res["cells"].items() if not k.startswith("mut")}
    res["primary_min_p"] = min(primary.values())
    res["primary_min_cell"] = min(primary, key=primary.get)
    res["primary_rejections"] = [k for k, p in primary.items() if p < threshold]
    res["gate_p"] = res["cells"][f"{GATE[0]}_m{GATE[1]}"]["p"]
    res["invalid_cells"] = invalid
    res["verdict"] = ("INVALID" if any(not c.startswith("mut") for c in invalid) else
                      "UNINFORMATIVE" if res["gate_p"] >= threshold else
                      "PASS" if res["primary_min_p"] >= threshold else "FAIL")
    return res


if __name__ == "__main__":
    if len(sys.argv) >= 5 and sys.argv[1] == "run":
        run(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif len(sys.argv) >= 4 and sys.argv[1] == "analyze":
        r = analyze(sys.argv[2])
        Path(sys.argv[3]).write_text(json.dumps(r, indent=1, sort_keys=True))
        print(json.dumps({k: r.get(k) for k in ("verdict", "primary_min_p", "primary_min_cell", "gate_p",
                                                "threshold", "invalid_cells", "missing")}, indent=1))
    else:
        raise SystemExit(__doc__)
