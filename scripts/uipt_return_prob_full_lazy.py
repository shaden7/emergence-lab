"""Preregistered full/lazy cross-check of the return probability Q(t) (Issue #37 engineering).

FROZEN before execution (see docs/ISSUE37_UIPT_RETURN_PROB_FULL_LAZY_20261207.md).
This is part A of the transport-observable precondition in section 3.4 of the
design-sampler freeze record (docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md).
Part B (reference-free lazy20 vs lazy16, s <= 7) is a separate later control.

Question: do fill="full" and fill="lazy" at sampling radius R = 12 give the
same law of the transport observable Q(t) = P^(2t)(root, root), t = 1..10, and
of the dyadic slopes d_s(s) = -2 log2(Q(2s)/Q(s)), s = 1..5?  Every value is
valid at R = 12 (even_returns needs t < R; slope s needs exposure 2s+1 <= 12).

Arms (fresh namespaces), caps max_vertices = 200000, max_total_peel_steps =
1000000 in every arm, N = 240 per arm, seed = base + 12*10**6 + i, i < 240:
  full12    namespace 53e12   fill="full", radius 12
  lazy12    namespace 54e12   fill="lazy", radius 12
  no_fill   namespace 55e12   lazy, holes never peeled (frozen helper; validation
                              disabled; not a valid sampler)       -> GATE
  stop_Rm3  namespace 56e12   lazy, holes peeled only while touching
                              distance < R-3 (not a valid sampler) -> reported
  stop_Rm6  namespace 57e12   lazy, holes peeled only while touching
                              distance < R-6 (not a valid sampler) -> reported
Observables (15): q_1..q_10 and ds_1..ds_5.
Tests per comparison and observable: two-sided Mann-Whitney U and two-sample
  KS (exact/auto), i.e. 30 tests per comparison.
Primary comparison: lazy12 vs full12; 30 primary tests, Bonferroni family
  alpha 0.01 -> per-test threshold 3.33e-4.
Gate: no_fill vs full12 MUST be rejected (min p below the same threshold),
  otherwise the verdict is UNINFORMATIVE. stop_Rm3 / stop_Rm6 vs full12 are
  reported as power indications, not gates.
Verdict: INCOMPLETE if any part exhausts its wall budget or any arm has fewer
  than N rows; UNINFORMATIVE if the gate is not rejected; PASS if no primary
  test is below the threshold; FAIL otherwise.  Caps are recorded per arm; a
  capped row is excluded from the tests (laws conditioned on no cap) and more
  than 5 % caps in a primary arm labels the verdict size-selected.
Seeds in namespaces 53e12-57e12 are excluded from any Issue #37 gated inventory.

Usage:
  python scripts/uipt_return_prob_full_lazy.py run <part> <out_dir>
      parts: A (full12, no_fill, stop_Rm3), B (lazy12, stop_Rm6)
  python scripts/uipt_return_prob_full_lazy.py analyze <out_dir>
"""
from __future__ import annotations

import hashlib
import json
import math
import platform
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from scipy.stats import ks_2samp, mannwhitneyu

from emergence_lab import uipt_peeling as U

R = 12
T_MAX = 10
S_MAX = 5
N = 240
ARMS = {
    "full12": (53 * 10**12, "full", None),
    "lazy12": (54 * 10**12, "lazy", None),
    "no_fill": (55 * 10**12, "lazy", "no_fill"),
    "stop_Rm3": (56 * 10**12, "lazy", 3),
    "stop_Rm6": (57 * 10**12, "lazy", 6),
}
PARTS = {"A": ["full12", "no_fill", "stop_Rm3"], "B": ["lazy12", "stop_Rm6"]}
WALL_BUDGET_S = 3600.0
CAPS = {"max_vertices": 200_000, "max_total_peel_steps": 1_000_000}
FAMILY_ALPHA = 0.01
PRIMARY = ("lazy12", "full12")
GATE = ("no_fill", "full12")
REPORTED = (("stop_Rm3", "full12"), ("stop_Rm6", "full12"))
SIZE_SELECTED_FRACTION = 0.05
OBS = [f"q_{t}" for t in range(1, T_MAX + 1)] + [f"ds_{s}" for s in range(1, S_MAX + 1)]


def seed_for(arm: str, i: int) -> int:
    return ARMS[arm][0] + R * 10**6 + i


def mutant_context(variant):
    """Install a deliberately wrong lazy rule; returns a restore callable."""
    orig_first, orig_validate = U._CombinatorialMap._first_inner_dart, U._CombinatorialMap._validate
    if variant == "no_fill":
        U._CombinatorialMap._first_inner_dart = lambda self, f, r: None
    else:
        k = int(variant)
        U._CombinatorialMap._first_inner_dart = lambda self, f, r: orig_first(self, f, r - k)
    U._CombinatorialMap._validate = lambda self, r: None

    def restore():
        U._CombinatorialMap._first_inner_dart = orig_first
        U._CombinatorialMap._validate = orig_validate

    return restore


def transport_observables(sample) -> dict:
    q = sample.even_returns(range(1, T_MAX + 1))
    out = {f"q_{t}": float(q[t]) for t in range(1, T_MAX + 1)}
    for s in range(1, S_MAX + 1):
        out[f"ds_{s}"] = float(-2.0 * math.log2(q[2 * s] / q[s]))
    return out


def run_arm(arm: str, deadline: float, n: int = N) -> tuple[list[dict], bool]:
    _, fill, variant = ARMS[arm]
    restore = mutant_context(variant) if variant is not None else None
    rows = []
    try:
        for i in range(n):
            if time.time() > deadline:
                return rows, False
            seed = seed_for(arm, i)
            t = time.time()
            try:
                s = U.sample_uipt_neighborhood(R, seed, fill=fill, **CAPS)
                rows.append({"i": i, "seed": seed, "outcome": "ok", "wall_s": round(time.time() - t, 3),
                             "n_vertices": int(len(s.distances)), **transport_observables(s)})
            except U.UIPTSamplingLimitError as exc:
                rows.append({"i": i, "seed": seed, "outcome": "cap", "wall_s": round(time.time() - t, 3),
                             "error": str(exc)})
    finally:
        if restore is not None:
            restore()
    return rows, True


def _git_head() -> tuple[str, bool]:
    try:
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
        dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], text=True).strip())
        return head, dirty
    except Exception:  # pragma: no cover
        return "unknown", True


def run_part(part: str, out_dir: str, n: int = N) -> dict:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    deadline = t0 + WALL_BUDGET_S
    raw, wall, complete = {}, {}, True
    for arm in PARTS[part]:
        t = time.time()
        rows, done = run_arm(arm, deadline, n)
        raw[arm] = rows
        wall[arm] = round(time.time() - t, 2)
        complete = complete and done
        if not done:
            break
    raw_bytes = json.dumps(raw, sort_keys=True).encode()
    (out / f"raw_rows_{part}.json").write_bytes(raw_bytes)
    head, dirty = _git_head()
    meta = {
        "part": part, "arms": {a: ARMS[a] for a in PARTS[part]}, "n": n, "r": R, "caps": CAPS,
        "wall_budget_s": WALL_BUDGET_S, "complete": complete, "wall_s": wall,
        "raw_sha256": hashlib.sha256(raw_bytes).hexdigest(),
        "sampler_sha256": hashlib.sha256(Path(U.__file__).read_bytes()).hexdigest(),
        "sampler_path": str(Path(U.__file__).resolve()),
        "git_head": head, "worktree_dirty": dirty,
        "python": sys.version.split()[0], "numpy": np.__version__, "platform": platform.platform(),
    }
    (out / f"meta_{part}.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def compare(a_rows: list[dict], b_rows: list[dict]) -> dict:
    res = {}
    a_ok = [r for r in a_rows if r["outcome"] == "ok"]
    b_ok = [r for r in b_rows if r["outcome"] == "ok"]
    for name in OBS:
        a = np.array([r[name] for r in a_ok])
        b = np.array([r[name] for r in b_ok])
        res[f"{name}:mwu"] = float(mannwhitneyu(a, b, alternative="two-sided").pvalue)
        res[f"{name}:ks"] = float(ks_2samp(a, b).pvalue)
    return res


def analyze(out_dir: str, n: int = N) -> dict:
    out = Path(out_dir)
    raw, complete = {}, True
    for part in PARTS:
        meta = json.loads((out / f"meta_{part}.json").read_text())
        complete = complete and meta["complete"]
        raw.update(json.loads((out / f"raw_rows_{part}.json").read_text()))
    counts = {a: len(raw.get(a, [])) for a in ARMS}
    caps = {a: sum(r["outcome"] != "ok" for r in raw.get(a, [])) for a in ARMS}
    complete = complete and all(c == n for c in counts.values())
    threshold = FAMILY_ALPHA / (2 * len(OBS))
    result = {"n": n, "counts": counts, "caps": caps, "threshold": threshold, "complete": complete}
    if not complete:
        result["verdict"] = "INCOMPLETE"
    else:
        primary = compare(raw[PRIMARY[0]], raw[PRIMARY[1]])
        gate = compare(raw[GATE[0]], raw[GATE[1]])
        reported = {f"{a}_vs_{b}": compare(raw[a], raw[b]) for a, b in REPORTED}
        pmin = min(primary.values())
        gmin = min(gate.values())
        result.update({
            "primary": primary, "primary_min_p": pmin, "primary_argmin": min(primary, key=primary.get),
            "gate": gate, "gate_min_p": gmin, "gate_rejected": gmin < threshold,
            "reported": reported,
            "reported_min_p": {k: min(v.values()) for k, v in reported.items()},
            "reported_rejected": {k: min(v.values()) < threshold for k, v in reported.items()},
            "size_selected": any(caps[a] > SIZE_SELECTED_FRACTION * n for a in PRIMARY),
        })
        if not result["gate_rejected"]:
            result["verdict"] = "UNINFORMATIVE"
        elif pmin >= threshold:
            result["verdict"] = "PASS"
        else:
            result["verdict"] = "FAIL"
        ok = {a: [r for r in raw[a] if r["outcome"] == "ok"] for a in ARMS}
        result["descriptive_median"] = {a: {o: float(np.median([r[o] for r in ok[a]])) for o in OBS}
                                        for a in ARMS}
        smd = {}
        for o in OBS:
            x = np.array([r[o] for r in ok["lazy12"]])
            y = np.array([r[o] for r in ok["full12"]])
            sd = math.sqrt((x.var(ddof=1) + y.var(ddof=1)) / 2)
            smd[o] = float((x.mean() - y.mean()) / sd) if sd > 0 else 0.0
        result["descriptive_smd_lazy_minus_full"] = smd
    text = json.dumps(result, indent=1, sort_keys=True)
    (out / "result.json").write_text(text)
    return result


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "run":
        print(json.dumps(run_part(sys.argv[2], sys.argv[3]), indent=1))
    elif cmd == "analyze":
        r = analyze(sys.argv[2])
        print(r["verdict"], r.get("primary_min_p"), r.get("gate_min_p"))
    else:
        raise SystemExit(__doc__)
