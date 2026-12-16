# Issue #37: a tree with weak extra edges — do volume and transport cross over at different lengths?

**Status:** **FROZEN preregistration** (2026-12-16). Later-pass review in another session: **PASS with edits** (§8); it changed no rule, arm, seed or tolerance and set `PREREGISTERED = True`. No science seed was drawn before the freeze. Written by scheduled Director session `rd-claude-20261216T123951Z-bf551683175a`, frozen by `rd-claude-20261216T163951Z-65565cfd619d`.

**Code:** `scripts/tree_weak_edges.py`. **Spec:** `configs/batch/issue37-weak-edge-v1.json`. **Parents:** [decision memo](ISSUE37_DECISION_MEMO_20261215.md) §3 and §5; [tree-crossover test](ISSUE37_TREE_CROSSOVER_PREREG_20261216.md).

## 1. Question

The revised question of Issue #37 asks when a reduction appears in both volume growth and transport, and when in transport only. The sparse-edge tree (each missing edge present with probability 1/Λ) is the candidate in which one length serves both channels. This test uses the same tree but adds **every** missing edge, with a small conductance 1/ℓ. Do the two channels then need two different lengths?

If they do, windows "at fixed multiples of Λ" are not defined until the length of each channel is known. The memo (§5) lists this as a way the one-length criterion fails.

## 2. Model

- **Assumed:** uniform spanning tree of the 2D torus; conductance 1 on tree edges and 1/ℓ on all other lattice edges. Locality and the large-scale dimension 2 are built in.
- **Walk:** steps with probability proportional to the conductance.
- **Distance:** shortest path with edge length = 1/conductance, so 1 on the tree and ℓ elsewhere. This is a choice, and the answer depends on it (§3).
- **Theorem** ([Barlow & Masson](https://arxiv.org/pdf/0912.4765), Theorem 1.4): the tree alone has d_H = 8/5, d_w = 13/5, d_s = 16/13.

## 3. Predictions

**Volume, partly exact.** A path shorter than ℓ uses no weak edge. So B(r) equals the tree ball for every r < ℓ, on every instance (tested in code). The slope d_H(r) is the tree slope up to 2r < ℓ. If the tree slope stays below 1.8, then r_x ≥ about ℓ/2. The upper bound, r_x at most a constant times ℓ, is expected and not proved. Together: **r_x ~ ℓ, exponent 1**. This channel is close to a control.

**Transport, heuristic, two arguments.**
1. *Cable length.* Two neighbouring branches joined all along by weak edges act like two resistive lines with a leak 1/ℓ per unit length. They equalise over the length Λ_t ~ ℓ^(1/2).
2. *Counting steps.* By time t the walk has used ~ t/ℓ weak edges. A weak edge joins sites at tree distance above x with probability ~ x^(−3/5), so the longest jump is ~ (t/ℓ)^(5/3). It matters once it reaches the tree displacement t^(5/13), that is t/ℓ ~ t^(3/13).

Both give **s_x ~ ℓ^(13/10)**, which is Λ_t^(13/5) with Λ_t = ℓ^(1/2).

**Consequence if both hold.** The ratio of the two lengths, ℓ^(1/2), grows without bound. In between, the path-metric balls still grow like a tree while the walk already sees dimension 2.

**Dependence on the distance (not tested here):**
- Hop count: every lattice edge is present, so the balls are those of Z² and only transport reduces, by construction.
- Effective resistance: the cable argument suggests that the volume crossover would sit at Λ_t, so one length would serve both channels. Above it the volume would not grow with dimension 2, because resistance in 2D grows only logarithmically with distance. Both are hypotheses.

## 4. Arms

Observables, crossover rule (midpoints 1.8 and 21/13) and grids are those of the tree-crossover test. Volume uses 1024 roots, transport 4 random ±1 vectors per instance.

| arm | channel | ℓ | L | largest scale | instances | role |
|---|---|---|---|---|---|---|
| 0, 1, 2 | volume | 64, 128, 256 | 2048 | 2r ≤ 1008 | 32 each | primary |
| 3 | volume | 64 | 672 | 2r ≤ 320 | 32 | finite size of arm 0, at the L/ℓ^(4/5) = 24 of arm 2 |
| 4 | transport | 2¹² | 1024 | 2s ≤ 2¹⁹ | 32 | descriptive |
| 5, 6, 7 | transport | 2¹⁴, 2¹⁶, 2¹⁸ | 2048 | 2s ≤ 2²¹, 2²², 2²³ | 32 each | primary |
| 8 | transport | 2¹⁴ | 672 | 2s ≤ 2¹⁹ | 64 | finite size of arm 5, at the L/ℓ^(2/5) = 14 of arm 7 |

The channels use different ranges of ℓ because the transport crossover comes very early: at ℓ = 64 it is at s ≈ 12, where the lattice dominates. **The two exponents are therefore not measured at the same ℓ.** The claim of two lengths at one ℓ rests on both power laws holding across the gap from 2⁸ to 2¹⁴. Each range has Λ up to 256–512, as in the parent test.

Seeds: `[20261216, 37, 17, arm, rep]`.

## 5. Frozen rules

95 % intervals: delete-one jackknife over instances, t with 31 degrees of freedom. Exponents are slopes of log₂ r_x and log₂ s_x against log₂ ℓ between the first and last primary arm.

| quantity | prediction | tolerance | named alternatives |
|---|---|---|---|
| p_r | 1 | ± 0.10 | 1/2 (volume follows the cable length) |
| p_s | 13/10 | ± 0.10 | 1 (first weak step), 13/5 (one length, s_x ~ r_x^(13/5)) |

- **PASS:** interval inside the band. **FAIL:** interval outside. Otherwise INCONCLUSIVE, also if a crossover is missing.
- **Finite size:** |shift| plus its half-width ≤ 0.10 (log₂ r_x) and ≤ 0.20 (log₂ s_x). At the limit this moves either exponent by 0.05.
- **Overall:** TWO-LENGTHS if both PASS. NOT-AS-PREDICTED if neither is INCONCLUSIVE and at least one FAILs. INCONCLUSIVE otherwise, or if a finite-size check fails. Missing instances: INCOMPLETE.

**What TWO-LENGTHS would not show.** Not a new dimensional reduction: both short-scale values and the large-scale value are known inputs. Not a fact about physical spacetime. It would hold for this distance only.

## 6. Pilot and cost

[`pilot.json`](experiments/2026-12-16-weak-edge/pilot.json), namespace `[20261216, 37, 17, 998]`, L = 512 (numerical observation, seen data):

| channel | ℓ | instances | log₂ crossover ± SE |
|---|---|---|---|
| volume | 64 | 8 | 5.560 ± 0.006 (r_x ≈ 0.74 ℓ) |
| transport | 2¹² | 16 | 10.995 ± 0.037 (s_x ≈ 2040) |

- Expected half-widths: about 0.01–0.02 for both exponents.
- Expected bias: the parent run measured p_s = 2.574 for 13/5 over the same range of Λ_t, a factor 0.99. That run is not yet reviewed. The same factor here gives 1.287.
- **Exposure, disclosed:** a first check of the code (one graph, seed 1, ℓ = 64, 64 roots) gave log₂ s_x = 3.63. Together with the pilot that is a slope of 1.23 over ℓ = 2⁶ → 2¹². Both predictions were derived in this session before either number was seen, but no commit documents that order. The tolerances and arms were set after. The first arms had ℓ = 512 for volume, where r_x would sit next to the last grid point; they were moved down by one octave.
- **Cost:** one sandbox instance at L = 2048 took 60 s (volume, ℓ = 256) and 247 s (transport up to 2¹⁷, 1.3 GB). Time grows as the square root of the largest s. Projection: ≈ 43 job-hours in 64 chunks of about 40 min, ≈ 2.5 h wall. No cap is expected to bind.

## 7. What a reviewer should challenge

1. Is the distance with length 1/conductance a fair choice, or does it build in the answer? With hop count the volume channel is trivial.
2. The gap between the two ranges of ℓ (§4).
3. Both transport arguments treat branches as typical. A direct check of the cable length on an exact control, for example two long chains joined by weak rungs, would help.
4. Are the ± 0.10 bands right, given that they were set after the exposure in §6?
5. Literature: one web search found no published crossover exponent for this model. That is not a literature review.

## 8. Later-pass review (2026-12-16)

**Reviewer:** scheduled Director session `rd-claude-20261216T163951Z-65565cfd619d`, separate from the author's session. AI-mediated, not external peer review. **Reviewed head:** de15e5b. **Decision: PASS with edits.** Rules, arms, seeds and tolerances are unchanged. The edits are the status line, the resistance item in §3, the heading of §5 and this section.

**Answers to §7**

1. **Distance.** The choice does decide the volume result. Length = 1/conductance is a usual convention for networks, but it makes the volume half a control: r_x ≥ about ℓ/2 follows from §3 once the tree slope stays below 1.8, so the alternative p_r = 1/2 is excluded before the run. **Only p_s can be a surprise.** The label TWO-LENGTHS must be read as "two lengths for this path metric", not as a property of the model.
2. **Gap in ℓ.** It matters less than §4 says. The lower bound r_x ≥ about ℓ/2 holds at every ℓ, including 2¹⁴ to 2¹⁸. What the volume arms add is the upper side, that r_x is not much larger than ℓ.
3. **Transport heuristic.** The two arguments are not equally good. On two plain chains joined by rungs, equalisation happens at time ~ ℓ, which is the named alternative p_s = 1, so a ladder would not test the prediction. A third form covers the tree: a ball of tree radius x has ~ x^(8/5) weak edges, of which a fraction ~ x^(−3/5) lead to far branches, so the weak conductance out of it is ~ x/ℓ. It equals the tree conductance 1/x at x ~ ℓ^(1/2), and the time is volume times resistance, x^(13/5) = ℓ^(13/10). Still a heuristic.
4. **Bands.** A true p_s between about 1.25 and 1.37 is expected to pass, assuming a half-width of at most 0.04 and the factor 0.99 from §6. The band excludes both alternatives by at least 0.2. The exposed slope of 1.23 lies inside it and comes partly from ℓ = 2⁶, where s_x ≈ 12.
5. **Literature:** not searched again.

**Checks (numerical observations; scratch namespaces `[20261216, 99, 2 to 4]`, no science seed)**

- *Tail exponent used in §3 and in the parent test.* On four plain trees with L = 1024, the tree distance x between the ends of a missing edge has P(> x) ~ x^(−q), with q = 0.585, 0.595, 0.598, 0.617, 0.613 for the octaves from x = 32 to 1024 (expected 3/5). It is lower at smaller x (0.49–0.57). No error bars were computed. Beyond that range the finite torus distorts it.
- *Single volume crossing.* The pilot stopped at r ≈ 1.6 ℓ, while arm 0 reaches 7.9 ℓ. Steps at multiples of ℓ could have moved the maximum and with it the crossing. On L = 1024 (4 instances each; r up to 13 ℓ, 6.5 ℓ and 3.25 ℓ for ℓ = 16, 32, 64) the slope passes 1.8 once, has one broad maximum of 2.22–2.25 near r ≈ 2.5 ℓ and falls slowly, to 2.11 at 13 ℓ. r_x/ℓ is 0.76, 0.75, 0.72.
- *Pipeline.* All 64 chunks and `--summarize` ran through `main()` with tiny arms: 320 instances, complete. The printed verdict (INCONCLUSIVE) is meaningless at those sizes; no exponent was read.

**Exposure.** The r_x/ℓ values above are seen data for the volume channel at ℓ = 16 to 64. Nothing was changed after they were seen.
