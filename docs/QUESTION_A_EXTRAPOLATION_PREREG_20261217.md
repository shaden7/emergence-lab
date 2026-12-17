# Question A, first test: does the extrapolation of the spectral dimension recover a known answer?

**Status:** frozen before any model curve was fitted. Session `rd-claude-20261217T083953Z-2eccc525055f`, 2026-12-17. Parent: [literature review](QUESTION_A_LITERATURE_20261217.md) §4 and §6.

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
