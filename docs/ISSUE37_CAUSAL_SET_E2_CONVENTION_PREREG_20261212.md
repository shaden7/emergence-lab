# Issue #37 causal-set arm: E2 count-convention test at the ESV cutoff (preregistration)

**Status:** sections 1–7 are **frozen** in the commit that adds this file, before any seed of namespace `[20261212, 37, 6, rep]` is drawn. They take effect only after a later-pass review in a separate session; the run is dispatched only after that review merges this file. E2 is **non-gated** for Issue #37: it draws no Issue-37 target seeds and computes no walk, Q curve, n̄ slope or UV/IR contrast. Gate 1 is **not** passed by this record. Issue #37 remains **UNDECIDABLE**. Written 2026-12-12 by scheduled Director session `rd-claude-20261212T083946Z-124685716af2`.

- Script: `scripts/causal_set_e2_convention.py` (sha256 recorded in each chunk manifest). Tests: `tests/test_causal_set_e2_convention.py`.
- Batch spec: `configs/batch/issue37-e2-convention-v1.json` (`once: true`, 10 chunks, one replicate each).
- Sources: [target-scale statement](ISSUE37_CAUSAL_SET_TARGET_SCALE_20261212.md) (PR #135, §2 and §4a), [ESV record](ISSUE37_ESV_LITERATURE_COMPARISON_20261211.md) (PR #132, H3), [E1 record](ISSUE37_CAUSAL_SET_E1_FREEZE_20261211.md).

## 1. Question

**H3 (from PR #132):** the E1 compression of the meso-cutoff path metric (per-sprinkling median d/s ≤ 0.36) is driven by the discrete count convention, not by the construction as such. ESV's texts do not state the convention.

E2 asks, on the **same** sprinklings at the ESV-scale cutoff ℓ = 24: does the per-sprinkling median d/s differ between
- the **exclusive** count, V_x(c) = |Fut(A) ∩ Past(c)| with V = 0 kept (the merged project choice), and
- the **closed** count, V_c(c) = V_x(c) + 1 + |A ∩ Past(c)| (c and the antichain elements below c are counted; V_c ≥ 3 for every common-future c)?

**Expectation stated before the run (hypothesis, not a result):** by the merged monotonicity fact, exclusive-count compression persists at ℓ = 24, and the closed count gives larger d/s (Δ > 0). The test is two-sided.

## 2. Design

| item | frozen value |
|---|---|
| region | flat 2+1 Minkowski slab [0, T) × [−L/2, L/2)², T = **20**, L = **60**, ρ = 1 (Poisson mean 72 000) |
| antichain A | all minimal elements (as E1; the antichain question H1 is **not** tested) |
| replicates | **10**, paired: both conventions on each sprinkling |
| seeds | `default_rng(SeedSequence([20261212, 37, 6, rep]))`, rep = 0…9. Timing: `[20261212, 37, 6, 999, rep]`, values not reported |
| element guard | explicit `max_elements = 90 000` (PR #135); a draw above it is recorded as a refusal, not redrawn |
| cutoff | ℓ = **24**: edge iff d̃ < 24 ⟺ V ≤ 1809 (d̃ = 2(V/ζ₃)^{1/3}, ζ₃ = π/3) |
| truncation for the top check | T_a = **16** (same sprinkling, columns with t < 16) |
| core | antichain elements with \|x\|, \|y\| ≤ L/2 − ℓ/2 = 18 |
| primary band | core–core pairs with Euclidean s ∈ [12, 36] = [ℓ/2, 1.5ℓ] |

## 3. Definitions and frozen rules

**3.1 Pair minima.** For every antichain pair (a, b) and each convention, V(a, b) is the minimum of the convention's count over common-future elements c (a ≺ c, b ≺ c). No common future: `nocf`, no edge. The pair is **kept** iff some minimum-volume witness is side-safe (merged `side_safe_elements` rule: the whole past cone of c down to t = 0 lies inside the rectangle); otherwise it is **side**-censored and has no edge. This is the merged class rule, applied per convention.

**3.2 Graph and metric.** Vertices: A. Edge iff kept and d̃ < ℓ; weight d̃. V = 0 (exclusive only) gives zero-weight edges, kept, so d is a pseudometric (E1 §6). d = Dijkstra path distance on the whole slab graph (no disc restriction). Unreachable pairs have d = ∞ and enter medians as +∞.

**3.3 Primary statistic.** M_κ,k = median of d/s over unordered core–core pairs with 12 ≤ s ≤ 36, for convention κ on replicate k, at T = 20. **Δ_k = M_closed,k − M_exclusive,k.**

**3.4 Top-censoring gate (per convention).** For core–core pairs, per s-bin (width 2 on [0, 36) plus one overflow bin ≥ 36), a pair is *top-changed* if its edge status or weight differs between the T_a = 16 truncation and T = 20. Pooled over replicates, the top-changed fraction must be ≤ 0.01 in every bin that contains at least one T = 20 edge. The fraction's denominator is the number of **core–core pairs** in the bin (all pairs, not only edges), as in E1 §3.1 *(clarified 2026-12-12 in the later-pass review, before any E2-namespace seed was drawn; this states what the script already computes)*. The changed count per T = 20 edge is reported descriptively, without a gate. Rationale (planning heuristic): an element above t = 16 has a continuum past volume above A of ≈ π/3·14.4³ ≈ 3100 ≫ 1809, so edges should not depend on elements above 16, and a fortiori not on elements above 20. The structural identity "every minimal element has t < 16" is asserted (abort otherwise).

**3.5 Analytic controls (Mecke; no fitted parameter).** z-scores over the 10 replicates (sample sd) for N (expected 72 000) and for the number of side-safe minimal elements, E = ∫₀^{min(T, L/2)} (L − 2t)² e^{−πt³/3} dt. PASS iff |z| < 3 for both.

**3.6 Verdict, evaluated in this order (value-blind):**
1. Fewer than 10 `ok` replicates or any rep missing → **INCOMPLETE** (no other number used; never rerun under this namespace).
2. Controls FAIL → **CONTROL-FAIL**.
3. Top gate fails for either convention → **TOP-LIMITED** (Δ reported, not interpreted).
4. Exact two-sided sign test on the nonzero Δ_k gives p ≤ 0.01 **and** |median Δ| ≥ 0.2 → **CONVENTION-SENSITIVE**.
5. Otherwise, if the order-statistic interval [Δ₍₂₎, Δ₍₉₎] (≈ 97.9 % for the median, n = 10) lies inside (−0.2, 0.2) → **EFFECT-BELOW-0.2**.
6. Otherwise → **INCONCLUSIVE**.

**Descriptive only (no gate):** for each convention, whether every M_κ,k lies in [0.95, 1.05] (the E1 D1(b) band); M in the sub-bands [12, 24) and [24, 36]; unreachable and zero-distance fractions; quantiles of d/s; per-bin nocf/side/kept/edge counts, V = 0 counts and median d̃ − s; zero-weight edge counts; the largest edge separation.

The summary is computed by `--summarize` on the collected chunk outputs. No threshold, band, ℓ, T, T_a, L, core or replicate count is changed after any replicate of the frozen namespace is drawn.

## 4. What each verdict would and would not show

- **CONVENTION-SENSITIVE:** a numerical observation that, at this geometry, antichain and cutoff, the inclusion convention changes the path metric by ≥ 0.2 in median d/s. It supports H3 as a *possible* account of the E1 degeneracy; it does not establish which convention ESV used, nor that either convention reproduces Euclidean distance.
- **EFFECT-BELOW-0.2:** the convention does not explain the E1 compression at this scale; H1 (antichain) or the region then become the next candidates.
- Neither outcome passes gate 1, selects d_m, or says anything about physical spacetime.
- A closed-convention M within [0.95, 1.05] would be a descriptive observation only; using it for d_m selection needs a new frozen design.

## 5. Budget and host

Single-replicate timing probe on the 2 vCPU / 8 GB sandbox (namespace 999; only timing read, §6): ≈ 14 min and 2.1 GB peak per replicate, so 10 replicates ≈ 2.3 CPU-h (below the 6.5 CPU-h projected in PR #135, because both conventions and the truncation share one witness pass). Frozen run: batch path (WORKFLOW_POLICY §3a item 5), 10 chunks × 1 replicate on hosted `ubuntu-latest` (4 vCPU / 16 GB for public repositories), `max_parallel` 10. Measured peak RSS 2.1 GB per replicate; the 16 GB host leaves > 25 % headroom. Chunk timeout 60 min (≈ 4× the probe's 14 min). A timeout is recorded as INCOMPLETE, never rerun.

## 6. Disclosure: what was seen before freezing

- The timing probe `[20261212, 37, 6, 999, 0]` was run by this session on commit-equivalent code. Only wall times, peak RSS and group sizes were read from its output; the d/s statistics were **not** read. Read: N = 72 280, n_A = 3170, 1120 core vertices, 5.02 × 10⁶ antichain pairs; wall 828 s (relation 143 s, fused witness pass 663 s, graphs and Dijkstra 17 s), peak RSS 2.08 GB, one process. No code, threshold or rule was changed after reading these values; the spec timeout was set from them.
- E1 results (merged) were known: zero-volume degeneracy and per-sprinkling median d/s ≤ 0.36 at d_m ≤ 4, on a different slab and seed namespace.
- No E2-namespace seed has been drawn.

## 7. Limitations fixed in advance

- One antichain rule (minimal elements, heights up to ≈ 1.6), one density, one region. The closed count is one reading of 1905 Eq. (4), not the only alternative to the exclusive count.
- The band [12, 36] reaches only 1.5ℓ because the slab is 60 wide; pairs with s < ℓ can be joined by a direct edge.
- ℓ = 42 (ESV's upper value) is out of reach at this scale (PR #135 §3).
- AI-mediated design; the later-pass review is not independent external peer review.

---

*Sections 8 onwards (execution, results) are added only after the frozen run.*

## 8. Execution (2026-12-12)

- Dispatched from main **f36db58** (PR #136 merge) by Director session `rd-claude-20261212T123948Z-e9f622a3a8e1` → Actions run [48976200038](https://github.com/shaden7/emergence-lab/actions/runs/48976200038), attempt 1, completed-success. Once-only marker created at 12:52:36 UTC before any chunk ran; release [`batch-issue37-e2-convention-v1`](https://github.com/shaden7/emergence-lab/releases/tag/batch-issue37-e2-convention-v1) holds `batch_manifest.json` (sha256 6de56800…), `batch_results.tar.gz` (sha256 41bae062…, matches `batch_results.sha256`). Manifest status **COMPLETE**, no failed chunks, no unexpected artifacts.
- Every chunk manifest records code_revision f36db58 and script sha256 b93ac5a9… (equal to the script on main). Host: GitHub-hosted `ubuntu-latest`, nproc 4. Per replicate: wall 804–1399 s, peak RSS 2.06–2.10 GB; total ≈ 2.5 CPU-h. No refusal (N 71 399–72 455 < 90 000); no cap bound.
- Summary: `python scripts/causal_set_e2_convention.py --summarize <chunks> --out <dir>` on main f36db58, run in the Director sandbox after downloading the release assets through the REST asset endpoint. Copies: [`summary.json`](experiments/2026-12-12-causal-set-e2-convention/summary.json), [`batch_manifest.json`](experiments/2026-12-12-causal-set-e2-convention/batch_manifest.json).

## 9. Results (numerical observations, frozen rules of §3.6)

| step | outcome |
|---|---|
| 1 completeness | 10/10 `ok` |
| 2 controls | z_N = −1.01, z_safe-minimal = +0.25 → PASS |
| 3 top gate | top-changed count **0** in every bin, both conventions → PASS |
| 4 primary | Δ_k > 0 for 10/10, sign test p = 0.00195; median Δ = **0.991** ≥ 0.2 |
| **verdict** | **CONVENTION-SENSITIVE** |

Order-statistic interval [Δ₍₂₎, Δ₍₉₎] = [0.893, 1.013].

**Descriptive only (no gate):**
- Per-replicate M_exclusive: 0.067–0.220. In the band, 1 019 205 of 4 648 100 pooled core pairs (22 %) have d = 0; 72 401 zero-weight edges in total; no unreachable pair.
- Per-replicate M_closed: 1.085–1.108 (sub-bands [12, 24): 1.100–1.123; [24, 36]: 1.071–1.091); no zero distance, no unreachable pair. Neither convention has every M in the E1 D1(b) band [0.95, 1.05]: the closed count exceeds Euclidean s by about 9–11 %.
- Largest edge separation: 25.8 (exclusive), 24.1 (closed).

## 10. Interpretation (hypotheses, not established)

- **Observation:** at T = 20, L = 60, ρ = 1, minimal-element antichain and ℓ = 24, switching from the exclusive to the closed count raises the median core-band d/s from ≈ 0.1 to ≈ 1.1 on every one of 10 paired sprinklings. This supports H3 as a *possible* account of the E1 compression (§4). It does not show which convention ESV used.
- The exclusive-count compression persists, and is stronger, at the ESV-scale cutoff (E1: median d/s ≤ 0.36 at d_m ≤ 4). Zero-volume (V = 0) edges are a plausible mechanism (22 % zero distances), not a demonstrated one.
- The closed-count M ≈ 1.09–1.10 is **not** within [0.95, 1.05]. Possible reasons, untested: graph-path detour excess, the d̃ calibration bias at finite V, the slab geometry or the antichain choice (H1). Using the closed count for d_m selection needs a new frozen design (§4).
- Gate 1 is not passed; no d_m is selected; nothing here concerns physical spacetime. Issue #37 remains **UNDECIDABLE**.

