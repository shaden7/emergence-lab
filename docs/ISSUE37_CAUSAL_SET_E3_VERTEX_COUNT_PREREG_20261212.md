# Issue #37 causal-set arm: E3 vertex-count test of the closed-count excess (preregistration)

**Status:** sections 1–7 are **frozen** in the commit that adds this file, before any seed of namespace `[20261212, 37, 7, rep]` is drawn. They take effect only after a later-pass review in a separate session; the run is dispatched only after that review merges this file. E3 is **non-gated** for Issue #37: it draws no Issue-37 target seeds and computes no walk, Q curve, n̄ slope or UV/IR contrast. Gate 1 is **not** passed by this record, and no d_m is selected. Issue #37 remains **UNDECIDABLE**. Written 2026-12-12 by scheduled Director session `rd-claude-20261212T163950Z-b0b28febed59`.

- Script: `scripts/causal_set_e3_vertex_count.py` (a self-contained copy of the merged E2 script with a third convention, a new namespace and new verdict rules; sha256 recorded in each chunk manifest). Tests: `tests/test_causal_set_e3_vertex_count.py`.
- Batch spec: `configs/batch/issue37-e3-vertex-count-v1.json` (`once: true`, 10 chunks, one replicate each).
- Sources: [E2 record](ISSUE37_CAUSAL_SET_E2_CONVENTION_PREREG_20261212.md) (§9 results, §11 review diagnostic), [target-scale statement](ISSUE37_CAUSAL_SET_TARGET_SCALE_20261212.md) (PR #135), [ESV record](ISSUE37_ESV_LITERATURE_COMPARISON_20261211.md).

## 1. Question

E2 (merged, run 48976200038) found, at ℓ = 24, a per-sprinkling median core-band d/s of 0.07–0.22 for the exclusive count and 1.085–1.108 for the closed count; neither lies in the E1 D1(b) band [0.95, 1.05]. The E2 later-pass review found (post hoc) that the closed-count excess is already present in single-edge weights (median d̃ − s ≈ +1.8 to +2.0 against +0.07 to +0.25 for the exclusive count).

**H_A (area-term hypothesis, formed post hoc from E2 data):** the closed-count excess comes mainly from the antichain term |A ∩ Past(c)| ≈ (n_A/L²)·π(s/2)², which grows like s² while the suspended volume grows like s³. The exclusive-count compression comes mainly from zero-volume (V = 0) edges.

E3 tests both parts with a third count on fresh sprinklings:
- **exclusive** V_x(c) = |Fut(A) ∩ Past(c)| (reference; as E2),
- **vertex** V_v(c) = V_x(c) + 1 (c counted, no antichain elements; V_v ≥ 1, so no zero-weight edge),
- **closed** V_c(c) = V_x(c) + 1 + |A ∩ Past(c)| (as E2).

**Primary question:** does the vertex count give a per-sprinkling median d/s inside [0.95, 1.05]?

**Prediction stated before the run (hypothesis, not a result):** under H_A, median d/s for the vertex count lies inside [0.95, 1.05], and median(M_closed − M_vertex) lies in [0.04, 0.12]. Derivation of the second range (heuristic): with n_A/L² ≈ 0.88 the area term raises d̃ by ≈ +1.55 to +1.65 at s = 12–24; core-band paths have one or two edges, so the relative path excess is ≈ 1.6·(edges)/s ≈ 0.04–0.13. Both are expectations, not thresholds tuned on E3 data. A vertex-count M below 0.95 would mean that short edges with d̃ < s (not only V = 0 edges) still compress paths.

## 2. Design

| item | frozen value |
|---|---|
| region | flat 2+1 Minkowski slab [0, T) × [−L/2, L/2)², T = **20**, L = **60**, ρ = 1 (Poisson mean 72 000), as E2 |
| antichain A | all minimal elements (as E1/E2; H1 is **not** tested) |
| replicates | **10**, paired: all three counts on each sprinkling |
| seeds | `default_rng(SeedSequence([20261212, 37, 7, rep]))`, rep = 0…9 (fresh namespace; E2 used 6). Timing: `[20261212, 37, 7, 999, rep]`, values not reported |
| element guard | explicit `max_elements = 90 000`; a draw above it is recorded as a refusal, not redrawn |
| cutoff | ℓ = **24**: edge iff d̃ < 24 ⟺ count ≤ 1809 (d̃ = 2(V/ζ₃)^{1/3}, ζ₃ = π/3) |
| truncation for the top check | T_a = **16** |
| core | antichain elements with \|x\|, \|y\| ≤ 18 |
| primary band | core–core pairs with Euclidean s ∈ [12, 36] |

Fresh seeds are used because H_A and its prediction were formed after reading E2 results; reusing E2 seeds would test the hypothesis on the data that suggested it.

## 3. Definitions and frozen rules

**3.1–3.2 Pair minima, graph and metric:** exactly as E2 §3.1–3.2, applied per convention (minimum count over common-future elements; kept iff some minimum witness is side-safe; edge iff kept and d̃ < ℓ, weight d̃; Dijkstra path distance on the whole slab graph; unreachable pairs enter medians as +∞). Because V_v = V_x + 1 pointwise, the vertex minimum equals the exclusive minimum + 1 with the same witnesses and the same kept class (asserted in tests).

**3.3 Primary statistic.** M_κ,k = median of d/s over unordered core–core pairs with 12 ≤ s ≤ 36, for convention κ on replicate k. Primary: the ten values M_vertex,k and their order-statistic interval [M₍₂₎, M₍₉₎] (≈ 97.9 % for the median, n = 10).

**3.4 Top-censoring gate:** as E2 §3.4 (fraction of core–core pairs per s-bin whose edge status or weight changes between T_a = 16 and T = 20, pooled, ≤ 0.01 in every bin with a T = 20 edge), required for **all three** conventions. "Every minimal element has t < 16" is asserted.

**3.5 Analytic controls:** as E2 §3.5 (Mecke z-scores for N and the number of side-safe minimal elements, |z| < 3).

**3.6 Verdict, evaluated in this order (value-blind):**
1. Fewer than 10 `ok` replicates or any rep missing → **INCOMPLETE** (never rerun under this namespace).
2. Controls FAIL → **CONTROL-FAIL**.
3. Top gate fails for any convention → **TOP-LIMITED** (M reported, not interpreted).
4. 0.95 ≤ M₍₂₎ and M₍₉₎ ≤ 1.05 (vertex) → **VERTEX-EUCLIDEAN**.
5. M₍₂₎ > 1.05 → **VERTEX-ABOVE**.
6. M₍₉₎ < 0.95 → **VERTEX-BELOW**.
7. Otherwise → **INCONCLUSIVE**.

**Secondary (H_A prediction; reported, no verdict):** Δ_A,k = M_closed,k − M_vertex,k; exact two-sided sign test on nonzero values; `prediction_met` iff p ≤ 0.01 and 0.04 ≤ median Δ_A ≤ 0.12.

**Descriptive only (no gate):** as E2 (per convention: whether every M lies in [0.95, 1.05], sub-band medians, zero and unreachable fractions, d/s quantiles, per-bin counts and median d̃ − s, zero-weight edges, largest edge separation). The exclusive and closed values are also a fresh-seed replication of E2's descriptive ranges.

No threshold, band, ℓ, T, T_a, L, core, prediction range or replicate count is changed after any replicate of the frozen namespace is drawn.

## 4. What each verdict would and would not show

- **VERTEX-EUCLIDEAN:** a numerical observation that, at this geometry, antichain and cutoff, removing both the V = 0 degeneracy and the antichain area term gives a path metric within 5 % of Euclidean distance in median. It supports H_A as an account of both E1/E2 deviations. It is a **calibration** result for a length estimator on flat-space sprinklings (choosing the count that reproduces a known flat answer), not evidence about physical spacetime, and it does not show which convention ESV used. Using the vertex count for d_m selection needs a separate frozen design.
- **VERTEX-ABOVE:** the area term is not the main source of the excess; edge-level d̃ bias from discreteness, antichain height scatter (minimal elements up to t ≈ 1.6) or path detours remain candidates.
- **VERTEX-BELOW:** short edges with d̃ < s compress paths even without V = 0; the estimator needs a different correction.
- **INCONCLUSIVE:** replicate spread too large for the ±5 % band at n = 10.
- None of these passes gate 1, selects d_m, or says anything about physical spacetime.

## 5. Budget and host

Target scale (PR #135): ℓ = 24 at N ≈ 72 000, unchanged; E3 moves no scale. Replicates: E2 per-replicate spread of M was ≈ 0.007 (closed) and ≈ 0.05 (exclusive); 10 replicates resolve a ±0.05 band if the vertex spread is closer to the closed one (assumption; otherwise INCONCLUSIVE is possible). Cost: E2 measured 804–1399 s and 2.1 GB per replicate on hosted `ubuntu-latest` (nproc 4); a third count adds one more pass over the common-future mask inside the witness loop. Timing probe (§6): 1424 s per replicate on the 2 vCPU / 8 GB sandbox, 1.72× the E2 probe (828 s); scaled from E2's slowest hosted replicate (1399 s), ≈ 40 min per chunk, ≈ 4–5 CPU-h in total; peak RSS 2.1 GB leaves > 25 % headroom on the 16 GB hosted runner. Frozen run: batch path (WORKFLOW_POLICY §3a item 5), 10 chunks × 1 replicate, `max_parallel` 10, chunk timeout 90 min (≈ 2.2× the scaled worst case). A timeout is recorded as INCOMPLETE, never rerun.

## 6. Disclosure: what was seen before freezing

- E2 results and the E2 review diagnostic (merged, PR #137) were known; H_A and its prediction were written from them.
- Timing probe `[20261212, 37, 7, 999, 0]` on this session's 2 vCPU / 8 GB sandbox: only wall times, peak RSS and group sizes read; d/s values **not** read. Values: N = 72 621, n_A = 3220, 1164 core vertices, 5.18 × 10⁶ antichain pairs; wall 1424 s (relation 161 s, fused witness pass 1228 s, graphs and Dijkstra 30 s), peak RSS 2.09 GB, one process. No code, threshold or rule was changed after reading these values; the spec timeout was set from them.
- No E3-namespace seed has been drawn.

## 7. Limitations fixed in advance

- One antichain rule (minimal elements), one density, one region, one cutoff; ℓ = 42 is out of reach (PR #135 §3).
- The vertex count is a third discrete reading of the suspended volume chosen *because* it removes the two identified artifacts; agreement with Euclidean distance at one scale would be calibration, not a derivation. The area-term heuristic ignores antichain height scatter and Poisson fluctuations of the minimum.
- The band reaches only 1.5ℓ; pairs with s < ℓ can be joined by a direct edge.
- AI-mediated design; the later-pass review is not independent external peer review.

---

*Sections 8 onwards (execution, results) are added only after the frozen run.*
