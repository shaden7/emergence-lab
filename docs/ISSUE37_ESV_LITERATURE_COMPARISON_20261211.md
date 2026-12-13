# Issue #37 — ESV literature comparison (gate-1 condition 3): cutoff scale and count convention

**Status:** literature record. No code, no seeds, no sprinkling. It resolves part of the hard blocker named in the [E1 record](ISSUE37_CAUSAL_SET_E1_FREEZE_20261211.md) §7/§11 and the [d_m / d_c proposal](ISSUE37_CAUSAL_SET_DM_DC_PROPOSAL_20261211.md) §10 condition 3. It freezes nothing. Gate 1 is **not** passed. Issue #37 remains **UNDECIDABLE**.

## 1. Sources and how they were read

- Eichhorn, Surya & Versteegen (ESV 2018), *Induced Spatial Geometry from Causal Structure*, [arXiv:1809.06192](https://arxiv.org/abs/1809.06192), PDF v1.
- Eichhorn, Surya & Versteegen (ESV 2019), *Spectral dimension on spatial hypersurfaces in causal set quantum gravity*, [arXiv:1905.13498](https://arxiv.org/abs/1905.13498), PDF v1.

Both were fetched on 2026-12-11 by a web-fetch tool in the scheduled session `rd-claude-20261211T163945Z-6b278d9eba25`. The tool returns text extractions, not the typeset PDF.
- **1905.13498:** read verbatim in full.
- **1809.06192:** read verbatim up to about 77 % of the text (through Sec. 4.1.5 and Eq. 44). Appendix A and the Sec. 5 conclusions came back only as a model summary. Everything from that part is marked **[summary only, unverified]**.

Quotes below are short excerpts; equation and section numbers are those of the PDFs.

**Later-pass verification (2026-12-12, session `rd-claude-20261212T072316Z-7f304edc10a1`).** A second, independent fetch of both PDFs re-read 1905.13498 verbatim in full and 1809.06192 verbatim up to the end of Sec. 4.1.5 (about 77 % of the text, again). Every quote in §2 from those parts was found verbatim. Corrections from that pass are marked **[corrected 2026-12-12]**. Appendix A and Sec. 5 of 1809 were again returned only as a summary and remain **[summary only, unverified]**.

## 2. Findings (literature, quoted)

### 2.1 The meso-scale cutoff is ≈ 24–42 in 2+1 D at ρ = 1, not 2–4

- Units (1809, Sec. 4): "the sprinkling density is set to one, i.e., ρ=1 such that we implicitly work in Planckian units."
- Eq. (41): ℓ_DAS^[n] = 2(V_AS/ζ_n)^{1/n}. **Eq. (44): ℓ_DAS^[3] ≈ 42**, derived from "V_AS = ζ_2 (ℓ_DAS^[2])^2 ≈ 199^2 ζ_2".
  - **[corrected 2026-12-12]** ζ_n is defined in Sec. 2, Eq. (5): ζ_n = π^{(n−1)/2} / (n Γ((n+1)/2)), so ζ_2 = 1 and ζ_3 = π/3 (arithmetic). Inverting Eq. (41) gives V_AS = ζ_2 (ℓ^[2]/2)^2; with ℓ^[2] = 199 this reproduces ℓ^[3] ≈ 42.3. The printed intermediate step omits the factor 1/4 (taken literally it gives ≈ 67), and Eq. (43) states "ζ_3 > ζ_2 > 1" although ζ_2 = 1. These are typos in the paper; the final value 42 is consistent. The paper does not say why 199 (the largest cutoff in Fig. 12) is used as ℓ_DAS^[2]; Sec. 4.1.2 separately quotes "ℓ_DAS ≈ 33" in 2 D.
- Sec. 4.1.3 (flat 2+1 D): "ℓ=42 lies well outside of the DAS regime."
- Fig. 19 caption: "the line ℓ = 42 … lies on top of ℓ = 24 …, indicating that the latter already suffices as a cut-off in 3 dimensions."
- Sec. 3: "At small d_h(p,q) this leads to a significant overestimation of d_h(p,q) by d_ℓ(p,q). Accordingly, ℓ should not be made too small."
- Sec. 4.1.1 (2 D): "for ℓ ∼ ℓ_DAS, the deviation from the continuum becomes significant not only for small distances, but also for large distances."
- 1905 Sec. II: v_m = ζ_n d_m^n. **No numerical d_m is given** in 1905. The graph cutoffs d_c used there are 3.5, 3.9, 4.3, 5.9, 7.9, 9.8 and 11.8 across Figs. 2, 5, 6, 8 and 9 (**[corrected 2026-12-12]**: Fig. 2 itself shows only 4.3, 7.9 and 11.8). The antichains have "an average of 1600 points". Fig. 3 uses r_0 = 2.166, "the critical distance above which an element has more than one nearest neighbour".
- [summary only, unverified] Appendix A, n = 3, K = 0: L_t = L_x = L_y = 60, N = 75 510, |A| = 1571. These are the numbers already quoted in the merged [spatial reference](ISSUE37_CAUSAL_SET_SPATIAL_REFERENCE_20261127.md).
  - **[added 2026-12-13] Appendix A read verbatim (ar5iv HTML, https://ar5iv.arxiv.org/html/1809.06192, stored copy; quotes capped at 125 characters by the fetch tool).** Verbatim: "Here L_t, L_x, L_y refer to the continuum dimension of the patch of spacetime used for the sprinkling." and "N is the size of the causal set and AC_size the size of the corresponding, inextendible and minimal antichain." Table A.1 (K = 0) values confirmed: n = 2: L_t = L_x = 400, N = 58 674, AC_size = 227; n = 3: L_t = L_x = L_y = 60, N = 75 510, AC_size = 1571. Appendix A gives **no density and no region shape**; Sec. 5.1 states "In our simulations we have assumed ρ=1 in Planckian units." and Sec. 4 speaks of "a Poisson sprinkling into a prescribed finite spacetime region in Minkowski spacetime". The ≈ 0.35 ratio below is therefore **unresolved, not explained**: the shape is unstated. The numbers are now verified as printed, but the rule below still holds: do not size designs from them. Sec. 5 was read only in short verbatim fragments (opening sentence: "In this work we have presented a key step in the derivation of spatial geometry from causal structure.").
  - **[added 2026-12-12] Consistency flag (arithmetic).** A 60 × 60 × 60 coordinate box at ρ = 1 has Poisson mean 216 000, not 75 510 (ratio ≈ 0.35). The 2 D row of the same summary (400 × 400, N = 58 674) shows the same mismatch (mean 160 000). Either the region is not a coordinate box or the L's mean something else; the verbatim text read does not say. **These sizes must not be used to size any design** until Appendix A is read verbatim.

### 2.2 Volume definition: the discrete inclusion convention is not stated

- 1809 Eq. (27): "For every c ∈ fut(A) define N(c) = |fut(A) ∩ past(c)|", with fut/past "the future and past, respectively of a subset of C". **The text does not say whether A or c are included.**
- 1809 Eq. (28): V(a,b) = inf over c ∈ F(a,b) of V(c), F(a,b) = fut(a) ∩ fut(b). The infimum runs over the whole common future, as in the merged spatial reference.
- 1905 Eq. (4): V(e) ≡ inf over r ∈ F(p,q) of Vol(J^−(r) ∩ J^+(A)), F(p,q) = J^+(p) ∩ J^+(q). In the continuum, J^± conventionally denotes the *closed* causal future and past.
- Zero volume (1809 Sec. 3): "Unlike in the continuum, null related events in C almost surely do not exist." On the bias direction: "V(e) is almost surely 'too large', so that the beam … overestimates the spatial distance." **No rule for V = 0 is stated in either paper** (no +1, no exclusion).
- Antichain (1809, Sec. 4 opening, **verbatim, [corrected 2026-12-12]**): "we choose A to be the antichain to the past of all other elements in the causal sets, with the assumption that for sufficiently high sprinkling density it will \"hug\" the initial boundary." 1905 does not say how its antichain was extracted.
- 1809 Sec. 2 defines J^+(p) ≡ {r | p ≺ r} and J^−(p) ≡ {s | s ≺ p} without saying whether ≺ is strict. 1905 defines J^+(A) as ∪_{i∈A} J^+(i), again without an inclusivity statement, and notes separately (graph neighbourhoods, Eq. 8) "we include e itself as one of its nearest neighbours" — a statement about N_c(e), not about the volume count.

## 3. Comparison with the project's design (inferences, labelled)

**Fact (arithmetic).** With ζ₃ = π/3, d̃ < 24 ⟺ V < 1810, and d̃ < 42 ⟺ V < 9698.

**Mismatch 1 — cutoff scale (well supported by the verbatim quotes).** The PR #130 grid d_m ∈ {2, 2.5, 3, 4}, measured in E1, lies an order of magnitude below ESV's 2+1 D cutoff (24 suffices; ℓ_DAS^[3] ≈ 42). By ESV's own analysis it is inside the discrete-asymptotic-silence regime, where they *expect* the path distance not to approximate the continuum. The E1 D1 failure is therefore **not evidence against the ESV construction at ESV's parameters**. E1 tested a regime ESV explicitly advise against.

**Mismatch 2 — geometry.** A continuum witness for d̃ ≈ 24 sits at height ≈ 12. The E1 slab (T = 4.5, L = 65, N ≈ 19 000) cannot host ℓ = 24 edges. ESV's 2+1 D region is 60³ with N ≈ 75 500 [summary only]. That is above the merged scalable path's N ≤ 20 000 cap. A faithful replication at ESV's ℓ needs the larger-N path already named in proposal §6 (E1.3 note).

**Mismatch 3 — sign of the error (hypothesis).** ESV expect and report *over*-estimation at small scales (V "too large"). E1 observes strong *compression* (per-sprinkling median d/s ≤ 0.36), driven by V = 0 zero-weight edges under the exclusive count. **Fact (monotonicity):** on a fixed vertex set with fixed witness classification, raising the cutoff only adds edges and leaves existing weights unchanged, so every path distance can only decrease. Under the exclusive count with this antichain, d/s at ℓ = 24 is therefore **≤** its value at d_m = 4 on the same vertices. Only changes in region or censoring rules could alter this. ESV report Δ → 0 at large d_h for flat 2+1 D. **Hypothesis H3:** ESV's effective count is not the strict exclusive count with V = 0 kept. For example, the closed-set reading of 1905 Eq. (4) counts r and the antichain elements below r, which makes V ≥ 3 for every pair. Alternatively, their antichain differs. H3 is untested and is **not** established by the texts, which are silent on the discrete convention.

**Consequence for the merged spatial reference.** Its statement that ESV's Fut/Past are exclusive is sourced to Surya's review conventions, not to ESV's text. This record finds **no ESV sentence that fixes the convention**. That point stays open and must be labelled as a project choice, not a literature fact.

## 4. What this changes for gate 1

1. The d_m grid {2–4} should not be carried forward as "the ESV cutoff". Any new d_m design must start from ESV's ℓ ≈ 24–42 (ρ = 1, 2+1 D), or justify a departure explicitly.
2. The convention question (exclusive with V = 0, versus a closed-set or inclusive count) is now a **discriminating, cheap test**. At fixed sprinklings, compare d/s under both conventions at a cutoff ESV regard as safe. This needs its own preregistered freeze (new seed namespace, value-blind rules). It is **not** a relaxation of E1.
3. ESV-scale cutoffs need T ≳ 15–20 and N well above 20 000, so the larger-N path is a prerequisite for a faithful comparison. A smaller convention-only check at ℓ ≈ 8–12 in a deeper slab may be feasible under the cap. Whether that is informative must be argued in the freeze, because it is still inside ESV's DAS regime.
4. Remaining literature gaps: Appendix A and Sec. 5 of 1809 verbatim; the 1905 antichain extraction; the 1905 d_m value.

## 5. Evidence classification

- **Literature (quoted):** §2.1, and the verbatim parts of §2.2.
- **Literature (verbatim, 2026-12-13, ar5iv):** Appendix A sizes and the definition of L_t, L_x, L_y (region shape and density not stated there; still ≈ 0.35 of a ρ = 1 coordinate box, unresolved). Sec. 5 of 1809 only in fragments.
- **Literature (verified verbatim by a later pass, 2026-12-12):** all other quotes in §2, including the antichain sentence.
- **Arithmetic:** the V thresholds in §3.
- **Inference (well supported):** Mismatches 1 and 2.
- **Hypothesis (untested):** H3 / Mismatch 3.
- **Not established:** any frozen d_m / d_c, any gate-1 pass, any Issue-37 outcome.
