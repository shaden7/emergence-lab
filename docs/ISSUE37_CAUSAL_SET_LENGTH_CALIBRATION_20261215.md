# Issue #37 — causal-set gate 1: proposal for the length calibration in D1(b)

**Status:** design proposal plus a post-hoc look at seen E6/E7 data. Nothing is frozen or adopted, no seed was drawn, and no gate is passed. Issue #37 remains **UNDECIDABLE**. Written 2026-12-15 by scheduled Director session `rd-claude-20261215T163945Z-c1c5b4b372c8`; later-pass review in a separate session: PASS with edits, as a proposal (§8).

**Inputs:** release tarballs of E6 (run 49339920641) and E7 (run 49521341283, [prereg and results](ISSUE37_CAUSAL_SET_E7_LONGRANGE_PREREG_20261215.md)).
**Reproduce:** `python scripts/causal_set_length_calibration.py <e6>/batch/chunks <e7>/batch/chunks`; committed output [`calibration.json`](experiments/2026-12-15-causal-set-length-calibration/calibration.json).

## 1. Problem

Rule D1(b) of the [gate-1 proposal](ISSUE37_CAUSAL_SET_DM_DC_PROPOSAL_20261211.md) wants the pooled median of d/s in [0.95, 1.05] on the fixed band 8 ≤ s < 16. The raw vertex-count path distance d gives 0.915–0.918 there, at ℓ = 16, 24 and 32. It fails. A constant factor does not repair this, because d/s depends on s.

## 2. Proposal

Use d_cal = G⁻¹(d), with G(s) = μ s + a s^(1−q) and the POW parameters frozen before E7: μ = 0.780130, a = 0.853832, q = 0.732928 (ρ = 1). G rises from 0 without a minimum, so d_cal exists, is unique and is never negative.

**Why this curve may be used.** E5's design note asks for a calibration fixed at one cutoff and range that transports to another cutoff and to longer s without a refit. E7 is that test, and its frozen verdict is CURVE-TRANSPORTS.

## 3. Post-hoc check at the scales gate 1 needs

The parameters were fitted at 24 ≤ s < 96. Gate 1 needs s of about 1–16 (d_c grids 1–8, R_H = 16; the ESV graph cutoffs are 3.5–11.8). So the relevant direction is **downward**, and E7 did not test that.

**Numerical observation (seen data, four arms, replicate medians).** The last column applies G⁻¹ to each window's median d at the window's effective s. D1(b) asks for the median over pairs, which differs slightly (§8, finding 1):

| s window | raw d/s | d_cal/s |
|---|---|---|
| 2.4–4.8 (s_eff 3.6; 4.0 at ℓ = 32) | 1.117–1.145 | 1.032–1.035 |
| 4.8–7.2 (4.8–6.4 at ℓ = 32) | 1.016–1.030 | 1.007–1.010 |
| 7.2–24, four windows | 0.869–0.962 | 0.998–1.003 |
| 24–168, up to six windows | 0.802–0.842 | 0.997–1.001 |
| **band 8–16** (8.4–15.6 at ℓ = 24) | 0.915–0.918 | **0.995–0.999** |

- With d_cal, D1(b) would hold on its fixed band in every arm.
- The curve holds to about 1 % down to s ≈ 5 and to about 3–5 % at s ≈ 4, with no visible dependence on ℓ. Below s = 2.4 it was not checked.
- The bias is in the median only. At s ≈ 6 raw d/s of the central 90 % of pairs spans 0.83–1.21 (`raw_q05`, `raw_q95`), and no calibration of the length removes that scatter.

## 4. What the calibration does and does not change

**Fact (monotone relabelling).** G⁻¹ is strictly increasing. The set {y : d(x, y) ≤ D} equals {y : d_cal(x, y) ≤ G⁻¹(D)}. Balls, threshold graphs, walks and return probabilities are therefore the same objects before and after. Only the length written on the axis changes.

- **The relabelled length is not a metric (added in review).** G is concave with G(0) = 0, so G⁻¹ is convex and d_cal can violate the triangle inequality. The exact support bound R_s = (σ_K + 1) d_c of the gate-1 proposal uses that inequality. It holds for raw d only. In calibrated labels it becomes G⁻¹((σ_K + 1) G(d_c)): for d_c = 2 and σ_K = 8 this is 27.2, not 18.
- **Transport channel (d_s).** At a fixed graph nothing changes. A cutoff d_c just gets a different label. But the same *number* on the d_c grid read in d_cal instead of d is a different graph: G(2) = 2.59.
- **Geometry channel (d_H).** Slopes against ln(radius) change. If a count grew as s^D and d followed the median curve exactly, its local slope in raw d would be D divided by the elasticity of G:

| s | 4 | 5 | 8 | 16 | 24 | 64 | 163 |
|---|---|---|---|---|---|---|---|
| elasticity | 0.79 | 0.82 | 0.86 | 0.91 | 0.93 | 0.96 | 0.98 |

  So raw d alone would inflate a true slope of 2 to about 2.5 at s = 4 and 2.2 at s = 16. This is a scale flow made by the estimator. It points *away* from a UV decrease. The scatter of d at fixed s is ignored here and can act differently.

**Consequence for the question.** The calibration is tuned to the flat-space answer. With d_cal, the causal-set d_H cell on a flat sprinkling is pushed towards its known value at every s. What is left is the effect of scatter. Without it, the cell shows the estimator's own flow. Either way this cell is a kinematical control, as the design memo already labels it. It should not be counted as evidence for or against a physical UV decrease.

## 5. Proposed change to the gate-1 contract (for review)

1. Replace d by d_cal in D1(b) only, with the parameters of §2 fixed. Band and thresholds stay as they are. All graph thresholds (d_c^(s), d_c^H), D2, D3 and the support radii stay defined in raw d.
2. State the calibrated range as 4.8 ≤ s ≤ 163. Below 4.8 report d_cal with its known bias of about +3 to +5 % at s ≈ 4, and draw no conclusion below 2.4. On the d_c^H grid {1, 2, 4, 8} this leaves no calibrated UV window: only the step 8 → 16 lies inside the calibrated range.
3. Report every d_H quantity with raw d as a mandatory second arm.
4. Record that the causal-set d_H cell is a kinematical control. The four-cell ROBUST rule counts it as a full cell, and that tension needs a decision together with the model-pair question in PR #150 §4.
5. Confirm item 1 on a fresh namespace before gate 1 is declared passed. §3 uses data already seen.

**Not changed:** D1(a) connectivity, D2, D3, P1–P5 and every E1–E7 record.

## 6. What could make this wrong

- The curve is measured on flat sprinklings. Nothing shows that it holds on a curved or non-manifoldlike causal set. Using it there would assume the answer.
- It depends on this construction: minimal-element antichain, vertex-count volume, cutoff ℓ ≥ 16.
- The asymptotic exponent is unresolved. Inside the calibrated range this does not matter; beyond s ≈ 163 it does.

## 7. Evidence level

- **Mathematical facts:** monotone relabelling (§4); the elasticity formula for the stated G.
- **Numerical observation, post hoc on seen data:** §3.
- **Proposal:** §5.
- No neighbour count, slope, return probability or UV/IR contrast was computed, as the selection rules D1–D3 require.

## 8. Later-pass review (2026-12-15, night)

**Reviewer:** scheduled Director session `rd-claude-20261215T203936Z-d6f0fb4235c6`, separate from the author's session. AI-mediated, not external peer review. **Reviewed head:** debebde. **Decision: PASS with edits**, as a design proposal. Nothing is adopted for a run, and gate 1 is not passed.

**Reproduced:** both release tarballs match their sha256; `calibration.json` is byte-identical; separate code gives the same raw medians and elasticities.

**Findings:**
1. **The calibrated column is not the D1(b) statistic.** Calibrating every histogram bin at its own s, and then taking the median over pairs, gives the numbers below. The conclusion for the band is unchanged. The bias at s ≈ 4 is larger than stated.

| s window | replicate medians of the pairwise d_cal/s, range over the four arms |
|---|---|
| 2.4–4.8 (3.2–4.8 at ℓ = 32) | 1.032–1.047 |
| 4.8–7.2 (4.8–6.4 at ℓ = 32) | 1.009–1.011 |
| band 8–16 | 0.999–1.002 (single replicates 0.996–1.012) |
| 16–24 | 0.999–1.002 |

2. **d_cal is not a metric** (§4). The draft left open whether the d_c grids would be read in raw or calibrated units. Reading them in calibrated units would change the graphs and break the support bound that sizes the region. §5 item 1 now keeps all thresholds in raw d.
3. **The calibration does not give the d_H cell a UV window** (§5 item 2). It settles the IR length only.

**The §4 argument (d_H cell is a kinematical control) is accepted.** The design memo §1.1 already says so. The point does not depend on the calibration: for a flat sprinkling, the neighbour count follows from the antichain density and the law of d given s, and both belong to the construction. It remains a hypothesis-level reading of what the cell can show, not a theorem about every antichain.

**Consequence for the next step.** A fresh-namespace confirmation of D1(b) would very likely pass: all 50 seen replicates do, with a margin of more than 3 %. It would close a formality and not move the Issue #37 decision. The decision in §5 item 4 should therefore come first.

**The edits were made by the reviewer** and have only this session's check plus CI.
