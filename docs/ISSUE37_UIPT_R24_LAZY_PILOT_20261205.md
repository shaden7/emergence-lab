# Issue #37 engineering: lazy-mode raised-cap pilot at R = 24 on the fused-validation code (2026-12-05)

**Status:** non-gated engineering pilot. It is **not** an Issue #37 measurement, preregistration of a scientific test, window freeze or power calculation. Issue #37 remains **UNDECIDABLE**. No ball-growth, return-probability or other scientific observable values are recorded or analysed.

## Frozen protocol (committed before execution)

**Question.** PR #108 (`docs/ISSUE37_UIPT_RAISED_CAP_PILOT_20261204.md`) classified lazy mode as operationally feasible at R = 16 and R = 20 with `max_vertices = 200000`, but left R = 24 untested; its stated next step was an R = 24 pilot. Since then PR #111 (main b3aa4d6) removed a duplicated exact prefix-sum pass, which made cold R = 20 samples ≈ 28–40 % faster in four paired runs with byte-identical output. On this code, what are the cap/timeout failure fraction, completed-sample wall time and peak memory of `fill="lazy"` at R = 24 with the PR #108 raised caps?

**Why.** Before any Issue #37 window or power freeze we need the largest exposure radius at which the sampler completes almost all samples within a stated budget (PR #107/#108). R = 24 is the next radius on that grid.

**Code.** Unchanged `scripts/uipt_resource_pilot.py`, `scripts/uipt_resource_pilot_summary.py`, `scripts/uipt_cap_invariance_check.py` and sampler `src/emergence_lab/uipt_peeling.py`, all as on main b3aa4d6. This PR adds only this record and the artifacts.

**Configuration.**
- Mode `fill="lazy"`; radius 24 only, in one fresh child process (cold table cache, default 64 MiB budget; within the process the cache stays warm across seeds, exactly as in PR #108).
- Caps: `max_vertices = 200000`, `max_total_peel_steps = 1000000` (as PR #108); `max_boundary_parameter = 5000` (default). If the boundary or step cap binds, that is reported as a finding, not worked around.
- Seeds `10**12 + 24*10**6 + i`, i = 0, 1, … in order: the excluded pilot namespace and the same seeds as PR #107 lazy R = 24, which enables the control.
- Stop rules: `n_max = 24`; no new seed after `wall_budget = 1500 s`; a sample exceeding `timeout = 300 s` is recorded as **censored** (outcome `timeout`), never dropped. The wall budget is larger than PR #108's 900 s **only** so that the run is likely to reach the control seeds (the last is i = 20); this choice is made before seeing any R = 24 raised-cap data.
- Command: `python scripts/uipt_resource_pilot.py --out <scratch>/lazy --radii 24 --fill lazy --n-max 24 --wall-budget 1500 --timeout 300 --max-vertices 200000 --max-total-peel-steps 1000000`, run from a clean checkout of this protocol commit; output written outside the repository and copied in afterwards.
- Worst-case compute: 1500 + 300 s = 30 min on the 2-vCPU sandbox, sequential. No Lightsail or remote compute. An out-of-memory abort is reported as a failed run with whatever partial output exists and is not silently rerun.

**Control (validity gate, pre-stated).** Caps only abort a sample and never consume randomness. The 4 seeds that were `ok` in PR #107 lazy at R = 24 at default caps (i = 7, 10, 19, 20) must reproduce identical structural fields here: `python scripts/uipt_cap_invariance_check.py docs/experiments/2026-12-04-uipt-lazy-resource-pilot/lazy <new lazy dir>`. Any mismatch invalidates the run. If the wall budget stops the run before at least 2 of these seeds are attempted, the control is **insufficient** and the classification below is *undetermined (control)*. (PR #107 ran on pre-fusion code; equality here also re-checks PR #111's byte identity at R = 24.)

**Reported quantities** (via `uipt_resource_pilot_summary.py` plus raw rows): attempted, ok, failures by reason, timeouts; Clopper–Pearson 95 % upper bound on the failure fraction (caps + timeouts); wall median / p90 / max over all attempts and over ok samples; vertex median / p90 / max (ok); maximum boundary parameters; peak RSS; exact-table time share; cross-table against PR #107 lazy R = 24.

**Pre-stated engineering decision rule (same as PR #108).** R = 24 is *operationally feasible at the raised caps* iff (a) ≥ 12 seeds attempted; (b) failures (caps + timeouts) ≤ 10 % of attempts; (c) median wall of ok samples ≤ 60 s; (d) control passes. If (a) fails because of the wall budget, the classification is *undetermined (budget)*. The label only guides the choice of radii and caps for a later frozen design; it says nothing about the UIPT law or Issue #37.

**Interpretation limits stated in advance.**
- Wall times are single-sandbox and indicative only; sandbox variation between sessions has been ≥ 10–35 % (PR #109–#111 reviews).
- No comparison of wall times with PR #108 is a controlled A/B: the code (PR #111) and the session differ.
- With ≤ 24 seeds a "feasible" label still allows a true failure rate well above 10 % (see the CP bound).
- Lazy/full law equivalence remains a hypothesis (distributional support only at R ≤ 5, PR #105); not tested here.
- A failure fraction at a raised cap is not a statement about the UIPT ball-volume law.

## Results (numerical observations)

**Run details.** Executed 2026-12-05 12:51:43–13:17 UTC on protocol commit b0b8aae (`worktree_dirty: false` in the manifest), exactly the frozen command. Platform: 2-vCPU sandbox, Python 3.13.18, NumPy 2.5.3. Artifacts in `docs/experiments/2026-12-05-uipt-r24-lazy-pilot/`: `lazy/` (manifest, `radius_24.json` raw rows), `lazy_summary.json` (summary script), `cap_invariance_control.json`, `lazy_log.txt`. Nothing was re-run or dropped; total compute ≈ 25 min.

**Control: PASS, sufficient.** The wall budget stopped the run after 17 seeds (i = 0…16), so 2 of the 4 baseline-ok seeds (i = 7, 10) were attempted; both reproduced every structural field exactly, 0 mismatches. (i = 19, 20 were not reached.)

| R | attempted (stop) | ok | caps | timeouts | failure CP95 upper | wall median / p90 / max, all (s) | ok-only wall median / p90 / max (s) | V median / p90 / max (ok) | max m (UIPT / free) | peak RSS (MiB) | radius wall (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 24 | 17 (wall_budget) | 13 | 0 | 4 | 0.50 | 13.2 / ≥ 300 / ≥ 300 (censored) | 10.0 / 68.0 / 104.6 | 35,703 / 75,394 / 95,527 | 2476 / 875 | 488 | 1519 |

- **Every failure is a timeout; no cap bound.** Largest completed sample: 95,527 vertices (48 % of the raised cap) and 273,809 peel steps (27 %); steps per vertex ≤ 2.93. The boundary cap (5000) was not reached.
- **The timeouts are the large-boundary samples.** The 4 timed-out seeds (i = 1, 8, 13, 16) had reached UIPT boundary parameters m = 2168, 2185, 2476 and 1845 when aborted, and spent 93–98 % of their 300 s inside `uipt_transition_probabilities`. No completed sample exceeded m = 1491. The censoring is therefore strongly size-selected, as PR #107 warned for caps.
- Exact UIPT tables took 84 % of summed ok-sample wall time (`uipt_table_s` / wall; `exact_table_frac_ok` including free tables and draws: 0.89).
- The S0 return-kernel cost stayed small: ≤ 0.06 s per sample, operation bound ≤ 1.3 × 10⁷.
- Cross-table against PR #107 lazy R = 24 (default-cap outcome, this outcome): (ok, ok) 2; (cap, ok) 11; (cap, timeout) 4.

**Pre-stated decision rule applied.**

| R | (a) attempted ≥ 12 | (b) failures ≤ 10 % | (c) median ok wall ≤ 60 s | (d) control | Result |
|---|---|---|---|---|---|
| 24 | 17 | **4/17 = 24 %** | 10.0 s | pass (2 seeds) | **not feasible** at the raised caps with a 300 s per-sample timeout |

## Interpretation (engineering conclusions and hypotheses, not scientific results)

- **Engineering conclusion.** On the fused-validation code, R = 24 lazy sampling with a 300 s per-sample budget fails the pre-stated rule: about a quarter of samples (CP95 upper 0.50) time out. The binding resource is not the vertex cap but exact-rational UIPT table construction at large boundary parameter m ≳ 1800. Most samples are cheap (median 10 s), so the cost distribution is extremely heavy-tailed.
- **Consequence for design.** A design at R = 24 that drops timed-out samples would condition on small boundaries, i.e. size-select the law. Within the currently tested budgets, R = 20 (PR #108, 0/24 failures, max m 1799, pre-fusion code) is the largest radius classified feasible.
- **Hypotheses (untested).**
  - With a larger per-sample budget (e.g. 1200 s) the timed-out seeds complete; their completion cost and size are unknown.
  - Per-miss table cost grows superlinearly in m and the 64 MiB LRU budget forces rebuilds at large m (PR #109 saw ≈ 2.2–2.6 rebuilds per table at R = 20); a larger cache budget or a persistent precomputed table store for m ≤ ~2500 could remove most of the tail.
- **Not supported by this pilot:** feasibility at R = 24 under any other budget; any statement about the timed-out samples' sizes beyond the lower bound m at abort; full-mode feasibility; lazy/full law equivalence at R ≥ 6; anything about Issue #37.
- **Next discriminating engineering step.** A frozen tail-completion check: re-run exactly the 4 timed-out seeds (i = 1, 8, 13, 16) at R = 24 with a 1200 s timeout and a 4096 MiB cache budget, recording completion, wall, V, max m and peak RSS. This decides whether R = 24 is feasible at an affordable larger per-sample budget, or whether R = 20 should be frozen as the maximum design radius.
