# Question A, third test: can ordinary random walks separate the short-scale values 2 and 3/2?

**Status:** protocol §1–§5 frozen at commit 6b61ac5 before any comparison with a published curve; only the curve controls had been run. Results in §6–§8. Later-pass review 2026-12-17: **PASS with edits** (§9; §7 and §8 corrected for walks in steps). Session `rd-claude-20261217T163943Z-fc60a282a71d`, 2026-12-17. Parents: [first test](QUESTION_A_EXTRAPOLATION_PREREG_20261217.md), [second test](QUESTION_A_MARKOV_PREREG_20261217.md), whose family had integer limits only.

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

## 6. Result of the frozen test (numerical observation, no sampling error)

Commit 6b61ac5, clean tree, [summary.json](experiments/2026-12-17-ds-continuous-limit/summary.json), sandbox (2 vCPU, one core), about 35 CPU-min.

**W1: NEITHER.** No tested value is allowed. W2 and the halved tolerances: no value either.

The score is the largest of the conditions, each divided by its limit; allowed means ≤ 1.

| window | best value, n = 4 | score | score at 3/2 | score at 2 |
|---|---|---|---|---|
| W1 (2005) | 1.2 | 1.20 | 1.47 | 2.22 |
| W2 (finest 2014) | 1.1 | 1.03 | 3.46 | 10.3 |

- n = 3 is worse everywhere (best 1.76 and 3.78). The second optimiser agrees at 2 and 3/2.
- **The expectation in §4 was wrong.** It was NOT-SEPARATED.
- The verdict says little about 2 against 3/2. The second test's family with limit 2 (n = 2) meets all three conditions: distance 0.016, intercept 2.02, D(1) = 2.03. So the new family is simply too stiff.

## 7. Post-hoc check: is the averaging law too smooth? (seen data)

`scripts/ds_continuous_limit_posthoc.py`, [posthoc.json](experiments/2026-12-17-ds-continuous-limit/posthoc.json). The law gets a sharper bend, (1 + g^m)^(−(γ+β)/m); m = 1 is the frozen one. I chose m after seeing the frozen scores: three values for W1, four for W2. 40 searches in total; five have a score below 1:

| window | m, n | true limit | distance | first form D(0) | D at σ = 1 |
|---|---|---|---|---|---|
| W1 | 2, 4 | 1.5 | 0.019 | **1.68** | 1.62 |
| W1 | 2, 4 | 1.8 | 0.018 | 1.91 | 1.87 |
| W1 | 4, 4 | 2.0 | 0.024 | **1.65** | 2.03 |
| W1 | 16, 3 | 2.0 | 0.024 | 1.95 | 2.10 |
| W2 | 2, 4 | 1.5 | 0.012 | 1.61 | 1.52 |

All five were recomputed with separate code (own quadrature, numerical derivative, direct fit).

- The examples do not depend on the search: each one exists and meets the conditions.
- **The intercept does not order the limits.** In continuous time a walk with limit 2 gives 1.65, one with limit 3/2 gives 1.68. Both follow the 2005 curve within 0.024 over the whole range. (The example with 1.65 does not survive in steps; the statement does, see §9.) The second test had found the right order, but inside one narrow family.
- The finest 2014 curve is matched by a limit of 3/2 (γ = 3, on the edge of its allowed range). The NONE of the second test was therefore a property of its family. A limit of 2 cannot match there if D rises with σ, since that curve is already at 1.83 at σ = 60.

## 8. Conclusion and limits

- **Frozen:** NEITHER, for one averaging law.
- **Supported by explicit examples, found post hoc:** ordinary random walks with limits 2 and 3/2 both agree with the published 2005 curve and its intercept, with the limit nearly reached at one step. The 2005 window alone does not separate the two. This holds for walks in steps as well (§9).
- **Consequence for the question:** what can separate them is data below σ = 40, where the two main examples differ most at small σ: 1.62 against 2.03 at σ = 1, 1.87 against 2.13 at σ = 5, 2.08 against 2.24 at σ = 10. Lattice effects are large exactly there.
- **Asymmetry:** the finest 2014 curve lies below 2 inside its window. If it is free of lattice effects, a limit of 2 needs a curve that does not rise monotonically.
- **Not supported:** that simulated geometries are such averages, or any statement about their true limit. The 2005 and 2014 data belong to different lattice spacings; they are not one curve.
- **Limits:** the limit is put in by hand; continuous time instead of steps; τ is not a measured error band; noise is left out.

**For the reviewer:** is condition 3 a fair way to exclude hidden limits? Do the five examples hold when the walk moves in steps? Is the shift near 0.05 at σ = 40 enough to break them?

Nothing here is evidence about physical spacetime.

## 9. Later-pass review (2026-12-17, session `rd-claude-20261217T203939Z-40628ace4ac6`)

**PASS with edits.** Same model family as the author, so not an independent review.
- **Reproduced:** A full rerun at 6b61ac5 gives identical numbers in every field. The post-hoc script gives an identical file. Separate code (own quadrature, derivative and fit, no shared functions) agrees with all five examples in distance, D(0) and D(1).
- **Condition 3** is a filter chosen by us, not an observable. It is fair for what is claimed, which is that examples exist. A walk in steps has no limit σ → 0 at all; there "limit" means the value D approaches down to about one step.

**Do the examples survive in steps?** In one sense always: a continuous-time walk read at whole numbers is itself a walk in steps, with occasional long jumps. The real question is about nearest-neighbour steps. `scripts/ds_continuous_limit_steps.py`, [steps.json](experiments/2026-12-17-ds-continuous-limit/steps.json) (written in review, seen data, about 8 CPU-min): one unit of σ is the smallest number of lazy nearest-neighbour steps that keeps the chance to move at or below c = 0.5. Condition 3 uses D(2). Exact return probabilities; a second code agrees on the curves to 2·10⁻⁴ and on D(0) to 10⁻³.

| window | m, n | limit | score, same parameters | score, γ and time refitted | D(0) after refit |
|---|---|---|---|---|---|
| W1 | 2, 4 | 1.5 | **1.62** | 0.83 | 1.59 |
| W1 | 2, 4 | 1.8 | 0.80 | 0.38 | 1.81 |
| W1 | 4, 4 | 2.0 | **1.67** | **1.19** | 1.50 |
| W1 | 16, 3 | 2.0 | 0.93 | 0.48 | 1.87 |
| W1 | 2, 4 (near miss in §7) | 2.0 | 0.79 | 0.64 | 1.96 |
| W2 | 2, 4 | 1.5 | 0.55 | 0.28 | 1.58 |

- Steps lower D by 0.02 to 0.05 at σ = 40. That **breaks both main examples** as given. The one with limit 3/2 recovers after a refit; the one with limit 2 and D(0) = 1.65 does not at fixed m. With c = 0.8 the verdicts in this table are the same.
- Limits 2 and 3/2 still both have examples that meet all conditions in steps.

**Range of the fitted intercept, m free** (largest distance ≤ 0.04 and condition 3 only; the published intercept is not imposed; n = 4; the search can only understate a range):

| limit | continuous time | steps, c = 0.5 |
|---|---|---|
| 2 | 0.91 to 2.28 | 0.68 to 2.30 |
| 3/2 | 0.48 to 2.02 | 0.49 to 2.00 |

- The ranges overlap over more than one unit and both contain 1.80. So the main point stands, and more strongly than the two examples in §7 showed.
- The lower ends for limit 2 have m on its bound of 32. The ends were searched on every sixth point; on the full window the distance is up to 1.6 % above τ.
- For n = 3, limit 2 gives 1.81 to 2.27 in steps. For n = 3 and limit 3/2 no parameters were found.

**What this does not show:** D(0) here varies because τ = 0.04 is allowed as a smooth misfit. The published error 0.25 rests on the fit form being right; these examples are curves for which it is not. Neither says which curve the simulations follow.

**Correction (same session, after the merge of PR #164):** D(2) in steps.json uses the scaled correction for k > 4, which is inaccurate at σ = 1 to 3. The exact values are lower by up to 0.065. No verdict in the table changes; the values in the fit windows are not affected. A rounding tolerance in the choice of k was also widened; it changes D by less than 0.001.
