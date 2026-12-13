# Issue #37 — causal-set arm: design note for E5 (path-level calibration and its transport test)

**Status:** design proposal (2026-12-13). Nothing here is frozen; no seed of any new namespace has been drawn. A later preregistration PR must freeze the rules before any run. Builds on E1–E4 (all reviewed and merged; E4 = PR #141).

## 1. What is established (reviewed numerical observations, flat 2+1 D slab, ρ = 1, T = 20, L = 60, minimal-element antichain, ℓ = 24)

- E3 / E4: with the vertex count, the band median of path d/s over core pairs with 12 ≤ s ≤ 36 is 0.871 (E3) and 0.869 (E4, fresh seeds). Sub-bands (E4, range over replicates): 0.872–0.888 for s ∈ [12, 24), 0.836–0.862 for s ∈ [24, 36].
- E4: single core edges with s ∈ [12, 24) are nearly unbiased (median d̃/s 1.005); band paths use a median of 5 hops; permuting residuals within 1-unit s-bins compresses paths **more** (M_perm 0.838), so edge-error correlations are not needed for the compression. Frozen verdict INCONCLUSIVE (Δ_P interval straddles −0.03).
- Hypothesis (not tested): the shortfall is a minimum-selection effect over the spread of d̃ − s, the generic first-passage-percolation (FPP) behaviour; it grows with hop number, which fits the lower ratio in the far sub-band.

## 2. The circularity problem a calibration must avoid

The gate-1 proposal ([DM_DC proposal](ISSUE37_CAUSAL_SET_DM_DC_PROPOSAL_20261211.md) D1(b)) requires the pooled median of d/s in [0.95, 1.05]. A multiplicative factor κ fitted on a held-out namespace at the **same** geometry and cutoff would pass D1(b) on any further namespace by construction: replicate spread of M_vertex is ≈ 0.015. Arithmetic on reviewed E4 values: κ = 1/0.869 ≈ 1.151 maps the sub-bands to ≈ 1.003–1.022 and ≈ 0.962–0.992, both inside the window. A same-geometry held-out test therefore checks only replicate stability, not whether the corrected distance is a valid length estimator. D1(b) would become vacuous.

**Proposal:** a calibration is admissible for gate 1 only if it is fixed at one (ℓ, s-range) and then **transported** to a second cutoff and a longer s-range without refitting, with a preregistered tolerance. If FPP-type selection drives the shortfall, the ratio should keep drifting with hop number, and a constant κ should fail transport; that failure would itself be informative (the estimator needs a hop-dependent or asymptotic correction, or a different distance).

## 3. Candidate E5 (to be frozen later)

- **Fit (namespace 9):** ℓ = 24, current geometry (T = 20, L = 60); κ₂₄ = 1 / median M_vertex. Five or ten replicates; same code path as E4 (vertex weighting only, plus the exact positive control).
- **Transport (namespace 10):** ℓ′ = 32 (between ESV's 24 and 42; ESV report ℓ = 24 already sufficient in 2+1 D). Margin rule of [PR #135](ISSUE37_CAUSAL_SET_TARGET_SCALE_20261212.md): h = ℓ′/2 = 16, T = 16 + 8 = 24; L = 2·16 + 1.5·32 = 80; band 16 ≤ s ≤ 48. Primary: κ₂₄ · M_vertex(ℓ′) within ±0.03 of 1 (order-statistic interval, n = 10), plus the same per sub-band. Verdicts (sketch): TRANSPORTS / DRIFTS-DOWN / DRIFTS-UP / INCONCLUSIVE, with controls, top gate and exact positive control as in E4.
- **Descriptive:** band ratio per hop count, to test the FPP reading directly (ratio vs hops, not vs s).

## 4. Target-scale statement and projected cost (projection, not measured)

- Target: ℓ′ = 32 at N ≈ T·L² = 24 · 6 400 ≈ 153 600 (2.1× E4).
- Packed relation N²/8 ≈ 2.95 GB (E4: 0.65 GB). E4 peak RSS was ≈ 3.2× the relation size; the same factor gives ≈ 9.4 GB, inside 75 % of a 16 GiB hosted runner (12 GiB) but with little headroom. **A timing/memory probe at the frozen ℓ′ geometry (timing namespace 999) is required before freezing**; if the projection is exceeded, reduce L only with an explicit statement of the shortened s-range (WORKFLOW_POLICY §3a item 3).
- Antichain ≈ 3 100 · (80/60)² ≈ 5 500 elements, ≈ 1.5 × 10⁷ pairs (≈ 3× E4) with larger futures per witness: rough guess 30–60 min per replicate on a hosted runner. Batch path, 10 chunks × 1 replicate, timeout to be set from the probe.
- Fit stage at ℓ = 24 reuses the E4 cost (≈ 10–15 min per replicate).

## 5. Alternatives considered

- **H1 (antichain choice):** still open; E4 found no need for correlations, which weakens H1 as the leading explanation of the compression but does not test it.
- **Hop-dependent correction (κ(hops))** fitted on namespace 9: more flexible, so its transport test must use the second cutoff as well; preregister the functional form before any fit.
- **Different distance for gate 1:** if no correction transports, record that the ESV-type spatial distance with this antichain does not provide an IR-consistent length at these scales, and consider whether D1(b) should be served by another observable. That is a change to the gate-1 contract and needs its own reviewed PR.

## 5a. Later-pass review addendum (2026-12-13, value-blind; no seed drawn, no code run)

- **Arithmetic checked:** κ = 1/0.869 ≈ 1.151 and the mapped sub-bands (1.003–1.022, 0.962–0.992); margin rule (ℓ = 24 → T = 20, L = 60 reproduced; ℓ′ = 32 → T = 24, L = 80, band [16, 48]); N ≈ 153 600; packed relation N²/8 ≈ 2.95 GB (the E4 script uses a bit-packed relation, `np.unpackbits` on row bitsets); 3.2 × → ≈ 9.4 GB ≈ 8.8 GiB vs 12 GiB; antichain and pair-count scaling. Circularity argument in §2 holds.
- **Correction to the §2 transport rationale (design flaw if left unstated).** Edges exist iff d̃ < ℓ, and the band is [ℓ/2, 1.5ℓ]. At ℓ′ = 32 both scale with the cutoff, so band paths should have **about the same hop counts** as at ℓ = 24 (E4 median 5). The ℓ → ℓ′ transport therefore does **not** test hop-number dependence, and the sentence "the ratio should keep drifting with hop number, and a constant κ should fail transport" does not follow for this design. What does change at fixed ρ = 1 is the cutoff relative to the discreteness scale: per-edge volumes grow ∝ ℓ³, so the relative spread of d̃/s (Poisson counts, antichain height scatter) should shrink, and under the FPP reading the minimum-selection compression should shrink with it. The FPP-reading prediction for this transport is then **DRIFTS-UP** (κ₂₄ · M_vertex(ℓ′) > 1 + tol), not a generic failure; TRANSPORTS would mean the compression does not depend on ℓ/discreteness over this range. A preregistration must state this prediction and measure the edge-level d̃/s spread at both cutoffs (descriptive) so a drift can be attributed.
- **Hop dependence needs a separate arm.** To test the ratio against hop number at fixed spread, extend the band at fixed ℓ = 24 beyond 1.5ℓ (e.g. s up to ≈ 2.5ℓ = 60 needs L ≈ 2·12 + 60 = 84, N ≈ 20 · 84² ≈ 141 000, cost comparable to ℓ′ = 32). The preregistration should either add this arm or record why one of the two arms is chosen first. A constant κ is admissible for gate 1 only if it transports along **both** axes.
- **Not re-verified by this pass:** the Appendix A verbatim quotes (ar5iv fetch refused with PROVENANCE_REQUIRED in this session). They remain as recorded by the producing session; they are not used for sizing.

**Review decision: PASS with this addendum** (design note only; nothing frozen).

## 6. Evidence level

All statements in §2–§5 are design proposals or projections. The ESV Appendix A sizes, now read verbatim ([ESV record](ISSUE37_ESV_LITERATURE_COMPARISON_20261211.md) §2.1, 2026-12-13), are not used for sizing (region shape unstated). Gate 1 not passed; Issue #37 UNDECIDABLE.
