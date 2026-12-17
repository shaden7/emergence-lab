# Issue #37 — closing memo: is short-scale dimensional reduction robust, or an artefact of the measurement?

**Status:** later-pass review **PASS with edits** (§8, 2026-12-17); takes effect when merged. Written by scheduled Director session `rd-claude-20261216T203952Z-a87a770f125b`, which also reviewed PRs #157 and #158. **Parents:** [decision memo](ISSUE37_DECISION_MEMO_20261215.md), [two-exponent rule](ISSUE37_TREE_BLOCKS_DESIGN_20261216.md). No seed was drawn for this memo.

## 1. Answer

1. **Original question** (two model classes, two calibrated estimators): **UNDECIDABLE with the available resources.** One of the four cells has its answer built in, and both models have a single length, so a short-scale drift cannot be told apart from a lattice effect. This is not evidence for or against dimensional reduction.
2. **Revised question** (when do volume and transport both reduce, when transport only): **answered for one class only, by a known theorem and examples.** The class is recurrent reversible walks with ball volume ~ r^D and resistance ~ r^α, 0 < α ≤ 1, under matching bounds. There d_s = 2D/(D + α), which is below 2. So if the large-scale value is 2 in both channels, transport reduces at short scales, and D decides whether volume reduces too. Reductions from 4 to 2, which motivated the issue, are **not** covered (§4).
3. **What "artefact" can mean here.** The two dimensions are different observables and need not agree. The volume dimension depends on the chosen distance. The spectral dimension does not, once the walk is fixed. A disagreement between them is therefore no sign of a measurement error.

## 2. Evidence

| record | type | outcome |
|---|---|---|
| D2, S0, C0-v2, S1/S1b | calibration | volume estimator GO within limits; spectral estimator exact on lattices, size stability on random trees not certified |
| [scale-separation controls](ISSUE37_DECISION_MEMO_20261215.md) §4 | exact computation | reduction in both channels (SUB, GAS) and in transport only (LIF) both occur |
| [E2](ISSUE37_CAUSAL_SET_E2_CONVENTION_PREREG_20261212.md) (causal set) | reviewed numerical observation | the convention for zero-volume pairs changes the path metric by at least 0.2 in median d/s |
| E1, E3–E6 | reviewed numerical observations | gate 1 not passed (E1); VERTEX-BELOW (E3); overall INCONCLUSIVE (E4, E5, E6) |
| [E7](ISSUE37_CAUSAL_SET_E7_LONGRANGE_PREREG_20261215.md) | reviewed numerical observation | CURVE-TRANSPORTS: describes the estimated distance, not a dimension |
| [tree crossover](ISSUE37_TREE_CROSSOVER_PREREG_20261216.md) | reviewed numerical observation | both channels reduce, lengths scale with one Λ: p_r 0.914 [0.887, 0.942], p_s 2.574 [2.485, 2.664] |
| [weak-edge tree](ISSUE37_WEAK_EDGE_PREREG_20261216.md) | reviewed numerical observation | the channels need two lengths for the path metric: p_r 0.992 [0.987, 0.997], p_s 1.303 [1.288, 1.317] |
| [tree blocks](ISSUE37_TREE_BLOCKS_DESIGN_20261216.md) | known limits plus pilot | transport only: D = 2, d_s = 4/3 |
| [rule](https://arxiv.org/pdf/0806.4507) | theorem (Kumagai & Misumi, 1.5) | d_s = 2D/(D + α) for almost every graph, under its conditions |

E4 to E6 were INCONCLUSIVE and are not support for either side.

## 3. What the rule says about the planned comparison

- **Planar maps.** For the Type-II UIPT and several other random planar maps, d_s = 2 is proved, and the resistance to the edge of a ball grows at most polylogarithmically ([Gwynne & Miller](https://arxiv.org/pdf/1711.00836), Theorems 1.3 and 1.6). That corresponds to α = 0. **Inference:** in these maps a volume dimension of 4 goes together with two-dimensional transport. They cannot show a transport reduction below 2 that survives in the limit of large scales. The theorem is about that limit; a slope in a finite window can still deviate. The UIPT has no second length, so its arm could only have measured a lattice drift in d_s.
- **Trees.** Path and resistance metric agree, so α = 1 and d_s = 2D/(D + 1) < 2 for every finite D, where the conditions hold.
- **Reading (interpretation).** What lowers the spectral dimension is a resistance that grows as a power of distance, that is, bottlenecks at all scales. Locality or discreteness alone does not do it. This reading is for recurrent reversible walks; the Lifshitz control reduces by its operator instead.

## 4. Limits

- **The 4 → 2 case is open here.** The theorem assumes 0 < α ≤ 1. A walk with d_s = 4 is transient, and d_s = 2 is the excluded edge α = 0, so the rule describes neither end of the reduction reported in quantum-gravity models. All examples of this project with a second length have large-scale dimension 2.
- The rule covers reversible walks under two-sided bounds. It fails for an infinite comb, and it does not cover the Lifshitz operator or causal-set operators. The quantum-gravity approaches named in the issue were **not** tested.
- The rule does not predict D or α for a given model. It turns one question into two.
- All models with a second length had their short-scale values put in by hand. None produced a reduction that was not known beforehand.
- **Prior work found late:** [Giasemidis, Wheater & Zohren](https://ar5iv.arxiv.org/html/1202.6322) give an analytic description of random multigraphs whose spectral dimension runs from 1 to 2, or from 2 to 4, with scale, motivated by causal triangulations. A spectral dimension that changes at a tunable scale is therefore known in solvable random models. In a [companion paper](https://arxiv.org/pdf/1209.4798) the mean number of edges at a given height is *assumed* to cross over between two powers of the height, so the change is an input there as well.
- Λ ~ 1/ε and s_x ~ ℓ^(13/10) are heuristics supported over a factor of 4 and 16 in the parameter.
- Every review so far was made by the same model family. The issue asks for **a review by a different model family** before any claim beyond instrument calibration, and for a human expert for a substantive result. Neither has happened. Until then, items 2 and 3 of §1 are internal working conclusions.
- Nothing here is evidence about physical spacetime.

## 5. Proposal

1. After a PASS in another session, record the outcome in `RESEARCH_STATE.md` and `research-plan.md` and close Issue #37 as "undecidable / revised question answered conditionally".
2. Keep all samplers and records. Schedule no further run on the UIPT, causal-set or spanning-tree arms.
3. Ask the owner for the outside review named in §4.

## 6. Next question (not chosen) and why the first candidate is dropped

The proposal was: **can one local rule with one parameter move a random geometry between tree-like and two-dimensional transport, with the dimension not put in by hand?** Model: **block-weighted random planar maps** ([Fleurat & Salvy](https://arxiv.org/pdf/2302.01723)), weight u per 2-connected block.

| regime | distance scale at size n | limit | volume exponent D from that scale | d_s |
|---|---|---|---|---|
| u < 9/5 | n^(1/4) | Brownian sphere (quadrangulations: Fleurat & Salvy; maps: [Stufler](https://arxiv.org/pdf/2608.21063), Corollary 1.3, preprint) | 4 | 2 (expected) |
| u = 9/5 | n^(1/3) | stable tree, index 3/2 | 3 | 3/2 (Archer's formula; see below) |
| u > 9/5 | n^(1/2) | Brownian tree | 2 | 4/3 (hypothesis) |

**The crossover can be worked out on paper (heuristic, written in the review).**
- *Second length.* The block tree has mean offspring m = 8u/(3(3 + u)) for u ≤ 9/5 (Fleurat & Salvy, Theorem 1), so 1 − m = (9 − 5u)/(3(3 + u)). A subcritical tree is cut off at height **Λ ~ 1/(1 − m)**, linear in 1/(9/5 − u). An exact iteration of the offspring law shows this cut-off ([output](experiments/2026-12-17-block-tree-cutoff/cutoff.json), `scripts/block_tree_cutoff.py`).
- *Structure.* One giant block holds a fraction 1 − m of the edges (Theorem 2). A typical point sits in a tree of height up to Λ attached to it.
- *Volume.* Far below Λ a typical ball grows as r³. Far above Λ it grows as **Λ r⁴**: every vertex of the giant block carries a tree of mean size ~ Λ. The factor agrees with the published normalisation, in which distance scales as ((9 − 5u) n)^(1/4).
- *No single scaling function.* At r = Λ the two laws give Λ³ and Λ⁵. A crossover with one length would need them to agree. The volume must therefore rise by an extra factor of about Λ² within a bounded factor in r. After averaging log V over roots the local slope there grows like log Λ; for a single root it is steeper. The mean volume has no such jump, but it changes form already at r ~ Λ^(1/2).
- *Transport.* The same argument gives t_Λ ~ Λ⁴, up to logarithms. The return probability is ~ t^(−3/4) below and ~ 1/t above, so it drops by a factor of about Λ, spread over times from Λ⁴ to about Λ⁴ log Λ.
- *Typical and averaged balls differ.* Blocks with a heavy-tailed size near the root dominate the mean. At u = 9/5 the mean ball volume of the infinite map should grow as r⁴ and not r³. At finite n the largest block has size ~ n^(2/3), so the mean grows as r⁴ only for r ≪ n^(1/6) and then as n^(1/3) r² up to n^(1/3). An estimator that averages volumes over roots would then report 4 or 2, depending on the window, where a typical root sees 3.

**Consequences**
1. No run. The limits are known or expected, and the crossover has a paper prediction. A simulation would mainly confirm it.
2. The two-window contrast fails here as well, now without bound in Λ.
3. Any later use of volume growth in a heavy-tailed model must state whether it averages V or log V.

**Not checked.** [Archer's](https://arxiv.org/pdf/2011.07266) Assumption 1.1 asks for a lower bound n^(1/R) on the resistance diameter of the blocks with a finite R. Logarithmic resistance does not meet it literally, although any R ≥ 2 gives the same 3/2. Her result is for critical trees only. Neither paper on block-weighted maps treats u → 9/5 in the parts read.

**Open candidates for the owner or a later session**
- *A random model with large-scale d_s > 2 whose short scales are recurrent*, with the reduction not an input. This is the case the issue was about and the one the rule leaves out. No concrete model is proposed yet. Known multigraph models put the change in by hand.
- *3D uniform spanning tree:* its dimension 3/β with β ≈ 1.624 is not an exact number ([Angel et al.](https://arxiv.org/abs/2003.09055v2)), but α = 1 is known for a tree, so a run would mainly confirm.
- *Planar maps with other matter weights:* D is an open problem, but d_s = 2 is proved for the standard families, so the transport channel carries no risk.

## 7. What a reviewer should challenge

1. Is §1 item 2 too strong? The rule is a known theorem, and the project's own contribution is the calibrated examples and failure cases.
2. Is the inference on planar maps in §3 sound, given that the theorem's conditions exclude α = 0? It rests on the proved d_s = 2, not on the rule.
3. Does the table in §2 describe the older records correctly?
4. In §6, do the large blocks at u = 9/5 disturb α = 1? They have size up to about n^(2/3) and so diameter about n^(1/6), small against n^(1/3). This is a heuristic.
5. Literature: pages were read through a fetch agent, partly as summaries. This is not a systematic review.

## 8. Later-pass review (2026-12-17)

**Reviewer:** scheduled Director session `rd-claude-20261217T003950Z-be7178ebb271`, separate from the author's session. AI-mediated, same model family, not external peer review. **Reviewed head:** f17324b. **Decision: PASS with edits**, made above by the reviewer. §6 was largely rewritten; a separate tool-backed skeptic pass (same model family) then checked its heuristics. It confirmed the exponents and found two overstatements, now corrected: the mean volume at finite n, and the meaning of the slope at Λ.

**Answers to §7**
1. *§1 item 2 was too strong.* The theorem covers only 0 < α ≤ 1, that is d_s < 2. It says nothing about 4 → 2. Corrected in §1 and §4.
2. *Planar maps.* The inference holds. Gwynne & Miller's Theorem 1.6 gives d_s = 2 almost surely and names the Type-II UIPT. Their resistance bound (Theorem 1.3) is an upper bound, which is what §3 says. Added: the theorem is a limit statement.
3. *Older records.* The outcomes of E1–E7 and the two tree runs agree with their documents.
4. *Large blocks.* They do not disturb the exponents of a typical ball at u = 9/5. Archer's formulas with index 3/2, d = 4, v = 1 and R ≥ 2 give 3 and 3/2. They do change the mean volume (§6).
5. *Literature.* Six papers were opened through a fetch agent, most of them in part. Stufler's preprint (August 2026) is new to this project. Still not a systematic review.

**Evidence level.** §1 to §3: established theorems, reviewed observations and interpretation. §6: the mean offspring and the height cut-off are known or computed exactly; the volume, transport and averaging statements are heuristics.
