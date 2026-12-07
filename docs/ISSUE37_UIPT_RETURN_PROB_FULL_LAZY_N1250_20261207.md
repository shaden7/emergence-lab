# Issue #37 engineering control: successor full/lazy cross-check of Q(t) at R = 12, N = 1250 (2026-12-07)

**Status:** preregistered sampler-validation control (engineering). It is **not** an Issue #37 measurement, window freeze, power calculation or preregistration. No target seeds or target maps are involved. Issue #37 remains **UNDECIDABLE**.

**Role:** successor of the control in `docs/ISSUE37_UIPT_RETURN_PROB_FULL_LAZY_20261207.md` (PR #119, merged in 9ffcdc6), whose preregistered verdict was **UNINFORMATIVE** because the no_fill gate was not rejected at N = 240. Like PR #119, this is part A of the transport-observable precondition in §3.4 of the design-sampler freeze record (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`). Part B (reference-free lazy20 vs lazy16, s ≤ 7) remains a separate later control.

## Protocol (frozen before execution)

The protocol, `scripts/uipt_return_prob_full_lazy_n1250.py` and `tests/test_uipt_return_prob_full_lazy_n1250.py` are frozen in the commit that adds this file, **before** any arm is run. The sampler module is unchanged: sha256 `58c82f59…134f`, the frozen identity of the freeze record. The PR #119 script stays unchanged.

**Question (unchanged from PR #119).** Do `fill="full"` and `fill="lazy"` at sampling radius R = 12 give the same marginal laws of
- Q(t) = P^{2t}(ρ, ρ) for t = 1 … 10, and
- d_s(s) = −2 log2(Q(2s)/Q(s)) for s = 1 … 5?

**What differs from PR #119, and nothing else.** A test (`test_identical_analysis_and_sampling_code_to_pr119_script`) checks that everything from `seed_for` onwards is byte-identical to the PR #119 script. Only these constants change:
- N = 1250 per arm (was 240);
- fresh namespaces 58e12, 59e12, 60e12;
- the stop_Rm3 / stop_Rm6 reported mutants are dropped (their PR #119 SMDs, ≤ 0.13 SD, are out of reach even at N = 1250, and they would cost about 40 CPU-min);
- the parts are split as A = {full12} and B = {lazy12, no_fill};
- the wall budget is 5400 s per part (was 3600 s).

**Arms.** Caps `max_vertices = 200000` and `max_total_peel_steps = 1000000` in every arm. Seed = base + 12·10^6 + i, i < 1250.

| arm | namespace | sampler | role |
|---|---|---|---|
| full12 | 58e12 | `fill="full"`, R = 12 | reference |
| lazy12 | 59e12 | `fill="lazy"`, R = 12 | design sampler |
| no_fill | 60e12 | lazy, holes never peeled; validation disabled | **gate** (must be rejected) |

**Tests (unchanged).** For each of the 15 observables q_1 … q_10 and ds_1 … ds_5, a two-sided Mann–Whitney U test and a two-sample KS test: 30 tests per comparison.
- **Primary:** lazy12 vs full12. Bonferroni family α = 0.01, so the per-test threshold is 3.33e-4.
- **Gate:** no_fill vs full12 must have min p below the same threshold. Otherwise the verdict is UNINFORMATIVE.

**Verdict rule (unchanged except N and budget).**
- INCOMPLETE if a part exhausts its 5400 s wall budget or any arm has fewer than 1250 rows.
- UNINFORMATIVE if the gate is not rejected.
- PASS if no primary test is below the threshold.
- FAIL otherwise. A FAIL reopens the design-sampler freeze (§6.2).
- Capped rows are recorded and excluded from the tests. More than 5 % caps in a primary arm labels the result **size-selected**.

**Sample size rationale (from the PR #119 pilot only; its seeds are not reused).**
- In PR #119 the largest no_fill SMD was 0.31 SD, but it was the post-hoc maximum of 15 observables at an SMD standard error of about 0.09. The later-pass review (review #6215745405) therefore expected a winner's-curse-corrected true shift of about 0.2 SD.
- With the normal approximation, Mann–Whitney efficiency 3/π, two-sided α = 3.33e-4 and power 0.9, a 0.2 SD shift needs about 1250 per arm.
- So the gate is expected, but not guaranteed, to be rejected. If the true no_fill shift is below about 0.2 SD, the verdict can again be UNINFORMATIVE. That outcome would itself be informative: it would show that marginal Q(t) tests cannot validate the sampler at any affordable N.
- Equivalently, a PASS would exclude lazy/full marginal shifts of roughly ≥ 0.2 SD (at 90 % power per observable). It would not exclude smaller shifts.

**Not adopted:** the review's alternative, a frozen multivariate statistic. Keeping the PR #119 family unchanged makes this a pure sample-size successor. A multivariate statistic remains an option for a later control.

**Execution plan.** Two concurrent processes in the 2-vCPU sandbox, as in PR #119; no Lightsail or remote compute. Expected wall times, scaled linearly from the PR #119 arm walls (which were measured under the same two-process concurrency):
- part A (full12): 652 s × 1250/240 ≈ 3400 s;
- part B: lazy12 419 s × 1250/240 ≈ 2180 s, plus no_fill 316 s × 1250/240 ≈ 1650 s, total ≈ 3830 s.

The 5400 s budget gives about 40 % headroom over the larger estimate. PR #119 saw heavy-tailed per-sample times (max 45 s), but over 1250 samples the sum is dominated by the mean. No cost probe is run: the PR #119 walls are the cost model.

**Namespaces.** 58e12–60e12 lie inside the k ≤ 99 range that freeze record §3.3 reserves for non-gated engineering work. They are therefore excluded from any Issue #37 window selection, fitting, power or target inventory.

**What PASS would mean.** No detectable difference between the full and lazy modes in the marginal laws of Q(t), t ≤ 10, and d_s(s), s ≤ 5, at R = 12 with N = 1250, on a design shown to detect no_fill. It would satisfy freeze record §3.4 part A.
- It would not be a proof of law equivalence.
- It would not test the joint law (B1).
- It would say nothing about half-times above 10 or slope points above 5. Those need part B and leave B9 open.

## Results

### Execution status (recorded before any test statistic was computed)

- Executed 2026-12-07 08:42–10:12 UTC on protocol commit 4d2d29e (`git_head` in both metas). The sampler sha256 was `58c82f59…` in both.
  - `worktree_dirty: true` only because the untracked output directory existed; no tracked file differed.
- Exact-head CI on 4d2d29e: both `test` check runs completed-success.
- Platform: 2-vCPU sandbox, Python 3.13.18, two concurrent processes. No Lightsail or remote compute.
- Artifacts are in `docs/experiments/2026-12-07-uipt-return-prob-full-lazy-n1250/`:
  - `raw_rows_A.json` (sha256 `93b327b400e8…`) and `raw_rows_B.json` (`76ce12e32346…`), both matching their metas;
  - `meta_{A,B}.json` and the logs.

| part | complete | wall (s) | peak RSS (MiB) | rows | caps |
|---|---|---|---|---|---|
| A | yes | full12 4259 | 819 | 1250 | 5 (0.4 %) |
| B | **no** (budget exhausted) | lazy12 2827, no_fill 2576 | 260 | lazy12 1250, no_fill **1232** | 0 / 0 |

- Per-sample wall time, median / p90 / max:
  - full12: 1.06 / 7.0 / 221 s;
  - lazy12: 0.80 / 5.6 / 72 s;
  - no_fill: 0.49 / 4.8 / 55 s.
- **The cost model failed.** Actual walls were 25 % (full12), 30 % (lazy12) and 56 % (no_fill) above the linear scaling of the PR #119 walls. The 40 % headroom therefore did not cover part B. The cause is unknown (sandbox CPU variability or the heavy tail are possible). It is not investigated here.

### Preregistered verdict: **INCOMPLETE**

Part B exhausted its 5400 s budget, and no_fill has 1232 < 1250 rows. Under the frozen rule the verdict is INCOMPLETE. That verdict is final for this preregistration and is not changed by the addendum below. **Section 3.4 part A of the freeze record is not met by this record.**

### Completion addendum (frozen before any test statistic was computed)

No p-value, effect size or other test statistic of this run had been computed when this addendum was committed. Only row counts, caps and wall times had been inspected. The addendum is frozen, together with `scripts/uipt_return_prob_full_lazy_n1250_complete.py`, in the commit that adds this text. Its rules:

1. Generate the 18 missing no_fill rows (i = 1232 … 1249; seeds 60e12 + 12·10^6 + i) with the frozen code path. The run uses the same mutant, caps and observables and has no wall budget (expected under 1 min).
2. As an identity check, first re-generate rows i = 1230 and 1231 and require them to equal the recorded rows except for `wall_s`. If the check fails, the addendum is void and nothing is tested.
3. Run the frozen `analyze()` (unchanged threshold, gate and rules) on the run with no_fill extended by exactly these rows. Report its verdict as the **completion-addendum verdict**.
   - This verdict is a protocol deviation: it is completed after a budget overrun.
   - The rows are deterministic, so completion adds no data choice. The only residual risk is a forking path: the decision to complete was made after the overrun, although before any statistic was seen.
   - A later-pass review decides whether a completion-addendum PASS may be counted towards freeze record §3.4 part A. It is never relabelled as the preregistered verdict.
4. Regardless of outcome, all rows (the original 1232 and the 18 completion rows) are retained and reported.

### Completion-addendum results

**Execution.** Run 2026-12-07 at about 10:13 UTC on addendum commit 3782ecd, in a single process (32 s wall).
- The identity check passed: re-generated rows i = 1230 and 1231 equal the recorded rows except for `wall_s`.
- All 18 completion rows are `ok` (no caps).
- Artifacts:
  - `raw_rows_B_completion.json` (sha256 `d8fc4078e33e…`) and `meta_B_completion.json`;
  - `result.json` (the frozen `analyze()` on the original artifacts, verdict INCOMPLETE; sha256 `1d827c561ac6…`);
  - `result_completion_addendum.json` (the frozen `analyze()` on the completed rows; `9d90fb406d31…`).

**Completion-addendum verdict (protocol deviation; not the preregistered verdict): PASS.** Per-test threshold 3.33e-4; counts 1250 / 1250 / 1250; caps full12 5, lazy12 0, no_fill 0; not size-selected.
- **Gate, no_fill vs full12: rejected.** Min p = 8.6e-10 (Mann–Whitney ds_1); 27 of 30 gate tests are below the threshold.
  - Descriptive robustness check: on the original 1232 no_fill rows, without the completion, the gate min p is also 8.6e-10.
  - The completion rows therefore cannot have produced the gate rejection.
- **Primary, lazy12 vs full12: no rejection.** Min p = 0.020 (KS q_1); next 0.042 (Mann–Whitney q_10) and 0.046 (Mann–Whitney q_9). All are well above the threshold.

### Descriptive observations (computed after the verdicts; not gated)

- **no_fill effect size.** The no_fill − full12 SMDs are 0.17–0.21 SD on q_1 … q_10 and −0.10 to −0.28 SD on ds_1 … ds_5 (largest |SMD| 0.28 on ds_1).
  - This agrees with the winner's-curse correction of PR #119 (0.31 SD post-hoc maximum → about 0.2 SD typical). The sizing was adequate for the gate.
- **lazy12 effect size.** The lazy12 − full12 SMDs are −0.044 to −0.048 SD on every q_t and +0.058 to +0.070 SD on every ds_s.
  - The 15 observables are strongly correlated, so this is essentially one common direction, not 15 independent signals.
  - It is about 3–4× smaller than the no_fill shift and is not significant (marginal min p 0.02 before any multiplicity correction).
  - **Hypothesis-level caveat:** a systematic lazy/full shift of about 0.05–0.07 SD is not excluded by this design. N = 1250 has about 90 % power per observable only for shifts of about 0.2 SD or more.
- **Between-map variance.** In full12, CV(q_10) = 0.75 and SD(ds_5) = 0.63. This is consistent with PR #119 (0.80 / 0.61) and confirms the large per-map spread flagged as a warning for Issue #37 map-level power.

### Interpretation and status

- **Preregistered verdict: INCOMPLETE.** This record alone does not satisfy freeze record §3.4 part A.
- **Completion-addendum verdict: PASS.** It holds on a design whose no_fill gate was rejected with a wide margin (8.6e-10 vs 3.33e-4, also without the completion rows).
  - If a later-pass review accepts the addendum, §3.4 part A can be counted as met **in the scoped sense**: no detectable lazy/full difference in the marginal laws of Q(t), t ≤ 10, and d_s(s), s ≤ 5, at R = 12, at a sensitivity of about 0.2 SD.
  - It is not a proof of law equivalence.
  - It does not test the joint law (B1).
  - It does not cover t > 10, s > 5 (part B and B9).
- **Lazy/full Q-law equivalence remains a hypothesis.** Issue #37 remains **UNDECIDABLE**.
- **Cost lesson.** Walls exceeded the linearly scaled PR #119 walls by 25–56 %. Future budgets should add at least about 100 % headroom, or split into more parts.
