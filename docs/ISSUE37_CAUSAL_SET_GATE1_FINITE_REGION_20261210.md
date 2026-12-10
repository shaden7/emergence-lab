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

Executed once at the freeze commit 3c6cce5 (sandbox, 1 core, 276 s wall). Artifacts: `docs/experiments/2026-12-10-causal-set-gate1-boundary/` with `summary.json` (sha256 `19df1477…088b9`), `rows.json.gz` (decompresses to `rows.json`, sha256 `500131dd…63e21` as recorded in `manifest.json`; gzip -9 -n), and `manifest.json` (script sha256 `cf0ab485…ffef`; slab and spatial modules unchanged from main). 1200/1200 sprinklings, 0 refusals.

### 5.1 Analytic control — PASS

| config | T | L | mean N | E[n_safe] (Mecke) | mean n_safe (sd) | z |
|---|---|---|---|---|---|---|
| c0 | 2.0 | 9.5 | 180.7 | 64.00 | 64.47 (6.06) | +1.54 |
| c1 | 3.0 | 7.75 | 180.9 | 40.52 | 40.51 (5.00) | −0.03 |
| c2 | 4.5 | 6.25 | 176.4 | 24.68 | 24.58 (4.16) | −0.51 |

All |z| < 3, so the pipeline outputs below may be used. The structural check (every witness gap > 0) raised no error.

### 5.2 Antichain and roots (numerical observations)

| config | mean \|A\| | exposed fraction (pooled) | P2 roots: mean (min) | sprinklings with 0 roots |
|---|---|---|---|---|
| c0 | 82.4 | 0.217 | 20.1 (11) | 0 |
| c1 | 55.1 | 0.264 | 13.4 (6) | 0 |
| c2 | 35.9 | 0.316 | 8.5 (1) | 0 |

### 5.3 Pair classes by spatial separation s (pooled fractions)

| config | bin | pairs | no common future | side-censored | kept | t* ≥ T | witness gap q50 / q99 |
|---|---|---|---|---|---|---|---|
| c0 | s < 1 | 34,701 | 0.244 | 0.343 | 0.413 | 0.001 | 0.74 / 1.40 |
| c0 | 1 ≤ s < 2 | 111,012 | 0.522 | 0.225 | 0.252 | 0.011 | 0.57 / 1.12 |
| c1 | s < 1 | 22,372 | 0.006 | 0.615 | 0.380 | 0.000 | 0.84 / 1.88 |
| c1 | 1 ≤ s < 2 | 70,237 | 0.018 | 0.673 | 0.309 | 0.000 | 0.77 / 1.64 |
| c2 | s < 1 | 14,237 | 0.000 | 0.725 | 0.275 | 0.000 | 0.86 / 1.97 |
| c2 | 1 ≤ s < 2 | 42,570 | 0.000 | 0.807 | 0.193 | 0.000 | 0.78 / 1.85 |

The 2 ≤ s < 3 and s ≥ 3 bins are in `summary.json`; their kept fractions are lower still (≤ 0.23). In c0 the gap quantiles are right-censored by T (only witnesses below T are seen), so c1/c2 are the better gap estimates.

### 5.4 Reading under §4 (pre-declared uses only)

- **P4 is not met at N ≤ 256 in any configuration or bin.** The pooled kept fraction for s < 1 is 0.28–0.41, against the proposed 0.95. In every one of the 1200 sprinklings, the per-sprinkling kept fraction for s < 1 is below 0.95, even after removing pairs with t* ≥ T from the denominator.
- **The two boundaries trade off.** At small T (c0) the future boundary dominates: 24 % of s < 1 pairs and 52 % of 1 ≤ s < 2 pairs have no common future. At larger T/L (c1, c2) the side censor dominates: 62–81 % of short pairs. No configuration that fits under N ≤ 256 avoids both.
- **Witness height (candidate g_q for P3).** Minimum-volume witnesses sit well above the continuum apex t*: median ≈ 0.8, q99 ≈ 1.6–2.0 in units of ρ^(−1/3) (c1/c2, s < 2). P3 therefore needs T ≥ t* + ≈ 2 ρ^(−1/3) at the edge scale. This is a descriptive value at this size, to be re-measured at the target scale.
- **Roots.** P2 yields at least one root in every sprinkling, but only 8–20 on average. That is too few for a per-sprinkling neighbour-count slope, so N ≤ 256 cannot host the gate-1 root sample.

### 5.5 Design implications (post-hoc; not frozen, not measured here)

1. **P4 as worded is the wrong statistic.** It pools pairs over the whole antichain, including pairs near the sides that no central root can reach within the analysis radius. The natural revision restricts P4 to pairs whose endpoints both lie within R_an + s_e of some P2 root, where R_an is the largest neighbour radius used. That fraction needs its own frozen measurement; it cannot be recomputed from these rows, which do not store positions.
2. **Rough size scale (back-of-envelope, hypothesis-level).** A witness at height t_c is side-safe only within the inner square of side L − 2t_c. With t_c ≈ t* + 2 and pooled 95 % retention, L must be roughly 80 t_c or more. That implies N = ρTL² of order 10⁵ (≈ 8 × 10⁴ for t_c = 2, T = 3). This is the same order as the published ESV 3D example (N = 75,510; audit §1), but it is an order-of-magnitude argument, not a measurement. A central-restricted P4 (item 1) should need much less.
3. **Gate 1 needs the scalable path first.** A finite-region contract cannot be checked at a size where the contract's own thresholds are unreachable. The next step is the bitset/CSR relation, minimal-antichain and witness routines, validated against the dense oracle for N ≤ 256 (audit §5 item 3, memo §5 gate 1). Then the central-restricted P4 and P3 can be measured at N ≈ 10³–10⁴.

## 6. Evidence classification

- **Mathematical facts:** the Mecke-formula expectation for side-safe minimal elements; t* as the earliest point of J⁺(a) ∩ J⁺(b) for spacelike a, b in flat 2+1 Minkowski space, so every witness gap is ≥ 0.
- **Numerical observations (non-gated):** §5.
- **Proposals:** P1–P5.
- **Not established:** any target region, root rule, threshold, gate-1 pass, or Issue-37 outcome.

## 7. Later-pass review (2026-12-10, separate session)

**Decision: PASS (scoped).** The review was AI-mediated, from the same model family as the producer, in a separate session (lease `rd-claude-20261210T124002Z-8d4d5b7389b6`). It is not external peer review. Reviewed head: a3df7bb.

Checks actually executed:
- **Freeze integrity.** The script is byte-identical between the freeze commit 3c6cce5 and a3df7bb (sha256 `cf0ab485…ffef`, matching `manifest.json`). §1–4 of this record are unchanged; the only removed line is the §5 placeholder. The slab and spatial module hashes in `manifest.json` match `main` at 7b787a4. The PR changes no `src/` or `tests/` file.
- **Reproduction.** The frozen script was re-run in full (S = 400 × 3, sandbox, 336 s). `summary.json` is bit-identical (sha256 `19df1477…088b9`). `rows.json` is identical except the per-sprinkling `wall_s` timing field, so its file hash differs, as expected for timing data.
- **Independent recomputation.** Separate reviewer code rebuilt the strict causal relation, the minimal antichain, the |Fut(A) ∩ Past(c)| witness volumes, all tied minimizers and the side-safety test from the sprinkled points. It reproduced N, |A|, n_safe and every pair-class count (nocf / side / kept per separation bin) exactly for reps 0–24 of all three configurations (75 sprinklings, 0 mismatches).
- **Mecke control.** The integral was recomputed by a fine trapezoid rule instead of adaptive quadrature: 64.0019, 40.5207, 24.6805, equal to the script values to 4 decimals. The derivation is correct. A side-safe point at height t has its whole past cone (volume πt³/3) inside the slab, it is minimal iff that cone is empty, and the side-safe set at height t is a square of side L − 2t for t ≤ L/2.
- **Gap ≥ 0.** Correct. For c ⪰ a, b: 2t_c ≥ t_a + t_b + |x_c − x_a| + |x_c − x_b| ≥ t_a + t_b + s = 2t\*.
- **§5 numbers.** Every value in §5.1–5.3 matches `summary.json` (half-up rounding: 82.35 → 82.4, 0.6145 → 0.615). The §5.4 per-sprinkling claim holds: the maximum per-sprinkling kept fraction for s < 1 is 0.73 / 0.81 / 0.68 (c0/c1/c2), unchanged when pairs with t\* ≥ T are removed. No sprinkling had zero P2 roots or zero s < 1 pairs.
- **Tests.** The PR changes no library or test code. CI on the exact head a3df7bb passed (push 48508651593, PR 48508688548).

Scope of the PASS:
- §5.1–5.4 stay inside the §4 pre-declared reading. The statement that 8–20 roots are "too few for a per-sprinkling neighbour-count slope" is a judgement, not a measurement.
- P1–P5 are accepted as **proposals** only. Nothing is frozen for a target run, and gate 1 is not passed.

Clarification to §5.5 item 2 (no frozen value changes). The text says "t_c ≈ t\* + 2" but then evaluates with t_c = 2. The reviewer measured the minimum-witness height t_c directly for s < 2 pairs (reps 0–19, same seeds). Median t_c is 1.70 / 2.00 / 2.07 (c0/c1/c2) and q99 is 2.00 / 2.91 / 3.29; median t\* is 1.04–1.24. So t_c = 2 is the typical witness height, not t\* + 2 (≈ 3.2, closer to the q99 height). P3 with g_q ≈ 2 also needs T ≳ 3.2, so T = 3 in the example is slightly too small. With T ≈ 3.5–4.5 and L = 160, N ≈ 0.9–1.2 × 10⁵. The **order 10⁵** conclusion is unchanged; the specific "≈ 8 × 10⁴" is the low end. Both stay hypothesis-level. A central-restricted P4 (item 1) remains the next statistic to measure.
