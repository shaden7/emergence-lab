# Issue #37 engineering: sizing analysis for freeze §3.4 part B (Q(t) reference-free check), from existing R = 12 artifacts (2026-12-07)

**Status:** this is a planning analysis for engineering. It draws **no new maps** and uses no Issue #37 namespace. It is **not** an Issue #37 measurement, preregistration, window freeze or power calculation, and it changes no verdict of PR #119 or PR #120. Issue #37 remains **UNDECIDABLE**.

**Purpose.** Before preregistering part B of freeze record §3.4 (lazy20 vs lazy16, Q(s) for s ≤ 7), choose the test statistic and N.
- PR #120 needed N = 1250 per arm for the marginal Q family to detect the no_fill gate at R = 12.
- From the PR #116 cost record, lazy R = 20 maps cost about 42 s each and lazy R = 16 about 12.5 s. Applying N = 1250 to all part-B arms would therefore cost about **22 CPU-hours**, roughly 7–8 Director runs.
- This record asks whether a different, frozen statistic gives the same gate power at a fraction of that N.

## Inputs (merged engineering artifacts; already analysed)

- PR #120 (`docs/experiments/2026-12-07-uipt-return-prob-full-lazy-n1250/`): full12 (1245 ok), lazy12 (1250), no_fill (1250, including the 18 completion rows).
- PR #119 (`docs/experiments/2026-12-07-uipt-return-prob-full-lazy/`): full12 (239 ok), no_fill, stop_Rm3 and stop_Rm6 (240 each).
- The sha256 of every input file is recorded in `sizing.json`.
- Observables are the 15 used in PR #119 and PR #120: q_1 … q_10 and ds_1 … ds_5.

## Statistics compared

All statistics are two-sided and are evaluated at α = 0.01.

| name | definition |
|---|---|
| **marginal** | The PR #119/#120 family: Mann–Whitney and KS per observable, 30 tests, Bonferroni. |
| **hotelling** | Hotelling T² on the **pooled ranks** of all 15 observables, with the F approximation. This is one test. |
| **composite** | Mann–Whitney on each map's mean pooled rank, computed separately over q_1..q_10 and over ds_1..ds_5. Two tests, Bonferroni. |

**Method.**
- **Power:** subsample n maps per arm **without replacement**, with 400 replicates and seed 20261207.
  - A first version resampled with replacement. It was discarded because duplicate rows inflate multi-df statistics (by roughly p·n/N for T²).
  - Subsampling without replacement under-disperses as n approaches N, so only n ≤ about N/4 is fully trustworthy.
- **Type-I rate:** take disjoint random halves of full12, which is a true null.
- **Code:** `scripts/uipt_return_prob_partb_sizing.py`, tested by `tests/test_uipt_return_prob_partb_sizing.py`.
- **Output:** `docs/experiments/2026-12-07-uipt-qt-partb-sizing/sizing.json` (sha256 `e13931fe…11fa`).
- **Run environment:** the 2-vCPU sandbox, about 2 min.

## Numerical observations

**Full-sample p-values.** These are descriptive and post hoc; none of them is a preregistered test.

| comparison | marginal | hotelling | composite |
|---|---|---|---|
| PR #120 lazy12 vs full12 (N ≈ 1250) | 0.59 | 0.40 | 0.14 |
| PR #120 no_fill vs full12 (N ≈ 1250) | 2.6e-8 | **8.0e-62** | 6.4e-8 |
| PR #119 no_fill vs full12 (N = 240, independent seeds) | 0.019 | **4.0e-10** | 1.6e-3 |
| PR #119 stop_Rm6 vs full12 (N = 240) | 1.0 | 0.052 | 0.40 |
| PR #119 stop_Rm3 vs full12 (N = 240) | 1.0 | 0.67 | 1.0 |

**Type-I rate** from full12 halves, as a rejection rate at α = 0.01 with 400 replicates (standard error about 0.005):

| n per arm | marginal | hotelling | composite |
|---|---|---|---|
| 200 | 0.0025 | 0.0075 | 0.005 |
| 300 | 0.000 | 0.015 | 0.0075 |
| 600 | 0.005 | 0.0025 | 0.015 |

**Power against no_fill** (subsampled from PR #120):

| n per arm | marginal | hotelling | composite |
|---|---|---|---|
| 200 | 0.25 | **0.985** | 0.36 |
| 300 | 0.39 | **1.00** | 0.53 |
| 400 | 0.59 | 1.00 | 0.71 |
| 600 | 0.90 | 1.00 | 0.95 |

Observed-effect power against lazy12 stays at or below 0.03 for every statistic and every n. That is the same as the null rate within error. It is post hoc, and it degenerates near n = N.

## Interpretation (hypothesis level)

**1. The marginal family was the bottleneck, not N.**
- The rank-Hotelling statistic rejects no_fill at **N = 240 on the independent PR #119 seeds** (p = 4e-10). Under the frozen marginal family, those same seeds gave the UNINFORMATIVE verdict.
- Its estimated power against no_fill at n = 200 is about 0.99, against 0.25 for the marginal family.
- Its type-I rate is consistent with nominal.
- A plausible reading: no_fill changes the **shape** of the Q curve, a low-variance direction across t. The marginals, by contrast, are dominated by one large common mode, the per-map overall return level (CV(q_10) ≈ 0.75). T² weights directions by the inverse covariance. This reading is unverified.

**2. The post-hoc multivariate statistics do not contradict the PR #120 PASS.** Lazy12 vs full12 at N ≈ 1250 gives hotelling p = 0.40 and composite p = 0.14. These are descriptive checks; the PASS rests on the frozen marginal family only.

**3. The subtle mutants remain undetected at N = 240.** stop_Rm6 reaches hotelling p = 0.052 and stop_Rm3 reaches 0.67. A no_fill-type gate detects gross filling errors, not small boundary-local ones. Q(t) tests stay **weak against boundary-local errors**, and part B must state that limit.

**4. Limits of the sizing evidence.**
- Every input is at R = 12 with t ≤ 10.
- Part B uses R = 16 vs 20, t ≤ 14 and 21 observables (q_1..q_14, ds_1..ds_7). Power there is **not measured**; this record only extrapolates to it.
- With 21 observables, the T² F approximation needs n well above 21 per arm; n ≥ 300 satisfies this.

## Recommendation for the part-B preregistration (proposed, not frozen)

- **Statistic.**
  - Primary and gate: a single rank-Hotelling T² on (q_1..q_14, ds_1..ds_7) at α = 0.01.
  - Calibrate it with a **permutation p-value**, for example 2000 permutations, rather than relying only on the F approximation.
  - Report the marginal family alongside it as a descriptive output, not a gating one.
- **Arms.**
  - lazy16 against lazy20 restricted to the radius-16 half-kernel.
  - Gate: no_fill at R = 16 against lazy20. It must be rejected; otherwise the verdict is UNINFORMATIVE.
  - Optional reported mutant: stop_Rm3 at R = 16.
  - Use fresh namespaces k ≤ 99 that no earlier record has used (61e12 and up).
- **N.** About 400 per arm. This gives margin over the about 0.99 power seen at n = 200 for the R = 12 no_fill effect, to cover the unknown change at R = 16/20.
- **Cost.** Expected about 400 × (42 + 12.5 + about 11) s ≈ 7.3 CPU-hours (no_fill cost at R = 16 is assumed to be about 0.9 × lazy16, as at R = 12). Run it as a restartable, chunked execution in the style of PR #116, with no peeking, ≥ 100 % wall headroom per Director run and sandbox compute only. That is about 2–4 Director runs instead of about 7–8.
- **Validity check.** Even at N = 400, part B **cannot** certify the absence of shifts of about 0.05 SD. This matches part A, which also did not exclude them.
