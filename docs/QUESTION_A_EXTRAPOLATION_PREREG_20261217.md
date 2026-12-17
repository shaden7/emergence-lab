# Question A, first test: does the extrapolation of the spectral dimension recover a known answer?

**Status:** protocol §1–§8 frozen at commit 98258bd before any model curve was fitted; results in §9–§11. Later-pass review on 2026-12-17: **PASS with edits** (§12, same model family). Session `rd-claude-20261217T083953Z-2eccc525055f`, 2026-12-17. Parent: [literature review](QUESTION_A_LITERATURE_20261217.md) §4 and §6.

## 1. Question

Four-dimensional simulations measure D_S(σ) for diffusion times σ ≥ 40 and quote a value at σ = 0 from a fit. If the same fits are applied to exact curves whose value at σ → 0 is known, how large is the error, and can they tell 2 from 3/2?

**Scope.** This tests a fitting step, with no noise. It is not a test of the simulations, and nothing here concerns physical spacetime.

## 2. Models (exact, no seed, large-scale value 4)

| model | short-scale value ("truth") | role |
|---|---|---|
| operator p²(1 + p^(2m))^((k − 1)/m), k = 2, m = 1/2, 1, 2 | 2 | primary |
| same, k = 8/3, m = 1/2, 1, 2 | 3/2 | primary |
| same, k = 3, m = 1/2, 1, 2 | 4/3 | primary |
| two continuous directions times a two-dimensional lattice, continuous time | 2 | primary, a Markov process |
| k = 4, m = 1; one continuous direction times a three-dimensional lattice | 1 | secondary |
| p²(1 + p⁴)/(1 + p²/100), with a hidden middle regime of value 4/3 | 2 | secondary |

m sets how sharp the crossover is. The operators with k > 1 are not Markov processes. The lattice with subdivided edges from the parent note was replaced by the layered models, which have closed forms.

## 3. Windows

| window | σ, step 4 | model placed so that D_S at the first σ is | stands for | tolerance τ |
|---|---|---|---|---|
| W1 | 40 to 400 | 2.754 | 2005 fit | 0.04 |
| W2 | 60 to 488 | 1.828 | finest 2014 point with 160 000 simplices, mean of two published fits | 0.03 |

The scale of each model is its only free parameter. It is fixed by the value at the first σ, at the largest scaled time where that value occurs. In W2, models that never fall to 1.828 are recorded as NOT-REACHED. The value at the last σ is reported and not matched.

## 4. Fits

Forms: a − b/(c + σ), a − b·exp(−cσ), a − (b/(c + σ))^d. Equal weights (primary), because the published weighting is not stated. A fit is **admissible** if its optimum is inside the search range, c > 0 where needed, its largest residual is ≤ τ, and 0 ≤ D_S(0) ≤ 4.

**Origin of τ.** Two published fits to the same data differ by up to 0.081 (first 2014 point) and 0.045 to 0.059 (finest points). So at least one accepted fit misses the data by half of that: 0.04 and 0.03.
**Change before the freeze.** A draft used the full differences, 0.08 and 0.06, and no bound on D_S(0). The control fit of the first form to a *published* exponential curve then gave D_S(0) = −4.8 with residual 0.062, which no author would accept. The tolerance was halved and the bound added. No model had been fitted.

## 5. Frozen rule, per window

Over all admissible pairs (primary model, form) with equal weights, let E be the largest abs(D_S(0) − truth).
- **UNINFORMATIVE:** fewer than 4 admissible pairs, or only one truth value among them.
- **CREDIBLE:** E ≤ 0.25. **NOT-CREDIBLE:** E ≥ 0.5. **INTERMEDIATE:** otherwise.
- **2 against 3/2:** SEPARATED if every admissible value from truth 3/2 lies below every one from truth 2, else OVERLAP. Not evaluated if a truth is missing.

## 6. Reported without a verdict

1. The same rule with weights 1/σ, and with τ = 0.01.
2. Secondary models.
3. Look-alikes: the smallest largest distance between each model and the published curve over the free scale. A model within τ with another limit shows the ambiguity without any fit.

## 7. Checks

- Each curve by two routes (quadrature average; separate adaptive quadrature with a numerical derivative), agreement 1e-8.
- Each fit by two methods. Where an admissible value differs by more than 0.01 between them, the pair is reported and the verdict is given both ways.
- Both fitters recover planted parameters. The first form, fitted to the published alternatives of the finest point, gives 1.64 and 1.52 against the published 1.534 ± 0.058.

## 8. Limits known in advance

- Real data have noise, correlations and finite volume; each makes the step harder, not easier.
- The choice of models decides how bad E can be. A NOT-CREDIBLE verdict says that such errors are possible, not that they are typical.
- Reuter and Saueressig (2011) argued the same point for one curve in three dimensions. The new part is a set of exact curves and the frozen rule.

**Budget:** under 10 CPU-min on one core. Command: `python scripts/ds_extrapolation_test.py --out DIR`.

## 9. Result (numerical observation, no sampling error)

Commit 98258bd, clean tree, [summary.json](experiments/2026-12-17-ds-extrapolation/summary.json), sandbox (2 vCPU), about 2 CPU-min. A second run is byte-identical. The first call was stopped by a two-minute tool limit before it wrote any output; nothing was changed.

| window | verdict | largest error E | admissible pairs | 2 against 3/2 |
|---|---|---|---|---|
| **W1** (2005 fit) | **NOT-CREDIBLE** | 1.30 | 24 of 30 | **OVERLAP** |
| **W2** (finest 2014 point) | **INTERMEDIATE** | 0.43 | 12 of 18 | not evaluated, truth 2 is never reached |

Range of admissible D_S(0):

| truth | W1 | W2 |
|---|---|---|
| 2 | 1.94 to 2.66 | (value 1.828 never reached) |
| 3/2 | 1.40 to 2.64 | 1.62 to 1.78 |
| 4/3 | 1.22 to 2.63 | 1.53 to 1.77 |

- **Sensitivity (§6.1):** weights 1/σ and τ = 0.01 give the same verdicts in both windows (E = 1.27 and 0.95 in W1, 0.43 and 0.43 in W2).
- **A small residual does not protect.** In W1 the power form fits the model k = 8/3, m = 1 to 0.0014 everywhere and returns 2.15 for a truth of 3/2. The secondary model with truth 1 gives 2.03 at residual 0.0015.
- **W2 errors are all positive** for the primary models (+0.12 to +0.43): the fit stops too high. The power form hit its lower bound for d there in every operator model, so W2 rests on two forms.
- **Look-alikes.** W1: none within 0.04 (closest 0.061, truth 2). W2: two within 0.03, with limits **4/3** (k = 3, m = 2, distance 0.022) and **2** (hidden middle regime, 0.020).
- The layered models never gave an admissible fit in W1, because their curves overshoot 4.
- The two fitters agree to 4·10⁻⁸ on every admissible pair.

## 10. Post-hoc check (seen data)

The largest W1 errors come from models whose curve ends far from the published 3.758 at σ = 400. Restricting to models that end close to it:

| distance allowed at σ = 400 | pairs | E | 2 against 3/2 |
|---|---|---|---|
| 0.10 | 3 (truth 2 only) | 0.32 | one truth only |
| 0.15 | 8 | 0.70 | OVERLAP |
| 0.20 | 13 | 1.01 | OVERLAP |

So the W1 verdict does not depend on the badly matching models alone, but its size does. Within 0.15 the published main form, a − b/(c + σ), is off by only 0.06 to 0.12. Within 0.20 it is off by up to 0.96. The published curve lies between the models with m = 1 and m = 2, so this choice matters.

## 11. Conclusion and limits

- **Supported:** for data like those of 2005, a fit with small residuals can return about 2 when the true limit is 2, 3/2, 4/3 or 1. The extrapolated number alone then does not separate 2 from 3/2. The shape of the crossover would have to be known.
- **Supported:** for the finest 2014 point the step is smaller. The largest error is 0.43 among the primary models and 0.65 among the secondary ones (truth 1). If the curve keeps falling below σ = 60, the limit is below 1.83. For every operator whose curve keeps falling, primary or secondary, the fit then came out too high. A limit of 2 is then possible only if the curve rises again, as in the hidden-regime model.
- **Not supported:** any statement about the true value in the simulations, or that such errors are typical.
- **Limits:** one family of smooth operators carries nearly all pairs, and it contains no Markov process. Noise, finite volume and lattice effects at σ ≈ 60 are left out. The same session wrote and ran the protocol.

**For the reviewer:** is the placement by the value at the first σ fair? Is τ strict enough? Does a Markov model with a monotone curve and large-scale value 4 give the same result?

## 12. Later-pass review

Session `rd-claude-20261217T123954Z-db18c0c5b599`, 2026-12-17, same model family as the author.

- **Reproduced:** a rerun at 98258bd gives the same `summary.json` byte for byte. Script and tests did not change after the freeze.
- **Separate code** (own quadrature, placement and fit by parameter scan) agrees on all admissible fits of the first two forms within 0.002, for both weightings. The largest errors come from those two forms. The power form was not recoded; it rests on the two fitters in the script.
- **Redone by hand from the rows:** the table in §10 and the ranges in §9.
- **Corrected:** §11 gave 0.43 as the bound for the whole model set in W2. That holds for the primary models only; the secondary model with truth 1 misses by 0.65.
- **Placement and τ:** both are fair for the question "can such errors occur". They do not make the models alike over the whole window, so the size of E in W1 depends on the model set (§10).
- **Markov models:** still open here. The layered models overshoot 4, so this test contains no Markov model with an admissible fit in W1. A follow-up treats this point.

Nothing here is evidence about physical spacetime.
