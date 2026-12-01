# Type-II UIPT resource and cap-failure pilot (non-gated, 2026-11-30)

**Status:** non-gated engineering feasibility pilot of the merged sampler (PR #102). This is **not** an Issue #37 measurement, preregistration, power calculation or run authorization. No ball-growth or return-probability values were recorded or analysed. No target seeds, target maps, S2 work, deployment, Lightsail or EatSleepFeel resources were used.

## Question

At which exposure radii R is the merged exact Type-II local peeling sampler (`sample_uipt_neighborhood`, default caps 20,000 vertices / 100,000 peel steps / boundary parameter 5,000) usable inside the S0 envelope (512 MiB process, 100M directed-edge-step operation proxy), and how often does it fail closed on a cap? Where does the time go?

R matters because one rooted sample reused across a paired geometry/transport window must expose R_sample = max(2 r_max, 2 s_max + 1).

## Frozen protocol

Frozen in commit [`bca1183`](https://github.com/shaden7/emergence-lab/commit/bca11835de1d237fea8d9a45cc843fa9c36ba6b6) (`scripts/uipt_resource_pilot.py`) **before** execution; the run manifest records that revision with a clean worktree.

- Radii R ∈ {2, 4, 6, 8, 10, 12}. Each radius runs in a fresh child process, so the peak RSS (`ru_maxrss`) is per radius.
- Seeds `10**12 + R*10**6 + i`, i = 0, 1, … consumed in order. **The namespace [10^12, 10^12 + 10^8) is reserved for this pilot and must be excluded from any later gated seed inventory.**
- Stop rules: at most 64 seeds per radius; no new seed is started after 180 s of wall time at that radius; a sample still running after 60 s is recorded as a censored timeout, never dropped. Because seeds are taken in order, the budget stop does not select samples.
- The script records the following for each sample: outcome (ok / cap / timeout), wall and CPU time, time inside the exact-rational UIPT table, the free-table builders and `_draw_exact`, the largest UIPT/free boundary parameter m, vertices, edges, peel steps, and the time and S0 operation upper bound `(R-1)·2E` for `even_returns(1..R-1)`.
- Environment: Python 3.13.18, NumPy 2.5.3, Linux x86_64, 2 vCPU cloud sandbox (not Lightsail). `OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=1`. The pilot ran alone, apart from a 1.6 s test run during R=4/6.

## Numerical observations

Raw rows, manifest and summary are in [`docs/experiments/2026-11-30-uipt-resource-pilot/`](experiments/2026-11-30-uipt-resource-pilot/). Summary: `python scripts/uipt_resource_pilot_summary.py <dir>`. SHA-256 of the radius files: R2 `d2eda099…`, R4 `b8228ca4…`, R6 `d12508df…`, R8 `e52dee96…`, R10 `e31871a4…`, R12 `b75b89dd…`. The manifest is `090b47cb…`.

| R | attempted (stop) | ok | cap fail | fail-rate 95% CP upper | wall median / p90 / max (s) | exact-table share of ok wall | vertices median / p90 / max | max UIPT m | peak RSS (MiB) | S0 ops upper (max) |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 64 (n_max) | 64 | 0 | 0.056 | 0.005 / 0.019 / 0.047 | 76% | 36 / 103 / 149 | 46 | 61 | 8.4e2 |
| 4 | 64 (n_max) | 64 | 0 | 0.056 | 0.052 / 0.21 / 0.52 | 86% | 202 / 523 / 1,517 | 109 | 66 | 2.7e4 |
| 6 | 64 (n_max) | 63 | 1 | 0.084 | 0.31 / 1.6 / 15.7 | 92% | 635 / 2,086 / 8,110 | 376 | 93 | 2.4e5 |
| 8 | 62 (wall) | 61 | 1 | 0.087 | 1.5 / 7.3 / 24.4 | 93% | 2,628 / 8,770 / 14,766 | 425 | 120 | 6.2e5 |
| 10 | 22 (wall) | 20 | 2 | 0.29 | 2.5 / 25.8 / 57.0 | 96% | 3,873 / 10,640 / 13,877 | 650 | 114 | 7.4e5 |
| 12 | 13 (wall) | 13 | 0 | 0.25 | 9.8 / 30.8 / 31.1 | 96% | 12,654 / 16,874 / 18,906 | 529 | 134 | 1.2e6 |

Notes on the table:

- All 4 failures out of 289 attempts are the **20,000-vertex cap** (R6 i=29, R8 i=24, R10 i=15 and i=20). No step-cap, boundary-cap, bit-refinement or timeout failures occurred. The failed R6 sample spent 15.7 s and reached free-component boundary parameter m=397 before it was discarded.
- The vertex quantiles cover successful samples only, so they are conditioned on staying under the cap and are biased low. Wall-time quantiles cover all attempts.
- `even_returns(1..R-1)` took ≤ 14 ms. The S0 operation upper bound was at most 1.25 × 10^6, about 1% of the 100M proxy.
- R=10 and R=12 used up the 180 s budget after 22 and 13 seeds. Their rates and quantiles therefore rest on small samples; the R12 zero-failure count gives a CP upper bound of 0.25, not a low rate.

## Interpretation (hypotheses and engineering conclusions, not measurements of Issue #37)

1. **Memory and the transport kernel do not bind at R ≤ 12** under this implementation. Peak RSS is ≤ 134 MiB per process (below 512 MiB) and the S0 kernel cost is small. This supersedes nothing in the Type-III 1.49 GiB projection, which concerns another representation.
2. **Sampler CPU time binds,** and 76–96% of it is spent building exact-rational transition tables and running the exact cumulative-sum check in `_draw_exact`. The share grows with R. These tables are deterministic functions of m, and the same m recurs many times. **Engineering hypothesis:** caching per-m cumulative tables, or an exact-integer cumulative representation, would cut sampler time several-fold without changing any sample. A byte-identical same-seed regression test can check this. The hypothesis is not yet tested.
3. **The default vertex cap conditions the law already at R=6.** The failure rate is roughly 1–9% at R=6–10 (wide CP intervals). At R=12 the median successful sample already uses 63% of the cap. Discarding failed samples, or silently reseeding them, samples the law conditioned on small free components. The heavy tail is expected: free Boltzmann components have heavy-tailed volume. That tail comes from **filling every finite component completely**, even when all of that component's boundary vertices lie at distance ≥ R, where it cannot affect B(R) or the degrees of vertices inside radius R−1.
4. **Algorithmic hypothesis (lazy filling; not implemented, not tested):** by the spatial Markov property of free Boltzmann triangulations, a finite hole can be left unfilled unless an edge on its boundary has an endpoint at distance < R. It would be peeled by the same stopping rule as the infinite boundary. Holes whose boundary lies entirely at distance ≥ R cannot shorten any path to a vertex inside radius < R. The explored ball B(R), and the degrees at distance < R, would then keep exactly the same law, while the dominant heavy-tailed cost disappears. This requires a multi-boundary-face map representation, a proof sketch reviewed in a later pass, and law-equivalence controls against the current sampler: the radius-2/3 joint laws and the choice-invariance script.
5. **Window implication (planning only):** under the current implementation and caps, R_sample ≤ 12 gives r_max ≤ 6 and s_max ≤ 5. That is too short for an independently frozen UV-to-IR window with several dyadic steps. The asymptotic Type-II result |B(r)| ≈ r^4 (Angel, up to polylogarithmic factors) is a literature anchor, not a finite-size calibration. It suggests that each doubling of R costs about ×16 in explored volume, before lazy filling is considered. Do not freeze UIPT windows or power until the sampler cost and failure rate have been re-measured after items 2 and 4.

## Limitations

- These are wall-clock numbers from one non-Lightsail sandbox with one sampler process. They are not portable throughput guarantees.
- R10 and R12 have very small samples, the failure rates have wide intervals, and timeouts were never exercised at the sampled radii.
- The time spent inside the exact tables is measured by Python wrappers, which add a small overhead. `_draw_exact` time excludes table construction.
- Only radii at or below 12 and the default caps were measured. Behaviour at larger caps or radii is extrapolation.

## Next single informative step

Implement the per-m table cache together with a byte-identical same-seed regression test. That change is purely an engineering speed-up. Then implement and review **lazy finite-hole filling** with law-equivalence controls, and repeat this frozen pilot protocol with a fresh disjoint seed namespace at R up to at least 16–24 before any window or power freeze.
