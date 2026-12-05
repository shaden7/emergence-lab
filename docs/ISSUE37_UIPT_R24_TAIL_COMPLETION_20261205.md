# Issue #37 engineering: R = 24 tail-completion check at a larger per-sample budget (2026-12-05)

**Status:** non-gated engineering pilot. It is **not** an Issue #37 measurement, preregistration of a scientific test, window freeze or power calculation. Issue #37 remains **UNDECIDABLE**. No ball-growth, return-probability or other scientific observable values are recorded or analysed.

## Frozen protocol (committed before execution)

**Background.** PR #112 (merged as 07f954a; `docs/ISSUE37_UIPT_R24_LAZY_PILOT_20261205.md`) ran lazy R = 24 with the PR #108 raised caps, a 300 s per-sample timeout and the default 64 MiB exact-table cache. 13 of 17 seeds completed; seeds i = 1, 8, 13, 16 timed out at UIPT boundary parameters m = 2168, 2185, 2476, 1845 (progress lower bounds at abort, which depend on cache state and session speed, see the PR #112 review). The censoring is size-selected. The cache-budget pilot (PR #109, R = 20) found that the 64 MiB budget forces ≈ 2.2–2.6 rebuilds per table, and that a 4096 MiB budget cut cold pass-1 wall to 0.36–0.55 × at a peak RSS of 2.1–2.4 GiB.

**Question.** With a 1200 s per-sample timeout and a 4096 MiB cache budget, do the four PR #112 timeout seeds at R = 24 complete, and at what wall time, size, maximum m and peak memory? This decides whether R = 24 is feasible at an affordable larger budget or whether R = 20 should be frozen as the maximum design radius under the current code.

**Code.** Unchanged `scripts/uipt_cache_budget_pilot.py` and sampler `src/emergence_lab/uipt_peeling.py`, both as on main 07f954a. This PR adds only this record and the artifacts.

**Configuration.**
- Mode `fill="lazy"`, R = 24, caps `max_vertices = 200000`, `max_total_peel_steps = 1000000` (as PR #108/#112); `max_boundary_parameter = 5000` (default). A cap hit is reported as a finding, not worked around.
- Seeds: excluded pilot namespace `10**12 + 24*10**6 + i`. Indices in this order: **i = 10** (control), then the four PR #112 timeout seeds **i = 16, 1, 8, 13**. Nothing else; these are hand-picked (they are exactly the censored seeds), not a random sample.
- Budget arm: 4096 MiB only. One pass per seed (`--passes 1`), each seed in a fresh child process with a cleared cache (cold).
- Timeout 1200 s per sample, recorded as censored; address-space limit 6144 MiB per child (`--rlimit-as-mib 6144`); a `MemoryError` or a killed child is recorded as a failure, not retried.
- **Sequential**, one child at a time. Running two 4096 MiB children concurrently could exhaust the 8 GB sandbox, so no parallelism.
- Command, from a clean checkout of this protocol commit, output outside the repository and copied in afterwards:
  `python scripts/uipt_cache_budget_pilot.py --out <scratch>/runs --radius 24 --indices 10,16,1,8,13 --budgets-mib 4096 --passes 1 --timeout 1200 --max-vertices 200000 --max-total-peel-steps 1000000 --rlimit-as-mib 6144`
- Worst-case compute: ≈ 4 × 1200 s + control ≈ 81 min on the 2-vCPU sandbox. No Lightsail or remote compute.

**Validity control (pre-stated).** Caching changes cost only. Control seed i = 10 must reproduce all structural fields of its PR #112 row (vertices, edges, triangles, peel, fill and total steps, boundary length, open holes). Any mismatch invalidates the run.

**Recorded per seed:** outcome, wall and CPU time, builder time, builds, distinct keys built, maximum m built, cache hits/misses/entries/estimated bytes, structural fields, peak RSS.

**Pre-stated engineering decision rule.**
- **Feasible at the larger budget:** all four tail seeds `ok` within 1200 s, no cap or memory failure, control passes. Then, combined with the 13 seeds that completed in PR #112 (not re-run here; assumed to complete, since a larger cache and timeout change only cost and their max m ≤ 1491 lies below the tail seeds'), all 17 pilot seeds complete at (1200 s, 4096 MiB): failure 0/17, Clopper–Pearson 95 % upper bound 0.195.
- **Not feasible at the larger budget:** any tail seed times out or fails on memory or a cap. Recommendation: freeze R = 20 as the maximum design radius under the current code, unless a separately reviewed engineering change (for example a persistent table store) is pilot-tested.
- **Memory qualifier (always reported):** if any child's peak RSS exceeds 3 GiB, the result holds for the sandbox only; such samples would not fit alongside other services on the 4 GB shared Lightsail instance, which must not be disrupted.
- **Invalid:** control mismatch.

**Interpretation limits stated in advance.**
- Four hand-picked seeds, one radius. 0/17 with the CP bound 0.195 does not exclude a true failure rate well above 10 %; any later design needs its own frozen seed sequence.
- Wall times are single-sandbox and indicative only (session-to-session variation ≥ 10–35 %). The tail seeds ran cold here but in a warm 64 MiB process in PR #112, so wall times are not a controlled A/B.
- Lazy/full law equivalence remains a hypothesis (distributional support only at R ≤ 5, PR #105); not tested.
- Nothing here bears on the UIPT ball-volume law or on Issue #37.

## Results (numerical observations)

**Run details.** Executed 2026-12-05 16:47:37–≈17:03 UTC on protocol commit bb150d8 (`worktree_dirty: false` in the manifest), exactly the frozen command. Platform: 2-vCPU sandbox (8 GB RAM), Python 3.13.18, NumPy 2.5.3. Artifacts in `docs/experiments/2026-12-05-uipt-r24-tail-completion/`: `runs/` (manifest plus one JSON per seed), `log.txt`, `summary.json` (derived from `runs/` and the PR #112 raw rows by an inline script run after the experiment; it adds no new measurement). Nothing was re-run or dropped; total compute ≈ 16 min. No child hit the 6144 MiB address-space limit.

**Control: PASS.** Seed i = 10 at 4096 MiB reproduced all 8 structural fields of its PR #112 row (64 MiB, warm process) exactly.

| i | PR #112 (300 s, 64 MiB) | outcome here (1200 s, 4096 MiB) | wall / CPU (s) | builder time (s) | builds / distinct keys | max m built | V | peak RSS (MiB) |
|---|---|---|---|---|---|---|---|---|
| 10 (control) | ok | ok | 1.5 / 1.4 | 0.6 | 398 / 398 | 298 | 10,660 | 137 |
| 16 | timeout (m ≥ 1845) | **vertex cap** (> 200,000) | 143.2 / 142.5 | 118.1 | 2979 / 2979 | 2103 | — | 4207 |
| 1 | timeout (m ≥ 2168) | **vertex cap** (> 200,000) | 276.9 / 273.5 | 245.4 | 3895 / 3317 | 2476 | — | 4283 |
| 8 | timeout (m ≥ 2185) | ok | 207.7 / 206.5 | 170.8 | 3058 / 3014 | 2524 | 157,340 | 4560 |
| 13 | timeout (m ≥ 2476) | ok | 276.5 / 274.8 | 249.3 | 3764 / 3106 | 2613 | 86,458 | 4380 |

- **No tail seed needed more than ≈ 280 s once the cache could hold its tables.** None came close to the 1200 s timeout. i = 13 completed in 276.5 s, i.e. below the 300 s budget it exceeded in PR #112 with the 64 MiB cache. (Not a controlled A/B: different session and cache state.)
- **Two of the four tail seeds exceed the vertex cap.** With the time limit relaxed, the binding resource at R = 24 becomes `max_vertices = 200000`. The completed i = 8 sample has 157,340 vertices (79 % of the cap), the largest at R = 24 so far.
- **Memory.** Peak RSS 4.2–4.6 GiB for every tail seed; the estimated cache reached its 4096 MiB budget in all four (some evictions: builds exceed distinct keys for i = 1, 8, 13). That exceeds the 4 GB shared Lightsail instance outright.
- Builder time was 82–90 % of wall time.

**Pre-stated decision rule applied.** 2 of 4 tail seeds failed on a cap → **not feasible at the larger budget**. Combined with the 13 PR #112 ok seeds (assumed ok, not re-run): 15/17 ok, failures 2/17 = 11.8 %, Clopper–Pearson 95 % upper bound 0.36. **Memory qualifier triggered:** peak RSS > 3 GiB, so even the completed samples are sandbox-only.

## Interpretation (engineering conclusions and hypotheses, not scientific results)

- **Engineering conclusion.** At R = 24 with the PR #108 caps, a larger time and cache budget turns timeouts into vertex-cap failures for half of the censored seeds. R = 24 is not feasible at (1200 s, 4096 MiB, 200,000 vertices), and needs > 4 GiB RAM per worker for the large-boundary samples. Following the pre-stated recommendation, **R = 20 (PR #108: 0/24 failures, max m 1799) remains the largest feasible radius and is the recommended maximum design radius under the current code.** This is a recommendation for a later frozen design, not a design freeze.
- **Size selection, again.** At R = 24, any fixed vertex cap that fits the resources discards the largest balls. A design that drops capped samples conditions the law on small volume; this must be handled explicitly (e.g. by choosing radii at which caps essentially never bind), not by silent exclusion.
- **Hypotheses (untested).**
  - Raising `max_vertices` to ≈ 400,000 would let i = 1 and i = 16 complete; their sizes and costs are unknown (lower bound > 200,000 vertices).
  - The per-sample cost at R = 24 is dominated by exact-table construction at m ≈ 2000–2600; a persistent precomputed table store would remove most of it, but its memory/disk footprint (> 4 GiB in-process here) is the limiting resource.
- **Not supported by this check:** any failure rate beyond the 17 pilot seeds; full-mode feasibility; lazy/full law equivalence at R ≥ 6; anything about the UIPT law or Issue #37.
- **Next step.** With R = 20 as the recommended maximum radius, the next dependency for Issue #37 is the lazy/full law-equivalence question at radii R ≥ 6 (only R ≤ 5 has distributional support, PR #105) before any window or power freeze.
