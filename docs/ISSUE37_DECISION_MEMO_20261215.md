# Issue #37 — decision memo: close the four-cell question, and a criterion for its successor

**Status:** proposal, not adopted. It needs a later-pass review in a separate session. Until then Issue #37 stays **UNDECIDABLE** and open. Written 2026-12-15 by scheduled Director session `rd-claude-20261215T203936Z-d6f0fb4235c6`. No seed was drawn and no target model was run.

**Reproduce the controls:** `python scripts/scale_separation_controls.py`; committed output [`controls.json`](experiments/2026-12-15-scale-separation-controls/controls.json).

## 1. Why decide now

The issue asks for a written result by 2027-03-31: robust, artifact or undecidable. The frozen ROBUST rule ([design memo](ISSUE37_CALIBRATION_POWER_DESIGN_20261128.md) §4.2) is a conjunction of four cells. If one cell cannot pass with the available resources, work on the others cannot produce ROBUST.

| cell | state | can it deliver what the rule needs? |
|---|---|---|
| UIPT d_s | R = 20 admissible; 1700–3500 maps, ≈ 31–63 CPU-h ([target scale](ISSUE37_UIPT_TARGET_SCALE_20261215.md)) | yes, against planar-lattice margins only |
| UIPT d_H | reference near the asymptotic value needs R ≈ 42–69; the sampler is validated to 20 | **no**, by extrapolated cost |
| causal-set d_s | gate 1 not passed; no scale or cost statement | open |
| causal-set d_H | known flat-space answer built into the construction; no calibrated UV window ([length calibration](ISSUE37_CAUSAL_SET_LENGTH_CALIBRATION_20261215.md) §4–§5) | **control only** |

ARTIFACT is not available either. The design memo §4.3 asks for positive evidence that a control removes an observed effect, and no target effect has been measured.

## 2. The deeper problem: both models have one length

The UIPT has its edge, and a flat sprinkling has ρ^(−1/3). Their large-scale values are known. Any short-scale drift sits at the discreteness scale.

**Exact fact.** Such a drift already exists on the plain square lattice, where nothing reduces:

| Z², simple random walk | 1 | 2 | 4 | 8 | 16 | 64 |
|---|---|---|---|---|---|---|
| d_s at half-time s | 1.660 | 1.823 | 1.910 | 1.955 | 1.977 | 1.994 |
| d_H at radius r | 1.379 | 1.657 | 1.822 | 1.910 | 1.955 | 1.989 |

Both channels decrease towards short scales. The frozen rule guards against this with control margins. But a margin only sets a size. It cannot show whether a larger drift is more than a different lattice artefact.

## 3. Proposed criterion: scale separation

Use models with a second length Λ that can be varied independently of the spacing a. Put the UV and IR windows at fixed multiples of Λ (radii) or Λ² (times). Then increase Λ/a.

- **Reduction at Λ:** the UV−IR contrast converges to a nonzero value beyond its margin.
- **Discreteness effect:** the contrast in those windows goes to zero.
- **Not testable:** the model has no such Λ. This covers the UIPT and the flat sprinkling.

## 4. Exact controls for the criterion

Deterministic computations, no sampling. Values for Λ/a = 8, 16, 32, 64:

| control | channel, window | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| **SUB:** Z², every edge a path of Λ steps | d_s at s = Λ²/64 | 0.971 | 1.105 | 1.141 | 1.150 |
| | d_s at s = 16 Λ² | 2.007 | 2.008 | 2.008 | 2.008 |
| | d_H at r = Λ/8 | 0.888 | 1.004 | 1.073 | 1.111 |
| | d_H at r = 4 Λ | 1.979 | 1.990 | 1.995 | 1.997 |
| **LIF:** operator w + Λ²w² on Z² | d_s at s = Λ²/64 | 1.113 | 1.088 | 1.082 | 1.081 |
| | d_s at s = 16 Λ² | 1.872 | 1.872 | 1.871 | 1.870 |
| | d_H at r = Λ/8 | 1.379 | 1.657 | 1.822 | 1.910 |
| | d_H at r = 4 Λ | 1.977 | 1.989 | 1.994 | 1.997 |

**What this shows (exact for these controls):**
- SUB reduces in both channels, and both contrasts survive Λ/a → 64. A positive control for the conjunction exists.
- LIF reduces in transport only. Its d_H contrast shrinks from −0.60 to −0.09, the lattice artefact of Z². So the two channels can disagree at a genuine second scale. Agreement cannot be assumed.
- At Λ/a = 8 the d_H contrast of LIF looks like a reduction. One value of Λ is not enough.

**Limits.** Both are built by hand, so their reductions are inputs and not discoveries. LIF is not a Markov process; its Q is a heat trace. It is a lattice analogue of the z = 2 case of [Hořava 2009](https://ar5iv.labs.arxiv.org/html/0902.3657), where the spectral dimension 1 + D/z flows with the operator. The contrast between operator and graph is therefore known physics.

## 5. Proposed decision

1. Record the four-cell question as **UNDECIDABLE with the available resources**, for the reasons in §1. This is not evidence for or against dimensional reduction.
2. Stop target-directed work on both arms: no UIPT d_s design run, no new D1(b) confirmation. All records and samplers stay. E1–E7 stay valid as observations about the path metric.
3. Replace the question by: **In random models with a tunable second length, when does a reduction that survives Λ/a → ∞ appear in both volume growth and transport, and when in transport only?**

**Candidate models (none frozen):**

| model | second length | expected short-scale values | status |
|---|---|---|---|
| 2D uniform spanning tree plus each missing edge with probability ε | crossover length growing as ε → 0 (scaling not derived here) | d_H = 8/5, d_s = 16/13 (tree values, already used in D2 and S1) | hypothesis; tree generator exists |
| 2D percolation above p_c | correlation length ξ(p) | d_f = 91/48 ([table](https://ar5iv.arxiv.org/html/0811.1414)), d_s ≈ 1.32 ([table](https://arxiv.org/pdf/1609.01229)) | hypothesis; the d_H contrast is only about 0.10 |
| nonlocal causal-set operator | nonlocality scale, separate from discreteness in principle ([Belenchia et al.](https://ar5iv.arxiv.org/html/1507.00330)) | d_s → 2; d_H not addressed | continuum operator, analytic plus numerics |

The first is the proposed start: both expected contrasts are large (0.4 and 0.77), and the tree end has existing records: D2 for volume growth (GO within limits), S1/S1b for transport (qualified; size stability not certified).

**Target scale for it (planning assumption, §3a item 1).** Windows from Λ/8 to 4Λ in r need balls up to 8Λ. With Λ = 32 and 64 and no wrapping, the torus side must exceed 16Λ, so L ≥ 1024, or about 10⁶ vertices. Cost is unmeasured.

**What would refute the approach.** If the crossover of the first model does not collapse when windows are scaled by one length, or if the two channels need different lengths, the criterion needs a length per channel.

## 6. What a reviewer should challenge

- Whether §1 is right that the UIPT d_H cell blocks the conjunction. The frozen pilot rule called it FEASIBLE at R = 20 through length-2 windows. The "no" rests on the stricter reference and on the Z⁴ margin of 1.18–1.24.
- Whether dropping the UIPT d_s run loses something. It is affordable and could be reported as a transport-only description, but the memo forbids reading it as ROBUST.
- Whether the new question is a change of the owner's question that the issue permits. The issue allows "continue with revised scope, or change the guiding question" if the milestone is not reached.
- Crossover in percolation and in diluted trees is textbook physics. The new part would be the calibrated two-channel test and its failure cases, not the crossover.

## 7. Evidence level

- **Exact computation:** §2 and §4, for the stated controls.
- **Established results, cited:** tree, percolation and Lifshitz values.
- **Hypotheses:** crossover behaviour of the candidate models, and the cost statements.
- **Proposal:** §3 and §5. Nothing here is evidence about physical spacetime.
