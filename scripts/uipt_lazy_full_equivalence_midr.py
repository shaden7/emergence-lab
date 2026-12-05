"""Preregistered lazy-vs-full law-equivalence control at intermediate radii (Issue #37 engineering).

FROZEN before execution (see docs/ISSUE37_UIPT_LAZY_FULL_EQUIVALENCE_MIDR_20261205.md).

Question: at R = 8 and R = 10, does fill="lazy" reproduce the law of the
radius-R local observables of the default fill="full" Type-II UIPT sampler?
Distributional support so far covers only R <= 5 (PR #105 and its review).

Observables (all determined once every open face has distance >= R):
  n_r for r = 1..R, ball_R = 1 + sum_r n_r, deg_root, E_in (edge count with
  multiplicity among edges with an endpoint at distance <= R-1) and maxdeg_in
  (largest degree among vertices at distance <= R-1).
Arms: full and lazy, independent fresh seed namespaces 30e12 / 31e12,
  N = 1000 per arm at R = 8 and N = 500 per arm at R = 10; caps raised to
  max_vertices = 200000, max_total_peel_steps = 1000000 in every arm.
Tests: per observable a chi-square homogeneity test (ordered categories
  accumulated until the pooled count reaches 10; helper reused unchanged from
  scripts/uipt_lazy_holes_equivalence.py) plus a two-sided Mann-Whitney U.
  Bonferroni with family alpha 0.01 over all primary tests of both radii.
Power controls at R = 8 (validation disabled; not valid samplers; helper
  reused unchanged from the frozen R <= 4 script):
  no_fill  (namespace 32e12) - holes never peeled; MUST be rejected at R = 8,
           otherwise the verdict is UNINFORMATIVE;
  stop_Rm1 (namespace 33e12) - holes peeled only while touching distance < R-1;
           reported as a power indication, not a gate.
Stop rule: each part runs in its own process with a wall budget; if it is
  exceeded no new seed is started and the radius is reported INCOMPLETE (no
  verdict is drawn from a partial radius). Caps are recorded per arm.
Seeds in namespaces 30e12-33e12 are excluded from any Issue #37 gated
  inventory; their observable values must not be used for Issue #37 window
  selection, fitting or power.

Usage:
  python scripts/uipt_lazy_full_equivalence_midr.py run R8 <out_dir>
  python scripts/uipt_lazy_full_equivalence_midr.py run R10 <out_dir>
  python scripts/uipt_lazy_full_equivalence_midr.py analyze <out_dir>
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import platform
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.stats import mannwhitneyu

from emergence_lab import uipt_peeling as U

_FROZEN = Path(__file__).with_name("uipt_lazy_holes_equivalence.py")
_spec = importlib.util.spec_from_file_location("_frozen_r4_equivalence", _FROZEN)
_frozen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_frozen)
chi2_test = _frozen.chi2_test
wrong_lazy_context = _frozen.wrong_lazy_context

PARTS = {
    "R8": {"radius": 8, "n": 1000, "arms": ("full", "lazy", "no_fill", "stop_Rm1"), "wall_budget_s": 2700.0},
    "R10": {"radius": 10, "n": 500, "arms": ("full", "lazy"), "wall_budget_s": 2700.0},
}
NAMESPACE = {"full": 30 * 10**12, "lazy": 31 * 10**12, "no_fill": 32 * 10**12, "stop_Rm1": 33 * 10**12}
CAPS = {"max_vertices": 200_000, "max_total_peel_steps": 1_000_000}
FAMILY_ALPHA = 0.01


def seed_for(arm: str, radius: int, i: int) -> int:
    return NAMESPACE[arm] + radius * 10**6 + i


def observables(sample, radius: int) -> dict:
    d = np.asarray(sample.distances)
    origin, twin = sample.dart_origin, sample.dart_twin
    deg = Counter()
    e_in = 0
    for k in range(len(origin)):
        if k < twin[k]:
            a, b = int(origin[k]), int(sample.dart_target[k])
            deg[a] += 1
            deg[b] += 1
            if d[a] <= radius - 1 or d[b] <= radius - 1:
                e_in += 1
    out = {f"n_{r}": int((d == r).sum()) for r in range(1, radius + 1)}
    out["ball_R"] = 1 + sum(out[f"n_{r}"] for r in range(1, radius + 1))
    out["deg_root"] = deg[sample.root]
    out["E_in"] = e_in
    out["maxdeg_in"] = max(deg[v] for v in np.flatnonzero(d <= radius - 1))
    return out


def run_arm(arm: str, radius: int, n: int, deadline: float) -> tuple[list[dict], bool]:
    rows = []
    for i in range(n):
        if time.time() > deadline:
            return rows, False
        seed = seed_for(arm, radius, i)
        fill = "full" if arm == "full" else "lazy"
        try:
            s = U.sample_uipt_neighborhood(radius, seed, fill=fill, **CAPS)
            rows.append({"i": i, "seed": seed, "outcome": "ok", **observables(s, radius)})
        except U.UIPTSamplingLimitError as exc:
            rows.append({"i": i, "seed": seed, "outcome": "cap", "error": str(exc)})
    return rows, True


def compare(rows_a: list[dict], rows_b: list[dict]) -> dict:
    ok_a = [r for r in rows_a if r["outcome"] == "ok"]
    ok_b = [r for r in rows_b if r["outcome"] == "ok"]
    keys = [k for k in ok_a[0] if k not in {"i", "seed", "outcome"}]
    tests = {}
    for k in keys:
        xa, xb = [r[k] for r in ok_a], [r[k] for r in ok_b]
        tests[f"chi2:{k}"] = chi2_test(xa, xb, ordered=True)
        mw = mannwhitneyu(xa, xb, alternative="two-sided")
        tests[f"mwu:{k}"] = {"stat": float(mw.statistic), "p": float(mw.pvalue)}
    return tests


def run_part(part: str, out_dir: str) -> None:
    cfg = PARTS[part]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    deadline = t0 + cfg["wall_budget_s"]
    raw, complete, wall = {}, True, {}
    for arm in cfg["arms"]:
        t = time.time()
        if arm in ("no_fill", "stop_Rm1"):
            restore = wrong_lazy_context(arm)
            try:
                rows, done = run_arm(arm, cfg["radius"], cfg["n"], deadline)
            finally:
                restore()
        else:
            rows, done = run_arm(arm, cfg["radius"], cfg["n"], deadline)
        raw[arm] = rows
        wall[arm] = round(time.time() - t, 2)
        complete = complete and done
        if not done:
            break
    raw_bytes = json.dumps(raw, sort_keys=True).encode()
    (out / f"raw_rows_{part}.json").write_bytes(raw_bytes)
    meta = {
        "part": part, "config": cfg, "namespace": NAMESPACE, "caps": CAPS, "complete": complete,
        "wall_s": wall, "total_wall_s": round(time.time() - t0, 1),
        "raw_rows_sha256": hashlib.sha256(raw_bytes).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "frozen_helper_sha256": hashlib.sha256(_FROZEN.read_bytes()).hexdigest(),
        "git_head": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
        "worktree_dirty": bool(subprocess.run(["git", "status", "--porcelain"], capture_output=True,
                                              text=True).stdout.strip()),
        "python": sys.version, "numpy": np.__version__, "platform": platform.platform(),
    }
    (out / f"meta_{part}.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    print(json.dumps({k: meta[k] for k in ("part", "complete", "wall_s", "total_wall_s")}))


def analyze(out_dir: str) -> dict:
    out = Path(out_dir)
    result = {"family_alpha": FAMILY_ALPHA, "primary": {}, "power_control": {}, "caps": {}, "complete": {}}
    raws = {}
    for part, cfg in PARTS.items():
        meta = json.loads((out / f"meta_{part}.json").read_text())
        raw_bytes = (out / f"raw_rows_{part}.json").read_bytes()
        if hashlib.sha256(raw_bytes).hexdigest() != meta["raw_rows_sha256"]:
            raise ValueError(f"raw rows of {part} do not match their recorded sha256")
        raw = json.loads(raw_bytes)
        raws[part] = raw
        result["complete"][part] = meta["complete"] and all(len(raw.get(a, [])) == cfg["n"] for a in cfg["arms"])
        result["caps"][part] = {a: sum(r["outcome"] != "ok" for r in raw.get(a, [])) for a in cfg["arms"]}
        if result["complete"][part]:
            result["primary"][part] = compare(raw["full"], raw["lazy"])
    for arm in ("no_fill", "stop_Rm1"):
        if result["complete"]["R8"]:
            result["power_control"][f"{arm}_R8"] = compare(raws["R8"]["full"], raws["R8"][arm])
    if not all(result["complete"].values()):
        result["verdict"] = "INCOMPLETE"
        return result
    n_tests = sum(len(v) for v in result["primary"].values())
    threshold = FAMILY_ALPHA / n_tests
    result["n_primary_tests"] = n_tests
    result["bonferroni_threshold"] = threshold
    flat = [(f"{part}/{name}", t["p"]) for part, v in result["primary"].items() for name, t in v.items()]
    result["primary_min_p"] = min(p for _, p in flat)
    result["primary_min_test"] = min(flat, key=lambda x: x[1])[0]
    result["primary_rejections"] = [name for name, p in flat if p < threshold]
    result["power_control_min_p"] = {k: min(t["p"] for t in v.values()) for k, v in result["power_control"].items()}
    result["power_control_rejected"] = {k: p < threshold for k, p in result["power_control_min_p"].items()}
    gross = result["power_control_rejected"]["no_fill_R8"]
    result["verdict"] = ("UNINFORMATIVE" if not gross else
                         "PASS" if result["primary_min_p"] >= threshold else "FAIL")
    return result


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run_part(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "analyze":
        res = analyze(sys.argv[2])
        (Path(sys.argv[2]) / "result.json").write_text(json.dumps(res, indent=1, sort_keys=True))
        print(json.dumps({k: res.get(k) for k in ("verdict", "primary_min_p", "primary_min_test",
                                                  "bonferroni_threshold", "power_control_min_p",
                                                  "caps", "complete")}, indent=1))
    else:
        raise SystemExit(__doc__)
