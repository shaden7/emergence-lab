# Issue #37 — causal-set arm: E7 preregistration (does the E6 d/s curve transport to another cutoff and extrapolate in s?)

**Status:** FROZEN (2026-12-15) by the second later-pass review of PR #149 (PASS, separate session from the author of the draft). `PREREGISTERED = True` in `scripts/causal_set_e7_longrange.py`. No science seed of namespace 15 was drawn before the freeze. Sections 1–7 do not change after merge; results go into new sections. Motivation and the rejected ℓ-ladder design: [E7 design note](ISSUE37_CAUSAL_SET_E7_DESIGN_NOTE_20261215.md) §7.

## 1. Question and hypotheses

**Question.** Is the median path ratio d/s of core–core pairs a function of the absolute separation s alone (ρ = 1), independent of the cutoff ℓ, and does a form fitted to E6 at s < 96 predict it at s ≈ 115–163 without refitting?

All three forms come from a post-hoc look at E6. E6 chose them and is not evidence for them. Parameters are least-squares fits to the mean over the 30 E6 replicates of the window medians, s ∈ [24, 96) ([`posthoc_collapse.json`](experiments/2026-12-14-causal-set-e6-scalefree/posthoc_collapse.json), `forms["s>=24.0"]`).

| form | μ | a | q | role |
|---|---|---|---|---|
| POW: μ + a s^{−q} | 0.780130 | 0.853832 | 0.732928 | primary |
| ABS: μ + a/s | 0.793164 | 1.738128 | 1 | rival (constant offset, design note §1) |
| KPZ: μ + a s^{−2/3} | 0.775276 | 0.727293 | 2/3 | reported; motivated by planar first-passage percolation (FPP) with χ = 1/3 |

In planar FPP the non-random fluctuation E T(0, x) − μ(x) is *believed* to be of order |x|^{1/3}, which gives q = 2/3. This is a conjecture; the proved lower bound is only (log |x|)^{1/2−κ} for every κ > 0 ([arXiv:2511.06166](https://arxiv.org/html/2511.06166v1)). [arXiv:1408.4444](https://ar5iv.labs.arxiv.org/html/1408.4444) proves that the rate exponent is ≥ χ, if χ exists and χ ≠ 1/2 (under mixing or association and moment hypotheses). Simulations of Euclidean-length shortest paths on spatial networks report χ ≈ 0.20 and χ ≈ 0.40 for two classes of graph ([arXiv:1906.04314](https://arxiv.org/abs/1906.04314v2)), so 1/3 is not a safe default here. None of these results covers this graph, whose weights are noisy and correlated estimates of length.

**What a pass would mean.** The curve is a property of the weighted graph at discreteness scale, not of ℓ, and a calibration fixed at s < 96 stays accurate to s ≈ 163. That is a *candidate* ingredient for D1(b). It does not pass gate 1 and says nothing about physical spacetime.

## 2. Geometry

One arm `long`: ℓ = 16, T = 16, T_a = 12 (h = 8, E6 margin rule), L = 220, ⟨N⟩ = 774 400, max_elements = ⟨N⟩ + 10σ = 783 201 (below the lean ceiling 800 000). The core margin is 16 (one ℓ, not ℓ/2), so the core side is 188. **20 replicates**, seeds `SeedSequence([20261212, 37, 15, rep])`, rep = 0…19.

ℓ = 16 is below the ESV-safe cutoff ([target-scale note](ISSUE37_CAUSAL_SET_TARGET_SCALE_20261212.md) §2). E7 uses it to test cutoff independence and to reach large s at fixed N. It is not a gate-1 calibration point.

The pipeline is E6's, unchanged: a private instance of the E6 module with a different geometry table, x range and class edges. A test checks that its pair statistics equal those of the reference module on the same points. One engineering constant also differs: the cap on the *descriptive* hop count is 256 instead of 64, because paths at L = 220 can exceed 64 hops (§6a). No hop quantity enters §3 or §4.

## 3. Observables

- Windows of width 4.8 in s (6 fine bins). m_r(k) is the lower median of d/s over core pairs with s ∈ [4.8k, 4.8(k+1)), unreachable pairs counting as +∞. s_k = 1/⟨1/s⟩ in the window, pooled over replicates.
- **Contrast** C_r = mean of m_r(k) over FAR (k = 24…33, s ∈ [115.2, 163.2)) minus the mean over NEAR (k = 8…12, s ∈ [38.4, 62.4)).
- **Level** A_r = mean of m_r(k) over k = 5…12 (s ∈ [24, 62.4)), the overlap with E6.
- Predictions: the same window averages of each form at s_k.
- Interval: [x₍₆₎, x₍₁₅₎] of the 20 replicates (coverage of the population median 0.9586).

## 4. Tests

- **T1 contrast**, for each form: PASS if the interval lies within C_pred ± 0.0015; FAIL if it lies entirely outside; INCONCLUSIVE otherwise. Planning predictions at window centres: POW −0.0258, ABS −0.0225, KPZ −0.0266. POW and ABS differ by 0.0033, so both cannot pass. POW and KPZ differ by 0.0009 and **cannot be separated**; E7 does not measure q = 2/3 against 0.73.
- **T2 level**: the same rule on A against POW ± 0.005.
- **Boundary sensitivity.** T1 is repeated inside the class nearest the slab sides (pair boundary distance b ∈ [16, 24)). If the pooled and class verdicts of a form are PASS and FAIL in either order, that form's verdict becomes INCONCLUSIVE (boundary-limited). The E6 §5a bound B·tv is not used: with tv ≈ 0.30 (value-free geometry) and half of this tolerance it would cap on noise alone.

**Overall verdict, in this order:**
1. Any control fails → **INVALID**.
2. T2 FAIL → **CUTOFF-DEPENDENT**.
3. T1(POW) FAIL → **EXTRAPOLATION-REFUTED**.
4. T1(POW) PASS and T2 PASS → **CURVE-TRANSPORTS**.
5. Otherwise **INCONCLUSIVE**.

The ABS and KPZ verdicts are reported next to it and do not enter it.

**Controls:** 20 status-ok replicates, each rep 0…19 exactly once; exact-weight window medians ≤ 1.02, and no exact d/s < 1 (asserted in-run); pooled top-gate change fraction ≤ 0.01 in every s-bin.

## 5. Power (planning values from seen E6 data)

- Per-replicate SD of the E6 contrast [72, 96) − [38.4, 62.4): 0.0009 / 0.0008 (ℓ = 24), 0.0007 (ℓ = 32). The E7 core area is ≈ 3 times the ℓ = 24 one, but FAR is at larger s, so the SD at E7 is assumed, not known.
- Simulated T1 for POW with Gaussian replicates:

| assumed SD | P(PASS), POW true | P(PASS), KPZ true | P(FAIL), ABS true |
|---|---|---|---|
| 0.0008 | 1.00 | 0.70 | 1.00 |
| 0.0012 | 0.97 | 0.38 | 1.00 |
| 0.0016 | 0.77 | 0.23 | 0.96 |

- Parameter uncertainty of the POW prediction (E6 replicate bootstrap, 95 %): [−0.0263, −0.0251], about ±0.4 TOL_D. Predictions are tested as fixed numbers, so a FAIL refutes these frozen parameters, not every power law.

**Later-pass review checks (2026-12-15, separate session, independent code).**
- The predictions and the interval coverage (0.9586) reproduce. The simulated table reproduces for POW and ABS. The KPZ column comes out slightly higher (0.76 / 0.43 / 0.26), so the separation from KPZ is even weaker than stated.
- The E6 ℓ = 32 arm has the same absolute boundary classes as E7 (16, 24, 32, 48). Applying its class medians to the E7 class fractions of FAR and NEAR (tv 0.307) gives a composition shift of −0.0005 ± 0.0004 (SE) in C. That is a third of TOL_D and not distinguishable from 0. It covers the change of class mix only. A boundary effect that grows with s beyond 96 is not constrained by E6; the class [16, 24) repeat of T1 is the check for it.
- A pass or fail within ≈ 0.0005 of a band edge should therefore be read with that systematic in mind. The verdict rule is unchanged.

## 6. Compute

- **Target scale:** s up to 163 (1.7 times the E6 fit range) at contrast precision ≈ 0.001. N is at the lean ceiling.
- **Batch path:** once-only spec `issue37-e7-longrange-v1` (20 chunks of one replicate, timeout 350 min). Projection from §6a: ≈ 35 job-hours, ≈ 2–2.5 h wall at 20 parallel jobs.
- **Probe result:** §6a.

### 6a. Probe (value-blind, timing namespace, redacted)

Run [49499688982](https://github.com/shaden7/emergence-lab/actions/runs/49499688982), commit 5d42aac, hosted runner (4 vCPU, 16 366 632 KiB):

| N | n_A | core | pairs computed / total | inputs s | witness s | graph s (both weightings) | wall min | peak RSS GB |
|---|---|---|---|---|---|---|---|---|
| 773 059 | 42 554 | 31 023 | 5.28 × 10⁷ / 9.05 × 10⁸ | 359 | 990 | 4879 | 104 | 7.7 |

- Timeout margin 3.4 times (required ≥ 1.5). RAM headroom ≈ 52 % (required ≥ 25 %).
- The element cap binds only beyond +10σ, so no cap hit is expected.
- Earlier attempts, both without any scientific value drawn or seen: 49465526280 (2ae9bda) stopped in the test job on a test-fixture memory problem. 49466615600 (239ee63) stopped after 35 min because E4's cap of 64 on the descriptive hop count was exceeded. The cap is 256 in the private E7 instance (§2).

## 7. Limitations

- E7 changes ℓ and the s range together. A contrast failure with a passing level points at the form, but one arm cannot fully separate the two causes.
- The asymptotic slope μ is an extrapolation and differs by 0.018 between the forms. E7 narrows this; it does not measure μ.
- ρℓ³ is the only dimensionless scale, so "independent of ℓ" here means ℓ ≥ 16, where the cutoff is ≥ 3.6 times the mean hop length.

## 8. Evidence level

Frozen preregistration. Nothing here is an E7 observation. Gate 1 is not passed; Issue #37 is UNDECIDABLE.
