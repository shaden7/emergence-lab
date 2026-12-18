# Question A: literature addendum (the three open items)

**Status:** proposed, unreviewed. Literature only: no code, no seed, no run. Session `rd-claude-20261218T084021Z-e6acda63bc55`, 2026-12-18.
**Closes the open literature list** of the [closing note](QUESTION_A_CLOSING_NOTE_20261218.md) and of [RESEARCH_STATE.md](RESEARCH_STATE.md) "Next steps" item 2. It does not change any verdict of the earlier records.
**Access:** web search first, then the pages below through a fetch agent without a block. Every quote marked *verbatim* was seen in the page text; everything else is marked.

## 1. Reuter & Saueressig, §5 and §6 ([arXiv 1110.5224](https://arxiv.org/pdf/1110.5224), read on [ar5iv](https://ar5iv.labs.arxiv.org/html/1110.5224))

Section titles (verbatim): "5 Matching the spectral dimensions of QEG and CDT", "6 Discussion and conclusions". §5 and §6 were read in full in the page text.

| item | text | level |
|---|---|---|
| data | 3D CDT, "N=70.000, N=100.000, and N=200.000 simplices" | verbatim |
| fit range | "random walks with discrete, integer length 20≤T≤500" | verbatim |
| accuracy | "For the N=200k data the relative error is ≈1%." | verbatim |
| extrapolation | "The fit function employed in analyzing the Monte Carlo data can not be reliable extrapolated to T=0" | verbatim, §6 |
| 2 against 3/2 | the paper speaks of "the apparent contradiction between the extrapolation result" (≈ 2) and the RG value 3/2, which its assessment "resolves" | verbatim, §6 |
| RG short-scale value | "the QEG prediction for the fixed point region is the value d_s=3/2" | verbatim |

- **Upgrade of the earlier record.** The literature review (§4) took the 1 % figure and the extrapolation objection partly from a summary. Both are now confirmed in the text, for 3D.
- **What the paper does not do (as read):** it does not test the fit form a − b/(c + σ) on curves with a known limit, and it gives no quantitative 4D fit. Our tests ([extrapolation record](QUESTION_A_EXTRAPOLATION_PREREG_20261217.md) and successors) therefore remain the only such check we know of; this is weak evidence, since the search was targeted.
- **Reading (interpretation).** Our 4D conclusion (published curves alone do not decide 2 against 3/2) is the 4D analogue of their 3D claim. It is a priority note, not a new result: the objection was in print in 2011.

## 2. Non-planar random models with D > 2 and resistance exponent ζ = 0

Searched for long-range percolation, the best-studied non-planar family with a variable exponent.

| paper | model | spectral dimension (quoted) | relevance |
|---|---|---|---|
| [Can, Croydon & Kumagai](https://arxiv.org/pdf/2111.00718) (EJP 2022), Cor. 1.7 | Z^d plus edges with probability 1 − exp(−\|x−y\|^(−s)), s > d | "2d/(s − d)" for s in (d, min{d+2, 2d}); "d" above that (verbatim) | equals 2 only for d = 2 with s ≥ 4 (our algebra; d = 1, s = 2 excluded by the paper). That is the planar lattice value, not D > 2. |
| [Fan & Huang](https://arxiv.org/pdf/2505.15037) (2025), Thm 1.1 | critical 1D, β\|u−v\|^(−2) | "d_s^(q)(β) = 2/(1+δ)" with resistance exponent δ in (0, 1) (verbatim) | strictly between 1 and 2 (our algebra), resistance grows polynomially (Lemma 3.2), so ζ > 0 |

- Neither paper states a graph-distance volume exponent in the part read.
- **Result of the search:** still **no** non-planar random model with D > 2 and a proved ζ = 0. Two searches do not show that none exists.

## 3. [arXiv 2606.20943](https://arxiv.org/abs/2606.20943) (Oggad, June 2026, gr-qc/math-ph, single author)

Opened; **abstract only** (a stored copy). Title "Quantum Dust from the Curse of Dimensionality".
- **Claim (the author's, not checked):** random pure states concentrate into an "equidistant dust" that a diffusion probe reads as two-dimensional; the value 2 is presented as "a property of the measurement rather than the structure". The abstract also says "a single scale above a gap reads two at its own clock" and that core statements are machine-checked in Lean 4; the tests use graph-Laplacian proxies, and transfer to "the physical nonlocal operator is left open".
- **Relation to our records (interpretation):** it is another route by which a reading of 2 need not reflect the structure, in the same spirit as our finding that the published curves are met by walks with limits 2 and 3/2. It concerns a different object (state-space geometry, not triangulations) and gives no number we can compare. No novelty or correctness is assessed here; the body was not read.

## 4. Consequence for Question A

None of the three items changes the state: the published 4D curves do not decide 2 against 3/2, and a decision needs measured D at σ ≈ 10–60 on fine lattices (owner decision, see RESEARCH_STATE "Next steps" item 1). The literature list for Question A is closed unless a reviewer finds a missed source.

## 5. What a reviewer should challenge

1. Is the algebra in §2 (d_s = 2 only at d = 2 in Can–Croydon–Kumagai) right, including the boundary s = d + 2 = 4?
2. Is there a non-planar ζ = 0 example we missed (e.g. random walks on conformally weighted lattices in d > 2)?
3. Is the §3 reading fair to the abstract? Only the abstract was read.

Nothing here is evidence about physical spacetime.
