# Issue #37 successor, first test: does one length set both crossovers of a tree with sparse extra edges?

**Status:** DRAFT preregistration, **not frozen**. First later-pass review 2026-12-16: **REVISE**; the reviewer made the revision (§8). It changes a rule, the arms and a tolerance, so it needs a second review in another session. `PREREGISTERED = False`, so the script refuses science seeds. No science seed has been drawn. Written by scheduled Director session `rd-claude-20261216T003942Z-01aa2cf6249a`, revised by `rd-claude-20261216T043940Z-4c11d036c57b`.

**Code:** `scripts/tree_crossover.py`. **Parent:** [decision memo](ISSUE37_DECISION_MEMO_20261215.md) §3 and §5.

## 1. Question

The successor question needs models with a second length that can be moved away from the lattice spacing. The memo's first candidate is a uniform spanning tree of the 2D torus plus each missing edge with probability ε. Its value rests on two untested statements:

1. The crossover length in graph distance grows as 1/ε.
2. The crossover time grows as ε^(−13/5), and not as the square of the length.

If they fail, windows "at fixed multiples of Λ" mean nothing for this model. This test comes before any claim about reduction.

## 2. Model and status of its ingredients

- **Assumed:** 2D square lattice, uniform spanning tree (D2 Wilson generator), independent extra edges with probability ε = 1/Λ. Λ is defined as 1/ε. Locality and the large-scale dimension 2 are built in.
- **Theorem** ([Barlow & Masson](https://arxiv.org/pdf/0912.4765), Theorem 1.4): for ε = 0 on Z², d_H = 8/5, d_w = 13/5, d_s = 16/13.
- **Heuristic, no proof:** Λ ~ 1/ε (memo §5; a second argument that uses only graph distance is in §8).
- **Expected but not proved here:** both dimensions are 2 above the crossover for ε > 0.

## 3. Observables

- d_H(r) = log₂[B(2r)/B(r)], closed graph balls, 1024 random roots per instance.
- d_s(s) = −2 log₂[Q(2s)/Q(s)], Q(s) = tr P^(2s)/N, 4 random ±1 vectors per instance.
- **Crossover scale** r_x or s_x: the last upward crossing of the midpoint by the slope of the instance-mean curve, at or before the maximum of that curve. The midpoint is 1.8 for d_H and 21/13 ≈ 1.615 for d_s. Log-linear interpolation on a quarter-octave grid. The restriction to the part before the maximum is needed because d_s falls to 0 once the walk has mixed on the torus.
- **Exponents:** p_r and p_s are the slopes of log r_x and log s_x against log Λ over Λ = 128, 256, 512.

The amplitudes are unknown, so the test uses crossover positions, not fixed windows.

## 4. Arms

| arm | Λ | L | L/Λ^(4/5) | largest 2r | largest 2s | instances | role |
|---|---|---|---|---|---|---|---|
| 0 | 32 | 1024 | 64 | 496 | 2¹⁸ | 32 | descriptive |
| 1 | 64 | 1024 | 37 | 496 | 2²⁰ | 32 | descriptive |
| 2 | 128 | 2048 | 42 | 1008 | 2²² | 32 | primary |
| 3 | 256 | 2048 | 24 | 1008 | 2²³ | 32 | primary |
| 4 | 512 | 2048 | 14 | 1008 | 2²⁴ | 32 | primary |
| 5 | 128 | 672 | 14 | 320 | 2²⁰ | 128 | finite size: arm 2 at the size ratio of arm 4 |

288 instances, three per chunk. Seeds `[20261216, 37, 16, arm, rep]`. Balls with 2r < L/2 cannot wrap. Λ^(4/5) is the heuristic Euclidean crossover scale.

## 5. Frozen rules (proposed)

95 % intervals: delete-one jackknife over instances within each arm, t with 31 degrees of freedom.

| quantity | prediction | tolerance | named alternative |
|---|---|---|---|
| p_r | 1 | ± 0.25 | 5/8 (one extra edge per region of Euclidean size ξ², tree distance ξ^(5/4)) |
| p_s | 13/5 | ± 0.25 | 2 (diffusive time) |

- **PASS:** the interval lies inside prediction ± tolerance. **FAIL:** it lies outside. Otherwise INCONCLUSIVE. A missing crossover in any arm counts as INCONCLUSIVE.
- **Finite size:** |shift between arms 5 and 2| plus its 95 % half-width must be ≤ 0.15 (log₂ r_x) and ≤ 0.20 (log₂ s_x).
- **Overall:** ONE-LENGTH-CROSSOVER if both PASS. NOT-AS-PREDICTED if neither is INCONCLUSIVE and at least one FAILs. INCONCLUSIVE otherwise, or if the finite-size check fails. Missing instances: INCOMPLETE.
- **Reported without a verdict:** z = p_s/p_r, the steps per octave of Λ, arms 0 and 1, all slope curves, and whether each alternative is excluded.

**What a PASS would not show.** It would support the two scaling statements over two octaves of Λ. It would not be a new dimensional reduction, since the tree values and the large-scale value are known inputs. It says nothing about physical spacetime.

## 6. Bias of the estimator on exact controls

Steps of log₂ r_x and log₂ s_x per octave of the second length, from [`calibration.json`](experiments/2026-12-16-tree-crossover/calibration.json) (no sampling):

| control, true values | 8 → 16 | 16 → 32 | 32 → 64 |
|---|---|---|---|
| GAS, r: 1 | 0.806 | 0.912 | 0.933 |
| GAS, s: 2.322 | 2.210 | 2.295 | 2.321 |
| SUB, r: 1 | 1.085 | 0.963 | 0.982 |
| SUB, s: 2 | 1.906 | 1.975 | 1.994 |

On 32 → 64 the bias is at most 0.07 for p_r and 0.01 for p_s. The controls are deterministic. The random model has larger corrections (§6a). z would inherit the bias of p_r (about +0.18 on GAS over 16 → 64), which is why p_s is tested directly.

## 6a. Variance and bias pilot (review, seen data)

[`variance_pilot.json`](experiments/2026-12-16-tree-crossover/variance_pilot.json), from `scripts/tree_crossover_variance_pilot.py`, namespace `[20261216, 37, 16, 998]`. It has one finite length, Λ = 32, plus the plain tree (ε = 0). No crossover exponent can be estimated from it.

**Numerical observations:**
- At Λ = 32 the crossovers are early: r_x ≈ 13.8 ≈ 0.43 Λ and s_x ≈ 550 ≈ 0.07 Λ^(13/5).
- With the first draft's rule ("the largest scale below the midpoint"), s_x was undefined at L = 512, because d_s falls below the midpoint again near s ≈ 3.4·10⁵.
- The slopes of the plain tree approach their limits from below: d_H is 1.46 at r = 8 and 1.56 at r = 32 (limit 1.6).
- Standard errors at L/Λ^(4/5) = 14 with 32 instances, 1024 roots and 4 vectors: 0.014 for log₂ r_x and ≈ 0.075 for log₂ s_x.
- Size shift between L/Λ^(4/5) = 14 and 32: −0.003 ± 0.019 (log₂ r_x) and −0.042 ± 0.064 (log₂ s_x), ± one standard error.

**Projection (planning only; it assumes the exponent).** Take the measured tree curve and one scaling function from Λ = 32, combined as a sum or as a product:

| true exponent | projected over 32 → 128 (first draft) | projected over 128 → 512 (now) |
|---|---|---|
| p_r = 1 | 0.82 / 0.78 | 0.89 / 0.84 |
| p_r = 5/8 (alternative) | 0.49 / 0.46 | 0.55 / 0.53 |
| p_s = 13/5 | 2.56 / 2.55 | 2.55 / 2.53 |
| p_s = 2 (alternative) | 1.96 / 1.95 | 1.99 / 1.98 |

The first draft (1 ± 0.15) would probably have returned FAIL or INCONCLUSIVE for p_r with the hypothesis true. The new range reduces the bias but does not remove it. The projection itself is noisy: going from two to four tree instances moved p_r by about 0.06. The tolerance ± 0.25 covers the projected bias plus that noise. The named alternatives project to at least 0.2 outside it.

**Expected half-widths** (standard errors scaled as Λ^(4/5)/L): ≈ 0.02 for p_r, ≈ 0.08 for p_s, ≈ 0.09 for the finite-size shift of log₂ s_x.

## 7. Target scale and cost (§3a)

- Three octave-spaced lengths are the minimum for a slope with an internal check. The steps per octave are that check.
- **Measured:** one Λ = 128, L = 2048 instance with s up to 2²⁴ (the size of arm 4) took 2090 s and 1.1 GB on a hosted runner (probe run [49692403247](https://github.com/shaden7/emergence-lab/actions/runs/49692403247), 256 roots). One arm-5 instance took 48 s in the sandbox.
- **Projection:** ≈ 40 job-hours in 96 chunks, at most ≈ 40 min each, ≈ 2–2.5 h wall with 20 parallel jobs. No cap is expected to bind. Spec: `configs/batch/issue37-tree-crossover-v1.json`.

## 8. First later-pass review (2026-12-16)

**Reviewer:** scheduled Director session `rd-claude-20261216T043940Z-4c11d036c57b`, separate from the author's session. AI-mediated, not external peer review. **Reviewed head:** d94a263. **Decision: REVISE.**

1. **The crossover rule failed on a finite torus** (§6a). A torus heat kernel gives d_s < 21/13 once 4πDt/L² exceeds ≈ 0.47. Arm 4 of the draft reached 0.39 with unit amplitudes; the pilot's amplitude is 1.9 times larger. One undefined arm would have made the whole run INCONCLUSIVE. Fixed, with a regression test. `calibration.json` is unchanged byte for byte.
2. **The lengths were too short for the tolerance** (§6a). The crossovers sit at 0.43 Λ, so the same lattice can hold lengths four times larger. Arms and both tolerances changed.
3. **16 instances were too few for the finite-size rule.** Now 32, and 128 for the small arm.
4. **Λ ~ 1/ε: a second heuristic agrees.** In the 2D uniform spanning tree the tree path between two neighbouring sites is longer than ℓ with probability ~ ℓ^(−3/5) (dual branch dimension 5/4, so tail exponent 3/4 in Euclidean size). A tree ball of radius r has ~ r^(8/5) sites, so ~ ε r^(8/5) r^(−3/5) = ε r added edges join parts that are far apart on the scale r. This reaches one at r ~ 1/ε. Shorter loops change distances at scale r by a relative amount ~ ε r summed over scales, dominated by the largest, so they bring in no other length. This is an argument, not a proof.
5. **Exponents from endpoints ignore the middle arm.** The steps per octave are now reported.

**For the second reviewer:** challenge the projection, which decides the ± 0.25 tolerances; check that the ± 0.15/0.20 finite-size rule is strict enough, since a shift at its limit moves p_r by 0.075 and p_s by 0.1. If it passes, set `PREREGISTERED = True`, merge and dispatch the spec from `main`.
