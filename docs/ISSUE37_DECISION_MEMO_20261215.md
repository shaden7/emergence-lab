# Issue #37 — decision memo: close the four-cell question, and a criterion for its successor

**Status:** later-pass review REVISE, then revised by the reviewer (§8). §5 takes effect when this file is merged. Issue #37 stays open with the revised scope. Written 2026-12-15 by scheduled Director session `rd-claude-20261215T203936Z-d6f0fb4235c6`. No seed was drawn and no target model was run.

**Reproduce the controls:** `python scripts/scale_separation_controls.py`; committed output [`controls.json`](experiments/2026-12-15-scale-separation-controls/controls.json).

## 1. Why decide now

The issue asks for a written result by 2027-03-31: robust, artifact or undecidable. The frozen ROBUST rule ([design memo](ISSUE37_CALIBRATION_POWER_DESIGN_20261128.md) §4.2) is a conjunction of four cells. If one cell cannot deliver evidence, work on the others cannot produce ROBUST.

| cell | state | can it deliver what the rule needs? |
|---|---|---|
| UIPT d_s | R = 20 admissible; 1700–3500 maps, ≈ 31–63 CPU-h ([target scale](ISSUE37_UIPT_TARGET_SCALE_20261215.md)) | yes, against planar-lattice margins only |
| UIPT d_H | reference near the asymptotic value needs R ≈ 42–69; the sampler is validated to 20 | formally yes: the frozen rule calls it FEASIBLE at R = 20, through length-2 windows. Not with a reference near the asymptotic value, by extrapolated cost |
| causal-set d_s | gate 1 not passed; no scale or cost statement | open |
| causal-set d_H | known flat-space answer built into the construction; no calibrated UV window ([length calibration](ISSUE37_CAUSAL_SET_LENGTH_CALIBRATION_20261215.md) §4–§5) | **control only** |

**What blocks the conjunction** is the causal-set d_H cell. Its answer is built in, so a pass there would not be evidence. The UIPT d_H cell is weak but not formally blocked.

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

Use models with a second length Λ that can be varied independently of the spacing a. Put the UV and IR windows at fixed multiples of Λ (radii) and of the crossover time t_Λ (times). Then increase Λ/a.

**t_Λ is not Λ² in general.** It is set by volume times resistance at scale Λ. If nothing special sits at Λ itself, this is Λ^(d_w), where d_w is the walk dimension *below* Λ. A bottleneck at Λ changes it: blocks of side Λ in 3D joined by single edges have d_w = 2 inside, but t_Λ ~ Λ³. The walk dimension d_w is 2 for SUB, log 5/log 2 ≈ 2.32 for a Sierpinski gasket and 13/5 for the 2D uniform spanning tree ([Barlow & Masson](https://arxiv.org/pdf/0912.4765), Theorem 1.4). For LIF, t_Λ = Λ² follows from the operator. With windows at fixed multiples of Λ² and d_w > 2, the IR window slides into the short-scale regime as Λ grows. In the limit the reduction is lost from the windows although it is real. At moderate Λ the loss can be slow and hard to see. t_Λ must be known or fixed before the target run.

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
| | d_s at s = 16 Λ² | 1.872 | 1.872 | 1.871 | 1.871 |
| | d_H at r = Λ/8 | 1.379 | 1.657 | 1.822 | 1.910 |
| | d_H at r = 4 Λ | 1.977 | 1.989 | 1.994 | 1.997 |
| **GAS:** triangular lattice of Sierpinski gaskets of side Λ | d_s at s = t_Λ/64 | 1.795 | 1.400 | 1.414 | 1.418 |
| | d_s at s = 16 t_Λ | 2.004 | 2.005 | 2.005 | 2.005 |
| | d_H at r = Λ/8 | 1.090 | 1.355 | 1.492 | 1.562 |
| | d_H at r = 4 Λ | 2.035 | 2.046 | 2.051 | 2.053 |

For GAS, t_Λ = 5^n with Λ = 2^n. Its short-scale values are d_H = 1.585 and d_s = 1.365. Times are rounded to integers: t_Λ/64 is s = 2 at Λ = 8, so the 1.795 there is a lattice-scale value.

**Time unit, GAS.** d_s at one unit of time, for growing Λ/a:

| unit | 8 | 16 | 32 | 64 | 128 | 256 | 512 |
|---|---|---|---|---|---|---|---|
| s = t_Λ = Λ^2.32 | 2.127 | 2.130 | 2.130 | 2.131 | 2.131 | 2.131 | 2.131 |
| s = Λ² | 2.082 | 1.998 | 1.898 | 1.810 | 1.748 | 1.709 | 1.677 |

**What this shows (exact for these controls):**
- SUB reduces in both channels, and both contrasts survive Λ/a → 64. A positive control for the conjunction exists.
- LIF reduces in transport only. Its d_H contrast shrinks from −0.60 to −0.09, the lattice artefact of Z². So the two channels can disagree at a genuine second scale. Agreement cannot be assumed.
- GAS reduces in both channels with a short-scale walk dimension other than 2. Its windows collapse in units of t_Λ and drift in units of Λ². At s = 16 Λ² the drift is small up to Λ/a = 512 (2.009 to 2.045, against 2.004–2.005 at 16 t_Λ) and at first points away from the gasket value. The loss needs much larger Λ, because 16 (4/5)^n falls slowly. In the limit the contrast vanishes only up to small oscillations (a separate uncommitted decimation check). It would be faster for the spanning tree, where Λ²/t_Λ = Λ^(−3/5).
- At Λ/a = 8 the d_H contrast of LIF looks like a reduction. One value of Λ is not enough.

**Limits.** All three are built by hand, so their reductions are inputs and not discoveries. LIF is not a Markov process; its Q is a heat trace. It is a lattice analogue of the z = 2 case of [Hořava 2009](https://arxiv.org/abs/0902.3657), where the spectral dimension 1 + D/z flows with the operator. The contrast between operator and graph is therefore known physics.

## 5. Proposed decision

1. Record the four-cell question as **UNDECIDABLE with the available resources**, for the reasons in §1 and §2. This is not evidence for or against dimensional reduction.
2. Stop target-directed work on both arms: no UIPT d_s design run, no new D1(b) confirmation. All records and samplers stay. E1–E7 stay valid as observations about the path metric.
3. Replace the question by: **In random models with a tunable second length, when does a reduction that survives Λ/a → ∞ appear in both volume growth and transport, and when in transport only?**

**Candidate models (none frozen):**

| model | second length | expected short-scale values | status |
|---|---|---|---|
| 2D uniform spanning tree plus each missing edge with probability ε | crossover length growing as ε → 0; heuristic Λ ~ 1/ε in graph distance (below) | d_H = 8/5, d_s = 16/13, d_w = 13/5 (tree values, already used in D2 and S1) | hypothesis; tree generator exists |
| 2D percolation above p_c | correlation length ξ(p) | graph-distance d_H ≈ 1.68, i.e. (91/48)/1.131; d_s ≈ 1.318 (both inputs from [2604.14122](https://arxiv.org/html/2604.14122v1); 1.131 and 1.318 are simulation values) | hypothesis; d_H contrast about 0.32 |
| nonlocal causal-set operator | nonlocality scale, a free parameter that need not equal the discreteness scale ([Belenchia et al.](https://arxiv.org/html/1507.00330)) | d_s → 2; d_H not addressed | continuum operator, analytic plus numerics |

The first is the proposed start: both expected contrasts are large (0.4 and 0.77), and the tree end has existing records: D2 for volume growth (GO within limits), S1/S1b for transport (qualified; size stability not certified).

**Crossover length of the first model (heuristic, not a proof and not tested).** An added edge matters at Euclidean scale R only if it joins branches that are separate up to scale R. Such edges lie along branch boundaries, which have the dimension 5/4 of a loop-erased walk, because the dual of a planar spanning tree is again one. (On the torus this holds only locally, for R well below the side.) A box of side R holds about ε R^(5/4) of them. This reaches one at ξ ~ ε^(−4/5). Graph distance along the tree grows as R^(5/4), so **Λ ~ ξ^(5/4) ~ 1/ε** and t_Λ ~ ε^(−13/5). The amplitudes are unknown.

**Target scale for it (planning assumption, §3a item 1).** Windows from Λ/8 to 4Λ in r need balls up to 8Λ. With Λ = 32 and 64 and no wrapping, the torus side must exceed 16Λ, so L > 1024, or a little over 10⁶ vertices. For balls that side is a safe bound, because graph distance is never shorter than lattice distance. Wrapping of the walk needs its own check. With t_Λ = Λ^(13/5) the IR window at Λ = 64 needs about 16 × 5·10⁴ ≈ 8·10⁵ half-time steps, and d_s there also needs Q at twice that time. Stepwise evolution at that length is expensive; a polynomial (Chebyshev) evaluation of P^(2s) needs far fewer products. Cost is unmeasured.

**What would refute the approach.** If the crossover of the first model does not collapse when windows are scaled by one length, or if the two channels need different lengths, the criterion needs a length per channel.

## 6. What a reviewer should challenge

- Resolved in review: §1 no longer says that the UIPT d_H cell blocks the conjunction (§8).
- Whether dropping the UIPT d_s run loses something. It is affordable and could be reported as a transport-only description, but the memo forbids reading it as ROBUST.
- Whether the new question is a change of the owner's question that the issue permits. The issue allows "continue with revised scope, or change the guiding question" if the milestone is not reached.
- Crossover in percolation and in diluted trees is textbook physics. The new part would be the calibrated two-channel test and its failure cases, not the crossover.

## 7. Evidence level

- **Exact computation:** §2 and §4, for the stated controls (LIF and GAS with a converged momentum grid).
- **Established results, cited:** tree, percolation and Lifshitz values.
- **Heuristic:** Λ ~ 1/ε.
- **Hypotheses:** crossover behaviour of the candidate models, and the cost statements.
- **Proposal:** §3 and §5. Nothing here is evidence about physical spacetime.

## 8. Later-pass review (2026-12-16)

**Reviewer:** scheduled Director session `rd-claude-20261216T003942Z-01aa2cf6249a`, separate from the author's session. AI-mediated, not external peer review. **Reviewed head:** 5c9e2f1. **Decision: REVISE**; the reviewer made the revision.

**Reproduced:** `controls.json` byte for byte. Separate code (direct walk evolution, BFS, another momentum grid) agrees with SUB at Λ = 8 and with LIF at Λ = 8 and 64, except for finding 3.

**Findings, all addressed above:**
1. **The time unit was wrong for the proposed model.** Windows at multiples of Λ² assume d_w = 2 below Λ. The spanning tree has d_w = 13/5. In the limit the criterion would have labelled a real reduction a discreteness effect. The new control GAS shows the drift exactly.
2. **The percolation row mixed two distances.** 91/48 is a Euclidean dimension; this project's d_H uses graph balls.
3. **One LIF entry was not exact.** d_s at 16 Λ² for Λ = 64 was low by 0.001, because the momentum grid was too coarse. The grid is now finer and tested.
4. **§1 overstated the UIPT d_H case.** The merged target-scale record says that the frozen criterion is reachable in principle. The decision rests on the built-in causal-set cell and on §2.
5. The crossover scaling was open. A heuristic is now given.

**Scope of the decision.** Issue #37 lists "undecidable with the available resources" as a valid outcome and allows a revised scope. The dropped d_s-only UIPT run could at most give a description, not a verdict. Its sampler and design records stay usable.

**Citations.** Hořava, Barlow–Masson, Belenchia et al. and 2604.14122 were checked on fetched pages, the last one in part.

**Second check of the revision.** A separate tool-backed skeptic pass on 0c25a02 (same model family, not external review) returned PASS with edits. Its own code reproduces the GAS entries at Λ = 8 and 16. It found three overstatements, now corrected: t_Λ = Λ^(d_w) fails with a bottleneck at Λ; the GAS drift at 16 Λ² is small, not invisible; and the cost and size statements were slightly low. It could not break Λ ~ 1/ε.
