# Issue #37: when does only transport reduce? A two-exponent rule and a random example

**Status:** design note with a pilot, **unreviewed** (2026-12-16). No preregistration, no science seed, no verdict. Written by scheduled Director session `rd-claude-20261216T163951Z-65565cfd619d`. **Code:** `scripts/tree_blocks.py`. **Parent:** [decision memo](ISSUE37_DECISION_MEMO_20261215.md) §5.

## 1. Question

The revised question asks when a reduction appears in both volume growth and transport, and when in transport only. The research state lists one gap: a random model in which only transport reduces, without that being fixed by the choice of distance. This note proposes a general rule and such a model.

## 2. Rule

Let balls have volume ~ r^D, and let the resistance from a point to the outside of its ball grow as r^α.

**Theorem** ([Kumagai & Misumi](https://arxiv.org/pdf/0806.4507), Theorem 1.5(III)): for a random graph with any metric, 0 < α ≤ 1, D ≥ 1, matching two-sided bounds and a polynomial tail condition, **d_s = 2D/(D + α)** and the exit time grows as r^(D+α). Volume is measured by the walk's own weights (vertex degrees).

**Consequences (elementary algebra):**
- A change of metric d → d^β divides D and α by β. D changes and d_s does not, because d_s depends on D/α only.
- With large-scale dimension 2 in both channels, the short scales fall into these classes:

| short scales | volume reduced | transport reduced | example |
|---|---|---|---|
| D < 2, α > 0 | yes | yes | SUB (1, 1 → d_s = 1), GAS (1.585, 0.737 → 1.365), spanning tree (8/5, 1 → 16/13) |
| D = 2, α > 0 | no | yes | tree blocks, §3 (2, 1 → 4/3) |
| D < 2, α = 0 | yes | no | weak-edge tree between ℓ^(1/2) and ℓ (hypothesis, run in progress) |
| D = 2, α = 0 | no | no | flat 2D |

- The rows with α = 0 are outside the theorem. There d_s = 2 is known for flat 2D and only expected for the weak-edge tree.

**Reading (interpretation, not a theorem).** Whether transport reduces is a statement about resistance growth. Whether volume reduces as well depends on D, and D depends on the metric. "Both or transport only" is therefore no property of the walk alone.

**Limits of the rule.** It needs the resistance condition. An infinite comb seen from its backbone has D = 2 in the path metric, but the many teeth lower the escape resistance, and d_s is 3/2 instead of 4/3 (known result, quoted without a fetched source). It covers reversible walks only, so it does not apply to the Lifshitz control or to causal-set operators.

## 3. Model

**Tree blocks:** a periodic M × M square lattice in which every edge is replaced by an independent uniform labelled tree on n = Λ² vertices. Two random vertices of each tree are glued to the ends of the edge. All lengths and conductances are 1.

- **Not fixed by the choice of distance:** inside a block the graph is a tree, so path metric and resistance metric are identical.
- **Short scales, from known results:** for fixed r and Λ → ∞, a random root does not see the glued vertices, and the block looks like the infinite critical Poisson tree. Such generic trees have d_H = 2 and d_s = 4/3 in the ensemble average ([Durhuus, Jonsson & Wheater](https://arxiv.org/abs/math-ph/0607020)). That paper roots its trees at a vertex of degree 1; the same exponents for a uniform root are assumed here.
- **Large scales:** d = 2 in both channels is expected, because the model is a random network on Z² with finite blocks. Not proved here.
- **Built in:** locality and the large-scale dimension 2. The short-scale values are inputs too. The model is an example, not a discovery.

Expected units: Λ for lengths, Λ³ (volume Λ² times resistance Λ) for times.

## 4. Pilot (numerical observation, [`pilot.json`](experiments/2026-12-16-tree-blocks/pilot.json))

Namespace `[20261216, 37, 18, 998, Λ, M, rep]`, 512 roots, 4 random vectors. ± is one jackknife standard error; with two instances it is only a rough guide.

| Λ | M | instances | d_H at Λ/8 | Λ/4 | Λ | 4Λ | d_s at Λ³/64 | Λ³/16 | Λ³ | 4Λ³ |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 20 | 8 | 1.078 ± 0.004 | 1.497 | 2.569 | 2.664 | 1.267 ± 0.003 | 1.453 | 2.888 | 3.132 |
| 16 | 20 | 8 | 1.364 ± 0.007 | 1.722 | 2.584 | 2.696 | 1.352 ± 0.002 | 1.481 | 2.813 | 3.236 |
| 32 | 20 | 4 | 1.623 ± 0.010 | 1.857 | 2.583 | 2.755 | 1.370 ± 0.002 | 1.481 | 2.817 | 3.246 |
| 64 | 12 | 2 | 1.797 ± 0.020 | 1.954 | 2.639 | 2.660 | 1.383 ± 0.014 | 1.455 | 2.731 | 3.024 |

- **Short scales.** d_H at Λ/8 rises towards 2, while d_s at Λ³/64 stays at 1.35–1.38. This agrees with transport-only reduction.
- **Strong overshoot.** Just above Λ both slopes exceed 2 by a lot: d_H reaches about 3.0 and d_s about 3.3. A root inside a block sees little of the other blocks until it reaches a glued vertex.
- **Slow return.** On a wide torus (Λ = 8, M = 128, two instances) d_H is 2.41 at 8Λ and 2.25 at 16Λ. d_s is 2.13 at 16Λ³ and 1.97 at 32Λ³. Beyond about 64Λ³ the two instances disagree strongly, because four random vectors no longer resolve the few remaining modes.

## 5. Consequence for the criterion

The memo compares a short-scale window with one at 4Λ. In this model d_H at 4Λ is about 2.7. The difference to Λ/8 is then 0.9 at Λ = 64, which looks like a volume reduction although the short scales approach 2. **A contrast between two windows is not enough.** The large-scale window has to lie beyond the overshoot, or each end has to be compared with its own limit. The sparse-edge tree also overshoots ([result](ISSUE37_TREE_CROSSOVER_PREREG_20261216.md) §11), though less.

## 6. Proposal

1. Accept the rule in §2 as the working answer to the revised question for reversible walks. Both, transport only and volume only all occur, and D and α decide which.
2. Replace the two-window contrast by two separate statements: the short-scale limit of each slope at fixed multiples of Λ, and the return to the large-scale value.
3. No large run of this model. Its limits are known, so a confirmation would carry little risk. A run would make sense for a model in which D or α is **not** known in advance.
4. After the weak-edge result, write the closing memo of Issue #37 from these pieces.

## 7. What a reviewer should challenge

- Is the local-limit argument in §3 sound for the averaged quantities used here, and does the degree-1 root matter?
- Is the gasket value α = log(5/3)/log 2 ≈ 0.737 in the table used consistently with the memo?
- Does the weak-edge entry with α = 0 hold up against the run?
- Is the rule too trivial to count as an answer? It moves the question to which models have which (D, α).
- Literature: two searches, two papers read through a fetch agent. That is not a review.
