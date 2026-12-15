# Issue #37 — causal-set arm: design note for E7 (does the path-ratio correction scale with ℓ or with the discreteness length?)

**Status:** design proposal (2026-12-15), **revised by the later-pass review of the same date (§7): the ℓ ladder of §4 is withdrawn, and the calibration remark at the end of §1 and the reading of a/s as the preferred form are superseded.** Sections 1–6 are kept as written for the record. Nothing here is frozen, and no seed of any new namespace has been drawn. A later preregistration PR must freeze the arms, forms, tolerances and verdict rules before any run. Builds on E6 ([prereg + results](ISSUE37_CAUSAL_SET_E6_SCALEFREE_PREREG_20261214.md), run 49339920641, later-pass review PASS, merged 66715e3).

## 1. What E6 shows beyond its frozen verdicts (post hoc, same data; descriptive only)

All numbers in this section come from [`posthoc_forms.json`](experiments/2026-12-14-causal-set-e6-scalefree/posthoc_forms.json), produced by `scripts/causal_set_e6_posthoc_forms.py`. That script reads the E6 release tarball and does not import the frozen analysis. The forms below were chosen **after** seeing E6. They are hypotheses for E7, not findings.

- **Numerical observation (frozen E6, reviewed).** The within-replicate contrast Δ = m(3, 4) − m(1, 2) is −0.0277 [−0.0299, −0.0268] at ℓ = 24 (heldout arm) and −0.0219 [−0.0231, −0.0210] at ℓ = 32 (transport arm). The fit arm, which has the same geometry as heldout, gives −0.0280. The near-band level ratio is R = 0.987.
- **Post hoc, cross-ℓ.** Δ(ℓ = 24) − Δ(ℓ = 32) = −0.0057, with a conservative interval [−0.0089, −0.0037] that excludes 0. The fit-arm and heldout contrasts (same ℓ) differ by −0.0004 [−0.0026, +0.0034]. So **the shape of d/s in x = s/ℓ is not the same at ℓ = 24 and ℓ = 32.** The frozen P1/P2 tests could not show this, because each compared one arm with a prediction.
- **Post hoc, joint fit over the three arms** (14 bins of width 0.25 on x ∈ [0.5, 4), medians over replicates; 42 points):

| form (ρ = 1) | parameters | rms | max \|resid\| |
|---|---|---|---|
| scale-free d/s = μ + c ℓ/s (H_SF) | μ 0.7959, c 0.0603 | 0.0056 | 0.0187 |
| absolute d/s = μ + a/s (H_ABS) | μ 0.7959, a 1.576 | 0.0017 | 0.0047 |
| mixed μ + c ℓ/s + a/s | c 0.0011, a 1.550 | 0.0017 | 0.0046 |
| scale-free + quadratic | | 0.0054 | 0.0155 |
| absolute + quadratic (μ + a/s + b/s²) | μ 0.7910, a 1.989, b −6.04 | 0.0008 | 0.0020 |

  The mixed fit puts almost all weight on the absolute term. In lengths, H_ABS reads d ≈ μ s + a with a ≈ 1.6 ρ^{-1/3}: an offset fixed in discreteness units, not in units of ℓ. The same μ ≈ 0.796 fits both cutoffs. Under H_ABS, Δ(ℓ) ∝ 1/ℓ, so the predicted ratio Δ(32)/Δ(24) is 0.75; under H_SF it is 1. The observed ratio is 0.79. H_ABS (two parameters) under-predicts |Δ| by 0.002–0.003 at both cutoffs; the quadratic extension removes most of that.
- **Post hoc, boundary classes (prereg §3).** Class-matched contrasts (both bands restricted to one boundary class) are −0.0276 / −0.0279 / −0.0275 at ℓ = 24 (heldout; classes [0.5, 0.75), [0.75, 1), [1, 1.5)ℓ) and −0.0209 / −0.0223 / −0.0203 at ℓ = 32. They are within ≈ 0.002 of the pooled contrasts. So boundary proximity does not appear to drive the E6 contrast at this precision. This is the "class-matched look" that the E6 §12 note allowed for design purposes only.
- **Why this matters for gate 1.** If H_ABS holds, d/s → μ ≈ 0.80 at fixed x as ρℓ³ → ∞. The calibration would then be d_cal = (d − a ρ^{-1/3})/μ, with no ℓ in the correction. H_SF's d_cal = (d − cℓ)/μ would carry a wrong ℓ term. The two calibrations differ by ≈ 0.01–0.02 in d/s at ℓ = 16–40. That is 2–4 × TOL_D.

## 2. Question for E7

At fixed L/ℓ = 5.5 and ρ = 1, does the within-replicate contrast Δ depend on ℓ, that is on ρℓ³ (H_ABS-like), or not (H_SF)? Secondary question: does the near-band level follow μ + a·u/ℓ?

At fixed L/ℓ the only remaining dimensionless parameters are ρℓ³ and the absolute margins (T = h + 8, T_a = h + 4). E6's top-gate control found 0 changed core pairs, so the truncation depth does not act on the edges. An ℓ ladder at fixed L/ℓ therefore varies ρℓ³ only, up to that control.

## 3. Target-scale statement (WORKFLOW_POLICY §3a item 1)

- **Discriminating quantity.** Δ at ℓ = 16. Frozen E6 parameters predict −0.0240 under H_SF (ĉ 0.0616) and −0.0384 under H_ABS (a 1.576, using E6's u_far − u_near = −0.390). The separation is 0.0144, close to 3 × TOL_D. At ℓ = 20 the predictions are −0.0240 vs −0.0307 (0.0067). The power-law reading of the two E6 points, Δ ∝ ℓ^{−0.82}, gives −0.0386 at ℓ = 16.
- **Precision.** E6 contrast interval widths were 0.0031 (core ≈ 10 300) and 0.0021 (≈ 18 300). At ℓ = 16 the core is ≈ (72/108)² × 10 300 ≈ 4 600. If the width scales like 1/√core, it is ≈ 0.0046. A ±0.005 band then separates the two predictions at ℓ = 16; at ℓ = 20 it does not (planning projection, not a guarantee).
- **Cost (hosted `ubuntu-latest`).** Pairs scale like L⁴ at fixed L/ℓ. From E6's 21–41 min per ℓ = 24 item: ℓ = 16 (L 88, T 16, N ≈ 124 000) ≈ 4–8 min; ℓ = 20 (L 110, T 18, N ≈ 218 000) ≈ 10–20 min; a fresh ℓ = 24 anchor ≈ 21–41 min. Ten replicates each come to ≈ 6–11 job-hours: batch path, one once-only spec. ℓ = 32 again ≈ 25–30 job-hours; ℓ = 40 (N ≈ 1.36 M) is projected at ≈ 4–7.5 h per item and ≈ 11 GB peak, which exceeds the 350 min chunk cap without splitting the source chunks. So **ℓ = 40 is out of reach without engineering**.
- **ℓ = 16 is below the ESV-safe cutoff** ([target-scale note](ISSUE37_CAUSAL_SET_TARGET_SCALE_20261212.md) §2). Here it is used to test the scaling of a correction term, not as a gate-1 calibration point. The prereg must label it so.

## 4. Candidate E7 (sketch, to be frozen later; fresh namespaces ≥ 15)

- **Arms (L = 5.5ℓ, E6 margin rule, E6 code path unchanged):** ℓ = 16, 20, 24, with 10 replicates each. The ℓ = 24 arm is a fresh anchor, so that no tested arm reuses seen data.
- **Frozen predictions from the committed E6 data** (fit before E7, recorded in the prereg): H_SF Δ_pred = ĉ·(u_far − u_near) and H_ABS Δ_pred = (a/ℓ)·(u_far − u_near). Both use the tested arm's own u values. The prereg must decide whether H_ABS is the 2-parameter or the quadratic form (u-moments of 1/x² are not stored per bin; the quadratic needs either a stored Σ1/x² or a fine-bin evaluation), and must freeze it before any draw.
- **Primary (ℓ = 16):** ±TOL_D band test for each hypothesis, with the E6 interval rule. Verdicts: ABS-CONSISTENT (ABS PASS and SF FAIL), SF-CONSISTENT (the reverse), NEITHER (both FAIL), INCONCLUSIVE otherwise.
- **Secondary:** a slope test of Δ(ℓ) across 16, 20, 24 (for example log-log slope with a replicate bootstrap or order-statistic interval), a near-band level comparison, and class-matched contrasts reported per arm. The E6 §5a boundary bound should be reported, not used as a cap on the cross-ℓ comparison: the class composition is identical across arms at fixed L/ℓ.
- **Controls:** as E6 §7 (exact-weight positive control, top-gate, completeness), per arm.

## 5. Alternatives and caveats

- Two cutoffs cannot separate 1/ℓ from other slow ℓ dependence (for example ℓ^{−p} with p ≈ 0.8, or log ℓ). E7's three cutoffs constrain p only coarsely.
- An absolute offset could come from the endpoints: core elements are antichain elements, and their first and last hops are set by the local discreteness. That would be an end effect, not a property of the bulk metric. A bulk/end split (for example comparing d at two separations for the same source) is a candidate secondary observable.
- Varying ρ at fixed ℓ is mathematically equivalent to the ℓ ladder (ρℓ³ is the only scale) and costs the same. It is not an independent check.
- The UIPT arm's R target-scale statement is still open and independent of this note.

## 6. Evidence level

§1 restates reviewed numerical observations from E6 (first bullet) and adds post-hoc descriptive fits on the same data (all other bullets). Those fits are hypotheses for E7, not evidence for H_ABS. §2–§4 are design proposals and projections. Gate 1 is not passed; Issue #37 is UNDECIDABLE.

## 7. Later-pass review (2026-12-15, separate scheduled session): REVISE

**Reproduced.** `posthoc_forms.json` is byte-identical when regenerated from the release tarball (sha256 dce9173a…). Independent code gives the same contrasts, cross-ℓ difference, class-matched values, joint-fit parameters and projections. H_SF is the worst of the forms tried.

**Finding 1: the ℓ ladder would mostly repeat what E6 already shows.** Comparing ℓ = 24 and ℓ = 32 at the same absolute s needs no fit. In windows of width 4.8 on s ∈ [14.4, 96), the mean medians differ by −0.0005 to +0.0011, with a standard error of ≈ 0.001 ([`posthoc_collapse.json`](experiments/2026-12-14-causal-set-e6-scalefree/posthoc_collapse.json)). Windows share replicates and are strongly correlated, so this is about one independent comparison, not 17. The mean hop length s/H is 4.40–4.47 at both cutoffs, far below ℓ. The geodesics do not use hops near the cutoff, which would explain why ℓ drops out. At fixed x, ρℓ³ then acts only through s, and a contrast at ℓ = 16 is close to a foregone conclusion.

**Finding 2: a/s is not the best two-parameter form, and μ depends on the choice.** Fits to the pooled window medians:

| form | rms, s ≥ 14.4 | rms, s ≥ 24 | μ (s ≥ 24) |
|---|---|---|---|
| μ + a/s | 0.00140 | 0.00065 | 0.793 |
| μ + a s^{−2/3} | 0.00032 | 0.00016 | 0.775 |
| μ + a s^{−q}, q free | 0.00003 (q 0.73) | 0.00003 (q 0.73, bootstrap [0.69, 0.77]) | 0.780 |

The fitted a of the 1/s form drifts from 1.60 to 1.86 as the lower end of the fit range rises from 14.4 to 38.4, so d − μs is not a constant offset over this range. The §1 calibration d_cal = (d − a)/μ should not be used. The width of d at fixed s grows like s^{0.29–0.30}. A sublinear correction and a growing width are what first-passage percolation would suggest; that is an interpretation, not a result. The quadratic form of §1 fits about as well as the power forms over the E6 range, so E6 does not select a functional form.

**Consequence.** The open question is the form at larger s, not ℓ against ρ^{−1/3}. With ℓ irrelevant, a *small* cutoff reaches larger s at fixed N. The replacement design (ℓ = 16, L = 220, s up to 163, frozen predictions, 20 replicates) is in the [E7 preregistration draft](ISSUE37_CAUSAL_SET_E7_LONGRANGE_PREREG_20261215.md). It also tests cutoff independence at a third ℓ.

**Evidence level.** Post-hoc description of seen E6 data, chosen after seeing it. Hypotheses for E7 only.
