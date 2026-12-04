# Issue #37 engineering: paired full vs lazy resource pilot at R = 12–24 (2026-12-04)

**Status:** non-gated engineering pilot. It is **not** an Issue #37 measurement, preregistration of a scientific test, window freeze or power calculation. Issue #37 remains **UNDECIDABLE**. No ball-growth, return-probability or other scientific observable values are recorded or analysed.

## Frozen protocol (committed before execution)

**Question.** At the sampler's default engineering caps (`max_vertices=20000`, `max_total_peel_steps=100000`, `max_boundary_parameter=5000`), how do cost and failure (cap or timeout) behave for `fill="lazy"` at exposure radii R = 12–24, and how do per-mode failure rates compare with `fill="full"` on the **same seeds**?

**Why.** PR #105 recorded that cap firing differs by mode, so laws conditioned on "no cap" may differ at large R. Before any window or power freeze, the per-mode cap rates and the radius range where lazy mode is operationally usable must be known.

**Code.** `scripts/uipt_resource_pilot.py` (merged 2026-11-30 protocol) with one opt-in addition: `--fill {full,lazy}` (default `full`, unchanged behaviour). Lazy rows additionally record `open_holes`. Sampler: `src/emergence_lab/uipt_peeling.py` as merged in a1def7b (PR #106).

**Configuration.**
- Radii: 12, 16, 20, 24. Each radius runs in its own fresh child process (clean peak RSS, cold table cache).
- Modes: lazy first (primary), then full, as two separate invocations with separate output directories.
- Seeds: `10**12 + R*10**6 + i`, i = 0, 1, … in order. This is the 2026-11-30 pilot namespace, which is already excluded from every gated inventory. The same seeds are used for both modes, so outcomes are paired by seed. For R = 12 the full-mode seeds i < 13 and the lazy seeds i < 16 were already used by earlier cost pilots; that is acceptable for a cost-only pilot.
- Stop rules per (R, mode): at most `n_max = 24` seeds; no new seed is started after `wall_budget = 120 s`; a sample exceeding `timeout = 60 s` is recorded as **censored** (outcome `timeout`), never dropped.
- Worst-case compute: 8 × (120 + 60) s ≈ 24 min on the 2-vCPU sandbox, sequential, single process. No Lightsail or remote compute.

**Reported quantities** (via `scripts/uipt_resource_pilot_summary.py`, per R and mode): attempted, ok, cap failures by reason, timeouts, Clopper–Pearson 95 % upper bound on the failure rate (caps + timeouts), wall median / p90 / max (lower bounds when timeouts occur), vertices median / p90 / max, max boundary parameters, peak RSS. Additionally, for seeds attempted in both modes, the paired outcome cross-table.

**Pre-stated engineering decision rule.** A (R, mode) pair is called *operationally feasible at default caps* iff (a) at least 12 seeds were attempted, (b) failures (caps + timeouts) ≤ 10 % of attempts, and (c) median wall time ≤ 10 s. This classification only guides the choice of radii for a later frozen design; it says nothing about the UIPT law or Issue #37.

**Interpretation limits stated in advance.**
- Wall times are single-sandbox and indicative only.
- A failure-rate difference between modes on ≤ 24 seeds is descriptive; no hypothesis test is planned.
- If lazy mode is feasible where full mode is not, the lazy/full law-equivalence hypothesis is still only supported distributionally at R ≤ 5 (PR #105). Extending that support to large R would need its own frozen control.

## Results

Pending execution (to be added in the same PR after the run, with code revision and artifacts).
