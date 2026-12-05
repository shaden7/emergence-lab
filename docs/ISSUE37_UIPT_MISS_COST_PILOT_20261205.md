# Issue #37 engineering: per-miss cost decomposition pilot at R = 20 (2026-12-05)

**Status:** non-gated engineering pilot. It is **not** an Issue #37 measurement, preregistration of a scientific test, window freeze or power calculation. Issue #37 remains **UNDECIDABLE**. No ball-growth, return-probability or other scientific observable values are recorded or analysed.

## Frozen protocol (committed before execution)

**Background.** The cache-budget pilot (PR #109, `docs/ISSUE37_UIPT_CACHE_BUDGET_PILOT_20261205.md`, merged in de730dd) found that at R = 20 a cold lazy sample spends time that is neither inside the exact-table builders nor part of the warm-pass sampler work. Derived by subtraction (pass-1 wall − builder − warm wall), it was ≈ 69 s / 54 s at 64 MiB and ≈ 24 s / 31 s at 4096 MiB for seeds i = 1 / 22. PR #109 attributed it, as an untested hypothesis, to per-miss bookkeeping in `_cached_table`.

**Competing hypotheses (all untested).**
- **H1, bookkeeping.** The residual is per-miss work in `_cached_table` outside the builder: `_cumulative_boundaries` (m exact `Fraction` additions with growing denominators) and the byte estimate (`_fraction_bytes` over outcomes and boundaries).
- **H2, garbage collection.** The residual is CPython's cyclic GC repeatedly traversing the growing number of tracked objects (cached outcome tuples, sampler state). This would scale with live objects, so it would be larger at 4096 MiB per collection but could also be large at 64 MiB through churn.
- **H3, neither.** The residual sits in sampler work outside `_cached_table` that is slower in a cold process (e.g. allocator effects), or the subtraction in PR #109 was misleading.

**Question.** For the two PR #109 seeds at R = 20, how is the non-builder time of a cold sample split between `_cumulative_boundaries`, other per-miss work in `_cached_table`, GC pauses, and work outside `_cached_table`? Does disabling GC remove the GC share in wall time?

**Code.** `scripts/uipt_miss_cost_pilot.py` (new; test `tests/test_uipt_miss_cost_pilot.py`). The sampler `src/emergence_lab/uipt_peeling.py` is unchanged from main de730dd. The script wraps module globals in its own child process only: `_cached_table`, `_cumulative_boundaries` and both `_build_*` builders. Each wrapper records its time **net of GC pauses** that occur inside it (GC time from `gc.callbacks`). `other_miss_net_s = cached_net − builder_net − cumulative_net` covers the byte estimate, `_ExactTable` construction, LRU operations, cache hits and wrapper overhead. `outside_net_s = wall − cached_net − gc_s`.

**Configuration.**
- Part A, micro-benchmark: kinds uipt and free, m ∈ {200, 800, 1600}. Builder, cumulative boundaries and byte estimate are timed separately, GC disabled, minimum over 3 repeats.
- Part B, in-sample: mode `fill="lazy"`, R = 20, caps `max_vertices = 200000`, `max_total_peel_steps = 1000000`. Seeds i = 1 and i = 22 of the excluded pilot namespace `10**12 + R*10**6 + i`, i.e. the same hand-picked slow seeds as PR #109.
- Arms: budget ∈ {64, 4096} MiB × GC ∈ {on (default thresholds), off (`gc.disable()` for the sample)}. That is 8 runs, each one cold pass in a fresh child process with a cleared cache.
- Per run: timeout 300 s, recorded as censored. Address-space limit 6144 MiB; a `MemoryError` is recorded, not retried.
- Worst-case compute: 8 × 300 s = 40 min plus Part A. Expected ≈ 10–15 min from PR #109. Sequential, 2-vCPU sandbox. No Lightsail or remote compute.

**Validity control (pre-stated).** For each seed, all 4 arms must have identical structural fields (vertices, edges, triangles, peel, fill and total steps, boundary length, open holes), equal to the PR #108/#109 row. Builds must equal cache misses and cumulative-boundary calls. The number of builds per budget must equal PR #109 pass 1 (4493 / 4038 at 64 MiB; 1699 / 1829 at 4096 MiB), since GC cannot change the cache sequence. Any mismatch invalidates the run.

**Pre-stated classification** (descriptive; per seed and budget, GC-on arm). Let X = wall − builder_net (all non-builder time).
- **Bookkeeping-dominated (H1):** cumulative_net + other_miss_net ≥ 0.5 X.
- **GC-dominated (H2):** gc_s ≥ 0.5 X, **and** the GC-off arm's wall is ≤ GC-on wall − 0.5 × gc_s, i.e. disabling GC actually saves at least half of the measured GC time.
- **Outside-dominated (H3):** outside_net ≥ 0.5 X.
- **Mixed / undetermined:** none of the above, or more than one, or any censored or failed run.

**Interpretation limits stated in advance.**
- Two hand-picked seeds at one radius; single-sandbox timings vary by ≥ 10–19 % (PR #109 review).
- The wrappers add per-call overhead, reported as part of other_miss_net (cache hits also pass through the wrapper). `cached_calls` is recorded so the overhead can be bounded.
- GC-off is a diagnostic arm, not a proposed production setting.
- The outcome may motivate a separate, reviewed cost-only optimisation with byte-identity tests, e.g. a cheaper byte estimate, integer cumulative boundaries, or `gc.freeze()` / untracking of cached tables. Any such change needs its own PR and identity tests. Nothing here changes the library.
- Nothing here bears on the UIPT law, on lazy/full equivalence, or on Issue #37.

## Results (numerical observations)

_Pending execution; to be filled in a separate commit without changing the protocol above._
