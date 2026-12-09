# Issue #37 decision record: Type-II UIPT design-sampler freeze (2026-12-06)

**Status:** decision record (documentation only; **no new compute**). It is **not** an Issue #37 measurement, window freeze, power calculation, preregistration or run authorization. No target seeds, target maps, S2 work or scientific acceptance are involved. Issue #37 remains **UNDECIDABLE**.

**Base:** main b1f387a (PR #117 integrated as 2f4b449, followed by a docs-only handoff commit).

## 1. Decision

**FROZEN (conditional): `sample_uipt_neighborhood(..., fill="lazy")` at sampling radius R_sample ≤ 20 is the design sampler for the Type-II UIPT cells of Issue #37.** The freeze is subject to the conditions in §3 and the residual blind spots in §4, and it is reopened by any trigger in §6.

What the freeze means:
- A later non-gated pilot and the later Issue #37 preregistration use this sampler, at this code identity and with these caps, without re-arguing its choice.
- `fill="full"` remains available only as a cross-check reference at R ≤ 12, where it is affordable and has been compared with lazy mode. It is not a design sampler: at R ≥ 16 it hits the vertex cap (PR #107).
- Freezing the sampler is a **tool-readiness decision**. It does not establish law equivalence of lazy and full mode as a theorem, does not freeze windows, margins, sample sizes or seeds, and says nothing about the UIPT ball-volume or return-probability laws or about Issue #37.

**Evidence level:** the kernel formulas are cited mathematics (Angel 2003; Angel–Schramm enumeration). Everything else below is **numerical observation** or **engineering evidence** within the stated scope. The lazy/full law equivalence is a **hypothesis** with distributional support; its argument (spatial Markov property plus distance finality, `docs/ISSUE37_UIPT_LAZY_HOLES_20261202.md`) is not formalised.

## 2. Frozen identity

| item | frozen value |
|---|---|
| module | `src/emergence_lab/uipt_peeling.py`, sha256 `58c82f59073b36b94d221b2baa813992e8fcafe4f3a921f6ca1a93484efd134f` (git blob `d4095e7be5f2a25e55044c941dd13be6fe02ba2f`); last changed in b3aa4d6 (PR #111) |
| entry point | `sample_uipt_neighborhood(radius, seed, fill="lazy", max_vertices=200000, max_total_peel_steps=1000000, max_boundary_parameter=5000)` |
| radius | R_sample ≤ 20 |
| root law | canonical oriented-root-edge tail (degree-biased); no uniform-vertex reweighting in the primary arm |
| exact-table cache | the cache budget is cost-only (byte identity shown in PRs #104, #109, #111); default 64 MiB unless a later design states otherwise |
| RNG / reproducibility scope | `random.Random(seed)`; same-seed byte identity is scoped to the recorded Python version (3.13.18 for all validations below) |

Every validation listed in §4 ran on this module blob, or on an earlier blob that pinned byte-identity tests show to give identical samples (PR #106: 212 seeds, 0 mismatches against the PR #105 code; PR #111: 22 pre-change fingerprints, all identical).

## 3. Conditions of the freeze

1. **Cap and timeout accounting.** Cap or timeout failures are recorded per configuration and never silently reseeded. A re-drawn seed after a failure samples the law conditioned on staying within the caps (PR #102 review, limitation 1). If any design arm has more than 5 % failures, it is labelled **size-selected** (the PR #116 rule) and must not be read as support for the unconditional law; the design must then lower R_sample or re-pilot, not drop samples.
2. **Compute location.** Runs at R = 20 use isolated non-Lightsail compute (design memo §6). The measured peak RSS at R = 20 was 424 MiB in one cold process with the 64 MiB cache (PR #108); raising the cache budget raises RSS (2.1–2.4 GiB at 4096 MiB, PR #109).
3. **Seed namespaces.** All `k·10^12` namespaces with k ≤ 99 are reserved for non-gated engineering work. At least k = 1, 7, 8, 9, 11, 12, 15, 16, 17, 19, 20, 21, 22, 30–42, 44, 46–52 and 97–99 have been used in scripts, tests or review records. *Update (2026-12-07, PR #121 review follow-up):* k = 53–57 (PR #119) and 58–60 (PR #120) have since been used, and k = 61–64 are assigned to the §3.4 part-B preregistration (`docs/ISSUE37_UIPT_QT_PARTB_PREREG_20261207.md`). *Update (2026-12-08):* k = 65–66 are assigned to the directional ds check (`docs/ISSUE37_UIPT_DS_DIRECTIONAL_PREREG_20261208.md`). *Update (2026-12-09):* k = 67–69 are assigned to the B3 conditional-uniformity control (`docs/ISSUE37_UIPT_B3_UNIFORMITY_PREREG_20261209.md`). *Update (2026-12-09, evening):* k = 70 is assigned to the non-gated UIPT pilot (`docs/ISSUE37_UIPT_NONGATED_PILOT_PROTOCOL_20261209.md`). None of these, and none of their observable values, may enter Issue #37 window selection, fitting, power or the target inventory. The target seed derivation is chosen only in the separate run authorization.
4. **Transport-observable cross-check before preregistration (required).** No control so far compared the return probability Q(s) itself between modes (§4, B2). The non-gated pilot protocol must include a frozen full/lazy comparison of Q(s) at a radius where full mode is affordable (R ≤ 12, i.e. s ≤ 5 under the 2s + 1 < R rule), with a negative control, before the windows and power preregistration is drafted. A FAIL reopens this freeze.
   - *Amendment from the later-pass review (2026-12-07):* the full/lazy part covers only s ≤ 5, while the planning limit in §5 is s_max = 9. The same pilot component must therefore also include a frozen **reference-free** Q(s) comparison, lazy at R′ = 20 versus lazy at R = 16, for slope points s with 2s + 1 ≤ 16 (s ≤ 7, i.e. half-times up to 14). The half-kernel values used there are valid in both arms (`even_returns(t)` for t < 16), so the two arms must agree in law. A `stop_Rm1`-type gate shows the comparison has power. Half-times s = 8–9 (exposure 17–19 at R = 20) remain covered by no comparison; see B9. A FAIL in either part reopens this freeze.

## 4. Validation inventory: scope and residual blind spots

### A. What has been validated (numerical observations, all integrated on main)

| # | component | control | scope | result | source |
|---|---|---|---|---|---|
| A1 | UIPT kernel formulas | exact rational transition sums; m = 1, 2 values against direct factorial formulas | exact, small m | pass (unit tests) | PR #102 |
| A2 | UIPT kernel orientation / peel-edge choice | joint law of (root degree, \|B(2)\|//5) under first/last/random eligible dart; T1/T2-swap mutant | radius 2, 6000 per arm | invariant (p = 0.157, 0.287); mutant rejected (p ≈ 6e-218) | PR #102 later-pass review |
| A3 | free filling, small polygon | Angel–Schramm count law and map enumeration for the 3-gon | m = 1, n ≤ 3 (non-committed 200,000-seed run to n ≤ 5) | pass | `tests/test_uipt_peeling_independent.py` |
| A4 | free filling, volume law | exact inner-vertex-count law; `full`, `lazy0`, `lazyrnd` paths; 3 % p_new mutant | boundary length 8 / 32 / 100, N = 20000 / 4000 / 600 | 0/9 rejections (min p 0.116); mutant rejected (p 7.0e-83) | PR #117 (`docs/ISSUE37_UIPT_FREE_FILLING_LAW_20261206.md`) |
| A5 | free filling, split side | reflection symmetry of the boundary-degree vector; volume-preserving `fold` mutant | boundary length 8 / 32 | 0/18 rejections (min p 0.014); mutant rejected (p < 1e-300) | [PR #117 review](https://github.com/shaden7/emergence-lab/pull/117#pullrequestreview-6211962480) |
| A6 | lazy stopping / eligibility rule vs full | 4–16 marginals (n_r, ball_R, deg_root, E_in, maxdeg_in); `no_fill`, `stop_Rm1` mutants | R = 2–4 (PR #105), 3, 5 (review), 8, 10 (PR #114), 12 (PR #115) | no rejection; mutants rejected | PRs #105, #114, #115 |
| A7 | lazy radius consistency (reference-free) | lazy at R vs lazy at R′ restricted to R; `stop_Rm1` gate | 12 → 16 (N = 240), 16 → 20 (N = 240) | no rejection (min p 0.019, 0.079); gate rejected (7.8e-30, 1.6e-39) | PRs #115, #116 |
| A8 | cap invariance / determinism | caps never consume randomness; same-seed identity across cap levels, cache budgets and fused validation | R = 16, 20, 24 pilot seeds | 0 mismatches | PRs #108, #109, #111, #112, #113 |
| A9 | feasibility at R = 20 | raised-cap pilot; reference-free run | 24 seeds (PR #108); 240 seeds (PR #116 `lazy20`) | 0/24 and 0/240 failures (CP95 upper 0.14 and ≈ 0.015); median 13 s, p90 154 s, max 256 s per sample (PR #108) | PRs #108, #116 |
| A10 | infeasibility above 20 | R = 24 pilot and tail completion | 17 seeds | timeouts at 300 s, then 2/4 vertex-cap failures at 1200 s and 4096 MiB; peak RSS > 4 GiB | PRs #112, #113 |

### B. Residual blind spots (not excluded by any control)

- **B1. Joint law of the ball.** Every full/lazy and reference-free comparison tests marginals only. A discrepancy that leaves all tested marginals unchanged but alters their joint law, for example the correlation between shells, is not excluded.
- **B2. The transport observable.** No control compared Q(s) = P^{2s}(ρ, ρ) between modes or across radii. E_in and maxdeg_in test the edge structure near the root only indirectly. This is why §3.4 makes such a check a precondition.
- **B3. Free-kernel errors that preserve both the volume law and reflection symmetry.** Examples: a symmetric but wrong split-position distribution compensated elsewhere, or digon-closure gluing errors that keep the degree symmetry (PR #117 review). The full and lazy paths share `free_transition_probabilities` and `_add_triangle`, so no full/lazy comparison can detect such an error.
- **B4. The UIPT (infinite) kernel at large m.** A1 and A2 test exact formulas and orientation at small m and radius 2. At R = 20 the boundary parameter reaches m ≈ 1800; there the kernel is covered only indirectly, by the internal consistency of A6/A7 (which are blind to errors shared by all radii) and by the exact sum-to-one check performed on every table.
- **B5. Lazy/full equivalence at R = 13–20.** Direct support stops at R = 12; R = 16 and 20 rely on the reference-free checks, which detect radius-dependent errors only. An error that is the same at every lazy radius and absent from full mode would have to appear already at R ≤ 12, where A6 found none.
- **B6. Power limits.** At N = 240 only marginal shifts of roughly ≥ 0.35–0.4 SD are likely to be detected after Bonferroni (PRs #115, #116); at N = 500–1000 roughly ≥ 0.2–0.25 SD (PR #114).
- **B7. Feasibility statistics.** 0/240 failures at R = 20 bounds the failure rate at about 1.5 % (CP95), but tail cost is heavy (p90 154 s, max 256 s in PR #108). Any design must re-measure its own failure and cost rates.
- **B8. No proof.** The law-equivalence argument is not formalised (no Lean or written proof). All reviews were AI-mediated and from the same model family; none is external peer review.
- **B9. Outermost shells at the design radius** (added by the later-pass review, 2026-12-07). At R_sample = 20, shells 17–20 have not been compared with any other sampler. A7 compares lazy20 with lazy16 only inside radius 16, and R = 24 is infeasible (A10), so no reference covers them. The largest-scale points of the §5 grid depend on exactly these shells: d_H(10) uses B(20), and Q(2s) at s = 9 needs complete degrees through distance 18. They also carry the largest UIPT boundary parameters (max m 1799 at R = 20 vs 1572 at R = 16, PR #108), so B4 is most acute there. Any error confined to these shells (for example in the kernel only at m > ≈ 1600) would bias exactly the IR end of the windows. The windows design must either report results with and without r = 9–10 and s = 8–9 as a sensitivity analysis, or justify those points separately.

## 5. Implied scale limits for the later windows design (planning only)

From the paired-exposure rule of the design memo and the peeling record (`docs/ISSUE37_UIPT_PEELING_IMPLEMENTATION_20261128.md`):
- geometry: d_H(r) = log2(B(2r)/B(r)) needs a complete ball B(2r), so 2 r_max ≤ R_sample;
- transport: d_s(s) = −2 log2(Q(2s)/Q(s)) needs returns at half-time 2s, valid only for 2s < R_sample, i.e. exposure through 2s + 1;
- one shared sample: R_sample = max(2 r_max, 2 s_max + 1) ≤ 20.

Hence **r_max ≤ 10 and s_max ≤ 9.** The slope grid is therefore r ∈ {1, …, 10} (balls up to radius 20) and s ∈ {1, …, 9} (half-times up to 18).

Consequences to carry into the windows design (hypotheses, not tested):
- The UV-to-IR span is at most a factor of 10 in r and 9 in s, i.e. about 3.3 dyadic octaves. Whether a non-degenerate IR reference window exists inside that span is **unknown**. The asymptotic values d_H = 4 (up to polylogarithmic factors) and d_s = 2 are infinite-volume results, not finite-size acceptance bands. If the pilot finds no admissible contiguous UV-to-IR window, the UIPT cells are **UNDECIDABLE under available resources**, as the design memo (§2, §4.2) requires; R must not be raised without new validation.
- The windows, margins δ, design alternatives Δ* and sample sizes are still to be set by the pilot and preregistration (design memo §4–§5). Nothing in this record selects them.

## 6. What reopens the freeze

Any of the following reopens the freeze. Until it is resolved, no pilot or target run may rely on the sampler.
1. **Any change to `uipt_peeling.py`** that changes its sha256. A cost-only change can be accepted without reopening only if it passes the pinned same-seed fingerprint tests (PRs #106, #111 style) and a later-pass review classifies it as cost-only.
2. **A FAIL in any sampler control**, including the §3.4 transport cross-check, or the discovery of an error in shared code paths (`free_transition_probabilities`, `uipt_transition_probabilities`, `_add_triangle`, the hole-eligibility index or the stopping rule).
3. **A failure rate above 5 %** in any design or pilot arm at its R_sample (size selection, §3.1).
4. **A design needing R_sample > 20.** This requires new engineering (e.g. a persistent exact-table store) plus validation at the new radius.
5. **A Python runtime change.** This affects same-seed reproducibility, not the law; reproducibility must then be re-checked against pinned fingerprints before reuse of recorded seeds.
6. **A literature or analytic result** contradicting the cited kernel formulas, the Angel–Schramm count, or the spatial-Markov argument for lazy filling.

## 7. Next step

Draft a **non-gated pilot protocol** for the UIPT cells (design memo §4.1). It should include the §3.4 transport-observable cross-check (full/lazy at s ≤ 5 and reference-free at s ≤ 7) as its first gated component, plan the B9 sensitivity analysis, then measure per-map d_H/d_s curves, their covariance, admissible windows and cost at R_sample ≤ 20 in fresh non-gated namespaces. Only after that pilot should a windows/power preregistration be drafted. The causal-set cells have their own, separate dependencies (design memo §5, gate 1).
