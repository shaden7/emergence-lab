# Issue #37 — causal-set arm: E5 preregistration (calibration transport across cutoff and hop number)

**Status:** preregistration draft (2026-12-13), PR #143. Sections 1–7 are frozen when a later-pass review records PASS and the PR merges. The script sets `PREREGISTERED = True` in this PR so the frozen spec can run after merge; the once-only spec can be dispatched only from `main`, so the review/merge gate is what keeps namespaces 9–11 unused until then. The hosted probe ran with `PREREGISTERED = False` (commits 84ae91a, 703e865). **No seed of namespaces 9, 10 or 11 has been drawn.** Builds on the reviewed [E5 design note](ISSUE37_CAUSAL_SET_E5_DESIGN_NOTE_20261213.md) incl. addendum §5a, and on E4 ([prereg](ISSUE37_CAUSAL_SET_E4_PATH_SELECTION_PREREG_20261213.md), PR #141).

## 1. Question

E3/E4 found that the vertex-count path metric d on the ESV spatial graph compresses band distances (median d/s ≈ 0.87 at ℓ = 24). A constant calibration factor κ fitted at one geometry passes D1(b) on any further namespace of the **same** geometry by construction (design note §2). **Is a constant κ₂₄ = 1 / median M_vertex(ℓ = 24) a transportable length calibration?** It is admissible for gate 1 only if it holds along both axes the review addendum separates:

- **Cutoff axis (transport arm):** ℓ′ = 32 at fixed density; band paths keep about the same hop count, while per-edge volumes grow ∝ ℓ³, so the relative edge error shrinks.
- **Hop axis (hops arm):** ℓ = 24 fixed, band extended to s = 60 (2.5 ℓ), so far pairs need more hops at the same edge-error spread.

**Hypothesis (FPP reading, not tested):** the compression is a minimum-selection effect over the spread of d̃ − s, as in first-passage percolation. Predictions: transport **DRIFTS-UP** (smaller relative spread → less compression), hops **DRIFTS-DOWN** (more hops → more compression). TRANSPORTS on either axis is a live outcome and contradicts that reading on that axis.

## 2. Arms and geometry (flat 2+1 D Poisson slab, ρ = 1, minimal-element antichain, vertex count, E4 code path)

| arm | ns | ℓ | T | T_a | L | band (closed) | sub-bands | expected N |
|---|---|---|---|---|---|---|---|---|
| fit | 9 | 24 | 20 | 16 | 60 | [12, 36] | [12, 24), [24, 36] | 72 000 |
| transport | 10 | 32 | 24 | 20 | 80 | [16, 48] | [16, 32), [32, 48] | 153 600 |
| hops | 11 | 24 | 20 | 16 | 84 | [12, 60] | [12, 24), [24, 36), [36, 48), [48, 60], [12, 36], **[36, 60]** | 141 120 |

Margin rule ([target-scale note](ISSUE37_CAUSAL_SET_TARGET_SCALE_20261212.md)): h = ℓ/2, T = h + 8, T_a = h + 4, L = 2h + band top, core |x|, |y| ≤ L/2 − h. Edges: kept and d̃ < ℓ, d̃ = 2 (V/ζ₃)^{1/3}, V = vertex count. Weightings on the one edge set: vertex (d̃) and exact (s, positive control). 10 replicates per arm, seeds `[20261212, 37, ns, rep]`, rep = 0..9. Draws above `max_elements` = expected N + 10√(expected N) are refused and recorded (probability negligible).

## 3. Statistics and frozen rules

M_arm(rep) = median of d/s over core–core pairs in the stated band (vertex weighting). Ratio of replicate medians with the conservative order-statistic interval [x(2)_num / x(9)_den, x(9)_num / x(2)_den]; coverage of the ratio of population medians ≥ 0.9785² ≈ 0.957.

- **Primary T (transport):** R_T = median M_transport[16, 48] / median M_fit[12, 36] (equivalently κ₂₄ · M_transport).
- **Primary H (hops):** R_H = median M_hops[36, 60] / median M_fit[12, 36].
- **Verdict per primary**, in this order: **CONTROL-FAIL** (|z| ≥ 3 for N or for the side-safe minimal count against the exact expectation, in either arm involved); **TOP-LIMITED** (in either arm, some 2-unit s-bin with a core edge has > 1 % of core–core pairs whose edge status or weight changes between T_a and T); **DETOUR-LIMITED** (some replicate has exact-weight band median > 1.02); then on the interval with tolerance 0.03: **TRANSPORTS** (within [0.97, 1.03]), **DRIFTS-UP** (lower end > 1.03), **DRIFTS-DOWN** (upper end < 0.97), else **INCONCLUSIVE**.
- **Gate-1 consequence:** κ₂₄ is admissible for D1(b) only if both primaries are TRANSPORTS. Otherwise D1(b) cannot be served by a constant κ at these scales (design note §5); this is recorded, not repaired inside E5.

Implemented in `scripts/causal_set_e5_transport.py` (`summarize`, `ratio_verdict`, `gated`), tested on constructed inputs (`tests/test_causal_set_e5_transport.py`).

## 4. Descriptive (no verdict depends on these)

Per arm and sub-band: ratio to M_fit with interval; path ratio by hop count (median of per-replicate medians); median hop count in the band; edge-level d̃/s median and IQR/median for core edges with s ∈ [ℓ/2, ℓ) (addendum §5a: spread at both cutoffs, to attribute a transport drift); exact-weight medians; hops-arm [12, 36] vs fit (same ℓ, larger L: a consistency check of the boundary margin).

## 5. Execution

`configs/batch/issue37-e5-transport-v1.json`: once-only, 30 chunks (one work item = arm × replicate each, order fit 0–9, transport 0–9, hops 0–9), `max_parallel` 20, `timeout_minutes` 210 (≈ 2.3 × the slowest probe item, §6a). Script refuses non-timing runs unless exactly the three arms and 10 replicates are requested. Frozen dispatch only after review and merge, from `main`.

## 6. Engineering probe (timing namespace, redacted)

Probe spec `configs/batch/issue37-e5-probe-v1.json` (`once: false`): one sprinkling per arm, `[20261212, 37, ns, 999, 0]`. Rows hold only sizes, wall times and peak RSS (redaction tested); no distance or ratio was written or read. First attempt, run 49135836959 (commit 84ae91a): fit chunk succeeded (562 s wall, values redacted); transport and hops chunks failed in < 1 s because `max_elements` (1.25 × expected N) exceeded the library ceiling `SCALABLE_HARD_MAX_ELEMENTS` = 150 000. Fixes in this PR: `max_elements` = expected N + 10σ; ceiling raised to 170 000 (largest round value ≤ `max_elements_for_memory(16 GiB)`); the batch runner now echoes bounded stdout/stderr tails into the job log, because workflow artifacts are not downloadable from the Director sandbox (blob-storage host refused by the proxy). Second attempt: §6a.

### 6a. Probe results (run 49137749165, commit 703e865, hosted `ubuntu-latest`, values from the job logs)

| arm | N | n_A | antichain pairs | relation s | witness s | graph s | wall min | peak RSS GB |
|---|---|---|---|---|---|---|---|---|
| fit | 71 564 | 3 110 | 4.83 × 10⁶ | 118 | 621 | 13 | 12.6 | 2.05 |
| transport | 153 685 | 5 664 | 1.60 × 10⁷ | 606 | 4 858 | 92 | 93.0 | 5.78 |
| hops | 140 899 | 6 164 | 1.90 × 10⁷ | 241 | 3 538 | 104 | 65.0 | 5.09 |

Peak RSS is reached at the relation stage in all arms: ≈ 1.96 × the packed relation at N ≈ 154 000 (3.2 × at N ≈ 72 000, where fixed overheads dominate), below the 9.4 GB projection and inside 75 % of the 16 GB runner; no cap bound. The transport witness stage is ≈ 1.6 × slower per pair·N than the hops arm on its runner (runner variance or cache effects; not investigated). Projected frozen cost: 10 × (12.6 + 93 + 65) min ≈ 28 job-hours on free hosted runners, ≈ 3 h wall with 20 concurrent jobs. The 210 min timeout leaves 2.3 × margin on the slowest item; a timeout is archived as INCOMPLETE, not rerun.

## 7. Unchanged after any frozen draw

No arm, ℓ, T, T_a, L, band, sub-band, core, tolerance, interval rule, verdict order or replicate count is changed after any replicate of namespaces 9–11 is drawn.

## 8. Evidence level

Design/preregistration only. E1–E4 are reviewed numerical observations; the FPP reading is a hypothesis. Gate 1 not passed; Issue #37 UNDECIDABLE.
