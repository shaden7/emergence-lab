# Question A, fourth test: does the case against 2 depend on where the fits start?

**Status:** protocol §1–§4 frozen before any model was fitted with a later start; §2 (arithmetic on published fits) was known. Results in §5 to §7; later-pass review in §8 (PASS with edits, same model family). Session `rd-claude-20261217T203939Z-40628ace4ac6`, 2026-12-17. Parents: [third test](QUESTION_A_CONTINUOUS_LIMIT_PREREG_20261217.md), [literature review](QUESTION_A_LITERATURE_20261217.md).

## 1. Question

The finest 2014 curves lie below 2 at the start of their fit range. That is the strongest published argument against a short-scale value of 2. How much of it is left if the first, most lattice-affected part is dropped?

**Scope.** Published fit curves, no raw data, no error bands. Nothing here concerns physical spacetime.

## 2. What the papers say (quoted or computed from their tables)

- [Coumbe & Jurkiewicz 2014](https://arxiv.org/pdf/1411.7712): odd-even oscillations "become negligible for σ ∼ 50 for the coarsest lattice... and for σ ∼ 60 for the finer lattices". On finer lattices they have "a larger amplitude and σ extension" (caption of their Fig. 6).
- [Ambjørn, Coumbe, Gizbert-Studnicki & Jurkiewicz 2016](https://arxiv.org/pdf/1603.02076) are more careful: points up to typically σ ≈ 80 are left out of the fits, and "To reduce discretisation effects we only compare values for which σ ≥ 100."
- **Rescaling.** Both papers rescale σ so that curves from different lattices overlap. The 2014 factors are 1, 0.57, 0.11 and 0.10 (in 2016 the factor for the lattice spacing enters squared: 0.336² = 0.113 at (4.4, 0.6)). Fit ranges in units of the coarsest lattice, our arithmetic:

| point (κ₀, Δ) | range of σ × factor | D at its start (exponential, power form) |
|---|---|---|
| (2.2, 0.6) | 50 to 494 | 2.84, 2.91 |
| (3.6, 0.6) | 34 to 280 | 2.40, 2.45 |
| (4.4, 0.6) | 6.6 to 54 | 1.85, 1.80 |
| (4.4, 2.0) | 6.0 to 49 | 1.84, 1.79 |

- So the fine lattices supply just the small σ that the 2005 window lacks, **if** the rescaling holds. From the tabulated fits it holds roughly: at 50 the first two points differ by 0.18 to 0.23, the first and third by 0.06 to 0.13. The papers judge the overlap by eye or by least variance and give no error for it.
- Under exact rescaling all points must share one D(0). The quoted 1.97 ± 0.27 and 1.53 ± 0.06 are 1.6 combined errors apart, so they do not contradict this.

**The fine curves at a later start** (our arithmetic):

| start σ | (4.4, 0.6) exp, power | (4.4, 2.0) exp, power |
|---|---|---|
| 60 | 1.85, 1.80 | 1.84, 1.79 |
| 80 | 1.91, 1.89 | 1.90, 1.86 |
| 100 | 1.97, 1.96 | 1.96, 1.93 |

**Elementary bound:** a curve that rises with σ and has the limit 2 stays at or above 2. Its distance to a published curve is at least 2 minus the value at the start: 0.15 to 0.21 at 60, only 0.03 to 0.07 at 100.

## 3. Frozen test

Models: the averaged walks of the third test in steps (c = 0.5), limit 2 with n = 3 and 4, limit 3/2 with n = 4, free parameters γ in [0.1, 3], time scale, m in [0.5, 32]. Targets: the four published curves above. Windows: start 60, 80 or 100, end 488. Score: largest distance.

Rule with τ = 0.03 (as before for this window) and a loose τ′ = 0.06 (the quoted error of D(0) at these points):
- **EXCLUDES-2** at a given start: limit 2 is farther than τ′ from all four curves.
- **ALLOWS-2:** limit 2 is within τ of at least one curve.
- **OPEN:** otherwise.

The same labels are reported for 3/2. **Expected:** EXCLUDES-2 at 60 (this follows from the bound), OPEN at 100, 3/2 allowed throughout.

## 4. Limits

A failed search is no proof. τ and τ′ are not measured error bands. The curves are fits made from σ = 60, not refitted at the later start; a refit needs the raw data. All fits share the assumption that D rises with σ.

Command: `python scripts/ds_cut_sensitivity.py OUT.json`, a few CPU-min, no seeds.

## 5. Result of the frozen test (numerical observation, no sampling error)

Commit fbb3d32, [summary.json](experiments/2026-12-17-ds-cut-sensitivity/summary.json), sandbox (2 vCPU, one core), about 15 CPU-min.

| start σ | limit 2, n = 4: distance to the four curves | verdict | limit 3/2, n = 4 | verdict |
|---|---|---|---|---|
| 60 | 0.20 to 0.25 | EXCLUDED | 0.003 to 0.029 | ALLOWED |
| 80 | 0.18 to 0.21 | EXCLUDED | 0.004 to 0.020 | ALLOWED |
| 100 | 0.16 to 0.18 | EXCLUDED | 0.003 to 0.014 | ALLOWED |

- n = 3 is worse for limit 2 (0.25 and more).
- **The expectation OPEN at 100 was wrong.**
- **Warning sign:** every best fit for limit 2 has γ at or near 3 and m at or near 32, the edges of their ranges. In the second and third test such a result was a property of the family and not of the data. §6 checks this.

## 6. Post-hoc check with all mixtures (seen data)

`scripts/ds_mixture_lp.py`, [mixtures.json](experiments/2026-12-17-ds-cut-sensitivity/mixtures.json), under 2 CPU-min. The averaging law is dropped: every positive mixture of step walks on R^(4−n) × (aZ)^n, n = 0 to 4, is allowed, on a grid of spacings. Then "D within δ of the curve" is linear in the weights and the smallest δ follows from linear programs. There is no local search that could get stuck.

Two conditions at small σ: **end** (D(2) and D(3) within 0.1 of the wanted value) and **no dip** (in addition D never more than 0.05 below that value, up to σ = 488).

| curve, start σ | 2, end only | 2, no dip | 3/2, no dip |
|---|---|---|---|
| 2005, 40 | < 0.001 | < 0.001 | < 0.001 |
| finest 2014, 60 | < 0.001 | 0.10 to 0.17 | < 0.001 |
| finest 2014, 80 | < 0.001 | 0.04 to 0.09 | < 0.001 |
| finest 2014, 100 | < 0.001 | 0.002 to 0.018 | < 0.001 |

- **The EXCLUDED verdicts of §5 are a property of the averaging law.** Ordinary random walks with D ≈ 2 at two or three steps reproduce every published curve within 0.001, at every start. (The linear programs use the full tolerance: the listed examples have D(3) = 1.90 for "2" and D(2) = 1.60 for "3/2". With tolerance 0.03 the result is the same; see §8.)
- The price on the finest curves is a curve that does not rise steadily: D falls from 2 to about 1.7 or 1.8 near σ = 20 to 30 and rises again.
- If such dips are forbidden, 2 misses the curves from 60 by 0.10 or more. From 100 it fits within 0.02, but then D has a bump of 2.2 to 2.7 near σ = 20. For a curve that only rises, the bound of §2 applies: 0.03 to 0.07 from 100.
- **2005:** walks that show 2 and walks that show 3/2 at two or three steps both follow the published form within 0.001. A fit of that form then returns the same intercept, about 1.8, for both.

Each mixture is listed in the file and can be checked directly. Separate code (own step returns, no linear programs) agrees on the distances to 0.001 and on D between 2 and 40 to rounding (0.005). This check found two small errors in the step code, both fixed; the frozen distances of §5 were computed before the fix, which changes D there by less than 0.001.

## 7. Conclusion and limits

- **Frozen:** limit 2 EXCLUDED and 3/2 ALLOWED at all three starts, for one averaging law. §6 shows that this must not be read as a statement about the data.
- **Supported by explicit examples, found post hoc:** the published curves alone do not fix the short-scale value, not even on the finest lattices. Every conclusion on 2 against 3/2 also uses an assumption about the shape of the curve below the window.
- **Under the assumption that D only rises with σ,** the finest curves speak against 2, and how strongly depends on the start: at least 0.15 at σ = 60, at least 0.03 at σ = 100. The quoted error of D(0) there is 0.06. The 2016 paper treats only σ ≥ 100 as safe for comparisons.
- **What would help:** measured D between about 10 and 60 on the fine lattices with a correction for the odd-even effect. That is where the curves with 2 and with 3/2 differ. More fits to the published windows will not decide it.
- **Not supported:** any statement about the true short-scale value in the simulations, or that they are mixtures of this kind.
- **Limits:** fit curves without error bands; mixtures chosen only to match, so they may look artificial; the value at two or three steps stands in for a limit, which a walk in steps does not have; the papers were read through a fetch agent, the 2016 one without its last part.

**For the reviewer:** is "D within 0.1 at σ = 2 and 3" a fair stand-in for the short-scale value? Does any mixture rely on one single spacing? Is the elementary bound at 100 robust if the curves are refitted from 100?

Nothing here is evidence about physical spacetime.

## 8. Later-pass review (2026-12-18, session `rd-claude-20261218T003949Z-b872b13c4495`): PASS with edits

Same model family as the producer; not an independent scientific review.

- **Reproduction.** `ds_mixture_lp.py` at b5feecf rerun: mixtures.json byte-identical (37 s). The frozen script was rerun in full at the PR head (about 30 CPU-min on one core): all six verdicts identical, distances within 0.001 of summary.json, as expected from the step-code fix.
- **Separate code** (`scripts/ds_cut_sensitivity_review_exact.py`): return probabilities in steps from closed-walk counts, taken from the series of I0(x)^n in log space, exact for every step count used (no correction above KMAX), no code shared with the PR. All 52 listed mixtures agree with the listed D at σ = 2 to 400 within 3·10⁻⁶ ([exact_listed.json](experiments/2026-12-17-ds-cut-sensitivity/review/exact_listed.json)).
- **The quotes from the 2016 paper** were checked in the page text: "To reduce discretisation effects we only compare values for which σ ≥ 100" (§4), points omitted "typically ... around σ ≈ 80" (§2), and σ rescaled by a_rel², with a_rel = 0.336 ± 0.006 at (4.4, 0.6) (Table 2).
- **Elementary bound** recomputed: 0.15 to 0.21 at 60, 0.09 to 0.14 at 80, 0.03 to 0.07 at 100.

**Answers to the questions of §7 (numerical observations, post hoc, seen data):**
1. *Is "D within 0.1 at σ = 2 and 3" fair?* It is loose, and the linear programs use it fully: the listed "2" examples sit at D(3) = 1.90 and the "3/2" ones at D(2) = 1.60, so the tested separation was 0.3, not 0.5. With 0.03 instead of 0.1 (D(2), D(3) at 1.97 to 2.03 against 1.47 to 1.53) every curve, every start and the 2005 curve are still met within 0.001.
2. *Does a mixture rely on one spacing, or on walks that hardly move?* No. On a grid of rates twice as coarse, and with no rate below e⁻⁸, all "end" cases stay within 0.001 and the "no dip" values are unchanged.
3. *What do the examples do outside the window?* Some listed mixtures fall to D ≈ 0.2 between σ ≈ 10⁴ and 10⁶, because a component barely moves; outside 488 nothing constrains them. Requiring in addition D within 0.15 of the published form, extrapolated, at 15 points from 600 to 10⁵ (continuous time there) leaves the result unchanged, also at tolerance 0.03 (`scripts/ds_cut_sensitivity_review_tail.py`, [tolerance 0.03](experiments/2026-12-17-ds-cut-sensitivity/review/tail_tol0.03.json), [0.1](experiments/2026-12-17-ds-cut-sensitivity/review/tail_tol0.1.json)). Between the points the curve can stray up to about 0.2; beyond 10⁵ it is still unconstrained.
4. *Is the bound at 100 robust under a refit from 100?* Not decidable here. It is 0.03 to 0.07, the same size as the quoted error of D(0) (0.06), and a refit from 100 can move the curve near 100 by an unknown amount. It is no evidence against 2 on its own.

**Edits:** the separation in §6 is now stated with the tolerance actually used; points 1 to 4 added. Nothing in §5 to §7 changes otherwise.

**Remaining limits:** all reviews by one model family; mixtures are constructions, not models of the simulations; the step walks stand in for a walk on a triangulation, where one unit of σ is one step, whereas components here take up to 15 lazy steps per unit.
