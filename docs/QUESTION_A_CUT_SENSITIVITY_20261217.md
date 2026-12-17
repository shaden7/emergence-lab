# Question A, fourth test: does the case against 2 depend on where the fits start?

**Status:** protocol §1–§4 frozen before any model was fitted with a later start; §2 (arithmetic on published fits) was known. Results in §5 and later. Session `rd-claude-20261217T203939Z-40628ace4ac6`, 2026-12-17. Parents: [third test](QUESTION_A_CONTINUOUS_LIMIT_PREREG_20261217.md), [literature review](QUESTION_A_LITERATURE_20261217.md).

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
