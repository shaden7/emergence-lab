"""Preregistered calibration of a reference-free lazy-mode consistency check (Issue #37 engineering).

FROZEN before execution (see docs/ISSUE37_UIPT_LAZY_RADIUS_CONSISTENCY_20261206.md).

Idea: if fill="lazy" is correct, a lazy sample at a larger radius R' > R,
restricted to radius R, has the same law of the radius-R observables as a lazy
sample at radius R (and as a full sample at R). This needs no full-mode
reference, so it can later be applied where full mode is unaffordable
(R = 16 vs R' = 20). Before relying on it there, it is calibrated here at
R = 12, R' = 16, where the full reference still exists.

Arms (fresh namespaces, never used before), caps max_vertices = 200000,
max_total_peel_steps = 1000000 in every arm, N = 240 per arm:
  full12    namespace 36e12   fill="full", radius 12
  lazy12    namespace 37e12   fill="lazy", radius 12
  lazy16    namespace 38e12   fill="lazy", radius 16, observables at radius 12
  stop_Rm1  namespace 39e12   radius 12, lazy with holes peeled only while
                              touching distance < 11 (frozen R <= 4 helper;
                              validation disabled; not a valid sampler)
Observables at radius R = 12 (same definition as PR #114): n_r, r = 1..12,
  ball_R, deg_root, E_in, maxdeg_in (16 observables).
Tests per comparison and observable: chi-square homogeneity (frozen helper)
  and two-sided Mann-Whitney U, i.e. 32 tests per comparison.
Primary comparisons: lazy16 vs lazy12 (the reference-free check), lazy16 vs
  full12, lazy12 vs full12; 96 primary tests, Bonferroni family alpha 0.01.
Gate (power of the reference-free design): stop_Rm1 vs lazy16 MUST be
  rejected at the same per-test threshold, otherwise UNINFORMATIVE.
  stop_Rm1 vs full12 is reported as well (not a gate).
Stop rule: per-part wall budget; if exhausted no new seed is started and the
  verdict is INCOMPLETE. Caps are recorded per arm; with caps the comparison
  is of laws conditioned on no cap. Seeds in namespaces 36e12-39e12 are
  excluded from any Issue #37 gated inventory.

Usage:
  python scripts/uipt_lazy_radius_consistency.py run <part> <out_dir>
      parts: A (full12, lazy12, stop_Rm1), B1 (lazy16 i < 120), B2 (lazy16 i >= 120)
  python scripts/uipt_lazy_radius_consistency.py analyze <out_dir>
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import platform
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from scipy.stats import mannwhitneyu

from emergence_lab import uipt_peeling as U

_HERE = Path(__file__).resolve().parent
_FROZEN = _HERE / "uipt_lazy_holes_equivalence.py"
_spec = importlib.util.spec_from_file_location("_frozen_r4_equivalence", _FROZEN)
_frozen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_frozen)
chi2_test = _frozen.chi2_test
wrong_lazy_context = _frozen.wrong_lazy_context

_MIDR = _HERE / "uipt_lazy_full_equivalence_midr.py"
_spec2 = importlib.util.spec_from_file_location("_midr_observables", _MIDR)
_midr = importlib.util.module_from_spec(_spec2)
_spec2.loader.exec_module(_midr)
observables = _midr.observables

R_OBS = 12
N = 240
# arm -> (namespace, sampling radius, fill)
ARMS = {
    "full12": (36 * 10**12, 12, "full"),
    "lazy12": (37 * 10**12, 12, "lazy"),
    "lazy16": (38 * 10**12, 16, "lazy"),
    "stop_Rm1": (39 * 10**12, 12, "lazy"),
}
# part -> list of (arm, i_start, i_stop)
PARTS = {
    "A": [("full12", 0, N), ("lazy12", 0, N), ("stop_Rm1", 0, N)],
    "B1": [("lazy16", 0, N // 2)],
    "B2": [("lazy16", N // 2, N)],
}
WALL_BUDGET_S = 3600.0
CAPS = {"max_vertices": 200_000, "max_total_peel_steps": 1_000_000}
FAMILY_ALPHA = 0.01
PRIMARY = (("lazy16", "lazy12"), ("lazy16", "full12"), ("lazy12", "full12"))
GATE = ("stop_Rm1", "lazy16")
REPORTED = (("stop_Rm1", "full12"),)


def seed_for(arm: str, i: int) -> int:
    base, radius, _ = ARMS[arm]
    return base + radius * 10**6 + i


def run_rows(arm: str, start: int, stop: int, deadline: float) -> tuple[list[dict], bool]:
    _, radius, fill = ARMS[arm]
    rows = []
    for i in range(start, stop):
        if time.time() > deadline:
            return rows, False
        seed = seed_for(arm, i)
        t = time.time()
        try:
            s = U.sample_uipt_neighborhood(radius, seed, fill=fill, **CAPS)
            rows.append({"i": i, "seed": seed, "outcome": "ok", "wall_s": round(time.time() - t, 3),
                         **observables(s, R_OBS)})
        except U.UIPTSamplingLimitError as exc:
            rows.append({"i": i, "seed": seed, "outcome": "cap", "wall_s": round(time.time() - t, 3),
                         "error": str(exc)})
    return rows, True


def run_part(part: str, out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    deadline = t0 + WALL_BUDGET_S
    raw, wall, complete = {}, {}, True
    for arm, start, stop in PARTS[part]:
        t = time.time()
        if arm == "stop_Rm1":
            restore = wrong_lazy_context(arm)
            try:
                rows, done = run_rows(arm, start, stop, deadline)
            finally:
                restore()
        else:
            rows, done = run_rows(arm, start, stop, deadline)
        raw[arm] = rows
        wall[arm] = round(time.time() - t, 2)
        complete = complete and done
        if not done:
            break
    raw_bytes = json.dumps(raw, sort_keys=True).encode()
    (out / f"raw_rows_{part}.json").write_bytes(raw_bytes)
    meta = {
        "part": part, "plan": PARTS[part], "arms": ARMS, "n": N, "r_obs": R_OBS, "caps": CAPS,
        "wall_budget_s": WALL_BUDGET_S, "complete": complete, "wall_s": wall,
        "total_wall_s": round(time.time() - t0, 1),
        "raw_rows_sha256": hashlib.sha256(raw_bytes).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "frozen_helper_sha256": hashlib.sha256(_FROZEN.read_bytes()).hexdigest(),
        "midr_observables_sha256": hashlib.sha256(_MIDR.read_bytes()).hexdigest(),
        "sampler_path": U.__file__,
        "sampler_sha256": hashlib.sha256(Path(U.__file__).read_bytes()).hexdigest(),
        "git_head": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True,
                                   cwd=_HERE).stdout.strip(),
        "worktree_dirty": bool(subprocess.run(["git", "status", "--porcelain"], capture_output=True,
                                              text=True, cwd=_HERE).stdout.strip()),
        "python": sys.version, "numpy": np.__version__, "platform": platform.platform(),
    }
    (out / f"meta_{part}.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    print(json.dumps({k: meta[k] for k in ("part", "complete", "wall_s", "total_wall_s")}))


def compare(rows_a: list[dict], rows_b: list[dict]) -> dict:
    ok_a = [r for r in rows_a if r["outcome"] == "ok"]
    ok_b = [r for r in rows_b if r["outcome"] == "ok"]
    keys = [k for k in ok_a[0] if k not in {"i", "seed", "outcome", "wall_s"}]
    tests = {}
    for k in keys:
        xa, xb = [r[k] for r in ok_a], [r[k] for r in ok_b]
        tests[f"chi2:{k}"] = chi2_test(xa, xb, ordered=True)
        mw = mannwhitneyu(xa, xb, alternative="two-sided")
        tests[f"mwu:{k}"] = {"stat": float(mw.statistic), "p": float(mw.pvalue)}
    return tests


def analyze(out_dir: str) -> dict:
    out = Path(out_dir)
    rows = {arm: [] for arm in ARMS}
    complete = True
    for part, plan in PARTS.items():
        meta = json.loads((out / f"meta_{part}.json").read_text())
        raw_bytes = (out / f"raw_rows_{part}.json").read_bytes()
        if hashlib.sha256(raw_bytes).hexdigest() != meta["raw_rows_sha256"]:
            raise ValueError(f"raw rows of {part} do not match their recorded sha256")
        raw = json.loads(raw_bytes)
        complete = complete and meta["complete"]
        for arm, start, stop in plan:
            got = raw.get(arm, [])
            complete = complete and [r["i"] for r in got] == list(range(start, stop))
            rows[arm].extend(got)
    result = {"family_alpha": FAMILY_ALPHA, "complete": complete,
              "caps": {a: sum(r["outcome"] != "ok" for r in v) for a, v in rows.items()},
              "n_rows": {a: len(v) for a, v in rows.items()}}
    if not complete:
        result["verdict"] = "INCOMPLETE"
        return result
    result["primary"] = {f"{a}_vs_{b}": compare(rows[a], rows[b]) for a, b in PRIMARY}
    result["gate"] = {f"{GATE[0]}_vs_{GATE[1]}": compare(rows[GATE[0]], rows[GATE[1]])}
    result["reported"] = {f"{a}_vs_{b}": compare(rows[a], rows[b]) for a, b in REPORTED}
    n_tests = sum(len(v) for v in result["primary"].values())
    threshold = FAMILY_ALPHA / n_tests
    result["n_primary_tests"] = n_tests
    result["bonferroni_threshold"] = threshold
    flat = [(f"{c}/{name}", t["p"]) for c, v in result["primary"].items() for name, t in v.items()]
    result["primary_min_p"] = min(p for _, p in flat)
    result["primary_min_test"] = min(flat, key=lambda x: x[1])[0]
    result["primary_min_p_by_comparison"] = {c: min(t["p"] for t in v.values())
                                             for c, v in result["primary"].items()}
    result["primary_rejections"] = [name for name, p in flat if p < threshold]
    gate_min = min(t["p"] for v in result["gate"].values() for t in v.values())
    result["gate_min_p"] = gate_min
    result["reported_min_p"] = {c: min(t["p"] for t in v.values()) for c, v in result["reported"].items()}
    result["verdict"] = ("UNINFORMATIVE" if gate_min >= threshold else
                         "PASS" if result["primary_min_p"] >= threshold else "FAIL")
    return result


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "run":
        run_part(sys.argv[2], sys.argv[3])
    elif len(sys.argv) >= 3 and sys.argv[1] == "analyze":
        res = analyze(sys.argv[2])
        (Path(sys.argv[2]) / "result.json").write_text(json.dumps(res, indent=1, sort_keys=True))
        print(json.dumps({k: res.get(k) for k in ("verdict", "primary_min_p", "primary_min_test",
                                                  "primary_min_p_by_comparison", "bonferroni_threshold",
                                                  "gate_min_p", "reported_min_p", "caps", "complete")},
                         indent=1))
    else:
        raise SystemExit(__doc__)
