# Issue #37 — causal-set gate 1: proposed finite-region decisions and a non-gated N ≤ 256 boundary measurement

**Status:** design record and non-gated engineering measurement. It **proposes** the still-open finite-region decisions of the [finite-region audit](ISSUE37_CAUSAL_SET_FINITE_REGION_AUDIT_20261127.md) (§3 and §5 item 1). It freezes nothing for a target run and draws no Issue-37 target seeds. Gate 1 of the [calibration/power memo](ISSUE37_CALIBRATION_POWER_DESIGN_20261128.md) §5 is **not** passed by this record. Issue #37 remains **UNDECIDABLE**.

Sections 1–4 were frozen (with the script) before any seed of the §3 namespace was drawn. Section 5 is filled after one execution.

## 1. Question

At the only sizes the exact dense oracle supports (N ≤ 256), how strongly do the slab's side boundary and future boundary t = T affect:
1. the initial antichain (fraction of minimal elements whose past cone leaves the slab sideways);
2. pair-level ESV witnesses (pairs with no common future; pairs whose every minimum-volume witness is side-unsafe);
3. the number of usable central roots?

The answer is meant to (a) check the measurement pipeline against an exact analytic expectation, and (b) give the numbers needed to set T, L, the central-root rule and the minimum retained-pair fraction **before** a scalable implementation is built. It is not a test of any Issue-37 hypothesis.

## 2. Proposed finite-region decisions (proposals, not frozen)

Units: ρ = 1, lengths in ρ^(-1/3). Region: the project-defined slab M(T, L, L) = [0, T) × [−L/2, L/2)² of the audit §2 (square cross-section).

- **P1 — Initial antichain.** Keep A = all minimal elements of the finite poset, as implemented. Side-exposed minimal elements (m(p) < t_p, where m(p) is the spatial distance to the nearest side) stay in A as vertices, because removing them would change the ESV volumes of others. They are **never roots**, and every pair involving them stays subject to the pair-level side censor.
- **P2 — Central-root rule.** Roots are **all** minimal elements p with m(p) ≥ t_p and max(|x_p|, |y_p|) ≤ L/4 (central square of half the side). No subsampling, no index-based selection. The root count is random and reported; a sprinkling with zero roots is kept in the accounting as a no-root case, not dropped.
- **P3 — Future boundary.** Pairs with no common future in the slab stay censored as +∞ (no imputation; audit §3). In addition, a direct graph edge (a, b) is admitted only if it is **future-safe**: t*(a, b) + g_q ≤ T, where t*(a, b) = (t_a + t_b + s)/2 is the earliest continuum time in J⁺(a) ∩ J⁺(b), s is the spatial separation, and g_q is a frozen upper quantile of the witness gap t_c − t* at the edge scale. T must then be chosen so that this rule removes at most 1 % of candidate edge pairs.
- **P4 — Minimum retained-pair fraction.** Among pairs with spatial separation below the edge scale s_e (the separation corresponding to the meso-cutoff d_m), the pooled fraction that is both side-retained and future-safe must be ≥ 0.95 in each configuration. Each sprinkling's own fraction is reported; sprinklings below 0.95 are counted, not dropped.
- **P5 — Explicit T, L, ρ.** Not proposed here. They follow from P3/P4 once d_m (hence s_e) and the scalable path's size limit are known. The N ≤ 256 cap makes any target choice premature.

## 3. Frozen measurement (non-gated)

Script: `scripts/causal_set_gate1_boundary_measurement.py`. It uses only the existing exact APIs (`minkowski_slab_causal_relation`, `minimal_antichain`, `minimum_common_future_witnesses`, `side_boundary_censor_mask`), which are unchanged.

- **Configurations** (ρ = 1): c0 T = 2, L = 9.5; c1 T = 3, L = 7.75; c2 T = 4.5, L = 6.25 (Poisson means 180.5, 180.2, 175.8). S = 400 sprinklings each.
- **Seeds:** `SeedSequence([20261210, 37, 1, config_index, rep])`. Fresh namespace; excluded from any Issue-37 gated inventory. A timing run (2 reps per config) used the separate namespace `[20261210, 37, 1, 999, …]`; its values are not reported.
- **Refusals:** a Poisson draw above 256 is recorded as refused and not redrawn (expected: none).
- **Per sprinkling:** N, |A|, n_safe, n_exposed, n_central (P2 roots); for each pair of A, its class (nocf / side / kept), whether t* ≥ T, and the witness gap, binned by s ∈ [0,1), [1,2), [2,3), [3,∞).
- **Exact analytic control (Mecke formula):** E[n_safe] = ρ ∫₀^{min(T, L/2)} (L − 2t)² exp(−ρπt³/3) dt, since a side-safe point's past within the slab is the full cone of volume πt³/3. **Control PASS iff |mean − E| / (sd/√S) < 3 in every configuration.** On FAIL, no other output of the run may be used.
- **Budget:** ≤ 15 CPU-min, sandbox only (timing: ≈ 0.25 s per sprinkling).

## 4. Pre-declared reading of the outputs

The run is descriptive. Its numbers may only be used as follows:
- exposed fraction and n_central: whether N ≤ 256 can host a usable root sample at all (P2), and how the side effect scales with T/L;
- nocf and side fractions by separation bin: which (T, s_e) combinations could meet P3/P4's 1 % and 0.95 thresholds;
- gap quantiles: a candidate g_q for P3 (descriptive; to be re-measured at the target scale).

None of them is a dimension estimate, a window, a margin or a power input. A configuration meeting the P3/P4 thresholds here would still not pass gate 1, which also needs the scalable path validated against the dense oracle.

## 5. Result (one execution)

*To be filled after the single execution of the frozen script.*

## 6. Evidence classification

- **Mathematical facts:** the Mecke-formula expectation for side-safe minimal elements; t* as the earliest point of J⁺(a) ∩ J⁺(b) for spacelike a, b in flat 2+1 Minkowski space, so every witness gap is ≥ 0.
- **Numerical observations (non-gated):** §5.
- **Proposals:** P1–P5.
- **Not established:** any target region, root rule, threshold, gate-1 pass, or Issue-37 outcome.
