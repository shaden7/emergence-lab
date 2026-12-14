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

## 9. Results (frozen run; added after the draw, sections 1–7 unchanged)

**Run:** once-only `issue37-e5-transport-v1`, dispatched from main **e09af81** (PR #143 merged after [later-pass review PASS](https://github.com/shaden7/emergence-lab/pull/143#issuecomment-7680140755)) → Actions run [49162314862](https://github.com/shaden7/emergence-lab/actions/runs/49162314862), success. The marker release `batch-issue37-e5-transport-v1` was published before the chunks ran. 30/30 chunks succeeded, 0 refused draws. Every chunk pins e09af81 / script sha256 975e518c…. The release assets were downloaded with sha256 matching `batch_results.sha256`. Manifest COMPLETE, no unexpected artifacts. `--summarize` on main produced [`summary.json`](experiments/2026-12-13-causal-set-e5-transport/summary.json). Host: hosted `ubuntu-latest`. Wall per item: fit 7–16 min, transport 45–86 min, hops 46–95 min. Total ≈ 23 job-hours. Peak RSS ≤ 5.66 GB. No cap bound.

**Gates (numerical observation).** Controls pass in all arms: z_N = −0.63 / −1.55 / −0.11 and z_safe = +0.30 / −1.00 / −2.22 for fit / transport / hops. The top gate records 0 changed core pairs in every arm. Positive control: max M_exact = 1.000 in every arm.

**Primary verdicts (frozen rules):** **transport = INCONCLUSIVE; hops = INCONCLUSIVE**, so `kappa_admissible_for_gate1` is **false**.

| primary | point R | 95.7 % order-statistic interval | verdict | FPP-reading prediction |
|---|---|---|---|---|
| R_T = M_transport[16,48] / M_fit[12,36] | 0.997 | [0.961, 1.017] | INCONCLUSIVE (straddles 0.97) | DRIFTS-UP: **not met** (interval lies entirely below 1.03) |
| R_H = M_hops[36,60] / M_fit[12,36] | 0.972 | [0.948, 0.986] | INCONCLUSIVE (straddles 0.97) | DRIFTS-DOWN: not established (interval excludes 1 but not 0.97) |

Replicate medians: M_fit 0.837–0.876 (median 0.857, κ₂₄ = 1.166); M_transport 0.839–0.865 (median 0.855); M_hops[36,60] 0.827–0.840 (median 0.834). The fit-arm spread is wider than in E4 (x(2)…x(9) 0.848…0.874) and sets most of the interval width. The power note in the review anticipated INCONCLUSIVE for |R − 1| between about 0.014 and 0.045.

**Descriptive (no verdict depends on these):**
- Path ratio by hop count (median of per-replicate medians) falls monotonically and is nearly the same in all three arms: for 1–8 hops, fit 0.967, 0.920, 0.888, 0.870, 0.857, 0.847, 0.839, 0.834; transport 0.964, 0.922, 0.895, 0.880, 0.868, 0.858, 0.850, 0.844; hops 0.966, 0.922, 0.897, 0.880, 0.867, 0.856, 0.848, 0.842. It flattens near 0.82–0.83 at 10–17 hops (hops arm).
- Edge-level d̃/s for core edges with s ∈ [ℓ/2, ℓ): median 1.008 / 1.005 / 1.009; IQR/median 0.050 (fit), 0.037 (transport), 0.049 (hops). The relative edge spread shrinks by about a quarter at ℓ′ = 32, while the per-hop path ratio changes by ≤ 0.011.
- Median band hop count: fit 5, transport 6, hops (full band [12, 60]) 7.
- Hops-arm sub-bands vs M_fit: [12,24) 1.029, [24,36) 0.994, [36,48) 0.976, [48,60] 0.965. Hops [12,36] vs fit: 1.007 [0.983, 1.022], so the boundary-margin consistency check is fine.

## 10. Interpretation (hypothesis level; later-pass review 2026-12-14, see §10a)

- The frozen test does not establish κ₂₄ as a transportable calibration, so gate 1 stays not passed. Neither axis gives TRANSPORTS. The hop-axis interval excludes R = 1, but under the frozen rule this is INCONCLUSIVE and not DRIFTS-DOWN.
- Against the FPP reading's cutoff prediction: shrinking the relative edge spread (IQR/median 0.050 → 0.037) left the path ratio at a given hop count almost unchanged, and R_T sits near 1 rather than above 1.03. A minimum-selection effect whose size scales with the relative edge spread would predict less compression at ℓ′ = 32. This weighs against that reading on the cutoff axis but does not refute it, because the frozen verdict is INCONCLUSIVE.
- The common, monotone ratio-versus-hops curve suggests that the compression depends mainly on hop number (path combinatorics) and only weakly on ℓ at these scales. This hypothesis would favour a hop-dependent or asymptotic correction (design note §4) over a constant κ. Testing it needs a new preregistration whose functional form is fixed before any fit, and fresh namespaces.
- Issue #37 stays UNDECIDABLE.

### 10a. Review addendum (later-pass review, 2026-12-14; no number or verdict changed)

- **Hop number vs s/ℓ.** The hop count is an outcome of path selection, not a set input. At fixed ℓ it scales roughly with s/ℓ. So the shared ratio-versus-hops curve fits equally well with a compression that depends only on s/ℓ, which approximate scale invariance of the cutoff construction at ρℓ³ ≫ 1 would give. That reading also predicts what E5 shows: R_T ≈ 1, because the fit and transport bands both cover s/ℓ ∈ [0.5, 1.5], and a drift down on the hop axis, where s/ℓ reaches 2.5. E5 cannot tell "hop combinatorics" apart from "a function of s/ℓ". An E6 design should name both candidate variables and include a contrast that separates them, or should explicitly state that it tests only their joint form.
- **The cutoff axis does not isolate the edge spread.** At fixed density, raising ℓ also raises the number of candidate intermediate vertices per hop (≈ ∝ ℓ²). A minimum-selection effect grows with the number of candidates and shrinks with the spread. The smaller IQR/median at ℓ′ = 32 is therefore not a clean test of the FPP reading. The second bullet of §10 stands only as "weighs against", not as evidence against that reading.
- **Controls.** All |z| < 3. The hops-arm z_safe = −2.22 is the largest; it is recorded here, and no action follows from it under the frozen rule.
