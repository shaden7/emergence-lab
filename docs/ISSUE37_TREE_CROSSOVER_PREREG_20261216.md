# Issue #37 successor, first test: does one length set both crossovers of a tree with sparse extra edges?

**Status:** DRAFT preregistration, **not frozen**. It needs a later-pass review in a separate session. `PREREGISTERED = False`, so the script refuses science seeds. No science seed has been drawn. Written 2026-12-16 by scheduled Director session `rd-claude-20261216T003942Z-01aa2cf6249a`.

**Code:** `scripts/tree_crossover.py`. **Parent:** [decision memo](ISSUE37_DECISION_MEMO_20261215.md) §3 and §5.

## 1. Question

The successor question needs models with a second length that can be moved away from the lattice spacing. The memo's first candidate is a uniform spanning tree of the 2D torus plus each missing edge with probability ε. Its value rests on two untested statements:

1. The crossover length in graph distance grows as 1/ε.
2. The crossover time grows as ε^(−13/5), and not as the square of the length.

If they fail, windows "at fixed multiples of Λ" mean nothing for this model. This test comes before any claim about reduction.

## 2. Model and status of its ingredients

- **Assumed:** 2D square lattice, uniform spanning tree (D2 Wilson generator), independent extra edges with probability ε = 1/Λ. Λ is defined as 1/ε. Locality and the large-scale dimension 2 are built in.
- **Theorem** ([Barlow & Masson](https://arxiv.org/pdf/0912.4765), Theorem 1.4): for ε = 0 on Z², d_H = 8/5, d_w = 13/5, d_s = 16/13.
- **Heuristic, no proof:** Λ ~ 1/ε (memo §5).
- **Expected but not proved here:** both dimensions are 2 above the crossover for ε > 0.

## 3. Observables

- d_H(r) = log₂[B(2r)/B(r)], closed graph balls, 256 random roots per instance.
- d_s(s) = −2 log₂[Q(2s)/Q(s)], Q(s) = tr P^(2s)/N, 4 random ±1 vectors per instance.
- **Crossover scale** r_x or s_x: the largest scale at which the slope of the instance-mean curve is below the midpoint, 1.8 for d_H and 21/13 ≈ 1.615 for d_s. Log-linear interpolation on a quarter-octave grid.
- **Exponents:** p_r and p_s are the slopes of log r_x and log s_x against log Λ over Λ = 32, 64, 128.

The amplitudes are unknown, so the test uses crossover positions, not fixed windows.

## 4. Arms

| arm | Λ | L | largest 2r | largest 2s | role |
|---|---|---|---|---|---|
| 0 | 16 | 1024 | 496 | 2²⁰ | descriptive |
| 1 | 32 | 1024 | 496 | 2²¹ | primary |
| 2 | 64 | 2048 | 1008 | 2²³ | primary |
| 3 | 128 | 2048 | 1008 | 2²⁴ | primary |
| 4 | 64 | 1024 | 496 | 2²³ | finite size, same Λ/L as arm 3 |

16 instances per arm, 80 in total. Seeds `[20261216, 37, 16, arm, rep]`. Balls with 2r < L/2 cannot wrap.

## 5. Frozen rules (proposed)

95 % intervals: delete-one jackknife over instances within each arm, t with 15 degrees of freedom.

| quantity | prediction | tolerance | named alternative |
|---|---|---|---|
| p_r | 1 | ± 0.15 | 5/8 (one extra edge per region of Euclidean size ξ², tree distance ξ^(5/4)) |
| p_s | 13/5 | ± 0.20 | 2 (diffusive time) |

- **PASS:** the interval lies inside prediction ± tolerance. **FAIL:** it lies outside. Otherwise INCONCLUSIVE. A missing crossover in any arm counts as INCONCLUSIVE.
- **Finite size:** |shift between arms 4 and 2| plus its 95 % half-width must be ≤ 0.15 (log₂ r_x) and ≤ 0.20 (log₂ s_x).
- **Overall:** ONE-LENGTH-CROSSOVER if both PASS. NOT-AS-PREDICTED if neither is INCONCLUSIVE and at least one FAILs. INCONCLUSIVE otherwise, or if the finite-size check fails. Missing instances: INCOMPLETE.
- **Reported without a verdict:** z = p_s/p_r, arm 0, all slope curves, and whether each alternative is excluded.

**What a PASS would not show.** It would support the two scaling statements over two octaves of Λ. It would not be a new dimensional reduction, since the tree values and the large-scale value are known inputs. It says nothing about physical spacetime.

## 6. Bias of the estimator on exact controls

Steps of log₂ r_x and log₂ s_x per octave of the second length, from [`calibration.json`](experiments/2026-12-16-tree-crossover/calibration.json) (no sampling):

| control, true values | 8 → 16 | 16 → 32 | 32 → 64 |
|---|---|---|---|
| GAS, r: 1 | 0.806 | 0.912 | 0.933 |
| GAS, s: 2.322 | 2.210 | 2.295 | 2.321 |
| SUB, r: 1 | 1.085 | 0.963 | 0.982 |
| SUB, s: 2 | 1.906 | 1.975 | 1.994 |

On 32 → 64 the bias is at most 0.07 for p_r and 0.01 for p_s. The tolerances leave room for about twice that bias in p_r. The controls are deterministic, so the random model may have larger corrections. z would inherit the bias of p_r (about +0.18 on GAS over 16 → 64), which is why p_s is tested directly.

## 7. Target scale and cost (§3a)

- Three octave-spaced lengths are the minimum for a slope with an internal check. L/Λ = 16 keeps balls from wrapping up to radius 8 Λ.
- One arm-0 instance in the timing namespace took 4 s (graph), 1.5 s (balls) and 87 s (returns) on the 2-vCPU sandbox, with 393 MB peak. Those settings had a smaller time range.
- **Projection, not a measurement:** 30–60 min per arm-3 instance and about 25 job-hours in total. The probe spec `issue37-tree-crossover-probe-v1` measures one arm-3 instance. No cap is expected to bind.
- Sampling error of the crossovers is **unknown**. If it is too large the result is INCONCLUSIVE, not a failure of the model.

## 8. Before freezing, a reviewer should

1. Challenge Λ ~ 1/ε and the alternatives, especially whether short loops change the graph distance at O(ε) only.
2. Check whether the last-crossing rule is stable against noise near the threshold.
3. Judge whether 16 instances are enough. A variance estimate needs seeds outside this namespace.
4. Read the probe result, then write the once-only spec (80 chunks) and set the freeze flag.
