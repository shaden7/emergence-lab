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

## Results

_Pending execution._
