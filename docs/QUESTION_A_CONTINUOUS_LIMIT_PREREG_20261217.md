# Question A, third test: can ordinary random walks separate the short-scale values 2 and 3/2?

**Status:** protocol §1–§5 frozen before any comparison with a published curve; only the curve controls were run. Session `rd-claude-20261217T163943Z-fc60a282a71d`, 2026-12-17. Parents: [first test](QUESTION_A_EXTRAPOLATION_PREREG_20261217.md), [second test](QUESTION_A_MARKOV_PREREG_20261217.md), whose family had integer limits only.

## 1. Question

The 2005 simulations reported 1.80 ± 0.25 for the short-scale spectral dimension, the 2014 ones about 3/2. Take ordinary random walks whose short-scale value can be any number. Which values are compatible with the 2005 result if the curve **and** the fitted intercept must agree?

**Scope.** Exact curves, no noise. Not a test of the simulations. Nothing here concerns physical spacetime.

## 2. Models

Space: 4 − n continuous directions times n lattice directions of spacing a, n = 3 or 4, continuous time. The return density is averaged over g = 1/a² with density ∝ g^(γ−1) (1 + g)^(−γ−β). Large-scale value 4. The share of very fine lattices falls as g^(−β), which makes the short-scale value 4 − 2β, for β < n/2. So the limit is set by hand through β.

**Prior work:** [Calcagni, Oriti & Thürigen](https://arxiv.org/pdf/1412.8390) obtain any plateau value 0 < α < d in this way from superposed lattices. The mechanism is theirs; only the comparison below is added.

Free parameters for each limit: γ in [0.1, 3] and the time scale.

## 3. Frozen rule (W1, the 2005 window, σ = 40 to 400)

A short-scale value is **allowed** if, for n = 3 or n = 4, one parameter choice meets all three conditions:
1. Largest distance to the published curve ≤ 0.04 (τ of the parent tests).
2. The published fit form, applied to the model in the window, gives D(0) within 0.25 of 1.80.
3. D at σ = 1 is within 0.25 of the true limit. Without this, a limit reached far below one lattice step could be anything and the question would be empty.

Values tested: 0.5 to 3.0 in steps of 0.1. Verdict from the values 2.0 and 1.5: **NOT-SEPARATED** (both allowed), **ONLY-2**, **ONLY-3/2**, **NEITHER**.

## 4. Reported without a verdict

- The range of allowed values.
- The same with τ halved.
- The finest 2014 window (W2, τ = 0.03) with conditions 1 and 3 only. The target curve there is a mean of two other fit forms, so the quoted intercept does not apply to it. The second test suggests that nothing will match.

**Known beforehand:** in the second test the limits 2, 1 and 0 gave intercepts of 2.02, 1.37 and 0.90, so 3/2 is likely to be allowed. **Expected:** NOT-SEPARATED.

## 5. Checks and limits

- Curves by two routes, agreement 1e-8. The values 2 and 1.5 also with a second optimiser.
- A failed search is not a proof that no parameters exist. "Allowed" is certain, "not allowed" is numerical.
- Continuous time; the simulated walks move in steps, which shifts D by about 2/σ on Z⁴.
- τ is an estimate of fit misfit. The published error 0.25 is used as a hard bound.
- One averaging law. The allowed range can only grow with more models.

**Budget:** under 2 CPU-h on one core. Command: `python scripts/ds_continuous_limit.py --out DIR`.
