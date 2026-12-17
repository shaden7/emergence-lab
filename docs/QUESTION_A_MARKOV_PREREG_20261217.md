# Question A, second test: do ordinary diffusions show the same ambiguity?

**Status:** protocol §1–§6 frozen before any comparison with a published curve or any fit. Session `rd-claude-20261217T123954Z-db18c0c5b599`, 2026-12-17. Parent: [extrapolation test](QUESTION_A_EXTRAPOLATION_PREREG_20261217.md), open point in §11 and §12.

## 1. Question

The first test used operators that are not Markov processes. The simulations measure a random walk, which is one. Can return probabilities of ordinary random walks, with large-scale value 4 and different short-scale values, follow the published curves within the same tolerance?

**Scope.** Exact curves, no noise. Not a test of the simulations. Nothing here concerns physical spacetime.

## 2. Why a single periodic space cannot do it

**Claim.** Take a reversible diffusion or finite-range random walk that is invariant under translations in d independent directions, with a finite cell of mass M. Let A be its effective diffusion matrix, K(t) the return density averaged over the cell, and D(t) = −2 dln K/dln t. Then:
1. The lowest Bloch eigenvalue satisfies λ₀(θ) ≤ θ·Aθ for every θ, in cell units.
2. t^(d/2) K(t) ≥ L (1 − ε(t)), where L is its limit at large t and ε(t) is the part of the Gaussian weight exp(−t θ·Aθ) outside the cell |θᵢ| ≤ π.
3. The integral of D(s) − d over ln s from t to ∞ is at least 2 ln(1 − ε(t)).

**Proof.**
1. Let χ be the corrector, so that the energy of θ·(x + χ) per cell is M θ·Aθ. Use the test function u = exp(iθ·(x + χ)). It has the right quasi-periodicity and |u| = 1, so its norm is M. Its energy is exactly Mθ·Aθ for a diffusion, and at most that for a walk, because |1 − exp(iy)| ≤ |y|.
2. K(t) is (1/M) times the mean over θ of Σ exp(−tλₙ(θ)). Keep n = 0 and use step 1.
3. ln(t^(d/2) K(t)/L) equals half the integral of D − d over ln s from t to ∞. ∎

**Meaning.** ε(t) is exponentially small once the walk has crossed a few cells. After that D cannot stay below d by any algebraic amount; if it differs, it must on balance lie above. This is why the layered models of the first test overshoot 4.

**Status of the claim:** short proof written in this session, checked numerically on random two-dimensional periodic walks (`tests/test_ds_markov_ambiguity.py`), not reviewed. The sign of the fourth-order term of λ₀ in periodic media is known: it is negative semi-definite ([Dohnal, Lamacz & Schweizer](https://arxiv.org/pdf/1401.7839), who cite an earlier paper). We do not claim novelty.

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
