# Proposal: a random model that is four-dimensional at large scales and recurrent at short scales

**Status:** later-pass review on 2026-12-17: **PASS with edits** (session `rd-claude-20261217T083953Z-2eccc525055f`, same model family; §9). Literature and paper scaling only: no code, no seed, no run. Written by scheduled Director session `rd-claude-20261217T043940Z-45ed1040e2ed`.
**Task:** default next step of [RESEARCH_STATE.md](RESEARCH_STATE.md) after the [closing memo of Issue #37](ISSUE37_CLOSING_MEMO_20261216.md), whose rule d_s = 2D/(D + α) covers recurrent walks only and leaves out reductions that start from d_s > 2.

## 1. Answer

1. **Such a model exists and is well known: bond percolation on Z^d slightly above its threshold.** Below the correlation length ξ the infinite cluster looks critical, and its walk is recurrent with d_s close to 4/3. Above ξ it has d_s = d. The only parameter is p. No second length and no short-scale exponent is put in.
2. **Both ends are theorems for d ≥ 11.** For d = 4 only the upper end is a theorem; the lower end rests on measured exponents (§3).
3. **Recommendation: no run.** The main facts are known, and a simulation would mostly confirm them. This note closes the gap named in the closing memo §4 as far as *existence* goes.
4. **What it does not give.** The large-scale dimension is inherited from the lattice Z^d. The small value is about 4/3 and not 2. The model must be tuned close to p_c. It is not a model of spacetime.

## 2. Established results used

| statement | conditions | source |
|---|---|---|
| on the incipient infinite cluster the return probability is t^(−2/3 + o(1)), so d_s = 4/3; graph balls grow as r², resistance as r | d ≥ 19, or d > 6 and spread out | [Kozma & Nachmias](https://arxiv.org/pdf/0806.1442v2), Thm 1.1 and introduction |
| the two-point input of that theorem is proved for nearest neighbours in d ≥ 11 | as cited in the next paper | [Gu, Hutchcroft & Li](https://arxiv.org/pdf/2611.30115), hypothesis (A) |
| on the infinite cluster the heat kernel has Gaussian bounds t^(−d/2) for t above a random finite time, so d_s = d | every d ≥ 2, every p > p_c | [Barlow](https://arxiv.org/abs/math/0302004), Thm 1 |
| diffusivity σ² ≍ ε² and chemical distance per unit length ≍ ε^(−1/2), with ε = p − p_c | d ≥ 9 and (A) | Gu, Hutchcroft & Li, Thms 1.1 and 1.3 |
| anomalous diffusion on percolation clusters as a scaling theory | physics argument, 1983 | [Gefen, Aharony & Alexander](https://scilit.com/publications/48650d2ce492490b6bba9dc3f1e4403c) (abstract only) |

Gu, Hutchcroft & Li is new to this project (November 2026 identifier). They write that analogous phenomena, meaning slow walks on large critical clusters, "remain poorly understood in dimensions d = 3, 4, 5, 6". About one seventh of the paper was read verbatim. No statement on the return probability *at* the crossover was found there.

## 3. d = 4 (inference from published exponents)

- Inputs: d_f = 3.0446(7), d_min = 1.6042(5), 1/ν = 1.461(5) ([Zhang et al.](https://arxiv.org/abs/2004.11289)); conductivity exponent t = 2.40(3) (series value quoted by [Redner](https://arxiv.org/pdf/0710.1105)).
- Graph-distance volume exponent: D = d_f/d_min ≈ **1.90**.
- Resistance exponent, two ways. (a) It lies between the cutting bonds, 1/ν, and the shortest path, d_min: α between 0.911 and 1. (b) From t/ν = d − 2 + ζ: ζ ≈ 1.51 ± 0.04, so α = ζ/d_min ≈ 0.94. The two agree.
- Rule: **d_s ≈ 1.34** (allowed range 1.31–1.35), with walk time t_ξ ~ ξ^z, z = d_f + ζ ≈ 4.55.

So both channels reduce: volume from 4 to about 1.9, transport from 4 to about 1.34. These are scaling relations from the physics literature, not proofs. The rule also needs two-sided bounds that are not proved in d = 4.

## 4. When one length is enough (heuristic, written here)

Compare the two volume laws at ξ. In Euclidean distance the critical law gives ξ^(d_f), and the homogeneous law gives θ(p) ξ^d, where θ ~ ξ^(−β/ν) is the density of the infinite cluster.

- **d < 6:** hyperscaling, d_f = d − β/ν, makes them equal. One scaling function with one length is possible.
- **d > 6:** d_f = 4 and θ ~ ξ^(−2), so the homogeneous law is larger by **ξ^(d − 6)**. About that many separate strands of the infinite cluster share a box of size ξ; a ball around one point sees only its own strand until they join.
- **Transport gives the same factor.** With θ ~ ε and σ² ~ ε², the late law is p_t ~ ε^(−1−d) t^(−d/2). At t_ξ ~ ε^(−3) it is lower than the critical value ε² by ξ^(d − 6).

The block-weighted maps in the closing memo §6 fail in the same way (Λ³ against Λ⁵). **Working criterion (hypothesis):** before any two-window test, compare both volume laws at the crossover. If they differ by a power of the length, local slopes overshoot without bound and no single scaling function exists. This costs no simulation. How the rise spreads over scales in d > 6, including logarithms, was not worked out.

## 5. Other candidates looked at

| model | large scale | short scale | why not preferred |
|---|---|---|---|
| long-range percolation on Z, edge probability ~ b·abs(x − y)^(−s), 1 < s < 2, small b | d_s = 2/(s − 1) > 2, a theorem at b = 1 with all nearest-neighbour edges ([Can, Croydon & Kumagai](https://arxiv.org/pdf/2111.00718), Cor. 1.7) | the line, d_s = 1 | the short-scale line is put in. Interesting because d_s exceeds the dimension of the underlying lattice; small b is not treated in the part read |
| random interlacements at low intensity u | Gaussian bounds for every u > 0 and d ≥ 3 ([Sapozhnikov](https://arxiv.org/pdf/1410.0605)) | one random-walk path | the path is put in |
| [multigraphs for causal triangulations](https://ar5iv.labs.arxiv.org/html/1209.4798) | 4 | 2 | gives 4 → 2, but the growth that causes it is assumed (closing memo §4) |

## 6. Reading (interpretation)

- A recurrent short-scale regime under a transient large-scale one needs no quantum or causal ingredient. Disorder close to a connectivity threshold is enough. Seeing a reduction is therefore weak evidence about the mechanism behind it.
- The *value* says more. Inside the rule's class d_s is strictly below 2, and percolation gives about 4/3. A short-scale value of exactly 2 needs a resistance that grows slower than any power of distance, as in the planar maps of the closing memo §3.
- None of this says how quantum-gravity models reach 2.

## 7. If the owner wants a run anyway

**Question with an open answer:** do both channels in d = 4 collapse on one length, with z = 4.55 ± 0.1? The null is the factor of §4 in d = 7 or 8.

**Target scale (planning arithmetic, all amplitudes set to 1, not measured):** ξ = 4, 8, 16, times up to 16 t_ξ.

| ξ | t_ξ | last time | return probability there | steps for 10⁵ walkers to half that time |
|---|---|---|---|---|
| 4 | 6·10² | 9·10³ | 6·10⁻⁵ | 5·10⁸ |
| 8 | 1.4·10⁴ | 2·10⁵ | 7·10⁻⁶ | 1·10¹⁰ |
| 16 | 3.5·10⁵ | 6·10⁶ | 8·10⁻⁷ | 3·10¹¹ |

- Exact propagation at ξ = 16 would touch about 10⁹ sites and does not fit a hosted runner.
- Edges can be made on demand from a hash. The return probability then follows from pair collisions of independent walkers started at one root (about 4·10³ pairs at ξ = 16). At an assumed 10⁷ to 5·10⁷ steps per second that is 1.5 to 8 CPU-h per root, so the batch path would be needed.
- Open design points: choosing a root on the infinite cluster without bias, the real amplitude of ξ, and averaging log V or V.

## 8. What a reviewer should challenge

1. Is "not put in by hand" fair when p is tuned to p_c and d is the lattice dimension?
2. §4: is the factor ξ^(d − 6) right, and does hyperscaling in d < 6 really exclude a jump for a *typical* root?
3. §3: t = 2.40 comes from an old series. Does a newer value move d_s out of 1.31–1.35?
4. Kozma & Nachmias state d ≥ 19 or spread-out lattices. The step to d ≥ 11 uses the later two-point result and was not checked in its source.
5. Pages were read through a fetch agent, mostly in part. This is not a systematic review.

## 9. Later-pass review

- **Arithmetic redone:** α = 0.939, d_s = 1.338, z = 4.55, the bounds 1.31 and 1.35, and the factor ξ^(d − 6) from both volume and transport. All agree.
- **Point 3 of §8:** t from 2.37 to 2.45 gives d_s from 1.351 to 1.317. So the two-digit value is stable, but no newer measurement of t in d = 4 was found in one search. Redner's 2.40 ± 0.03 is the exponent t itself, as used here.
- **Point 4:** Gu, Hutchcroft and Li state that the two-point input is proved for d ≥ 11 and only conjectured for all d > 6. The theorem of Kozma and Nachmias and those of Barlow and Zhang et al. were not reopened.
- **Scope:** the theorems cover the threshold itself and fixed p above it. That the cluster looks critical below ξ for p slightly above p_c is scaling theory.
- The recommendation against a run stands.
