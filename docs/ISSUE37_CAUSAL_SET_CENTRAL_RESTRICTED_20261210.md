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

_To be filled after the single execution of the frozen script._
