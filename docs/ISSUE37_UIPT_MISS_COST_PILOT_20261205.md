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

**Run details**
- Executed 2026-12-05 04:45:35–≈04:58 UTC on code revision 42eb4ff (the protocol commit), with `worktree_dirty: false`. Total compute ≈ 13 min.
- Platform: 2-vCPU sandbox, Python 3.13.18, NumPy 2.5.3, GC thresholds (2000, 10, 10).
- Artifacts are in `docs/experiments/2026-12-05-uipt-miss-cost-pilot/`: `runs/` (manifest, `micro.json`, one JSON per seed × budget × GC mode), `log.txt`, `summary.json` and `summarize.py`, which recomputes the summary from the raw runs.
- Exactly the frozen configuration was run; nothing was dropped. No run was censored or hit a memory error.
- **Aborted launch (disclosed).** A first launch at 04:45:16 was stopped after ≈ 20 s, during Part A, because its log file was redirected into the worktree, which made the manifest record `worktree_dirty: true`. It was relaunched unchanged with the log outside the worktree. No in-sample run had started; its partial Part A output was discarded and not used.

**Control: PASS.** For both seeds, all 4 arms reproduce every structural field of the PR #108/#109 row. In every run, builds = cache misses = cumulative-boundary calls, and the build counts equal PR #109 pass 1 (4493 / 4038 at 64 MiB; 1699 / 1829 at 4096 MiB).

**Part A, micro-benchmark** (GC off, min of 3; seconds):

| kind | m | outcomes | builder | cumulative boundaries | byte estimate |
|---|---|---|---|---|---|
| uipt | 200 | 401 | 0.0013 | 0.0007 | 0.0001 |
| uipt | 800 | 1601 | 0.0118 | 0.0083 | 0.0004 |
| uipt | 1600 | 3201 | 0.0427 | 0.0340 | 0.0012 |
| free | 200 | 201 | 0.0006 | 0.0004 | 0.0000 |
| free | 800 | 801 | 0.0055 | 0.0040 | 0.0002 |
| free | 1600 | 1601 | 0.0206 | 0.0169 | 0.0006 |

The cumulative boundaries cost 0.5–0.8 × the builder and scale like it; the byte estimate costs ≈ 3 %.

**Part B, in-sample** (GC-on arm unless stated; seconds; X = wall − builder):

| seed | budget | wall on / off | builder | X | cumulative | other miss | GC | outside | bookkeeping ÷ X | GC ÷ X | GC-off saving | peak RSS (MiB) | classification |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i = 1 | 64 MiB | 137.8 / 126.2 | 65.3 | 72.5 | 49.5 | 5.5 | 13.9 | 3.5 | 0.76 | 0.19 | 11.6 | 244 | **bookkeeping-dominated** |
| i = 1 | 4096 MiB | 54.9 / 40.7 | 23.7 | 31.2 | 17.5 | 1.1 | 8.8 | 3.8 | 0.59 | 0.28 | 14.2 | 2070 | **bookkeeping-dominated** |
| i = 22 | 64 MiB | 105.1 / 92.5 | 49.5 | 55.6 | 37.8 | 4.1 | 10.4 | 3.3 | 0.75 | 0.19 | 12.6 | 255 | **bookkeeping-dominated** |
| i = 22 | 4096 MiB | 57.6 / 47.5 | 25.5 | 32.2 | 19.3 | 1.0 | 8.8 | 3.1 | 0.63 | 0.27 | 10.1 | 2403 | **bookkeeping-dominated** |

**Observations**
- **`_cumulative_boundaries` is the bookkeeping cost.** In-sample it takes 0.74–0.76 × the builder time in every arm: 17.5–49.5 s per sample. "Other miss" work, which includes the byte estimate, cache hits (≈ 87k–96k calls) and wrapper overhead, is 1.0–5.5 s.
- **GC is secondary but not negligible.** It accounts for 19–28 % of X: 8.8–13.9 s and 3.3k–7.5k generation-0 collections. Disabling GC shortened the wall by 10.1–14.2 s, and did not change peak RSS (≤ 3 MiB difference). For i = 1 at 4096 MiB the saving (14.2 s) exceeds the callback-measured GC time (8.8 s). That could be run-to-run variability, or indirect GC costs that the callbacks do not capture; this pilot cannot tell which.
- **Outside-cache sampler work** is 3.1–3.8 s, consistent with the PR #109 warm passes (3.5 / 3.9 s).
- **Run-to-run variability.** The 64 MiB GC-on walls (137.8 s, 105.1 s) are 11–15 % below PR #109 pass 1 (155.6 s, 123.3 s) and close to the PR #109 review re-run of i = 22 (110.6 s).

**Pre-stated classification applied.** All four seed × budget cells are **bookkeeping-dominated** (H1): bookkeeping ÷ X is 0.59–0.76 ≥ 0.5. No cell meets the GC (H2) or outside (H3) criteria.

## Interpretation (engineering conclusions and hypotheses, not scientific results)

- **Engineering conclusion (two hand-picked seeds, R = 20).** PR #109's unexplained cold-pass residual is mostly the exact `Fraction` prefix sums in `_cumulative_boundaries`. Their cost is ≈ 0.75 × the table construction itself. Cyclic GC adds a further ≈ 20–28 % of the non-builder time.
- **Hypothesis (untested).** The cumulative boundaries could be computed far more cheaply without changing any value — for example by summing over a common denominator with integer arithmetic where the table's probabilities share one, or by reducing once at the end. That could cut cold cost by up to ≈ 25–35 % at both budgets, without extra memory. This needs its own PR with exact equality tests of `_cumulative` for all m in a test range, plus same-seed byte-identity tests.
- **Hypothesis (untested).** `gc.freeze()` after inserting a table, or keeping fewer GC-tracked containers per table, could remove most of the GC share. That would be a separate change with its own tests.
- **Not supported by this pilot:**
  - any rate or distribution over seeds;
  - R ≠ 20;
  - full mode;
  - any change to the library, which is unchanged;
  - anything about the UIPT law or Issue #37.
