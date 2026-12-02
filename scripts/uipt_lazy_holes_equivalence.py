"""Preregistered distributional control: lazy vs full finite-hole filling (Issue #37 engineering).

FROZEN before execution (see docs/ISSUE37_UIPT_LAZY_HOLES_20261202.md).

Question: does fill="lazy" reproduce the law of the radius-R local observables
of the merged fill="full" Type-II UIPT sampler?

Observables (all determined once every open face has distance >= R):
  n_r for r=1..R (vertices at distance r), deg_root, E_in (edge count with
  multiplicity among edges with an endpoint at distance <= R-1), and the
  R=2 joint signature (deg_root, sorted degrees of distance-1 vertices, n_2).
Arms: full and lazy, independent fresh seed namespaces, N per radius.
Tests: chi-square homogeneity per observable (ordered categories accumulated
until the pooled count reaches 10; the joint signature pooled by frequency)
plus a two-sided Mann-Whitney U per scalar observable. Bonferroni with family
alpha 0.01 over all primary tests (the same threshold is applied to controls).
Verdict: PASS if the minimum primary p >= threshold, FAIL otherwise; but
UNINFORMATIVE if the no_fill control is not rejected at both R=2 and R=3.
Power (negative) controls, validation disabled, R=2,3 only:
  no_fill   - holes are never peeled (gross error); MUST be rejected at R=2 and R=3,
              otherwise the primary comparison is declared uninformative.
  stop_Rm1  - holes peeled only while touching distance < R-1 (subtle error);
              rejection is reported as a power indication, not a gate.
Budget: sequential, one process, <= 15 min wall time; cap failures recorded.
"""
from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.stats import chi2_contingency, mannwhitneyu

from emergence_lab import uipt_peeling as U

RADII = (2, 3, 4)
N = {2: 3000, 3: 3000, 4: 1500}
NAMESPACE = {"full": 8 * 10**12, "lazy": 9 * 10**12, "no_fill": 11 * 10**12, "stop_Rm1": 12 * 10**12}
FAMILY_ALPHA = 0.01
MIN_BIN = 10


def seed_for(arm: str, radius: int, i: int) -> int:
    return NAMESPACE[arm] + radius * 10**6 + i


def observables(sample, radius: int) -> dict:
    d = np.asarray(sample.distances)
    origin, twin = sample.dart_origin, sample.dart_twin
    edges = [(int(origin[k]), int(sample.dart_target[k])) for k in range(len(origin)) if k < twin[k]]
    deg = Counter()
    e_in = 0
    for a, b in edges:
        deg[a] += 1
        deg[b] += 1
        if d[a] <= radius - 1 or d[b] <= radius - 1:
            e_in += 1
    out = {f"n_{r}": int((d == r).sum()) for r in range(1, radius + 1)}
    out["deg_root"] = deg[sample.root]
    out["E_in"] = e_in
    if radius == 2:
        d1 = sorted(deg[v] for v in np.flatnonzero(d == 1))
        out["joint"] = repr((deg[sample.root], tuple(d1), out["n_2"]))
    return out


def run_arm(arm: str, radius: int, n: int) -> list[dict]:
    rows = []
    for i in range(n):
        seed = seed_for(arm, radius, i)
        try:
            if arm == "full":
                s = U.sample_uipt_neighborhood(radius, seed)
            else:
                s = U.sample_uipt_neighborhood(radius, seed, fill="lazy")
            rows.append({"i": i, "seed": seed, "outcome": "ok", **observables(s, radius)})
        except U.UIPTSamplingLimitError as exc:
            rows.append({"i": i, "seed": seed, "outcome": "cap", "error": str(exc)})
    return rows


def chi2_test(a: list, b: list, ordered: bool) -> dict:
    ca, cb = Counter(a), Counter(b)
    keys = sorted(set(ca) | set(cb)) if ordered else sorted(set(ca) | set(cb), key=lambda k: -(ca[k] + cb[k]))
    bins, cur = [], [0, 0]
    for k in keys:
        cur = [cur[0] + ca[k], cur[1] + cb[k]]
        if sum(cur) >= MIN_BIN:
            bins.append(cur)
            cur = [0, 0]
    if sum(cur):
        if bins:
            bins[-1] = [bins[-1][0] + cur[0], bins[-1][1] + cur[1]]
        else:
            bins.append(cur)
    if len(bins) < 2:
        return {"bins": len(bins), "p": 1.0, "stat": 0.0}
    stat, p, dof, _ = chi2_contingency(np.array(bins).T)
    return {"bins": len(bins), "dof": int(dof), "stat": float(stat), "p": float(p)}


def compare(rows_a, rows_b, radius):
    ok_a = [r for r in rows_a if r["outcome"] == "ok"]
    ok_b = [r for r in rows_b if r["outcome"] == "ok"]
    keys = [k for k in ok_a[0] if k not in {"i", "seed", "outcome"}]
    tests = {}
    for k in keys:
        xa, xb = [r[k] for r in ok_a], [r[k] for r in ok_b]
        tests[f"chi2:{k}"] = chi2_test(xa, xb, ordered=(k != "joint"))
        if k != "joint":
            mw = mannwhitneyu(xa, xb, alternative="two-sided")
            tests[f"mwu:{k}"] = {"stat": float(mw.statistic), "p": float(mw.pvalue)}
    return tests


def wrong_lazy_context(variant: str):
    orig_first, orig_validate = U._CombinatorialMap._first_inner_dart, U._CombinatorialMap._validate
    if variant == "no_fill":
        U._CombinatorialMap._first_inner_dart = lambda self, f, r: None
    else:
        U._CombinatorialMap._first_inner_dart = lambda self, f, r: orig_first(self, f, r - 1)
    U._CombinatorialMap._validate = lambda self, r: None
    return lambda: (setattr(U._CombinatorialMap, "_first_inner_dart", orig_first),
                    setattr(U._CombinatorialMap, "_validate", orig_validate))


def main(out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    result = {"radii": list(RADII), "N": N, "namespace": NAMESPACE, "family_alpha": FAMILY_ALPHA,
              "min_bin": MIN_BIN, "primary": {}, "power_control": {}, "caps": {}, "wall_s": {}}
    raw = {}
    for radius in RADII:
        t = time.time()
        full = run_arm("full", radius, N[radius])
        lazy = run_arm("lazy", radius, N[radius])
        raw[f"full_R{radius}"], raw[f"lazy_R{radius}"] = full, lazy
        result["caps"][f"R{radius}"] = {arm: sum(r["outcome"] != "ok" for r in rows)
                                        for arm, rows in (("full", full), ("lazy", lazy))}
        result["primary"][f"R{radius}"] = compare(full, lazy, radius)
        result["wall_s"][f"R{radius}"] = round(time.time() - t, 2)
    for variant in ("no_fill", "stop_Rm1"):
        for radius in (2, 3):
            restore = wrong_lazy_context(variant)
            try:
                wrong = run_arm(variant, radius, N[radius])
            finally:
                restore()
            raw[f"{variant}_R{radius}"] = wrong
            result["power_control"][f"{variant}_R{radius}"] = compare(raw[f"full_R{radius}"], wrong, radius)
    n_tests = sum(len(v) for v in result["primary"].values())
    threshold = FAMILY_ALPHA / n_tests
    result["n_primary_tests"] = n_tests
    result["bonferroni_threshold"] = threshold
    result["primary_min_p"] = min(t["p"] for v in result["primary"].values() for t in v.values())
    result["power_control_rejected"] = {k: min(t["p"] for t in v.values()) < threshold
                                        for k, v in result["power_control"].items()}
    gross_detected = all(result["power_control_rejected"][f"no_fill_R{r}"] for r in (2, 3))
    result["verdict"] = ("UNINFORMATIVE" if not gross_detected else
                         "PASS" if result["primary_min_p"] >= threshold else "FAIL")
    result["total_wall_s"] = round(time.time() - t0, 1)
    script = Path(__file__).read_bytes()
    result["manifest"] = {
        "script_sha256": hashlib.sha256(script).hexdigest(),
        "git_head": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
        "python": sys.version, "numpy": np.__version__, "platform": platform.platform(),
    }
    raw_bytes = json.dumps(raw, sort_keys=True).encode()
    (out / "raw_rows.json").write_bytes(raw_bytes)
    result["manifest"]["raw_rows_sha256"] = hashlib.sha256(raw_bytes).hexdigest()
    (out / "result.json").write_text(json.dumps(result, indent=1, sort_keys=True))
    print(json.dumps({k: result[k] for k in ("primary_min_p", "bonferroni_threshold", "verdict",
                                              "power_control_rejected", "caps", "total_wall_s")}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "docs/experiments/2026-12-02-uipt-lazy-holes")
