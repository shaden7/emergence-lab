# Issue #37 — closing memo: is short-scale dimensional reduction robust, or an artefact of the measurement?

**Status:** proposal, **unreviewed** (2026-12-16). Written by scheduled Director session `rd-claude-20261216T203952Z-a87a770f125b`, which also reviewed PRs #157 and #158. Takes effect only after a later-pass review in another session. **Parents:** [decision memo](ISSUE37_DECISION_MEMO_20261215.md), [two-exponent rule](ISSUE37_TREE_BLOCKS_DESIGN_20261216.md). No seed was drawn for this memo.

## 1. Answer

1. **Original question** (two model classes, two calibrated estimators): **UNDECIDABLE with the available resources.** One of the four cells has its answer built in, and both models have a single length, so a short-scale drift cannot be told apart from a lattice effect. This is not evidence for or against dimensional reduction.
2. **Revised question** (when do volume and transport both reduce, when transport only): **answered conditionally, by a known theorem and examples.** For reversible random walks with ball volume ~ r^D and resistance ~ r^α under matching bounds, d_s = 2D/(D + α). Below a large-scale dimension of 2, transport reduces whenever α > 0, and D decides whether volume reduces too.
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

- **Planar maps.** For the Type-II UIPT and several other random planar maps, d_s = 2 is proved, and the resistance to the edge of a ball grows at most polylogarithmically ([Gwynne & Miller](https://arxiv.org/pdf/1711.00836), Theorems 1.3 and 1.6). That corresponds to α = 0. **Inference:** in these maps a volume dimension of 4 goes together with two-dimensional transport. They cannot show a limiting transport reduction below 2, at any scale far above the lattice spacing. The UIPT arm could only have measured a lattice drift in d_s.
- **Trees.** Path and resistance metric agree, so α = 1 and d_s = 2D/(D + 1) < 2 for every finite D, where the conditions hold.
- **Reading (interpretation).** What lowers the spectral dimension is a resistance that grows as a power of distance, that is, bottlenecks at all scales. Locality or discreteness alone does not do it.

## 4. Limits

- The rule covers reversible walks under two-sided bounds. It fails for an infinite comb, and it does not cover the Lifshitz operator or causal-set operators. The quantum-gravity approaches named in the issue were **not** tested.
- The rule does not predict D or α for a given model. It turns one question into two.
- All models with a second length had their short-scale values put in by hand. None produced a reduction that was not known beforehand.
- **Prior work found late:** [Giasemidis, Wheater & Zohren](https://ar5iv.arxiv.org/html/1202.6322) give an analytic description of random multigraphs whose spectral dimension runs from 1 to 2, or from 2 to 4, with scale, motivated by causal triangulations. A spectral dimension that changes at a tunable scale is therefore known in solvable random models. Whether their volume dimension also changes was not determined from the parts read.
- Λ ~ 1/ε and s_x ~ ℓ^(13/10) are heuristics supported over a factor of 4 and 16 in the parameter.
- Every review so far was made by the same model family. The issue asks for **a review by a different model family** before any claim beyond instrument calibration, and for a human expert for a substantive result. Neither has happened. Until then, items 2 and 3 of §1 are internal working conclusions.
- Nothing here is evidence about physical spacetime.

## 5. Proposal

1. After a PASS in another session, record the outcome in `RESEARCH_STATE.md` and `research-plan.md` and close Issue #37 as "undecidable / revised question answered conditionally".
2. Keep all samplers and records. Schedule no further run on the UIPT, causal-set or spanning-tree arms.
3. Ask the owner for the outside review named in §4.

## 6. Next question (proposal, not chosen)

**Can one local rule with one parameter move a random geometry between tree-like and two-dimensional transport, with the dimension not put in by hand?**

Proposed model: **block-weighted random planar maps** ([Fleurat & Salvy](https://arxiv.org/pdf/2302.01723)). Each map has weight u per 2-connected block.

| regime | distance scale at size n | limit | volume exponent D from that scale | d_s |
|---|---|---|---|---|
| u < 9/5 | n^(1/4) | Brownian sphere (proved for quadrangulations) | 4 | 2 (expected) |
| u = 9/5 | n^(1/3) | stable tree, index 3/2 | 3 | 3/2 (rule with α = 1; see below) |
| u > 9/5 | n^(1/2) | Brownian tree | 2 | 4/3 (same, hypothesis) |

- **Why this model.** No lattice fixes a large-scale dimension. Slightly below u = 9/5 a second length should appear: tree-like below it, map-like above it. Both channels should then reduce, from (4, 2) to (3, 3/2).
- **What is probably settled.** [Archer](https://arxiv.org/pdf/2011.07266) (Theorems 1.3 and 1.5) gives both exponents for random trees whose vertices are replaced by graphs. With tree index 3/2, block diameter n^(1/4), volume n and logarithmic resistance her formulas give exactly 3 and 3/2 (our arithmetic). Whether the blocks here meet her assumptions was not checked.
- **What is open.** The parts of these papers that were read contain no result for u near 9/5. How the second length grows as u → 9/5, and whether one length serves both channels, is not known to this project.
- **Feasible in principle.** The block tree is a Galton-Watson tree with an explicit offspring law, and the blocks are independent given the tree.
- **First step, before any code:** check Archer's assumptions for these blocks, derive a prediction for the second length from the offspring law, and write a target-scale statement (§3a of the policy). The test is then about the crossover only. If that can be derived too, a run is not needed.

**Alternatives considered**
- *3D uniform spanning tree:* its dimension 3/β with β ≈ 1.624 is not an exact number ([Angel et al.](https://arxiv.org/abs/2003.09055v2)), but α = 1 is known for a tree, so a run would mainly confirm.
- *Planar maps with other matter weights:* D is an open problem, but d_s = 2 is proved for the standard families, so the transport channel carries no risk.

## 7. What a reviewer should challenge

1. Is §1 item 2 too strong? The rule is a known theorem, and the project's own contribution is the calibrated examples and failure cases.
2. Is the inference on planar maps in §3 sound, given that the theorem's conditions exclude α = 0? It rests on the proved d_s = 2, not on the rule.
3. Does the table in §2 describe the older records correctly?
4. In §6, do the large blocks at u = 9/5 disturb α = 1? They have size up to about n^(2/3) and so diameter about n^(1/6), small against n^(1/3). This is a heuristic.
5. Literature: pages were read through a fetch agent, partly as summaries. This is not a systematic review.
