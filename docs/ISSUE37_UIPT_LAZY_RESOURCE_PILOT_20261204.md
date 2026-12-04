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

## Results (numerical observations)

Executed 2026-12-04 08:15–08:29 UTC on code revision a6930d6 (protocol commit; sampler identical to main a1def7b), 2-vCPU sandbox, Python 3.13.18, NumPy 2.5.3. Artifacts: `docs/experiments/2026-12-04-uipt-lazy-resource-pilot/{lazy,full}/` (manifest, per-radius rows) and `{lazy,full}_summary.json`. The manifests show `worktree_dirty: true` only because the untracked output directory itself existed during the run; no tracked file differed from a6930d6. Exactly the frozen configuration was run; nothing was re-run or dropped. Total compute ≈ 14 min.

| R | mode | attempted (stop) | ok | caps | timeouts | failure CP95 upper | wall median / p90 / max (s) | V median / max (ok) | peak RSS (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| 12 | lazy | 24 (n_max) | 24 | 0 | 0 | 0.14 | 0.62 / 5.0 / 21.0 | 4692 / 19517 | 192 |
| 12 | full | 24 (n_max) | 22 | 2 | 0 | 0.27 | 0.67 / 5.9 / 13.0 | 6955 / 18906 | 195 |
| 16 | lazy | 19 (wall) | 11 | 8 | 0 | 0.67 | 3.1 / 19.6 / 44.6 | 5726 / 18521 | 185 |
| 16 | full | 24 (n_max) | 10 | 14 | 0 | 0.78 | 2.7 / 8.8 / 15.8 | 13388 / 18133 | 187 |
| 20 | lazy | 19 (wall) | 7 | 12 | 0 | 0.84 | 4.3 / 15.4 / 28.4 | 11725 / 19238 | 193 |
| 20 | full | 20 (wall) | 1 | 19 | 0 | 1.00 | 3.5 / 14.2 / 30.0 | 9557 / 9557 | 163 |
| 24 | lazy | 24 (n_max) | 4 | 20 | 0 | 0.95 | 2.9 / 9.5 / 11.1 | 12042 / 16230 | 178 |
| 24 | full | 24 (n_max) | 3 | 21 | 0 | 0.97 | 3.1 / 6.3 / 14.8 | 19018 / 19941 | 186 |

- **Every** failure was `vertex budget exceeded` (`max_vertices = 20000`). No step-budget, boundary-parameter or timeout failures occurred. The largest boundary parameters seen were m = 1253 (UIPT kernel) and m = 646 (free kernel), far below the cap of 5000.
- Lazy samples left a median of 373 / 480 / 445 / 648 open holes at R = 12 / 16 / 20 / 24 (ok samples).
- Wall medians for failed samples are short because the vertex cap aborts them early; medians over all attempts therefore understate the cost of a completed sample.
- Paired-by-seed outcome table (lazy, full): R=12: (ok, ok) 22, (ok, cap) 2. R=16: (ok, ok) 6, (ok, cap) 5, (cap, ok) 2, (cap, cap) 6. R=20: (ok, ok) 1, (ok, cap) 6, (cap, cap) 12. R=24: (ok, ok) 1, (ok, cap) 3, (cap, ok) 2, (cap, cap) 18. The two modes consume the random stream differently, so the same seed does **not** couple the two samples; this table is descriptive only.

**Pre-stated decision rule applied.** Operationally feasible at default caps: **R = 12 lazy** (0/24 failures, median 0.62 s) and **R = 12 full** (2/24 = 8.3 % ≤ 10 %, median 0.67 s). **Not feasible: every R ≥ 16 in either mode** (failure fractions 42–95 %).

## Interpretation (hypotheses and engineering conclusions, not scientific results)

- At default caps the binding constraint for R ≥ 16 is the 20,000-vertex budget, in both modes. Lazy filling lowers the failure fraction at R = 16–20 in this small sample, but it does not remove the problem.
- With failure fractions of 40–95 %, any estimate conditioned on "no cap" at R ≥ 16 would be strongly selected towards small balls. Such a conditional law must **not** be used for Issue #37 windows or power. This is the practical form of the PR #105 caveat.
- Raising `max_vertices` is the obvious lever. Peak RSS stayed below 200 MiB, so memory alone does not forbid a cap several times larger, but completed-sample wall time at larger V was not measured here. (Background, not checked here: UIPT ball volume is known to grow like R⁴ in the large-R limit, which would put typical R = 24 balls well above 20,000 vertices. That is consistent with the observed cap rates but was not tested.)
- **Next discriminating engineering step:** a frozen lazy-mode pilot at R = 16 and 20 with a raised vertex cap (e.g. 100,000 or 200,000), measuring the failure fraction and completed-sample wall time, to find the largest R at which the cap failure fraction is ≤ 10 % within a stated per-sample budget.
