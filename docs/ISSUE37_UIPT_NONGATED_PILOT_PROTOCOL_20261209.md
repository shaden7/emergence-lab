# Issue #37: non-gated Type-II UIPT pilot — protocol freeze (2026-12-09)

**Status:** protocol **frozen before any seed in namespace k = 70 is drawn**. Non-gated, **non-confirmatory** feasibility pilot (design memo `docs/ISSUE37_CALIBRATION_POWER_DESIGN_20261128.md`, "memo", §4.1 and gate 5). It is not a windows/power preregistration, not a run authorization and gives no verdict on Issue #37. Issue #37 remains **UNDECIDABLE**.

**Base:** main ef07194 (PR #125 integrated as 87fa3c3, followed by docs-only handoff commits).
**Frozen code:** `scripts/uipt_nongated_pilot.py` (its sha256 is recorded in every chunk and checked by `analyze`); sampler `src/emergence_lab/uipt_peeling.py`, sha256 `58c82f59073b36b94d221b2baa813992e8fcafe4f3a921f6ca1a93484efd134f` (freeze record §2); Python 3.13.18.

**Question.** For Type-II UIPT local samples at R_sample = 20, (a) what are the between-map distributions, covariance and cost of the per-map effective-dimension curves d_H(r) and d_s(s); (b) does any contiguous UV/IR window pair have a non-degenerate IR reference under a frozen admissibility rule, on the restricted grid and on the extension grid; and (c) how large are the spurious UV−IR contrasts that the same estimators produce on constant-dimension controls (open decision D1)?

## 1. Decision D1: the control family for δ

The readiness record (`docs/ISSUE37_PREREG_READINESS_REASSESSMENT_20261209.md` §4.2) left D1 open. Decision:

1. **Deterministic planar lattices** — triangular (degree 6, a simple planar triangulation), square (degree 4) and honeycomb (degree 3). Each has constant dimension 2 at all scales in the asymptotic sense. They are evaluated **through the same estimator code as the UIPT maps**: closed BFS balls B(r) and `spectral_dimension.graph_even_returns` on the induced patch of graph radius 22 about the origin (all degrees within distance 21 are complete, so every q_t, t ≤ 18, and every B(r), r ≤ 20, equals its infinite-lattice value). For each window pair W, the lattice-derived margin is
   δ_lat(W) = max(0, max over the three lattices of −Δ_lattice(W)),
   i.e. the largest spurious UV *decline* on any lattice. Lattices are deterministic, so this is an exact value, not an estimate.
2. **Sampler-resolution floor** ρ = 0.10 per channel. For d_s it is the equivalence margin established for the ds composite between R = 20 and R = 16 (PR #123). For d_H **no comparison in d_H units exists**; ρ_H = 0.10 is adopted by convention and is flagged as an open gap (§6).
3. **Combination rule (proposal for the preregistration):** δ(W) = max(δ_lat(W), ρ). The pilot reports both components for every window pair. The preregistration may only make δ larger (e.g. a stricter matched control), never smaller.

**Justification and limits.**
- No matched null for the UIPT cells exists: there is no random planar map with known constant finite-scale dimension. Lattices are the only constant-dimension controls whose finite-scale estimator curves are exactly computable.
- They are **not matched** in local disorder, degree heterogeneity or root law (UIPT root is degree-biased; lattices are vertex-transitive). A UIPT contrast exceeding δ is therefore at most "**exceeds planar-lattice discretization and sampler resolution**". It is not, by itself, "non-artifactual" in the full memo §4.2 sense. This label must be carried into any later preregistration; the stronger claim needs a matched finite-size or disorder control, or remains out of reach (memo §4.2: report directionally, no calibrated robust reduction).

### 1.1 Control observation (deterministic, computed in this PR)

`python scripts/uipt_nongated_pilot.py controls <out>` (sandbox, 0.7 s). Exact checks in `tests/test_uipt_nongated_pilot.py`: square-lattice B(r) = 2r² + 2r + 1 and q_t = (C(2t, t)/4^t)²; triangular B(r) = 3r² + 3r + 1, q_1 = 1/6, q_2 = 90/6⁴; honeycomb shells 3r.

| lattice | d_H(1) | d_H(8) | d_H(10) | d_s(1) | d_s(7) | d_s(9) |
|---|---|---|---|---|---|---|
| triangular | 1.441 | 1.913 | 1.930 | 2.526 | 1.949 | 1.960 |
| square | 1.379 | 1.910 | 1.928 | 1.660 | 1.949 | 1.960 |
| honeycomb | 1.322 | 1.908 | 1.927 | 1.696 | 1.950 | 1.961 |

**Numerical observation (deterministic controls):** both dyadic estimators **rise towards 2 from below** on constant-dimension lattices (d_s on the triangular lattice is the exception at s = 1–2, where it starts above 2). The estimators alone therefore produce **spurious UV declines**:

| channel | grid | window pairs | δ_lat range | example |
|---|---|---|---|---|
| d_H | primary (r ≤ 8) | 70 | 0.037 – 0.424 | UV {1,2} vs IR {7,8}: −0.345 / −0.386 / −0.424 (tri / sq / hc) |
| d_s | primary (s ≤ 7) | 35 | 0.025 – 0.203 | UV {1,2} vs IR {6,7}: +0.408 / −0.203 / −0.171 |
| d_H | extension (r ≤ 10) | 210 | 0.021 – 0.445 | |
| d_s | extension (s ≤ 9) | 126 | 0.013 – 0.216 | |

This matters for Issue #37 independently of the pilot: a UV decline of up to ≈ 0.4 in d_H and ≈ 0.2 in d_s is produced by discreteness and the closed-ball / short-time convention in a model with no scale flow at all. It is an estimator property on these controls, **not** a statement about the UIPT.

## 2. Frozen pilot design

| item | frozen value |
|---|---|
| sampler | `sample_uipt_neighborhood(20, seed, fill="lazy", max_vertices=200000, max_total_peel_steps=1000000)` (other caps at defaults, as PRs #122/#123) |
| root law | canonical oriented-root-edge tail (degree-biased), one root per map; no uniform-vertex arm |
| namespace / seeds | k = 70; seed = 70·10¹² + 20·10⁶ + i, i = 0..199 |
| maps | N = 200, 20 chunks of 10, chunk order ascending; resumable across sessions |
| per-map raw output | B(0..20); q_t = P^{2t}(ρ, ρ), t = 1..18 (exact half-kernel identity, so no walker noise); root degree; vertex count; peel/free-fill steps; wall and CPU seconds; per-chunk ru_maxrss |
| derived curves | d_H(r) = log2(B(2r)/B(r)), r = 1..10; d_s(s) = −2 log2(q_{2s}/q_s), s = 1..9 |
| grids | **primary** r ≤ 8, s ≤ 7 (R_pair = 16, reference-checked shells); **extension** r ≤ 10, s ≤ 9 (R_pair = 20; freeze B9 sensitivity) |
| window pairs | UV = {a..b}, IR = {c..d}, contiguous, each of length ≥ 2, b < c (all such pairs; counts in §1.1) |
| contrast | Δ_g = mean_UV d − mean_IR d per map (negative = lower in UV) |
| failures | every capped map recorded, never re-drawn; > 5 % capped → status **SIZE_SELECTED** (freeze §3.1) |

**Not applicable by design (memo §4.1 items 2–3):** within-map root variation (one canonical root per independent map; a local sample has complete neighbourhoods only around its root) and walker noise (returns are computed exactly).

## 3. Frozen analysis (pilot outputs)

Implemented in `analyze`, which refuses to run until all 20 chunks exist and match the frozen script and sampler hashes, labels and seeds.

For each grid × channel × window pair (capped maps excluded from the curves, counted in cost):
- mean, SE and skewness of Δ; σ_U = max(χ² 95 % upper bound on the SD, 95th percentile of the whole-map bootstrap SD), B = 2000, seed 2026120970;
- leave-one-map-out: largest absolute shift of the mean and the map index;
- IR drift D_IR = mean(upper half of IR) − mean(lower half of IR) (halves of ⌊L/2⌋ points; the middle point of an odd window is excluded), its across-map mean and 95 % whole-map percentile bootstrap CI;
- lattice contrasts, δ_lat, ρ and δ_candidate = max(δ_lat, ρ).

Also: mean and SD of every curve point, and the full 19 × 19 covariance and correlation of (d_H(1..10), d_s(1..9)) across maps (paired within-map covariance, memo §2). Per-map raw values are kept in the result file, so a later preregistration can recompute any window pair without re-sampling.

**IR admissibility (frozen):** a window pair is admissible iff the 95 % bootstrap CI of D_IR lies inside [−τ, +τ], **τ = 0.2** dimension units. Rationale: τ is twice the sampler-resolution floor ρ, so a reference window whose internal drift cannot be distinguished from ±ρ-sized effects is still accepted, while a window that drifts by more than about the size of the lattice-derived d_s margins is not called a plateau. Admissible counts at τ = 0.1 and 0.4 are reported **descriptively** and do not change the outcome.

**Pilot outcome (frozen):**
- status **INCOMPLETE** if any chunk is missing (`analyze` refuses); **SIZE_SELECTED** if > 5 % of maps capped; else **COMPLETE**;
- per channel: **FEASIBLE** if at least one window pair is admissible on either grid; otherwise **UNDECIDABLE_UNDER_AVAILABLE_RESOURCES** for that UIPT cell (memo §2: no admissible non-degenerate IR reference; R must not be raised without new validation, freeze §5).

Nothing the pilot computes is confirmatory. In particular the pilot's mean Δ values must not be read as evidence for or against a UV reduction, and must not be used to choose windows by their Δ. Window choice in the preregistration may use admissibility, σ_U, δ and cost only.

## 4. Budget and execution

- **Compute:** sandbox / isolated non-Lightsail compute only (memo §6, freeze §3.2). Planning estimate from PR #123 lazy20 rows: ≈ 1.3 CPU-min per map, i.e. ≈ 4.4 CPU-h for 200 maps (≈ 2.2 h wall on 2 vCPUs); tail risk of a single map > 2 h (max observed 8886 s). **Ceiling:** 12 CPU-h total. If the ceiling is reached before 20 chunks, the pilot stops with status INCOMPLETE and the reason is recorded; maps are never dropped to save time.
- **Execution:** `run <chunk_dir> <worker> 2 <budget_s>` in successive Director sessions; chunk files are committed to this PR branch under `docs/experiments/2026-12-09-uipt-nongated-pilot/chunks/`. `run` prints only chunk ids, wall time and cap counts. Nobody inspects observable values in chunk files before `analyze` (no peeking, no optional stopping); the per-chunk cap count is a cost quantity and may be read.
- **Results:** `analyze` writes `docs/experiments/2026-12-09-uipt-nongated-pilot/results.json`; the controls go to `controls.json` in the same directory.

## 5. Seed namespace (freeze §3.3 update)

k = 70 is assigned to this pilot. Its seeds and values are excluded from any Issue #37 gated inventory, window fitting on target data, or target sample. Unit tests use the reserved test namespace k = 98.

## 6. Evidence classification and limitations

- **Deterministic control observation (this PR):** the lattice curves in §1.1 and the δ_lat ranges. Exact up to float rounding; checked against closed forms.
- **Decisions / conventions (this PR):** D1 (lattice family plus resolution floor), τ = 0.2, the grids, N = 200, the 12 CPU-h ceiling. All are fixed before any k = 70 seed is drawn.
- **Open gaps carried forward:**
  - ρ_H has no sampler comparison in d_H units; B1 (joint ball law) remains open and is what a d_H-unit resolution would need.
  - Lattice controls are not matched in disorder or root law (§1); a UIPT reduction exceeding δ would be "beyond lattice discretization and sampler resolution" only.
  - B3 (narrowed for m ≤ 3), B4, B5, B8 and B9 stand as in the freeze and readiness records. B9 is handled by the two-grid design.
  - The pilot's admissibility rule is a convention. A different rule (e.g. a fitted-plateau test) could reach a different feasibility verdict; the τ sensitivity counts expose part of this.
- **Not established:** any window, δ, Δ*, σ_U, sample size or Issue #37 outcome. No physical-spacetime inference.

## 7. Next step

Execute the 20 chunks in successive Director sessions within the 12 CPU-h ceiling, then run `analyze` once and record the outcome here (§8, to be added after execution), followed by a later-pass review. In parallel, the causal-set gate-1 restart remains on the critical path to 2027-03-31.
