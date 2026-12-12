# Issue #37 causal-set gate 1 — scalable packed-bitset path, validated against the dense oracle (2026-12-10)

**Status:** engineering milestone, **proposed (PR), not integrated** until merged. No physics claim. No Issue-37 gated or measurement seed is drawn. Gate 1 is **not** passed by this work.

## 1. Question

Can the gate-1 objects of the dense exact oracle (`causal_set_slab.py`, `causal_set_spatial.py`, capped at N ≤ 256) be computed at N of order 10³–10⁴ with **exactly the same definitions**? Those objects are the strict Minkowski order, the minimal antichain, suspended volumes, all tied minimum-volume common-future witnesses, and the side-boundary censor mask.

This is the prerequisite named in the PR #127 handoff (audit §5 item 3; memo §5 gate 1) for a frozen central-restricted P3/P4 measurement.

## 2. What was implemented

New module `src/emergence_lab/causal_set_scalable.py`. The dense oracle modules are **unchanged**: frozen scripts record their hashes.
- `PackedRelation`: the strict order as packed bit rows (uint8, little bit order). It uses N·⌈N/8⌉ bytes: 12.5 MB at N = 10⁴. The allocation guard is `SCALABLE_MAX_ELEMENTS = 20000` (50 MB). Since 2026-12-12 this is the default only: an explicit `max_elements` up to `SCALABLE_HARD_MAX_ELEMENTS = 150000` is accepted, sized from the host with `max_elements_for_memory` ([target-scale statement](ISSUE37_CAUSAL_SET_TARGET_SCALE_20261212.md)).
- `poisson_sprinkle_minkowski_slab_scalable`: the same RNG call sequence and post-processing as the dense sampler. Only the guard differs.
- `minkowski_slab_relation_packed`: a binary64 filter with exact `Fraction` fallback.
  - The sign of dt is exact for binary64 subtraction.
  - The interval q = dt² − dx² − dy² is recomputed exactly whenever |q| ≤ 2⁻⁴⁹·S (S = dt² + dx² + dy²) or S < 2⁻⁹⁰⁰.
  - Coordinates above 2⁵⁰⁰ in absolute value are rejected (overflow guard).
  - The rounding-error bound (≈ 6u·S with u = 2⁻⁵³; the threshold 2⁻⁴⁹·S = 16u·S gives a margin of about 2.7×, corrected from "8×" in the PR #128 review, §7) is a **standard argument, not a formal proof** in this repository.
- `minimal_antichain_packed`, `suspended_volumes_packed`, `minimum_common_future_witnesses_packed` and `side_boundary_censor_mask_packed` follow the oracle's definitions.
  - The witness routine keeps all tied minimizers, with no index tie-break.
  - The witness routine accepts an optional `pairs=` subset, intended for the central-restricted measurement.
  - `side_safe_elements` gives exact per-element side safety.
- Difference from the oracle: `side_boundary_censor_mask_packed` does **not** re-derive the relation from the points (that would be the O(N²) dense check). The caller must build `rel` with `minkowski_slab_relation_packed`.

## 3. Validation actually executed (`tests/test_causal_set_scalable.py`, 11 tests, 11 s locally)

Engineering seed namespace: `SeedSequence([20261210, 37, 2, case, rep])`.

- **Exact equality with the dense oracle** on 30 fixed Poisson sprinklings (N ≤ 256).
  - The 30 come from 5 slab shapes × 6 reps: the three gate-1 configurations (T, L) = (2, 9.5), (3, 7.75), (4.5, 6.25), plus (8, 4.5) and (1, 14).
  - For each, the test checks: the bit-identical sample from both samplers; the relation matrix; the minimal antichain; the suspended volumes; the full witness dict (all tied minimizers, same order); and the side-censor mask.
- **Adversarial fixtures:**
  - An integer (t, x, y) lattice with many exactly null pairs. The test asserts the exact fallback is exercised.
  - Points one ulp above, at and below the null cone at four scales.
  - Equal-time and coincident points.
- **Above the oracle cap** (one sprinkling, N ≈ 590): the test checks that the relation is a strict partial order, using `check_partial_order` on the unpacked matrix, and spot-checks 2000 random pairs against the float geometry. Minimal set and volumes are compared with direct dense computations from the same unpacked matrix. **No independent oracle exists above N = 256.** This check is structural, not an equality proof.
- **Restricted witness pairs** equal the corresponding entries of the all-pairs dict.
- **Mutation checks** (run by hand, not committed). Each of these mutants made at least one test fail:
  - disabling the exact fallback;
  - dropping tied minimizers;
  - changing the side-safety inequality from ≥ to >.

  Changing `dt > 0` to `dt ≥ 0` is an equivalent mutant: dt = 0 forces q ≤ 0.

## 4. Numerical observation: timing and resources (non-gated)

Script `scripts/causal_set_scalable_timing.py`, run at commit fb9ffa1.
- Setup: ρ = 1, T = 3.5, 2 reps per size, namespace `[20261210, 37, 2, 999, size, rep]`.
- Platform: sandbox, 2 vCPU (Xeon 2.1 GHz), Python 3.13, NumPy 2.5.3.
- Artifacts: `docs/experiments/2026-12-10-causal-set-scalable-timing/` (`timing.json` sha256 `b68a1061…4144b`, `manifest.json`).

| L | N | n_A | antichain pairs | exact fallbacks | relation s | volumes s | all-pairs witnesses s | side mask s | peak RSS MB |
|---|---|---|---|---|---|---|---|---|---|
| 17 | 1070 / 990 | 259 / 247 | 3.3·10⁴ / 3.0·10⁴ | 0 | 0.02 | 0.001 | 0.14 / 0.12 | 0.03 | ≈ 100 |
| 29.25 | 2984 / 3011 | 748 / 764 | 2.8·10⁵ / 2.9·10⁵ | 0 | 0.11–0.12 | 0.005 | 2.5 / 2.4 | 0.09 | ≈ 200 |
| 53.5 | 10032 / 9939 | 2516 / 2476 | 3.2·10⁶ / 3.1·10⁶ | 0 | 2.1 | 0.08 | 68 / 80 | 0.4 | 790 / 1210 |

Reading:
- All-pairs witness extraction dominates at N ≈ 10⁴, at about 70–80 s per sprinkling. Peak RSS is cumulative per process. Its attribution has not been measured; the 3·10⁶-entry Python result dict is a likely, but untested, contributor.
- A central-restricted measurement only needs pairs within R_an + s_e of a P2 root. Its pair count, and so its cost, should be much smaller. That is a **hypothesis**, to be measured in the frozen protocol.
- The unrestricted pooled-P4 estimate of N ~ 10⁵ (PR #127 §5.5) is **outside** this module's guard: a packed relation would take about 1.25 GB. The restricted design is the feasible path.

## 5. Limitations

- Equality with the oracle is established **only** on the tested fixtures at N ≤ 256. Above that, only structural checks were run.
- The floating-point filter's correctness rests on the rounding-error bound in §2. It has not been formalized (e.g. in Lean).
- The timing comes from a single sandbox platform. It is not a measurement on the shared Lightsail host. No Lightsail run was made.
- The module computes the gate-1 objects. It does **not** define the central restriction, choose T, L or ρ, or freeze any P1–P5 proposal.

## 6. Next discriminating step

Preregister and freeze (before drawing seeds) a **central-restricted P3/P4 measurement** at N ≈ 10³–10⁴ with this module. Required elements:
- store positions in the rows;
- set an explicit restriction radius and T;
- reuse the Mecke control on side-safe minimal elements as the pipeline control;
- set a compute budget sized from §4.

## 7. Later-pass review (2026-12-10, evening): PASS (scoped)

AI-mediated review by a separate Research Director session (`rd-claude-20261210T203951Z-ec071a6d7661`), same model family as the producer. It is **not** external peer review. Reviewed head 3d64e5e. Reviewer scripts and output: `docs/experiments/2026-12-10-causal-set-scalable-timing/review-pr128/` (`review128.py`, `filter_stress.py`, `review128_out.json`). Reviewer engineering seeds: `SeedSequence([20261210, 37, 2, 7000 + k, rep])` and `[20261210, 37, 2, 7100]`, disjoint from the PR's validation and timing namespaces. No Issue-37 gated or measurement seed was drawn.

Checks actually executed (sandbox, Python 3.13.18, NumPy 2.5.3):
- **Provenance.** Module and script sha256 at 3d64e5e equal the `manifest.json` values recorded at fb9ffa1 (fb9ffa1 → 3d64e5e adds only docs and artifacts). `timing.json` sha256 matches §4. The dense oracle modules are unchanged against 248a37e.
- **Tests at the exact head.** `tests/test_causal_set_scalable.py`: 11 passed. Full suite: 1302 passed; 2 errors in `test_cs0_engineering.py` / `test_cs0_supervisor.py` (`OSError: [Errno 7] Argument list too long` from a parametrized oversize-argument case). These files are untouched by the PR, the errors are a property of this sandbox, and CI on the exact head (48598029440, 48598095262) passed.
- **Oracle equality on fresh seeds.** 48 new sprinklings at N ≤ 256 (6 slab shapes × 8 reps), including three **non-square** slabs (Lx ≠ Ly), which the PR's tests did not cover. Sample, relation, antichain, volumes, the full witness dict and the side mask were all equal.
- **Independent reimplementation above the oracle cap.** Reviewer code (not importing the module; relation by float evaluation with a different, looser 10⁻⁶·S exact-recheck filter) rebuilt the relation, minimal antichain, volumes, tied minimum witnesses and side mask:
  - N ≈ 1.0·10³ (2 square + 2 non-square sprinklings): all antichain pairs (≈ 3.4–3.6·10⁴ each), with 853–1019 tied-witness pairs per sprinkling. All equal.
  - N ≈ 3·10³ (2 sprinklings): ≈ 4·10³ random pairs each, passed to `pairs=` in reversed order to exercise normalization. All equal.
- **Timing counts reproduced.** N, n_A, pair count and exact-fallback count for all 6 rows of `timing.json` (N ≈ 10³, 3·10³, 10⁴) match exactly. Wall times were not re-measured.
- **Filter error argument.** Re-derived: |q̂ − q| ≤ 3u·dt² + 4u·r² + u·|q| + O(u²) ≤ 5u·S + O(u²), u = 2⁻⁵³, so the stated "≈ 6u·S" bound holds. Stress test: 448 000 ordered pairs placed within a few ulp of the null cone at scales 2⁻⁴⁴⁰…2⁴⁴⁰ — **0 mismatches** against exact rational arithmetic (10 679 exact fallbacks). Mutation sensitivity of that stress test: threshold 0 → 214 mismatches; threshold u → 7 mismatches; thresholds 2u, 4u, 8u, 16u (shipped) → 0.
- **Tie / ordering semantics.** Witness tuples are ascending global indices of all minimizers; keys are ascending (a_i, a_j); pairs without common future map to `()`. This matches `minimum_common_future_witnesses` on every checked pair.

Finding, corrected in this review (no behaviour change): the docstring and §2 called the filter margin "8×". With u = 2⁻⁵³ the threshold 2⁻⁴⁹·S = 16u·S is about **2.7×** the ≈ 6u·S bound. The wording was corrected; the module's code is unchanged, so its sha256 now differs from the `manifest.json` value only by this docstring edit.

Non-blocking notes:
- `side_boundary_censor_mask_packed` trusts that `rel` was built from `points` (size check only), as §2 states. Callers in a frozen protocol should build both in the same step.
- Above N = 256 equality is now checked against an independent reimplementation up to N ≈ 3·10³, not only structurally. It is still not a proof.

Decision: **PASS (scoped)** as an engineering tool. It establishes no physics result. Gate 1 is **not** passed; Issue #37 remains UNDECIDABLE.
