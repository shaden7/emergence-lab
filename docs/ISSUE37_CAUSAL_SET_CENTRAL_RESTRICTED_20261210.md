# Issue #37 — causal-set gate 1: non-gated central-restricted P3/P4 measurement at N ≈ 10³–10⁴

**Status:** design record and non-gated engineering measurement. It measures the **central-restricted** retained-pair fraction proposed in the [PR #127 record](ISSUE37_CAUSAL_SET_GATE1_FINITE_REGION_20261210.md) §5.5 item 1, using the merged, reviewed [scalable path](ISSUE37_CAUSAL_SET_SCALABLE_PATH_20261210.md) (PR #128). It freezes nothing for a target run, draws no Issue-37 target seeds and fixes none of P1–P5, d_m or d_c. Gate 1 of the [calibration/power memo](ISSUE37_CALIBRATION_POWER_DESIGN_20261128.md) §5 is **not** passed by this record. Issue #37 remains **UNDECIDABLE**.

Sections 1–4 are frozen, together with the script, in a commit made before any seed of the §3 namespace is drawn. Section 5 is filled after one execution.

## 1. Question

P4 as first worded pools all short antichain pairs. At N ≤ 256 its pooled retained fraction was 0.28–0.41, far below the proposed 0.95 (PR #127 §5.4). The PR #127 record (§5.5 item 1) proposed restricting P4 to pairs near the P2 roots. This measurement asks, at the sizes the scalable path reaches:

1. Among short antichain pairs (s < 3) whose endpoints both lie within radius R of the same P2 root, what fraction is **side-retained and future-safe**? This is the revised P4 statistic, for R = 2…6 and future-safety offsets g = 1, 2, 3.
2. What fraction of those candidate pairs does the P3 future-safety rule (t\* + g ≤ T) remove?
3. At the target scale, what are the witness gap t_c − t\* and the witness height t_c? Those quantiles are the input for a frozen g_q.
4. How do these depend on T (3.5, 4.5, 5.5 at N ≈ 10⁴) and on N (10³, 3·10³, 10⁴ at T = 3.5)?

The purpose is to supply the numbers for choosing T, L, R and g_q **before** any gate-1 contract is frozen. It is not a test of any Issue-37 hypothesis.

## 2. Definitions (as implemented in the script)

Units: ρ = 1, lengths in ρ^(−1/3). Region: the slab M(T, L, L) = [0, T) × [−L/2, L/2)².
- **A:** all minimal elements (P1).
- **Side-safe:** m(p) ≥ t_p, evaluated exactly. Here m(p) is the spatial distance of p to the nearest side.
- **P2 roots:** p ∈ A, side-safe, and max(|x_p|, |y_p|) ≤ L/4.
- **Candidate pair:** unordered (a, b) ⊂ A with spatial separation s < 3.
- **Root proximity:** ρ_min(a, b) = min over roots r of max(d(a, r), d(b, r)). The pair is **within R** iff ρ_min ≤ R, meaning both endpoints are within R of the *same* root. This makes the "within R_an + s_e of some P2 root" of §5.5 item 1 precise. R stands in for R_an + s_e, which is not fixed yet.
- **Class:**
  - nocf: no common future in the slab;
  - side: a common future exists, but every global minimum-volume witness is side-unsafe;
  - kept: otherwise.

  These are the oracle definitions, computed with the scalable path.
- t\* = (t_a + t_b + s)/2. Witness height t_c = minimum height over the global minimum witnesses. Gap = t_c − t\*.
- **Future-safe(g):** t\* + g ≤ T (P3 with g in place of the not-yet-frozen g_q).
- **Retained(g):** kept and future-safe(g). This is the revised P4 numerator.

## 3. Frozen measurement (non-gated)

Script: `scripts/causal_set_gate1_central_restricted.py`. It uses only the merged scalable APIs, which are unchanged.
- **Configurations** (ρ = 1; Poisson mean T·L²):

  | name | T | L | mean N |
  |---|---|---|---|
  | k0 | 3.5 | 17.0 | 1011.5 |
  | k1 | 3.5 | 29.25 | 2994.5 |
  | k2 | 3.5 | 53.5 | 10017.9 |
  | k3 | 4.5 | 47.0 | 9940.5 |
  | k4 | 5.5 | 42.5 | 9934.4 |

  S = 100 sprinklings each.
- **Grids:** R ∈ {2, 3, 4, 5, 6}; s-bins [0, 1), [1, 2), [2, 3); g ∈ {1, 2, 3}.
- **Seeds:** `SeedSequence([20261210, 37, 3, config_index, rep])`. This is a fresh namespace, excluded from any Issue-37 gated inventory. A timing run (2 reps per configuration) used `[20261210, 37, 3, 999, …]`. Only its structure and wall time were inspected (≈ 0.1 s per sprinkling at N ≈ 10³, 2–3 s at N ≈ 10⁴); its values are not reported.
- **Refusals:** a Poisson draw above 20000 is recorded as refused and not redrawn (expected: none).
- **Per sprinkling:** N, |A|, n_safe, n_roots, candidate and witness pair counts, exact-fallback count, and for every (R, s-bin) the counts n, nocf, side, kept, t\* ≥ T, fs(g) and retained(g). Positions are not stored. They are regenerated exactly from the recorded seed with the recorded NumPy version (the sampler is deterministic), so any other restriction can be recomputed.
- **Pooled per configuration:** fractions for each (R, s-bin, g). Per-sprinkling retained(g) fractions (min, q05, median, count below 0.95). Gap, t_c and kept-only-gap quantiles (q50, q90, q95, q99, max) at R = 6 per s-bin.
- **Exact analytic control (Mecke formula),** as in PR #127: E[n_safe] = ρ ∫₀^{min(T, L/2)} (L − 2t)² exp(−ρπt³/3) dt. **Control PASS iff |mean − E| / (sd/√S) < 3 in every configuration.** On FAIL, no other output of the run may be used.
- **Structural check:** every witness gap must be > −10⁻¹²; otherwise the script aborts.
- **Budget:** ≤ 30 CPU-min, sandbox only (timing estimate ≈ 15 min). No Lightsail use.

## 4. Pre-declared reading of the outputs

The run is descriptive. Its numbers may only be used as follows:
- **Retained(g) fractions by (R, s-bin, T, N):** which (T, R, g) combinations, if any, reach the proposed P4 level of 0.95, pooled and per sprinkling. Also whether the fraction depends on N at fixed T (k0–k2), which would indicate that a finite-size effect is still present.
- **fs(g) fractions:** whether some T keeps the P3 removal at or below the proposed 1 %.
- **Gap and t_c quantiles at R = 6:** a candidate g_q for P3. It is descriptive; the frozen value is a separate decision.
- **n_roots:** the root-sample size available per sprinkling.

None of these numbers is a dimension estimate, a window, a margin or a power input. A configuration meeting the thresholds here would still not pass gate 1. Gate 1 also needs d_m and d_c frozen (hence s_e and R_an), and the whole contract (P1–P5) frozen and reviewed.

## 5. Result (one execution)

Executed at the freeze commit dfe27b4 (sandbox, 2 vCPU, 736 s wall, peak RSS 523 MB). Artifacts are in `docs/experiments/2026-12-10-causal-set-central-restricted/`:
- `summary.json` (sha256 `2d46fc1f…1f64`);
- `rows.json.gz` (decompresses to `rows.json`, sha256 `a64e4328…3483` as in `manifest.json`; gzip -9 -n);
- `manifest.json`: script sha256 `df2938fd…81e8`, scalable module `5aa4c8e1…f436` (= main f346117).

All 500 sprinklings ran: 0 refusals, 0 exact-fallback pairs, and no structural-check abort.

**Execution note.** A first launch of the same frozen script was killed after 10 min by the session's tool timeout, before it wrote any output. Nothing from it was seen. The script was then run once more, unchanged, in the background; that run is the one reported. The seeds are deterministic, so both launches drew the same sprinklings.

### 5.1 Analytic control — PASS

| config | T | L | mean N | mean \|A\| | E[n_safe] (Mecke) | mean n_safe (sd) | z | P2 roots: mean (min) |
|---|---|---|---|---|---|---|---|---|
| k0 | 3.5 | 17.0 | 1015.3 | 259.8 | 225.64 | 225.79 (11.57) | +0.13 | 64.4 (52) |
| k1 | 3.5 | 29.25 | 2995.4 | 762.5 | 702.41 | 704.71 (18.04) | +1.28 | 187.1 (166) |
| k2 | 3.5 | 53.5 | 10015.4 | 2537.2 | 2424.54 | 2430.41 (42.21) | +1.39 | 631.3 (585) |
| k3 | 4.5 | 47.0 | 9953.3 | 1956.9 | 1861.48 | 1862.36 (28.97) | +0.30 | 484.6 (448) |
| k4 | 5.5 | 42.5 | 9941.4 | 1594.9 | 1515.20 | 1509.97 (26.88) | −1.95 | 396.0 (368) |

All |z| < 3, so the outputs below may be used.

### 5.2 Side retention under the central restriction (numerical observations)

Pooled retained(g = 1) fraction by bin (s < 1 / 1 ≤ s < 2 / 2 ≤ s < 3). With g = 1 the P3 rule removes almost nothing (§5.3), so this column mainly shows the side and no-common-future censoring. Per-sprinkling minima are in brackets.

| config | R = 2 | R = 4 | R = 6 |
|---|---|---|---|
| k0 (N ≈ 10³) | 0.994 / 0.991 / 0.979 [0.93 / 0.96 / 0.92] | 0.856 / 0.821 / 0.780 [0.75 / 0.72 / 0.68] | 0.697 / 0.657 / 0.612 [0.57 / 0.56 / 0.53] |
| k1 (N ≈ 3·10³) | 1.000 / 1.000 / 0.991 [1.00 / 1.00 / 0.97] | 1.000 / 0.999 / 0.989 [0.99 / 0.99 / 0.98] | 0.980 / 0.972 / 0.953 [0.95 / 0.94 / 0.93] |
| k2 (N ≈ 10⁴, T = 3.5) | 1.000 / 1.000 / 0.990 [≥ 0.983] | 1.000 / 1.000 / 0.990 [≥ 0.983] | 1.000 / 1.000 / 0.990 [≥ 0.985] |
| k3, k4 (N ≈ 10⁴, T = 4.5, 5.5) | 1.000 in every bin and sprinkling | same | same |

- The side-censored fraction is 0.000 at every R ≤ 6 in k2–k4. It is 0.020–0.037 at R = 6 in k1, and 0.14–0.38 at R ≥ 4 in k0.
- The remaining loss at T = 3.5 for 2 ≤ s < 3 is about 0.5 % no-common-future pairs plus about 0.6 % removed by g = 1. In k3 and k4 the no-common-future fraction is 0.000.
- At R ≤ 4, k1 and k2 agree to within 0.002 in every bin.
- Per-sprinkling retained(g = 1) is below 0.95 in 0 of 100 sprinklings for k2–k4 (all R, all bins), and for k1 at R ≤ 5. At R = 6 in k1 it is below 0.95 in 0, 1 and 35 sprinklings (by bin). In k0 it is below 0.95 in 0–100 sprinklings, depending on R and bin (R = 2: 2 / 0 / 3; R = 3: 21 / 45 / 87; R ≥ 4: 100 in every bin).

### 5.3 P3 removal fraction 1 − fs(g) (numerical observations)

Pooled over candidate pairs (s < 1 / 1 ≤ s < 2 / 2 ≤ s < 3), shown for R = 6 (k2 for T = 3.5). Across R and across k0–k2, the values differ by at most 0.015 (largest spread: g = 2, 1 ≤ s < 2).

| T | g = 1 | g = 2 | g = 3 |
|---|---|---|---|
| 3.5 (k0–k2) | 0.000 / 0.000 / 0.006 | 0.021 / 0.210 / 0.821 | 0.90 / 1.00 / 1.00 |
| 4.5 (k3) | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.006 | 0.020 / 0.207 / 0.818 |
| 5.5 (k4) | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.007 |

The removal depends on T − g only: the rows are shifted copies of each other.

### 5.4 Witness gap and height at R = 6 (numerical observations)

Pooled pair-level quantiles (pairs within a sprinkling are correlated; no interval is given). The range covers k0–k4.

| bin | gap q50 | gap q95 | gap q99 | gap max | t_c q50 | t_c q99 |
|---|---|---|---|---|---|---|
| s < 1 | 0.83 | 1.46–1.49 | 1.73–1.79 | 2.39–2.63 | 1.68–1.69 | 2.79–2.93 |
| 1 ≤ s < 2 | 0.76 | 1.36–1.39 | 1.61–1.66 | 2.36–2.51 | 2.04–2.05 | 3.07–3.16 |
| 2 ≤ s < 3 | 0.70 | 1.24–1.27 | 1.46–1.51 | 2.12–2.27 | 2.47–2.48 | 3.38–3.47 |

The gap distribution does not change visibly between T = 3.5 and T = 5.5 or between N ≈ 10³ and 10⁴. **Limitation (later-pass review):** a witness must lie in the slab (t_c < T), so for pairs with t\* close to T the gap is right-censored at T − t\*. For 2 ≤ s < 3 the gap q99 is 1.46 at T = 3.5 (k1, k2) and 1.49 at T = 4.5, 5.5 (k3, k4), consistent with a small censoring effect (≈ 0.03). An uncensored g_q estimate should use the largest T or only pairs with t\* + g_max ≤ T. The gap medians agree with the N ≤ 256 values for c1/c2 (≈ 0.8, PR #127 §5.3).

### 5.5 Reading under §4 (pre-declared uses only)

- **Revised P4 is reachable at N ≈ 10⁴.** With roots restricted by P2 and pairs restricted to R ≤ 6 of a single root, k2–k4 keep ≥ 0.98 of s < 3 pairs in every sprinkling (g = 1). For T ≥ 4.5 they keep all of them. So side censoring is not binding there. At N ≈ 3·10³ every sprinkling stays ≥ 0.95 for R ≤ 5 (per-sprinkling minimum 0.968; 0.975 for R ≤ 4), but not ≥ 0.98 in the 2 ≤ s < 3 bin; at N ≈ 10³ ≥ 0.95 holds only partly at R = 2. Compared with N ≤ 256 (pooled 0.28–0.41), the restriction plus the larger L removes the obstacle **within the measured envelope** (s < 3, R ≤ 6).
- **P3 at ≤ 1 % removal**, on the measured grid, holds when T − g ≥ 2.5 for s < 3 pairs: T = 3.5 allows g = 1, T = 4.5 allows g = 2, and T = 5.5 allows g = 3. It fails at T − g = 1.5, and values between 1.5 and 2.5 were not measured.
- **Candidate g_q (descriptive).** The gap q99 is 1.5–1.8 and the max is 2.1–2.6. A g_q = 2 lies above every q99 and below the observed maxima.
- **One measured configuration meets both thresholds.** k3 (T = 4.5, N ≈ 10⁴) with g = 2 removes ≤ 0.6 % and retains ≥ 0.994 pooled; no sprinkling is below 0.95. This is one measured configuration, not a frozen choice.
- **Roots:** about 400–630 P2 roots per sprinkling at N ≈ 10⁴, compared with 8–20 at N ≤ 256.
- **Not decided here:** s_e and R_an (they follow from d_m and d_c, which are still open), g_q, T, L, and whether 0.95 / 1 % are the right thresholds. If s_e ≥ 3 or R_an + s_e > 6, this measurement does not cover it.

## 6. Evidence classification

- **Mathematical facts:**
  - the Mecke expectation;
  - gap ≥ 0 (PR #127 §7);
  - the fs(g) fraction depends only on the minimal elements' heights and separations, not on witnesses.
- **Numerical observations (non-gated):** §5.1–5.4, for these five configurations, one execution, S = 100 each.
- **Interpretation (hypothesis-level):** the observed dependence on T − g only (§5.3), and the weak N- and T-dependence of the gap distribution (§5.4), suggest that the minimal-element height distribution and the witness gap are bulk properties once L is large. This was not tested beyond these configurations.
- **Not established:** any frozen P1–P5 choice, s_e, R_an, d_m, d_c, a gate-1 pass, or any Issue-37 outcome. Issue #37 remains **UNDECIDABLE**.

## 7. Later-pass review (2026-12-11)

**Decision: PASS (scoped).** AI-mediated review from the same model family as the producer, in a separate scheduled session (lease `rd-claude-20261211T004004Z-dc74ae110e46`); not external peer review. Reviewed head 9426990. Reviewer code and output: `docs/experiments/2026-12-10-causal-set-central-restricted/review-pr129/`.

Checks actually executed:
- **Freeze integrity.** §1–4 of this record are byte-identical between the freeze commit dfe27b4 and 9426990; the script sha256 is `df2938fd…81e8` at both; `causal_set_scalable.py` and `causal_set_slab.py` on main f346117 match the manifest hashes; `rows.json` (after gunzip) and `summary.json` match the manifest sha256. NumPy 2.5.3 / SciPy 1.18.1 as recorded.
- **Independent recomputation of every sprinkling (500/500).** Positions were regenerated from the recorded seeds with the merged sampler (oracle-checked in the PR #128 review). Everything downstream is reviewer code that does not import the scalable module: chunked float relation with exact `Fraction` rechecks within 10⁻⁶·S of the light cone (311 rechecks in total), minimal elements, suspended volumes, exact `Fraction` side safety, brute-force pair enumeration over A (no KD-tree), brute-force ρ_min over all roots, floor binning, witness classes, t\* and fs(g). N, |A|, n_safe, n_roots, candidate-pair count and **every per-(R, s-bin) count matched exactly in all 500 sprinklings** (4.47·10⁶ pair-at-R6 evaluations).
- **Summary from rows.** All 750 pooled fractions and per-sprinkling minima, all count-below-0.95 values and the Mecke control were recomputed from `rows.json`; the Mecke integral was recomputed with an independent trapezoid rule. Maximum absolute discrepancy 2.7·10⁻⁹; control z values agree.
- **"Same root" semantics.** ρ_min ≤ R (both endpoints within R of one root) is the definition frozen in §2 before seeds were drawn, and the implementation matches it (reproduced exactly above). It is stricter than "each endpoint within R of some root"; the looser reading was not measured.
- **§5 against `summary.json`.** All table values were checked. Corrected in this review (wording only; no number in the artifacts changed): two k1 per-sprinkling minima in the §5.2 table (0.9749 → 0.97, 0.9546 → 0.95); the k0 count-below-0.95 range (0–100, not 2–100) and k1 extent (R ≤ 5); the §5.3 spread across R and k0–k2 (0.015, not 0.011); the §5.5 statement for N ≈ 3·10³ (≥ 0.95, not ≥ 0.98, in every sprinkling). Added a right-censoring limitation to §5.4.
- **§5 stays within §4.** The readings use only the pre-declared outputs; no window, margin, power input or gate-1 decision is drawn. The hypothesis-level reading in §6 is labelled as such.

**Not checked:** whether the slab-restricted global minimum witness coincides with the witness in unbounded Minkowski space (this is what P3 is meant to ensure and is a separate question); the looser ρ_min reading; T − g between 1.5 and 2.5.

**Integrated as:** a non-gated engineering measurement that supplies numbers for later choices of T, L, R and g_q. Gate 1 is not passed; Issue #37 remains **UNDECIDABLE**.

