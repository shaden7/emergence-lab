# Issue #37 causal-set arm: E4 path-selection test of the vertex-count compression (preregistration)

**Status:** sections 1–7 are **frozen** in the commit that adds this file, before any seed of namespace `[20261212, 37, 8, rep]` is drawn. They take effect only after a later-pass review in a separate session; the run is dispatched only after that review merges this file. E4 is **non-gated** for Issue #37: it draws no Issue-37 target seeds and computes no walk, Q curve, n̄ slope or UV/IR contrast. Gate 1 is **not** passed by this record, and no d_m is selected. Issue #37 remains **UNDECIDABLE**. Written 2026-12-13 by scheduled Director session `rd-claude-20261213T004001Z-1f04cfa4e33f`.

- Script: `scripts/causal_set_e4_path_selection.py` (self-contained; measurement core copied from the merged E3 script with one count convention; sha256 recorded in each chunk manifest). Tests: `tests/test_causal_set_e4_path_selection.py`.
- Batch spec: `configs/batch/issue37-e4-path-selection-v1.json` (`once: true`, 10 chunks, one replicate each).
- Sources: [E3 record](ISSUE37_CAUSAL_SET_E3_VERTEX_COUNT_PREREG_20261212.md) (§9 results, §10 candidate reasons; later-pass review PASS, PR #139), [E2 record](ISSUE37_CAUSAL_SET_E2_CONVENTION_PREREG_20261212.md), [target-scale statement](ISSUE37_CAUSAL_SET_TARGET_SCALE_20261212.md) (PR #135).

## 1. Question

E3 (merged, run 49023828248) found, at ℓ = 24, a per-sprinkling median core-band d/s of 0.858–0.879 for the vertex count V_x + 1, although the per-bin median single-edge offset d̃ − s of kept pairs was **positive** in every reported bin (+1.18 at s < 2, +0.07 at s ≈ 24). Median single edges are not short, yet paths are ≈ 13 % short. E3 §10 named a candidate reason, untested: Dijkstra picks the lowest-weight route among many candidate routes, so the lower tail of d̃/s, not its median, sets path length.

**H_P (path-selection hypothesis, formed post hoc from E3):** the vertex-count path compression is produced by minimum selection over routes whose edge errors follow the per-separation marginal law of the edge error d̃ − s; correlations of an edge's error with geometry, with shared endpoints or with neighbouring edges (antichain height scatter, shared witnesses) are not needed to produce it.

E4 tests H_P directly. On each fresh sprinkling it keeps **one edge set** (the vertex-count graph at ℓ = 24, as E3) and computes the path metric under three weightings of the same edges:
- **vertex:** weight d̃_e (E3 replication);
- **exact:** weight s_e, the Euclidean edge length (positive control: every path is at least s, so M_exact ≥ 1; it measures detours caused by the graph's sparsity alone);
- **perm:** weight s_e + ε_π(e), where the residual ε = d̃ − s is permuted uniformly among **all** edges whose s lies in the same 1-unit bin; three independent permutations per sprinkling, M_perm = mean of their three band medians.

The permutation keeps each bin's marginal law of d̃ − s and the graph topology, and destroys any relation of an edge's error to where it sits. Residuals rather than ratios d̃/s are permuted because d̃ ≥ 1.97 for the vertex count: at s < 1 the ratio varies like 1/s inside a bin, and permuting it would make some very short edges almost free. Permuted weights stay positive (s_e + ε_j ≥ d̃_j − 1 > 0).

**Primary question:** is Δ_P = M_perm − M_vertex within ±0.03 of zero?

**Prediction stated before the run (hypothesis, not a result):** under H_P, the verdict is MARGINAL-SUFFICIENT and median M_perm ≤ 0.95 (the permuted weights compress paths too). The ±0.03 tolerance is ≈ 23 % of the E3 compression (1 − 0.871 = 0.129): MARGINAL-SUFFICIENT means the marginal law alone reproduces at least ≈ 77 % of it.

## 2. Design

| item | frozen value |
|---|---|
| region | flat 2+1 Minkowski slab [0, T) × [−L/2, L/2)², T = **20**, L = **60**, ρ = 1 (Poisson mean 72 000), as E2/E3 |
| antichain A | all minimal elements (H1 not tested) |
| count | vertex V_v = V_x + 1 only (V_x = \|Fut(A) ∩ Past(c)\|); computed as the exclusive minimum + 1, which E3's tests showed has the same witnesses and kept class |
| replicates | **10**; all three weightings on each sprinkling (paired) |
| seeds | sprinkling `default_rng(SeedSequence([20261212, 37, 8, rep]))`, rep = 0…9 (fresh namespace; E3 used 7). Permutation p: `SeedSequence([20261212, 37, 8, rep, 1, p])`, p = 0, 1, 2. Timing: `[20261212, 37, 8, 999, rep]`, values not reported |
| element guard | `max_elements = 90 000`; a draw above it is recorded as a refusal, not redrawn |
| cutoff | ℓ = **24**: edge iff kept and d̃ < 24 (d̃ = 2(V/ζ₃)^{1/3}, ζ₃ = π/3) |
| truncation for the top check | T_a = **16** |
| core | antichain elements with \|x\|, \|y\| ≤ 18 |
| primary band | core–core pairs with Euclidean s ∈ [12, 36] |
| permutation bins | ⌊s / 1⌋ over all edges of the replicate |

Fresh seeds are used because H_P was formed after reading E3 results.

## 3. Definitions and frozen rules

**3.1 Graph:** as E3 §3.1–3.2 for the vertex count (minimum count over common-future elements; kept iff some minimum witness is side-safe; edge iff kept and d̃ < ℓ). The edge set is the same for all three weightings. Dijkstra path distance on the whole slab graph; unreachable pairs enter medians as +∞.

**3.2 Statistics.** For weighting w on replicate k, M_w,k = median of d/s over unordered core–core pairs with 12 ≤ s ≤ 36. M_perm,k = mean over p = 0, 1, 2 of the permuted band medians. Primary: Δ_P,k = M_perm,k − M_vertex,k, its median and the order-statistic interval [Δ₍₂₎, Δ₍₉₎] (≈ 97.9 % for the median, n = 10).

**3.3 Top-censoring gate:** as E3 §3.4 for the vertex count (fraction of core–core pairs per 2-unit s-bin whose edge status or weight changes between T_a = 16 and T = 20, pooled over replicates, ≤ 0.01 in every bin with a T = 20 edge). "Every minimal element has t < 16" is asserted.

**3.4 Analytic controls:** as E2 §3.5 (Mecke z-scores for N and for the number of side-safe minimal elements, |z| < 3).

**3.5 Positive control:** max_k M_exact,k ≤ **1.02**. Any path shorter than its Euclidean distance under exact weights aborts the replicate (code assertion; it would be a bug).

**3.6 Verdict, evaluated in this order (value-blind):**
1. Fewer than 10 `ok` replicates or any rep missing → **INCOMPLETE** (never rerun under this namespace).
2. Controls FAIL → **CONTROL-FAIL**.
3. Top gate fails → **TOP-LIMITED** (values reported, not interpreted).
4. Positive control fails → **DETOUR-LIMITED** (graph sparsity alone moves paths by > 2 %; Δ_P reported, not interpreted).
5. −0.03 ≤ Δ₍₂₎ and Δ₍₉₎ ≤ +0.03 → **MARGINAL-SUFFICIENT**.
6. Δ₍₂₎ > +0.03 → **CORRELATION-COMPRESSES** (the permuted weights compress paths less than the real ones: position-correlated edge errors add compression).
7. Δ₍₉₎ < −0.03 → **CORRELATION-RELIEVES** (the real edge errors compress paths less than independent ones of the same marginal law).
8. Otherwise → **INCONCLUSIVE**.

A tolerance of 10⁻⁹ is applied at the band edges for floating-point rounding only.

**Secondary (H_P prediction; reported, no verdict):** `hp_prediction_met` iff median M_perm ≤ 0.95. Also reported: median and [M₍₂₎, M₍₉₎] of M_vertex (fresh-seed replication of E3) and of M_perm; median M_exact.

**Descriptive only (no gate):** per 2-unit s-bin counts (pairs, no common future, side-rejected, kept, edges), median d̃ − s of kept pairs, the 0.05/0.25/0.5 quantiles of d̃/s over edges; edge-level d̃/s quantiles over core–core edges with s ∈ [12, 24); for the vertex weighting the hop-count histogram of band paths and the median hop count per s-bin; for every weighting sub-band medians, quantiles, zero and unreachable counts; per-permutation band medians.

No threshold, band, ℓ, T, T_a, L, core, bin width, permutation count, tolerance or replicate count is changed after any replicate of the frozen namespace is drawn.

## 4. What each verdict would and would not show

- **MARGINAL-SUFFICIENT:** a numerical observation that, at this geometry, antichain and cutoff, the vertex-count compression is reproduced (within 0.03) by independent edge errors with the same per-separation marginal law. It supports H_P: the shortfall is a path-selection effect of the spread of d̃ − s, so a count whose median edge is unbiased will still give short paths. A calibrated length estimator then has to address the spread or the minimum selection (e.g. a path-level correction), not the median edge bias. This is a statement about an estimator on flat-space sprinklings, not about physical spacetime.
- **CORRELATION-COMPRESSES / -RELIEVES:** the spatial arrangement of edge errors matters; antichain height scatter and shared witnesses become the leading candidates, and H1 (antichain choice) is the natural next test.
- **DETOUR-LIMITED:** the graph is too sparse for a path-level comparison at this ℓ; E4 does not discriminate.
- **INCONCLUSIVE:** replicate spread of Δ_P too large for the ±0.03 band at n = 10.
- None of these passes gate 1, selects d_m, or says anything about physical spacetime. The general expectation that minimum-weight paths over random edge weights fall below the mean weight per unit length is standard first-passage-percolation lore (not verified against a specific reference here); E4 measures its size for this estimator, it does not discover it.

## 5. Budget and host

Target scale (PR #135): ℓ = 24 at N ≈ 72 000, unchanged; E4 moves no scale. Replicates: E3's paired spread of M_closed − M_vertex was 0.219–0.231 and its M_vertex spread 0.858–0.879; a Δ_P spread of the same order (≈ 0.02) fits the 0.06-wide band, so 10 replicates can resolve it (assumption; otherwise INCONCLUSIVE is possible). Cost: one count convention in the witness pass (E2 had two, E3 three) plus five Dijkstra runs per replicate. Timing probe (§6): 608 s per replicate on the 2 vCPU / 8 GB sandbox (E3: 1424 s); hosted `ubuntu-latest` (nproc 4) per-chunk wall time was 0.97–1.69× the sandbox probe for E2 (804–1399 s vs 828 s) and 0.85–1.35× for E3 (1206–1920 s vs 1424 s). Projected: ≈ 9–17 min per chunk, ≈ 1.5–3 CPU-h in total; peak RSS 2.05 GB leaves > 25 % headroom on the 16 GB hosted runner. Frozen run: batch path (WORKFLOW_POLICY §3a item 5), 10 chunks × 1 replicate, `max_parallel` 10, chunk timeout 90 min (≈ 5× the projected worst case). A timeout is recorded as INCOMPLETE, never rerun.

## 6. Disclosure: what was seen before freezing

- E3 results, the E3 later-pass review (PR #139) and all E1/E2 records were known; H_P and its prediction were written from them.
- **Toy smoke run (seen):** while debugging the script (with an earlier ratio-permutation null, replaced by the residual null for the reason in §1 before any frozen-geometry value was read), one replicate of the timing namespace at a non-frozen toy geometry (T = 4, T_a = 3, L = 40; `[20261212, 37, 8, 999, 0]`) was run and its output printed: M_vertex ≈ 0.869, M_exact ≈ 1.001, M_perm ≈ 0.858, median hop count 4. At T = 4 edges are short (no core edge with s ≥ 12), so this geometry differs from the frozen one. The thresholds TOL_P = 0.03, EXACT_MAX = 1.02 and HP_PRED = 0.95 were written into the script before this run and were not changed after it. The unit tests (`test_cli_timing_small_geometry_and_summary`) run the same toy geometry and check only structure.
- **Frozen-geometry timing probe:** `[20261212, 37, 8, 999, 0]` at T = 20, L = 60 on the sandbox; only wall times, peak RSS and group sizes read; d/s values **not** read. Values: N = 71 856, n_A = 3140, 1114 core vertices, 4.93 × 10⁶ antichain pairs, 1.20 × 10⁶ edges; wall 608 s (relation 149 s, witness pass 425 s, five Dijkstra runs and statistics 31 s), peak RSS 2.05 GB, one process; the full test suite ran on the second core for ≈ 3.5 min of that time. The probe ran the earlier ratio-permutation code (module loaded before the switch to residuals); the work per replicate is the same. No threshold or rule was changed after reading these values.
- No E4-namespace seed (`[20261212, 37, 8, rep]`, rep = 0…9) has been drawn.

## 7. Limitations fixed in advance

- One antichain rule, one density, one region, one cutoff, one count convention; ℓ = 42 is out of reach (PR #135 §3).
- The permutation null preserves topology, so edges with s slightly above ℓ (present only because d̃ fell below 24) stay in the graph; their residuals are permuted among themselves within their 1-unit bin. The null therefore tests correlations of error with position given the edge set, not the selection of the edge set.
- Three permutations per replicate; the permutation-to-permutation spread is reported but is part of the replicate variance in the primary interval.
- MARGINAL-SUFFICIENT would not identify a correction; it would say which kind of correction is needed.
- AI-mediated design; the later-pass review is not independent external peer review.

### 7a. Later-pass review addendum (2026-12-13, session `rd-claude-20261213T043933Z-fa6d7a941c1f`; value-blind, no rule changed)

No threshold, band, seed, geometry, replicate count or code line was changed by the review; only this addendum and the batch-spec `description` (which still said "permuted d~/s ratios") were edited. No E4-namespace seed (`[20261212, 37, 8, rep]`, rep = 0…9) was drawn by the review.

- **Toy disclosure, clarified.** Re-running the §6 toy replicate (T = 4, T_a = 3, L = 40, `[20261212, 37, 8, 999, 0]`) with the residual code at the PR head gives M_vertex 0.8693, M_exact 1.0006, M_perm 0.8568, median hop count 4. The §6 value M_perm ≈ 0.858 therefore most likely came from the earlier ratio null; the null was switched after that toy value was printed. The stated reason (§1: the ratio varies like 1/s inside a bin at s < 1) holds independently of any value, and the two nulls gave nearly the same toy number, so the switch did not select a favourable result.
- **Reviewer toy sensitivity check (seen; timing namespace, toy geometry only).** On `[20261212, 37, 8, 999, 7]` at T = 4, T_a = 3, L = 40, residuals were reassigned inside each 1-unit bin in rank order of the lower endpoint time (same within-bin multiset, strongest monotone height correlation). The band median moved by ≈ +0.03 (low t → small residual) and ≈ +0.006 (high t → small residual) relative to the mean of three permutations; on that toy replicate the real residuals correlate with the lower endpoint time (Pearson r ≈ 0.39) and M_vertex − M_perm ≈ +0.06. At T = 4 these numbers do not predict the frozen geometry and set no threshold. They show that the band-median statistic responds to position-correlated residuals, and that a correlation effect of about the tolerance size (0.03) can lie inside the MARGINAL-SUFFICIENT band: that verdict bounds the correlation contribution by ≈ 0.03, it does not show it is zero.
- **Pre-run alternative expectation (reviewer, hypothesis).** Edge errors are plausibly correlated through endpoint heights (an element's height enters the common-future volume of all its edges), so CORRELATION-COMPRESSES or CORRELATION-RELIEVES are live outcomes, not only MARGINAL-SUFFICIENT.

---

*Sections 8 onwards (execution, results) are added only after the frozen run.*

## 8. Execution (2026-12-13)

- Later-pass review of the preregistration: **PASS** ([record](https://github.com/shaden7/emergence-lab/pull/140#issuecomment-7666101043)); value-blind review edits (§7a, batch-spec description); CI success on b581729; squash-merged with expected-head guard → main **d4457e0**.
- Dispatched from main d4457e0 by Director session `rd-claude-20261213T043933Z-fa6d7a941c1f` → Actions run [49068487649](https://github.com/shaden7/emergence-lab/actions/runs/49068487649), attempt 1, completed-success (plan, tests on the exact commit, once-only marker before any chunk, 10 chunks, collect). Release [`batch-issue37-e4-path-selection-v1`](https://github.com/shaden7/emergence-lab/releases/tag/batch-issue37-e4-path-selection-v1): `batch_results.tar.gz` sha256 0ed4f8f5… and `batch_manifest.json` sha256 5dbafc1e… (both match `batch_results.sha256`); manifest status **COMPLETE**, no chunk failed, no unexpected artifact.
- All 10 chunk manifests record code_revision d4457e0 and script sha256 4c08daf0… (equal to the script on main). Host: GitHub-hosted `ubuntu-latest`, nproc 4, one process per chunk. Per chunk: wall 441–803 s (≈ 1.6 h total), peak RSS 2.04–2.08 GB. No refusal (N 71 456–72 437 < 90 000); no cap bound; no chunk near the 90 min timeout.
- Summary: `python scripts/causal_set_e4_path_selection.py --summarize <chunks> --out <dir>` on main d4457e0 in the Director sandbox, after downloading the assets through the REST asset endpoint. Primary statistics re-computed from the rows with separate code (identical). Copies: [`summary.json`](experiments/2026-12-13-causal-set-e4-path-selection/summary.json), [`batch_manifest.json`](experiments/2026-12-13-causal-set-e4-path-selection/batch_manifest.json).

## 9. Results (numerical observations, frozen rules of §3.6)

| step | outcome |
|---|---|
| 1 completeness | 10/10 `ok` |
| 2 controls | z_N = +0.06, z_safe-minimal = −0.61 → PASS |
| 3 top gate | top-changed count **0** in every bin → PASS |
| 4 positive control | max M_exact = 1.000 (band q₀.₉₅ ≤ 1.000011 in every replicate) → PASS |
| 5–8 primary | Δ_P = M_perm − M_vertex: median **−0.029**, [Δ₍₂₎, Δ₍₉₎] = [**−0.0386, −0.0266**]; Δ₍₂₎ < −0.03 < Δ₍₉₎ → **INCONCLUSIVE** |

**Frozen verdict: INCONCLUSIVE.** The interval lies wholly below zero but straddles the −0.03 band edge, so neither MARGINAL-SUFFICIENT nor CORRELATION-RELIEVES applies. Note (review edit, value-blind): §4 anticipated INCONCLUSIVE as "replicate spread too large"; here the interval is narrow (width ≈ 0.012, well inside the 0.06 band) and the outcome is due to its **location** at the band edge, not to spread. More replicates under a fresh namespace could resolve the side, but the ±0.03 edge is a convention, so neither side would change the substantive reading below.

**Secondary (reported, no verdict):** median M_vertex 0.869, [0.860, 0.874] (fresh-seed replication of E3's 0.871, [0.863, 0.875]); median M_perm **0.838**, [0.829, 0.844]; `hp_prediction_met` = true (≤ 0.95); median M_exact 1.000.

**Descriptive (no gate):** Δ_P < 0 on 10/10 replicates (sign-test p = 0.002, not a frozen statistic). Spread of the three permutation band medians within a replicate 0.001–0.006. Sub-bands: M_vertex 0.872–0.888 (s ∈ [12, 24)) and 0.836–0.862 (s ∈ [24, 36]); M_perm 0.840–0.857 and 0.815–0.832. No unreachable pair. Median band hop count 5 in every replicate. Core–core edges with s ∈ [12, 24): median d̃/s 1.005; quantiles (medians over replicates) q₀.₀₅ 0.949, q₀.₂₅ 0.981, q₀.₇₅ 1.032, q₀.₉₅ 1.078.

## 10. Interpretation (hypotheses, not established)

- Independent edge errors with the same per-bin marginal law of d̃ − s compress band paths at least as much as the real ones (M_perm 0.838 vs M_vertex 0.869, on every replicate). This is consistent with H_P's core claim that position correlations are **not needed** to produce the compression. H_P's preregistered **primary** prediction (MARGINAL-SUFFICIENT) was **not met**; only its secondary prediction (median M_perm ≤ 0.95) was. The frozen rules do not classify it as MARGINAL-SUFFICIENT, because the real errors compress about 0.03 less than independent ones and that difference is at the tolerance edge.
- The sign (real correlations relieve, not add, compression) matches the reviewer's toy sensitivity check (§7a), where real residuals correlated with endpoint height and the planted low-t correlation also raised the band median. A candidate mechanism, untested: errors shared by edges at the same endpoint make good and bad edges cluster, so fewer independent low-weight routes are available to the minimum.
- Median single edges are nearly unbiased in [12, 24) (median d̃/s 1.005) while paths use ≈ 5 hops and land ≈ 13 % short: the compression comes from the selection of low-error routes among many, as standard first-passage-percolation behaviour would suggest (not verified against a specific reference here).
- Consequence for the next design (hypothesis): both neighbouring outcomes (MARGINAL-SUFFICIENT, CORRELATION-RELIEVES) point to path-level selection over the spread of d̃ − s, not to a median edge bias, as the leading cause. A correction should act at path level (or on the spread); recalibrating the median edge length would not remove it. Any such calibration must be fitted on a held-out namespace, not on E1–E4 data.
- None of this passes gate 1, selects d_m, or says anything about physical spacetime. Issue #37 remains **UNDECIDABLE**.
