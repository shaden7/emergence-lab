# Question A, second test: do ordinary diffusions show the same ambiguity?

**Status:** protocol §1–§6 frozen at commit 10add34 before any comparison with a published curve or any fit; results in §7–§9. Later-pass review 2026-12-17: **PASS with edits** (§10; §2 corrected to continuous time, §6 limits extended). Session `rd-claude-20261217T123954Z-db18c0c5b599`, 2026-12-17. Parent: [extrapolation test](QUESTION_A_EXTRAPOLATION_PREREG_20261217.md), open point in §11 and §12.

## 1. Question

The first test used operators that are not Markov processes. The simulations measure a random walk, which is one. Can return probabilities of ordinary random walks, with large-scale value 4 and different short-scale values, follow the published curves within the same tolerance?

**Scope.** Exact curves, no noise. Not a test of the simulations. Nothing here concerns physical spacetime.

## 2. Why a single periodic space cannot do it

**Claim (continuous time; corrected in review, see §10 for steps).** Take a reversible diffusion or finite-range random walk in continuous time that is invariant under translations in d independent directions, with a finite cell of mass M. Let A be its effective diffusion matrix, K(t) the return density averaged over the cell, and D(t) = −2 dln K/dln t. Then:
1. The lowest Bloch eigenvalue satisfies λ₀(θ) ≤ θ·Aθ for every θ, in cell units.
2. t^(d/2) K(t) ≥ L (1 − ε(t)), where L is its limit at large t and ε(t) is the part of the Gaussian weight exp(−t θ·Aθ) outside the cell |θᵢ| ≤ π.
3. The integral of D(s) − d over ln s from t to ∞ is at least 2 ln(1 − ε(t)).

**Proof.**
1. Let χ be the corrector, so that the energy of θ·(x + χ) per cell is M θ·Aθ. Use the test function u = exp(iθ·(x + χ)). It has the right quasi-periodicity and |u| = 1, so its norm is M. Its energy is exactly Mθ·Aθ for a diffusion, and at most that for a walk, because |1 − exp(iy)| ≤ |y|.
2. K(t) is (1/M) times the mean over θ of Σ exp(−tλₙ(θ)). Keep n = 0 and use step 1.
3. ln(t^(d/2) K(t)/L) equals half the integral of D − d over ln s from t to ∞. ∎

**Steps instead of continuous time (added in review).** The claim as first written also named random walks without saying "continuous time". For a walk that moves in steps it is false: the lazy walk on Z has D = 1 − 1/(4σ) + …, and the simple walk on Z⁴ has D ≈ 4 − 2/σ. Replacement for an even number of steps t: t^(d/2) K(t) ≥ L (1 − ε(t) − d(d + 2)/(4t)). Proof: the eigenvalue is at least 1 − x with x = θ·Aθ; for 0 ≤ x ≤ 1, (1 − x)^t ≥ exp(−tx)(1 − x²)^t ≥ exp(−tx)(1 − t x²); for x > 1 the right side is negative and even powers are not. The Gaussian mean of x² is d(d + 2)/(4t²). If the walk is bipartite, the eigenvalues −μ add an equal second copy to K and to L. So the shortfall allowed by the steps does not grow with the cell: for d = 4 it is on balance at most about 12/σ. The published 2005 form has 119/σ.

**Meaning.** ε(t) is exponentially small once the walk has crossed a few cells. After that, in continuous time, D cannot stay below d by any algebraic amount; if it differs, it must on balance lie above. This is why the layered models of the first test overshoot 4.

**Status of the claim:** short proof, checked numerically on random two-dimensional periodic walks (`tests/test_ds_markov_ambiguity.py`), both time conventions; reviewed by a later session of the same model family only. The sign of the fourth-order term of λ₀ in periodic media is known: it is negative semi-definite ([Dohnal, Lamacz & Schweizer](https://arxiv.org/pdf/1401.7839), who cite an earlier paper). We do not claim novelty.

**Not covered:** random media without a cell, finite or curved spaces, averages over spaces with very different cell sizes. Simulated geometries are all of these.

## 3. Models

Space: 4 − n continuous directions times n lattice directions of spacing a, continuous time. Short-scale value 4 − n, large-scale value 4, n = 1 to 4. Each space is a Markov process. The return density is averaged over spaces with g = 1/a² from a Gamma law with shape γ, so that the share of spaces with a² > t falls as t^(−γ). The average lets D approach 4 from below.

Two free parameters per n: γ in [0.1, 3] and the time scale.

**Prior work:** superpositions of lattices with power-law weights are known to produce a changing spectral dimension with a tunable plateau ([Calcagni, Oriti & Thürigen](https://arxiv.org/pdf/1412.8390)). They also report that one lattice peaks at about 1.22 d. New here is only the comparison with the published fits under a fixed tolerance. No such comparison was seen in the part of that paper that was read.

## 4. Frozen rule

For each window of the parent test (W1: 2005 curve, τ = 0.04; W2: finest 2014 point, mean of two published fits, τ = 0.03), compute the smallest largest distance between model n and the published curve over both parameters.
- A model **matches** if the distance is ≤ τ.
- **AMBIGUOUS:** at least two values of n match. Their short-scale values differ by 1 or more. **SINGLE:** one matches. **NONE:** none does.

## 5. Reported without a verdict

1. The three published fit forms applied to every model at its best parameters. For a matching model the first form returns nearly the published value by construction, so the error there is no separate evidence.
2. The σ below which the model is within 0.1 of its true limit, and D at σ = 1 to 20. If the limit is reached only far below σ = 1 (one lattice step), the ambiguity concerns the mathematical limit more than anything a lattice can show.
3. Whether the curve rises throughout the window; whether γ sits on its bound.

## 6. Checks and limits

- Each curve by two routes, agreement 1e-8. Each fit by two fitters.
- The averaging law was chosen for convenience. A match shows that such ensembles exist, not that simulated geometries are like them.
- Two free parameters against one in the first test: matching is easier here.
- The published curves are themselves fits. They have no error band in this test.

**Budget:** under 40 CPU-min on one core. Command: `python scripts/ds_markov_ambiguity.py --out DIR`.

## 7. Result (numerical observation, no sampling error)

Commit 10add34, clean tree, [summary.json](experiments/2026-12-17-ds-markov/summary.json), sandbox (2 vCPU, one core), 5 CPU-min. The two routes agree to 2·10⁻¹².

**W1 (2005 curve): AMBIGUOUS. W2 (finest 2014 point): NONE.**

| short-scale value | W1 distance (τ = 0.04) | γ | D at σ = 20, 10, 1 | within 0.1 of the limit below σ ≈ | first form D(0) | power form D(0) |
|---|---|---|---|---|---|---|
| 3 | 0.306 | 3 (bound) | no match | | | |
| 2 | **0.016** | 0.57 | 2.48, 2.27, 2.03 | 3.3 | 2.02 | 2.03 |
| 1 | **0.024** | 0.30 | 2.26, 1.82, 1.11 | 0.9 | 1.37 | 1.13 |
| 0 | **0.038** | 0.21 | 2.14, 1.52, 0.26 | 0.4 | 0.90 | 0.26 |

- All three matching curves rise throughout the window. The exponential form is not admissible for any of them.
- **W2:** smallest distances 0.26 (truth 2), 0.14 (truth 1), 0.31 (truth 0), tolerance 0.03. For truth 1 and 0 γ sits on its lower bound.
- **A prediction in §5.1 was wrong.** The first form does *not* return nearly the published 1.82 for a matching model. It returns 2.02, 1.37 and 0.90. A change of the curve by 0.02 to 0.04 inside the window moves the extrapolated value by up to 0.9.

## 8. Post-hoc checks (seen data)

`scripts/ds_markov_posthoc.py`, [posthoc.json](experiments/2026-12-17-ds-markov/posthoc.json), 5 CPU-min.

1. **All matching parameters in W1, on a grid.** The first form gives D(0) from 2.00 to 2.06 for truth 2, from 1.29 to 1.42 for truth 1, and 0.90 for truth 0 (one grid point). The ranges do not overlap.
2. **Against the published value 1.80 ± 0.25:** truth 2 is within one quoted error. Truth 1 is at least 1.5 quoted errors away, truth 0 about 3.6. This reading weakens the AMBIGUOUS verdict: the curve alone within 0.04 does not decide, but curve plus fitted intercept favours 2 over 1 and 0 *in this family*.
3. **W2 with γ down to 0.01:** still no match; the smallest distance is 0.13.

## 9. Conclusion and limits

- **Supported:** averages over ordinary random walks with limits 2, 1 and 0 can all follow the 2005 curve within 0.04 over its whole range. The ambiguity found in the first test is therefore not an effect of non-Markov operators.
- **Supported, against a stronger claim:** in this family the published fit form orders the models correctly, with errors of about +0.02, +0.4 and +0.9. The very large errors of the first test do not all carry over.
- **Derived (§2, corrected in review):** in continuous time one periodic space cannot approach its large-scale dimension from below by an algebraic amount. Steps allow a small one, about 12/σ at most. Among the models used here only an average over many cell sizes does.
- **Not decided:** 2 against 3/2. This family contains integer limits only.
- **Not supported:** that simulated geometries are such averages, or any statement about their true limit. The W2 result says only that this family does not fit the finest 2014 point.
- **Limits:** the models run in continuous time, the simulated walks in steps. On Z⁴ steps alone lower D by about 2/σ, 0.05 at σ = 40, which is as large as τ. One averaging law; τ is an estimate of fit misfit, not a measured error band; noise and correlations are left out.

**For the reviewer:** is the proof in §2 complete, above all the claim on the test function for walks with masses? Is τ = 0.04 fair now that the intercept is known to be so sensitive? Would a Markov family with limit 3/2, for example a fractal factor, overlap with 2?

Nothing here is evidence about physical spacetime.

## 10. Later-pass review (2026-12-17, session `rd-claude-20261217T163943Z-fc60a282a71d`)

**PASS with edits.** Same model family as the author, so not an independent review.
- **Reproduced:** rerun at 10add34 and the post-hoc script give identical numbers.
- **Separate code** (Gauss-Legendre panels, numerical derivative, differential evolution, direct fit of the first form; no shared functions): all eight distances agree to four digits, and the W1 values of D(0) are 2.02, 1.37 and 0.90.
- **Proof, §2:** the test function is valid for walks with masses, because |u| = 1 makes its norm the total mass. The statement was too wide: it fails for walks in steps. Corrected above, with a test.
- **τ:** 0.04 was fixed in the parent test and is kept. The distance alone is a weak filter, as §8 shows; a follow-up should also require the fitted intercept to lie within the published error.
- **2 against 3/2:** remains open here. It needs a family whose limit varies continuously.
