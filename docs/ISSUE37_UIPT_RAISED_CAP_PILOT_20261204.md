# Issue #37 engineering: lazy-mode raised-vertex-cap pilot at R = 16, 20 (2026-12-04)

**Status:** non-gated engineering pilot. It is **not** an Issue #37 measurement, preregistration of a scientific test, window freeze or power calculation. Issue #37 remains **UNDECIDABLE**. No ball-growth, return-probability or other scientific observable values are recorded or analysed.

## Frozen protocol (committed before execution)

**Question.** The paired full/lazy pilot (PR #107, `docs/ISSUE37_UIPT_LAZY_RESOURCE_PILOT_20261204.md`) found that at the default `max_vertices = 20000` every R ≥ 16 is infeasible, and that all failures were the vertex cap. If `fill="lazy"` runs at R = 16 and R = 20 with the vertex cap raised tenfold, what are the cap-failure fraction, the completed-sample wall time and the peak memory?

**Why.** Before any Issue #37 window or power freeze, we need to know the largest exposure radius at which the sampler completes almost all samples within a stated budget. A law conditioned on "no cap" at a high failure fraction would be size-selected (PR #107).

**Code.** `scripts/uipt_resource_pilot.py` gains opt-in `--max-vertices` / `--max-total-peel-steps`. When they are not given, nothing is passed to the sampler, so the defaults and behaviour are unchanged. The effective caps are written to the manifest and per-radius summary. `scripts/uipt_cap_invariance_check.py` is the control below. The sampler `src/emergence_lab/uipt_peeling.py` is unchanged from main a773f0d.

**Configuration.**
- Mode: `fill="lazy"` only. It had the lower failure fraction in PR #107; full mode is not run here.
- Radii: 16, 20, each in its own fresh child process.
- Caps:
  - `max_vertices = 200000`, 10× the default.
  - `max_total_peel_steps = 1000000`, 10× the default. PR #107 ok samples had total_peel_steps / n_vertices ≤ 3.0, so the step cap should not bind before the vertex cap.
  - `max_boundary_parameter = 5000`, the default, left unchanged. If the boundary cap becomes binding, that is reported as a finding and not worked around in this run.
- Seeds: `10**12 + R*10**6 + i`, i = 0, 1, … in order. This is the same excluded pilot namespace and the same seeds as PR #107 lazy, which makes the invariance control possible.
- Stop rules per R:
  - at most `n_max = 24` seeds;
  - no new seed is started after `wall_budget = 900 s`;
  - a sample exceeding `timeout = 300 s` is recorded as **censored** (outcome `timeout`) and never dropped.
- Worst-case compute: 2 × (900 + 300) s = 40 min on the 2-vCPU sandbox, sequential, single process. No Lightsail or remote compute. If the sandbox runs out of memory, the radius is reported as failed, with whatever partial output exists, and is not silently rerun.

**Control (validity gate, pre-stated).** Caps only abort a sample and never consume randomness. Every seed that was `ok` in PR #107 lazy at default caps must therefore reproduce identical structural fields under the raised caps: vertices, edges, triangles, peel and fill steps, boundary length and open holes. At R = 16 that is 11 seeds and at R = 20 it is 7, among those attempted here. The check is `python scripts/uipt_cap_invariance_check.py docs/experiments/2026-12-04-uipt-lazy-resource-pilot/lazy <new lazy dir>`. **Any mismatch invalidates the run** and indicates a sampler or harness bug.

**Reported quantities** (per R, via `scripts/uipt_resource_pilot_summary.py` plus the raw rows):
- attempted, ok, failures by reason, timeouts;
- Clopper–Pearson 95 % upper bound on the failure fraction (caps + timeouts);
- wall-time median / p90 / max over all attempts and over ok samples only;
- vertex median / p90 / max (ok samples);
- maximum boundary parameters; peak RSS;
- outcome cross-table against PR #107 lazy for the same seeds.

**Pre-stated engineering decision rule.** R is *operationally feasible at the raised caps* iff all of the following hold:
- (a) at least 12 seeds were attempted;
- (b) failures (caps + timeouts) ≤ 10 % of attempts;
- (c) the median wall time of ok samples is ≤ 60 s;
- (d) the control passes.

If (a) fails because the wall budget stopped the run early, the classification is *undetermined (budget)*, not feasible. The classification only guides the choice of radii and caps for a later frozen design. It says nothing about the UIPT law or Issue #37.

**Interpretation limits stated in advance.**
- Wall times are single-sandbox and indicative only.
- With ≤ 24 seeds a "feasible" label still allows a true failure rate well above 10 % (see the CP bound). Any design built on it must re-measure its own cap rate.
- Lazy/full law equivalence remains a hypothesis, supported distributionally only at R ≤ 5 (PR #105). This pilot does not test it.
- The failure fraction at a raised cap is not a statement about the UIPT ball-volume law. Any comparison with known volume growth is background only.

## Results (numerical observations)

**Run details**
- Executed 2026-12-04 20:45:46–21:09 UTC on code revision 1f86889 (the protocol commit), with `worktree_dirty: false`. Output was written outside the repository and copied in afterwards.
- Platform: 2-vCPU sandbox, 8 GiB RAM, Python 3.13.18, NumPy 2.5.3.
- Artifacts are in `docs/experiments/2026-12-04-uipt-raised-cap-pilot/`: `lazy/` (manifest, per-radius rows), `lazy_summary.json` (summary script), `cap_invariance_control.json` and `lazy_log.txt`.
- Exactly the frozen configuration was run; nothing was re-run or dropped. Total compute was ≈ 23 min.

**Manifest note:** at 1f86889 the manifest field `sampler_caps` was still hard-coded to the sampler *defaults*. The effective overrides for this run are in the manifest's `caps` field and in each per-radius summary: `max_vertices = 200000` and `max_total_peel_steps = 1000000`. The follow-up commit in this PR makes `sampler_caps` list the effective caps. This changes no sampling code.

**Control: PASS.** All 11 (R = 16) and 7 (R = 20) seeds that were `ok` in PR #107 at default caps reproduced every structural field exactly under the raised caps, with 0 mismatches (`cap_invariance_control.json`).

| R | attempted (stop) | ok | caps | timeouts | failure CP95 upper | wall median / p90 / max (s) | V median / p90 / max | max m (UIPT / free) | peak RSS (MiB) | radius wall (s) |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 24 (n_max) | 24 | 0 | 0 | 0.14 | 3.6 / 32.0 / 90.1 | 15,192 / 30,496 / 35,742 | 1572 / 391 | 271 | 333 |
| 20 | 24 (n_max) | 24 | 0 | 0 | 0.14 | 13.1 / 153.6 / 256.2 | 23,669 / 57,324 / 78,405 | 1799 / 650 | 424 | 1070 |

Wall times are over all attempts; since every attempt was ok, they equal the ok-only values. The p90 values use NumPy linear interpolation, as in `uipt_resource_pilot_summary.py`.

- The R = 20 radius wall of 1070 s exceeds the 900 s budget. This follows the frozen stop rule: the 24th seed started before 900 s and was allowed to finish, so stop = `n_max`.
- The largest sample used 78,405 vertices (39 % of the raised cap) and 218,612 peel steps (22 %). Steps per vertex stayed ≤ 2.93.
- The largest boundary parameter, m = 1799, stayed well below the unchanged cap of 5000. No cap of any kind was reached.
- **The cost is dominated by exact-rational UIPT transition tables.** Time inside all exact-rational table work (`uipt_transition_probabilities` + free tables + exact draws; `exact_table_frac_ok` in `lazy_summary.json`) was 93 % (R = 16) and 96 % (R = 20) of ok-sample wall time; `uipt_transition_probabilities` alone was 90 % and 94 % (ratio of summed times; corrected attribution in the later-pass review). Each slow sample, from 130 to 256 s, spent ≥ 94 % of its time there and had m ≥ 1340. Each radius ran in a fresh process with a cold in-process table cache.
- The S0 return-kernel cost stayed small: ≤ 0.04 s per sample, with an operation bound ≤ 8.9 × 10⁶.
- Lazy samples left a median of 1106 (R = 16) and 1460 (R = 20) open holes.

**Cross-table against PR #107 lazy (same seeds)**, as (default-cap outcome, raised-cap outcome):

| R | (ok, ok) | (cap, ok) | (not attempted, ok) |
|---|---|---|---|
| 16 | 11 | 8 | 5 |
| 20 | 7 | 12 | 5 |

The seeds that had failed at the 20,000-vertex cap completed at the raised cap with the following vertex counts:
- R = 16: 20,089 to 35,742;
- R = 20: 20,802 to 78,405.

**Descriptive illustration of the PR #107 size-selection caveat.** The median V of ok samples rises from 5,726 to 15,192 at R = 16 and from 11,725 to 23,669 at R = 20 when nothing is censored. The R = 20 PR #107 lazy value came from only 7 ok samples. This is a statement about conditioning on the cap, not about the UIPT volume law.

**Pre-stated decision rule applied.**

| R | (a) attempted ≥ 12 | (b) failures ≤ 10 % | (c) median ok wall ≤ 60 s | (d) control | Result |
|---|---|---|---|---|---|
| 16 | 24 | 0/24 | 3.6 s | pass | **feasible** at raised caps |
| 20 | 24 | 0/24 | 13.1 s | pass | **feasible** at raised caps |

Caveat from the protocol: 0/24 failures still allows a true failure rate of up to 14 % (CP95). The R = 20 tail is heavy: p90 is 154 s and the maximum is 256 s, close to the 300 s timeout.

## Interpretation (engineering conclusions and hypotheses, not scientific results)

- **Engineering conclusion.** With `max_vertices = 200000` and the step cap scaled to match, lazy mode completed every attempted sample at R = 16 and R = 20 in this pilot. This removes the vertex cap as the binding constraint observed in PR #107. The binding resource at R = 20 is now **wall time in the tail**, and it is driven by exact-rational UIPT tables at large boundary parameter m (≈ 1300–1800).
- **Hypothesis (untested).** A persistent, cross-process cache of exact UIPT transition tables, or a warm-cache design that runs many seeds per process, would remove most of the tail cost. In this run each radius started cold. The per-sample cost of a warm-cache run was not measured.
- **Not supported by this pilot:**
  - feasibility at R = 24 or above;
  - feasibility in `fill="full"` mode;
  - any failure-rate guarantee better than the CP bound;
  - lazy/full law equivalence at R ≥ 6.
- **Next discriminating engineering step.** Run a frozen lazy-mode pilot at R = 24 (and possibly 28) with the raised caps. It should either run many seeds per warm process or measure the table-cache effect explicitly, recording the cold-versus-warm per-sample wall time. The aim is to find the largest R that is feasible within a stated per-sample budget before any Issue #37 window or power freeze.
