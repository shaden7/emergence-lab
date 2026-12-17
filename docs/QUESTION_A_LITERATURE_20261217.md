# Question A: when is the short-scale spectral dimension exactly 2? Literature review and first test

**Status:** later-pass review on 2026-12-17: **PASS with edits** (session `rd-claude-20261217T083953Z-2eccc525055f`, same model family; changes listed in §8). Literature and arithmetic on published numbers: no code, no seed, no run. Session `rd-claude-20261217T063319Z-eafe49bf51e3`, 2026-12-17.
**Guiding question:** chosen by the owner on 2026-12-17, after the [closing memo of Issue #37](ISSUE37_CLOSING_MEMO_20261216.md).

## 1. Answer so far

1. **In a large class of random graphs the condition is known: d_s = 2 exactly when the resistance between scales grows slower than any power of distance.** The volume dimension does not matter (§2).
2. **Quantum-gravity approaches reach 2 by different routes, and the agreement is partly special to four dimensions.** Lauscher and Reuter said so in 2005 for their own theory (§3).
3. **The simulated value 2 is an extrapolation.** In the 2005 fit range the 4D curve does not go below about 2.75. On the finest 2014 lattices the fitted curves do fall below 2 inside the range, to about 1.8, and the authors prefer 3/2 (§4).
4. **Next step:** test that extrapolation on models whose answer is known exactly (§6). Reuter and Saueressig raised the objection in 2011 for three dimensions (§4). It costs minutes.

## 2. The mathematical condition

- **Theorem** ([Lee](https://arxiv.org/pdf/2007.06548v2), Theorem 1.1): for a reversible random network with E[1/c_ρ] < ∞, if the volume exponent D exists and the two resistance exponents agree at a value ζ, then the walk dimension is d_w = D + ζ and d_s = 2D/(D + ζ).
- **Consequence (algebra):** in that class d_s = 2 if and only if ζ = 0, that is d_w = D.
- **Correction to the closing memo.** It treated ζ = 0 as an excluded edge, because the theorem of Kumagai and Misumi needs ζ > 0. Lee's theorem includes ζ = 0. For ζ < 0 (transient) it gives inequalities only.
- **What is known to force ζ = 0:**

| mechanism | result | source |
|---|---|---|
| planar maps from several standard families | d_s = 2 almost surely, resistance at most polylogarithmic | [Gwynne & Miller](https://arxiv.org/pdf/1711.00836v3), Thms 1.3 and 1.6 |
| critical branching tree plus horizontal edges ("causal map") | d_s = 2, resistance at most exp(C√log r) | [Curien, Hutchcroft & Nachmias](https://arxiv.org/pdf/1710.03137), Thms 2 and 3 |

- **Warning example.** The causal map differs from its tree only by the horizontal edges. The tree has d_s = 4/3, the map 2. So local connections alone can move the value from 4/3 to 2.
- No non-planar random model with D > 2 and a proved ζ = 0 was found. The search for one was short.

## 3. Why quantum-gravity models give 2

| approach | short-scale value in d spacetime dimensions | d = 3 | d = 4 | d = 5 | source |
|---|---|---|---|---|---|
| asymptotic safety, diffusion | d/2 | 3/2 | 2 | 5/2 | [Lauscher & Reuter](https://www.arxiv.org/pdf/hep-th/0508202), eq. 3.15 |
| asymptotic safety, graviton propagator (d + η) | 2 | 2 | 2 | 2 | same paper |
| Hořava gravity with z = d − 1 | 1 + (d − 1)/z = 2 | 2 | 2 | 2 | [Hořava](https://ar5iv.labs.arxiv.org/html/0902.3657); d = 3 and 5 are our substitution |
| branched polymers | 4/3 | 4/3 | 4/3 | 4/3 | quoted by Hořava |

- The first two rows are the same theory. The authors write that the two values agree "if, and only if, d = 4". One follows the cosmological constant, the other Newton's constant.
- **Four dimensions cannot separate these explanations. Three can.** This is an inference from known formulas, not a new result.
- Other routes: strong-coupling Wheeler–DeWitt and several modified dispersion relations ([Carlip 2017](https://ar5iv.arxiv.org/html/1705.05417), read mostly as a summary).
- **Not everything gives 2.** On causal sets the spectral dimension from a walk on links *rises* at short scales ([Eichhorn & Mizera](https://arxiv.org/pdf/1311.2530)). Other estimators on causal sets fall towards 2 ([Carlip 2015](https://arxiv.org/pdf/1506.08775)).
- Different diffusion processes can share one spectral dimension ([Calcagni, Eichhorn & Saueressig](https://arxiv.org/pdf/1304.7247)). Equal values therefore do not show a common mechanism.
- Carlip's own summary in 2019 is that the cause of the reduction seems to differ between approaches ([paper](https://ar5iv.arxiv.org/html/1904.04379), §4).

## 4. How solid is the simulated value?

| simulation | short-scale value | source |
|---|---|---|
| 4D causal triangulations, 2005 | 1.80 ± 0.25 | [Ambjørn, Jurkiewicz & Loll](https://arxiv.org/pdf/hep-th/0505113) |
| same model, 2014, four coupling points | 1.970 ± 0.266; 1.576 ± 0.093; 1.534 ± 0.058; 1.540 ± 0.060 | [Coumbe & Jurkiewicz](https://arxiv.org/html/1411.7712v2), Table 2 |
| 4D Euclidean triangulations | 1.48 ± 0.11 (abstract: consistent with 3/2) | [Laiho et al.](https://arxiv.org/pdf/1604.02745v3); number from a summary |
| 3D causal triangulations, 2009 | 2.04 ± 0.10; two summaries disagree on whether the stated 10 % error belongs to this value or to the large-scale one | [Benedetti & Henson](https://ar5iv.arxiv.org/html/0911.0401); numbers from a summary |
| 3D causal triangulations, 2017 | depends on the coupling, approaches 2 near the phase transition | [Cooperman](https://ar5iv.arxiv.org/html/1711.02685), abstract |

The 2026 review by [Ambjørn & Loll](https://arxiv.org/html/2604.05641) quotes 1.80 ± 0.25 and does not mention 3/2.

**The value at σ = 0 is extrapolated** with D_S(σ) = a − b/(c + σ), which the 2005 paper states openly. Arithmetic on the published fits:
- 2005 fit, 4.02 − 119/(54 + σ), range σ = 40 to 400: the curve runs from **2.75** to 3.76. Smaller σ was left out because of lattice effects.
- 2014, three forms per coupling point. The last two columns are our arithmetic from the rounded parameters in Tables 3 and 4.

| coupling point | main form, σ = 0 | exponential, σ = 0 | power form, σ = 0 | fitted curve at the smallest σ used |
|---|---|---|---|---|
| (2.2, 0.6) | 1.970 | 2.01 | 1.49 | 2.84 to 2.91 at σ = 50 |
| (3.6, 0.6) | 1.576 | 1.60 | 1.69 | 2.40 to 2.45 at σ = 60 |
| (4.4, 0.6) | 1.534 | 1.65 | 1.52 | **1.81 to 1.85** at σ = 60 |
| (4.4, 2.0) | 1.540 | 1.66 | 1.53 | **1.79 to 1.85** at σ = 60 |

- The spread between forms exceeds the quoted error clearly at the first point only (0.5 against 0.266). At the other three it is 0.11 to 0.14.
- At the two finest points the curve crosses 2 near σ = 110, inside the fit range. There the value below 2 does not depend on the extrapolation.
- The 2014 authors write that they lack theoretical guidance on the right functional form.

**Prior objection, found in the review.** [Reuter & Saueressig](https://arxiv.org/pdf/1110.5224) (2011) compare a renormalization-group curve with the 3D simulation data. They state that the data probe a transition regime and that, for a power law valid only on an interval, the value "may not be given by extrapolating" to zero (read in the text). Their curve tends to 3/2, while the simulation fit tends to about 2; the relative difference on the fitted range is about 1 % for the largest lattice (these three from a summary). They did not test the fit forms on curves with known limits, as far as the summary shows.

**Reading (interpretation).** The 2005 data and the first 2014 point support a fall from about 4 to below 3 and do not separate 2 from 3/2. The finest 2014 points favour a value below 2, if σ = 60 is free of lattice effects and the curve keeps falling. In 3D the quoted 2.04 does not exclude the d/2 row, because a curve with limit 3/2 was reported to follow the same data.

## 5. What is open

1. Does the standard extrapolation recover a known short-scale value? (§6)
2. Is there a random model that is neither planar nor built on a tree, with D > 2 and ζ = 0?
3. Do 3D simulations separate 2 from 3/2 once the extrapolation error is included? The 2011 comparison suggests that they do not (§4).

## 6. Proposed first test

**Superseded where they differ** by the frozen protocol in the follow-up PR, which adds the window of the finest 2014 points.

**Question:** if the method of the published fits is applied to models with exactly known short-scale dimension, how far off is the answer?
- **Models (exact return probabilities, no sampling), large-scale dimension 4:** operator p² + Λ²p⁴ (short-scale 2); operators p² + Λ^(2k−2) p^(2k) with other k (short-scale 4/k, so k = 3 gives 4/3); the lattice Z⁴ with every edge replaced by a path (short-scale 1); plain Z⁴ as the null case.
- **Method:** the three published forms, with the fit range placed so that the local slope runs from about 2.75 to 3.76, as in the 2005 data. The crossover is then partly outside the range, as in the simulations.
- **Outcome to freeze before any fit:** the error of D_S(0) per model and form. If all errors stay below 0.25, the published extrapolation is credible in this respect. If errors reach 0.5, such fits cannot tell 2 from 3/2.
- **Target scale:** the published σ range. Estimated cost: minutes on one core. Two exact implementations should agree.
- **Limits:** a failure would not show that the simulations are wrong, only that this step does not support the second digit. The operators with k > 1 are not Markov processes.

## 7. What a reviewer should challenge

1. Is the "if and only if" in §2 stated inside the theorem's hypotheses?
2. Are the figures marked "from a summary" right? They were not seen in the page text.
3. Has the extrapolation been tested elsewhere? One dedicated search found nothing, which is weak evidence.
4. Is matching the slope range 2.75 to 3.76 a fair copy of the simulations?
5. This is a targeted review, not a systematic one. Papers were read through a fetch agent, most of them in part. One recent paper ([2606.20943](https://arxiv.org/html/2606.20943)) could not be opened.

## 8. Changes made by the later-pass review

- **Confirmed in the page text:** Lee's Theorem 1.1 (its hypothesis forces ζ ≥ 0, and ζ = 0 is included); the "if, and only if, d = 4" sentence of Lauscher and Reuter; the theorems on planar and causal maps; the 2005 formula and range; all 2014 tables. For Laiho et al. only the abstract wording, "consistent with 3/2", was read; 1.48 ± 0.11 was seen in summaries only.
- **Corrected:** the headline of §1 point 3 held for the 2005 range only. The text had used only the first of four coupling points for the spread between forms.
- **Added:** the prior objection of Reuter and Saueressig, and with it a weaker reading of the 3D value.
- Points 3 and 4 of §7 stay open until the test of §6 has been run.

Nothing here is evidence about physical spacetime.
