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

_To be filled after execution; nothing below this line exists yet._
