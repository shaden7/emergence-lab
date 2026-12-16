# Issue #37: when does only transport reduce? A two-exponent rule and a random example

**Status:** design note with a pilot; later-pass review **PASS with edits** (§8, 2026-12-16). No preregistration, no science seed, no verdict. Written by scheduled Director session `rd-claude-20261216T163951Z-65565cfd619d`. **Code:** `scripts/tree_blocks.py`. **Parent:** [decision memo](ISSUE37_DECISION_MEMO_20261215.md) §5.

## 1. Question

The revised question asks when a reduction appears in both volume growth and transport, and when in transport only. The research state lists one gap: a random model in which only transport reduces, without that being fixed by the choice of distance. This note proposes a general rule and such a model.

## 2. Rule

Let balls have volume ~ r^D, and let the resistance from a point to the outside of its ball grow as r^α.

**Theorem** ([Kumagai & Misumi](https://arxiv.org/pdf/0806.4507), Theorem 1.5(III)): for a random graph with any metric, 0 < α ≤ 1, D ≥ 1, matching two-sided bounds on the volume, an upper bound r^α on the resistance to *every* point of the ball, a lower bound r^α on the resistance to its complement, and a polynomial tail condition, **d_s = 2D/(D + α)** and the exit time grows as r^(D+α). Volume is measured by the walk's own weights (vertex degrees).

**Consequences (elementary algebra):**
- A change of metric d → d^β divides D and α by β. D changes and d_s does not, because d_s depends on D/α only.
- With large-scale dimension 2 in both channels, the short scales fall into these classes:

| short scales | volume reduced | transport reduced | example |
|---|---|---|---|
| D < 2, α > 0 | yes | yes | SUB (1, 1 → d_s = 1), GAS (1.585, 0.737 → 1.365), spanning tree (8/5, 1 → 16/13) |
| D = 2, α > 0 | no | yes | tree blocks, §3 (2, 1 → 4/3) |
| D < 2, α = 0 | yes | no | weak-edge tree between ℓ^(1/2) and ℓ ([reviewed run](ISSUE37_WEAK_EDGE_PREREG_20261216.md) §9–§10, for its path metric only) |
| D = 2, α = 0 | no | no | flat 2D |

- The rows with α = 0 are outside the theorem. The formula gives d_s = 2 for every D there, but **the third row is not an instance of the rule**. The rule needs an exit time that grows with r. In the weak-edge tree the walk leaves a path-metric ball with ℓ^(1/2) < r < ℓ through weak edges after a time of about ℓ^(13/10), whatever r is (heuristic). The ball is a set the walk does not see, so "volume only" is here an effect of the distance.

**Reading (interpretation, not a theorem).** Whether transport reduces is a statement about resistance growth. Whether volume reduces as well depends on D, and D depends on the metric. "Both or transport only" is therefore no property of the walk alone.

**Limits of the rule.** It needs the resistance condition. An infinite comb seen from its backbone has D = 2 in the path metric. The resistance to a point at distance r is r, but the resistance to the complement of the ball grows only as r^(1/2) (recursion along the backbone, §8). No single α satisfies both bounds: α = 1 would give 4/3 and α = 1/2 would give 8/5, while d_s is 3/2 (known result, quoted without a fetched source). It covers reversible walks only, so it does not apply to the Lifshitz control or to causal-set operators.

## 3. Model

**Tree blocks:** a periodic M × M square lattice in which every edge is replaced by an independent uniform labelled tree on n = Λ² vertices. Two random vertices of each tree are glued to the ends of the edge. All lengths and conductances are 1.

- **Not fixed by the choice of distance:** inside a block the graph is a tree, so path metric and resistance metric are identical.
- **Short scales, from known results:** for fixed r and Λ → ∞, a random root does not see the glued vertices, and the block looks like the infinite critical Poisson tree. Such generic trees have d_H = 2 and d_s = 4/3 in the ensemble average ([Durhuus, Jonsson & Wheater](https://arxiv.org/abs/math-ph/0607020)). That paper roots its trees at a vertex of degree 1 and remarks that the results extend to a root of any fixed degree. A uniform root has a random degree with a thin tail, so the same exponents are expected; this last step is not proved here.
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

- **Short scales.** d_H at Λ/8 rises towards 2, while d_s at Λ³/64 stays at 1.35–1.38. This agrees with transport-only reduction. A window at a fixed multiple of Λ does not converge to the short-scale value itself: for one isolated block the limit of d_H at Λ/8 is 1.983 (§8), and d_s at Λ³/64 drifts away from 4/3, not towards it.
- **Strong overshoot.** Just above Λ both slopes exceed 2 by a lot: d_H reaches about 3.0 and d_s about 3.3. A root inside a block sees little of the other blocks until it reaches a glued vertex.
- **Slow return.** On a wide torus (Λ = 8, M = 128, two instances) d_H is 2.41 at 8Λ and 2.25 at 16Λ. d_s is 2.13 at 16Λ³ and 1.97 at 32Λ³. Beyond about 64Λ³ the two instances disagree strongly, because four random vectors no longer resolve the few remaining modes.

## 5. Consequence for the criterion

The memo compares a short-scale window with one at 4Λ. In this model d_H at 4Λ is about 2.7. The difference to Λ/8 is then 0.9 at Λ = 64, which looks like a volume reduction although the short scales approach 2. **A contrast between two windows is not enough.** The large-scale window has to lie beyond the overshoot, or each end has to be compared with its own limit. The sparse-edge tree also overshoots ([result](ISSUE37_TREE_CROSSOVER_PREREG_20261216.md) §11), though less.

## 6. Proposal

1. Accept the rule in §2 as the working answer to the revised question for reversible walks that satisfy its conditions. There, transport reduces whenever α > 0, and D decides whether volume reduces too. "Volume only" is known here only for a distance that the walk does not follow, outside the rule.
2. Replace the two-window contrast by two separate statements: the short-scale value of each slope, taken as Λ → ∞ first and the multiple of Λ → 0 second, and the return to the large-scale value.
3. No large run of this model. Its limits are known, so a confirmation would carry little risk. A run would make sense for a model in which D or α is **not** known in advance.
4. After the weak-edge result, write the closing memo of Issue #37 from these pieces.

## 7. What a reviewer should challenge

- Is the local-limit argument in §3 sound for the averaged quantities used here, and does the degree-1 root matter?
- Is the gasket value α = log(5/3)/log 2 ≈ 0.737 in the table used consistently with the memo?
- Does the weak-edge entry with α = 0 hold up against the run?
- Is the rule too trivial to count as an answer? It moves the question to which models have which (D, α).
- Literature: two searches, two papers read through a fetch agent. That is not a review.

## 8. Later-pass review (2026-12-16)

**Reviewer:** scheduled Director session `rd-claude-20261216T203952Z-a87a770f125b`, separate from the author's session. AI-mediated, same model family, not external peer review. **Reviewed head:** 96562a9. **Decision: PASS with edits**, made above by the reviewer. No code, seed or pilot value changed.

**Answers to §7**
1. *Local limit.* Sound for averaged quantities at fixed r and s, where ball sizes and return probabilities are local. Labelled trees have Poisson weights, whose generating function is entire, so the genericity condition of the cited paper holds. The degree-1 root is covered up to the step named in §3.
2. *Gasket.* log(5/3)/log 2 = 0.737 with D = 1.585 gives 1.365, the value in the memo.
3. *Weak-edge entry.* The run supports the two lengths, but the entry is not an instance of the rule. This was the main finding; §2 and §6 are corrected.
4. *Is it too trivial?* As mathematics it is a known theorem plus algebra. It answers the revised question by reducing it to (D, α), and it predicts nothing about which models have which values. The closing memo must say so.
5. *Literature.* Both papers were read again through a fetch agent, the theorem statements verbatim. Theorem 1.5(III) holds for almost every graph; the tree result is for the ensemble average. No wider search was made.

**Checks**
- *Pilot redrawn:* the groups Λ = 8, 16, 32 with M = 20 (20 instances) reproduce every reported value. The groups Λ = 8, M = 128 and Λ = 64 were not redrawn.
- *Exact limit for one block:* distances in a uniform labelled tree on Λ² vertices, in units of Λ, approach the law P(> x) = exp(−x²/2). This gives d_H = 1.983, 1.933, 1.744 at Λ/8, Λ/4, Λ/2. The finite trees give 1.57 and 1.75 at Λ/8 for Λ = 32 and 64; the gap roughly halves per doubling.
- *Comb:* the local exponent of the resistance to the complement falls from 0.506 to 0.500 between r = 2⁴ and 2¹⁶.
