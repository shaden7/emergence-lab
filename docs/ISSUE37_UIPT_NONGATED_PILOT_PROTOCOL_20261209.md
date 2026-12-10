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

## 8. Execution and pilot outcome (added after execution; §1–§7 unchanged)

**Execution record.**
- Chunks 0–10 and 12: Director run rd-claude-20261209T203930Z-e7d3468a74e7, committed at ca6f9b4.
- Chunks 11, 13–17 and 19: Director run rd-claude-20261210T003936Z-33c6c43f2583, committed at 1b5f308. Chunk 18 was committed at 36107a5 before `analyze` was run.
- In the second run each chunk was launched as a single-chunk job, `run <dir> c 20 <budget>`; with 20 workers, worker c selects exactly chunk c. `run_chunk(c)` and the seeds are unchanged.
- The earlier stopped attempt at chunk 14 left no file. Chunk 14 was re-run from its frozen seeds, as planned.
- All 20 chunk files carry the frozen script hash `7985a543…` and sampler hash `58c82f59…` (checked by `analyze`). Environment: Python 3.13.18, NumPy 2.5.3, sandbox (2 vCPU), no Lightsail.
- No observable values were inspected before `analyze`. `analyze` was run **once**, on 36107a5. Output: `results.json`, sha256 `8520c017004ee9f51442ba9503871ddab2aab4439dbee01e1896e5e890e427a4`.

**Cost (numerical observation).**

| quantity | value |
|---|---|
| maps / caps | 200 / 0 (Clopper–Pearson 95 % upper bound on the cap rate 0.015) |
| recorded CPU | 3.59 CPU-h, plus ≈ 0.4 CPU-h from the abandoned first chunk-14 attempt, so ≈ 4.0 of the 12 CPU-h ceiling |
| wall per map | median 10.2 s, p90 89 s, p99 913 s, max 2927 s |
| memory / size | max ru_maxrss 722 MiB; max 148,204 vertices |

Chunk wall times are heavy-tailed: chunk 14 took 2430 s and chunk 18 took 3783 s, against 43–684 s for the other chunks in this run.

**Pilot status (frozen rule): COMPLETE.** Channel outcomes: **d_H FEASIBLE, d_s FEASIBLE.**

| grid | channel | window pairs | admissible (τ = 0.2) | τ = 0.1 | τ = 0.4 | σ_U range (all pairs) | admissible pairs with σ_U < δ_candidate |
|---|---|---|---|---|---|---|---|
| primary | d_H | 70 | 35 | 0 | 65 | 0.63 – 1.12 | 0 |
| primary | d_s | 35 | 35 | 34 | 35 | 0.30 – 0.89 | 0 |
| extension | d_H | 210 | 84 | 28 | 191 | 0.54 – 1.21 | 0 |
| extension | d_s | 126 | 126 | 125 | 126 | 0.23 – 1.00 | 0 |

- σ_U is the per-map upper SD of Δ. Largest leave-one-map-out shift of a mean Δ over the admissible pairs: 0.018 (d_H) and 0.014 (d_s).
- Mean Δ values are in `results.json`. They are **not** summarised here and must not be used to choose windows (§3).

**What the d_H "FEASIBLE" rests on (numerical observation; flagged for review).**
- Only **length-2 IR windows** are admissible for d_H: {3,4} up to {7,8} on the primary grid, and up to {9,10} on the extension grid.
- Every d_H IR window of length ≥ 3 fails. The upper ends of their drift CIs are 0.201–0.59; the closest miss is {8,10} at 0.201.
- The across-map mean of d_H(r) is still increasing at r = 10: 1.94, 2.56, 2.77, 2.89, 3.03, 3.16, 3.27, 3.36, 3.43, 3.49 for r = 1..10.
- The frozen drift statistic of a length-L window compares half-means ⌊L/2⌋ points apart. It is not normalised per scale step, so a 2-point window passes with a one-step rise of up to about 0.19.
- The d_H outcome is therefore **FEASIBLE under the frozen rule only**. Substantively, no d_H plateau of length ≥ 3 is observed at R = 20 on this grid. A preregistration that uses a d_H IR reference must address this, for example with a per-step drift bound or a minimum IR length of 3. Such a rule may be stricter than the frozen one, never laxer, and here it would turn d_H into UNDECIDABLE.

**d_s (numerical observation).** All d_s window pairs are admissible at τ = 0.2. The across-map mean d_s(s) for s = 1..9 is 2.49, 2.15, 1.89, 1.83, 1.83, 1.84, 1.86, 1.87, 1.88. The per-curve-point SD is 0.59–0.70. IR drift CIs for windows inside s = 4..9 lie within ±0.09.

**Literature context (established results, not tested here).** For the UIPT, the Hausdorff (volume-growth) dimension is 4 (Angel 2003) and the spectral dimension is 2 (Gwynne–Miller, Theorem 1.6, which covers Type II). Sources: Angel (2003), https://arxiv.org/abs/math/0208123; Gwynne–Miller, https://arxiv.org/abs/1711.00836. Both pilot curves are finite-range estimates at R = 20 and differ from these asymptotic values. The pilot neither tests nor contradicts these theorems, and the gap is not evidence of scale dependence of the UIPT itself.

**Evidence classification.**
- *Numerical observations:* the cost figures, admissibility counts, σ_U ranges and curve moments above, for seeds k = 70, i = 0..199, with the frozen code.
- *Not established:* any window, Δ*, sample size or verdict on Issue #37. σ_U exceeds δ_candidate in every admissible pair. This is a per-map dispersion: a preregistration needs N large enough that σ_U/√N is small relative to δ. It is not a negative result.
- **Issue #37 remains UNDECIDABLE.** The pilot is non-confirmatory.

**Producer self-review (same session, not a later-pass review).**
- Freeze integrity: §1–§7 and the script are unchanged since 8ce1780 (diff limited to chunk files, `results.json` and this §8).
- Unit tests: `tests/test_uipt_nongated_pilot.py` 11 passed. Full suite: 1291 passed; the 2 cs0 errors are the known sandbox-specific OSError and also occur on main.
- Open for the later-pass review: the length-2 admissibility issue above, the D1 rationale, `ir_drift` and the bootstrap code, and a re-run of `analyze` to check the hash.

## 9. Later-pass review (2026-12-10; §1–§8 unchanged)

**Reviewer:** Director run rd-claude-20261210T043936Z-e5069d87ade8, in a separate session from the producer. It is AI-mediated, from the same model family as the producer, and is not external peer review. **Reviewed head:** 0533672.

**Decision: PASS (scoped).** The pilot may be integrated as a **non-confirmatory feasibility record** with the frozen outcome (COMPLETE; d_H FEASIBLE; d_s FEASIBLE). Two corrections to §8's interpretation, and one carry-forward limitation of D1, are recorded below. They do not change any frozen value.

**Checks actually executed (sandbox, Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1):**
- **Freeze integrity.** `git diff 8ce1780 0533672` outside the chunk files touches only this document (additions only, §8) and `results.json`. Script sha256 `7985a543…` and sampler sha256 `58c82f59…` match the working tree and all 20 chunk files. `src/` is unchanged against main. Every chunk's `finished_utc` (20:56Z on 2026-12-09 or later) postdates the freeze commit (20:48:07Z). Chunks 0–10 and 12 record git head 8ce1780; the others record ca6f9b4 or 1b5f308. All 20 chunks have 0 caps.
- **Unit tests:** `tests/test_uipt_nongated_pilot.py` 11 passed.
- **Reproduction:** `controls` re-run gives identical lattice records. `analyze` re-run on the committed chunks gives a **bit-identical** `results.json` (sha256 `8520c017…427a4`).
- **Independent recomputation** (own code; reads only `per_map`): d_H(r) and d_s(s) means match the stored curves. IR admissibility at τ = 0.2 was recomputed with a different bootstrap (seed 12345, B = 4000). Independent lattice controls were built with different coordinates on the unbounded honeycomb (two-sublattice axial) and square lattices, with exact walk propagation and no patch. B(0..20) is equal and q_1..q_18 agree to ≤ 2·10⁻¹⁵ relative. The square q_t matches (C(2t,t)/4^t)². This also confirms that the radius-22 patch is complete for every quantity used.
- **Code review:** `curves` index mapping (q list position t−1 ↔ q_t; d_s uses q_{2s}/q_s), `ir_drift` halves, the common bootstrap index matrix, the one-sided χ² upper bound `sd·sqrt((n−1)/χ²_{0.05,n−1})`, `delta_lat` and the outcome logic are correct as specified in §3. Admissibility depends only on the IR window, so the admissible-pair counts in §8 multiply each admissible IR window by its number of compatible UV windows. The number of distinct admissible IR windows is the more informative count: for d_H, 5 of 15 (primary) and 7 of 28 (extension), all of length 2; for d_s, 10 of 10 and 21 of 21.

**Correction 1 — the d_H counterfactual in §8 is not robust (numerical observation).**
- The frozen d_H outcome is robust to bootstrap Monte-Carlo error. The worst length-2 windows, {3,4} and {4,5}, have a CI upper bound ≤ 0.2 in 100 % and 99 % of 200 re-seeded bootstraps (B = 2000). Their medians are 0.193 and 0.195.
- The §8 statement "under a minimum-length-3 rule, d_H would be UNDECIDABLE" is **not robust**. The only near-miss, extension IR {8,10}, has a CI upper bound of 0.2007 under the frozen seed. Over 200 bootstrap seeds the median is 0.2006, the 5–95 % range is 0.197–0.204, and 43 % of seeds give ≤ 0.2. Under that rule the outcome is a bootstrap coin flip, not UNDECIDABLE.
- The §8 suggestion of a "per-step drift bound" is **laxer, not stricter**, if τ = 0.2 is kept. Normalising the {8,10} drift by its 2-step half-centre gap gives an upper bound of 0.099. A per-step rule is stricter only with a per-step τ well below 0.1.
- Substantive reading, unchanged: the across-map mean d_H(r) rises by 0.06–0.07 per step at r = 8–10, and no d_H plateau of length ≥ 3 is clearly established at R = 20. A preregistration that uses a d_H IR reference must fix the window length, the drift normalisation and the bootstrap size B. With B large enough, the quantile Monte-Carlo error must be small relative to the distance from τ. The pilot's per-map raw values are enough to do this without re-sampling.

**Correction 2 — D1 understates estimator bias for d_H (deterministic observation; limitation carried forward).** For the closed-ball estimator d_H(r) = log2(B(2r)/B(r)) on Z^d, using the exact L1-ball counts Σ_k 2^k C(d,k) C(r,k):

| control | d_H(1) | d_H(8) | d_H(10) | Δ(UV {1,2} − IR {7,8}) | Δ(UV {1,2} − IR {9,10}) |
|---|---|---|---|---|---|
| Z² (= square, §1.1) | 1.379 | 1.910 | 1.928 | −0.386 | −0.406 |
| Z³ | 1.837 | 2.853 | 2.884 | −0.739 | −0.775 |
| Z⁴ | 2.188 | 3.778 | 3.828 | −1.181 | −1.239 |

- The spurious UV decline grows roughly in proportion to the target dimension.
- The UIPT volume-growth dimension is 4 (Angel 2003). The pilot's mean d_H curve (1.94 → 3.49) is closer in shape to Z⁴ than to any planar lattice.
- The planar-lattice δ_lat for d_H (≤ 0.445) is calibrated for a dimension-2 target, so it likely **understates** the estimator's own finite-r bias for a dimension-4 object by a factor of about 3.
- Z^d is also unmatched in disorder and root law, so this is not a replacement control. It is a demonstration that D1's d_H margin is not conservative.
- Consequence for the preregistration: a d_H δ must come from a control with the matching asymptotic growth exponent, or be at least the Z⁴ value. Freeze §1 point 3 allows δ only to grow. Until then, a d_H UV−IR contrast at R = 20 is not interpretable even as "beyond lattice discretization". The d_s margins are unaffected, because d_s = 2 for the UIPT (Gwynne–Miller) and the planar lattices match that target dimension.

**Not changed by this review:** the frozen status and channel outcomes, every number in §8, and the classification. Issue #37 remains **UNDECIDABLE**. No observable value was used to choose windows.
