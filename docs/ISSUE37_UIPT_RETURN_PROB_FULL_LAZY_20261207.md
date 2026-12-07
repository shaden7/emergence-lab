# Issue #37 engineering control: full/lazy cross-check of the return probability Q(t) at R = 12 (2026-12-07)

**Status:** preregistered sampler-validation control (engineering). It is **not** an Issue #37 measurement, window freeze, power calculation or preregistration. No target seeds or target maps are involved. Issue #37 remains **UNDECIDABLE**.

**Role:** part A of the transport-observable precondition in §3.4 of the design-sampler freeze record (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`, merged in a8755d7). That record lists blind spot B2: no control so far compared Q(s) between sampler modes. Part B (reference-free lazy20 vs lazy16, slope points s ≤ 7) is a separate later control. This record covers part A only.

## Protocol (frozen before execution)

The protocol, `scripts/uipt_return_prob_full_lazy.py` and `tests/test_uipt_return_prob_full_lazy.py` are frozen in the commit that adds this file, **before** any arm is run. The sampler module is unchanged: sha256 `58c82f59…134f`, the frozen identity of the freeze record.

**Question.** Do `fill="full"` and `fill="lazy"` at sampling radius R = 12 give the same law of the transport observables?
- Q(t) = P^{2t}(ρ, ρ) for t = 1 … 10 (`even_returns`, which is valid for t < R);
- the dyadic slopes d_s(s) = −2 log2(Q(2s)/Q(s)) for s = 1 … 5 (exposure 2s + 1 ≤ 12).

**Arms.** N = 240 per arm. Caps are `max_vertices = 200000` and `max_total_peel_steps = 1000000` in every arm. Seed = base + 12·10^6 + i, i < 240. Fresh namespaces:

| arm | namespace | sampler | role |
|---|---|---|---|
| full12 | 53e12 | `fill="full"`, R = 12 | reference |
| lazy12 | 54e12 | `fill="lazy"`, R = 12 | design sampler |
| no_fill | 55e12 | lazy, holes never peeled; validation disabled | **gate** (must be rejected) |
| stop_Rm3 | 56e12 | lazy, holes peeled only while touching distance < R − 3 | power indication (reported) |
| stop_Rm6 | 57e12 | lazy, holes peeled only while touching distance < R − 6 | power indication (reported) |

The mutants are not valid samplers.

**Tests.** For each of the 15 observables q_1 … q_10 and ds_1 … ds_5, a two-sided Mann–Whitney U test and a two-sample KS test, giving 30 tests per comparison.
- **Primary:** lazy12 vs full12; Bonferroni family α = 0.01, so the per-test threshold is 3.33e-4.
- **Gate:** no_fill vs full12 must have min p below the same threshold. Otherwise the verdict is UNINFORMATIVE.
- **Reported, not gated:** stop_Rm3 vs full12 and stop_Rm6 vs full12.

**Verdict rule.**
- INCOMPLETE if a part exhausts its 3600 s wall budget or any arm has fewer than 240 rows.
- UNINFORMATIVE if the gate is not rejected.
- PASS if no primary test is below the threshold.
- FAIL otherwise. A FAIL reopens the design-sampler freeze (§6.2).
- Capped rows are recorded and excluded from the tests, so the comparison is between laws conditioned on no cap. More than 5 % caps in a primary arm labels the result **size-selected**.

**Execution plan.** Two concurrent processes in the 2-vCPU sandbox: part A runs full12, no_fill, stop_Rm3; part B runs lazy12, stop_Rm6. No Lightsail or remote compute. Expected wall time is about 15–25 min per part, from PR #115 (full12 about 1000 s and lazy12 about 1000 s at N = 240) and a cost probe. The even-returns computation adds under 10 ms per sample.

**Cost probe (pre-execution, excluded):** one seed each with i = 999999 in namespaces 53e12, 54e12, 55e12, 56e12 and 57e12. These indices are outside every arm (i < 240) and were only used to time the code paths. No observable from the probe enters any test.

**Namespaces.** 53e12–57e12 are added to the excluded non-gated list of the freeze record §3.3.

**What PASS would mean.** There would be no detectable difference between full and lazy modes in the marginal laws of Q(t), t ≤ 10, and d_s(s), s ≤ 5, at R = 12 with N = 240.
- It would not be a proof of law equivalence.
- It would not test the joint law (B1).
- It would say nothing about half-times above 10 or slope points above 5. Those need part B and leave B9.
- At N = 240 only marginal shifts of roughly ≥ 0.35–0.4 SD are likely to be detected after Bonferroni.

## Results

### Execution and provenance

- Executed 2026-12-07 00:52–01:17 UTC on protocol commit 9597936.
  - `git_head` 9597936 in both `meta_*.json`.
  - The sampler sha256 was `58c82f59…` in both.
  - `worktree_dirty: true` only because the untracked output directory itself already existed. No tracked file differed (`git status --porcelain` listed only that directory).
- Each part ran as a one-line `runpy` wrapper so that peak RSS could be printed. No arguments or code paths were otherwise changed. The two parts ran concurrently.
- Platform: 2-vCPU sandbox, Python 3.13.18.
- Exact-head CI on 9597936: push 47725282260 and PR 47725353999, both completed-success.
- Artifacts are in `docs/experiments/2026-12-07-uipt-return-prob-full-lazy/`:
  - `raw_rows_A.json` (sha256 `d295bd77b783…`) and `raw_rows_B.json` (`50e20725afee…`);
  - `meta_{A,B}.json`, `result.json` (`b105133b1ece…`) and the logs.
- Nothing was re-run or dropped.

| part | complete | wall (s) | peak RSS (MiB) | caps |
|---|---|---|---|---|
| A | yes | full12 652, no_fill 316, stop_Rm3 481 | 708 | full12 1/240 (vertex cap), others 0 |
| B | yes | lazy12 419, stop_Rm6 339 | 258 | 0 / 0 |

Per-sample wall time, median / p90 / max: full12 0.8 / 7.2 / 42 s; lazy12 0.7 / 3.7 / 45 s. The single full12 cap is 0.4 %, so the result is not size-selected.

### Preregistered verdict: **UNINFORMATIVE**

- **Primary, lazy12 vs full12:** no rejection. Min p = 0.18 (Mann–Whitney on ds_5); the next smallest were 0.20 (KS ds_4) and 0.24 (Mann–Whitney ds_4). Threshold 3.33e-4.
- **Gate, no_fill vs full12: not rejected.** Min p = 6.3e-4 (Mann–Whitney ds_5); next 9.8e-4 (Mann–Whitney ds_4). Both are above the threshold. Under the frozen rule, the design did **not** show power, so the primary non-rejection carries **no** evidential weight for lazy/full equivalence of Q.
- **Reported, stop_Rm3 / stop_Rm6 vs full12:** min p 0.089 and 0.099. Not rejected.

**Section 3.4 part A of the freeze record is therefore not met.** It neither passed nor failed. The freeze is not reopened (no FAIL), but the transport precondition for a windows/power preregistration remains **open**.

### Descriptive observations (computed after the verdict; not gated; planning only)

- **Effect sizes.** The largest absolute standardised mean difference against full12 over the 15 observables was:
  - no_fill: 0.31 SD (ds_1);
  - stop_Rm6: 0.13 SD (q_5);
  - stop_Rm3: 0.08 SD (q_5);
  - lazy12: 0.14 SD (ds_5), with lazy12 − full12 SMD in [−0.08, 0.14] across all 15 observables.

  Even never filling the holes moves the marginal laws of Q(t) and d_s(s) by only about 0.3 SD. The reason is the large between-map variance: in full12, the coefficient of variation of q_10 is 0.80 and the SD of ds_5 is 0.61.
- **Interpretation (hypothesis).** Root-local return probabilities at t ≤ 10 are dominated by the near-root structure and by between-map fluctuation. The hole-filling errors these mutants introduce sit mostly beyond the walk's typical range. So marginal two-sample tests on Q are a **low-power** sampler check, much weaker than the ball-shell observables of A6/A7, where the `stop_Rm1` gates were rejected at p ≤ 1e-29.
- **Implied sample sizes (normal approximation with Mann–Whitney efficiency 3/π; two-sided α = 3.33e-4; power 0.9).** These are rough planning numbers, not a power analysis:
  - a 0.3 SD shift needs about 550 maps per arm;
  - 0.25 SD needs about 800;
  - 0.2 SD needs about 1250;
  - 0.1 SD needs about 5000.

  At the measured costs, full12 and lazy12 at N = 1000 each would take about 45 min and 30 min of single-core wall time. That is affordable in the sandbox, so a successor control is feasible.
- **Relevance beyond sampler validation (hypothesis, for the later pilot).** A per-map SD of about 0.6 in d_s(5) at R = 12 suggests that the between-map variance of the UIPT transport channel is large. That is a warning for the Issue #37 map-level power planning (design memo §4.2), not a measurement of it.

### Next step for §3.4 part A

A **successor preregistration** is needed. This record's verdict stays UNINFORMATIVE; the successor does not retest these seeds.
- Use fresh namespaces.
- Set N from the planning numbers above. For example, N = 1000 per arm would detect about 0.22 SD shifts, so the no_fill gate (about 0.31 SD) would be expected to be rejected.
- Keep a no_fill gate, and preferably a subtler gated mutant.
- Optionally add a multivariate statistic on the whole (q_1 … q_10) vector, frozen in advance.

These descriptive sizes come from this run's seeds. They may set N for the successor (pilot use), but those seeds must not be reused for its tests.
