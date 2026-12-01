# Type-II UIPT exact transition-table cache (engineering, 2026-12-01)

**Status:** engineering speed-up of the merged exact local peeling sampler. It is a cost-only change. This is **not** an Issue #37 measurement, preregistration or run authorization. No ball-growth or return-probability values were recorded.

## Change

`uipt_transition_probabilities(m)` and `free_transition_probabilities(m)` now return a cached, immutable `_ExactTable`, which is a tuple subclass. The table carries its validated exact cumulative boundaries. `_draw_exact` reuses those boundaries when they are present, and otherwise rebuilds them exactly as before.

The cache is an LRU with an estimated byte budget, `TRANSITION_TABLE_CACHE_MAX_BYTES` = 64 MiB. A budget is required because table size grows roughly like m² bits: at m=650 one table plus its cumulative boundaries is about 0.5 MB, and the sampler admits m up to 5,000. A table larger than the budget is built and used but not cached. The uncached builders are kept as `_build_*_transition_probabilities`.

**Why samples are unchanged (argument):** a cached table is element-wise equal to a fresh build. Its cumulative boundaries are computed by the same exact summation. `_draw_exact` consumes random bits in the same way. So the outcome sequence, and with it the sample, depends only on the seed.

## Checks

The new tests in `tests/test_uipt_table_cache.py` check:

- **Byte identity.** SHA-256 fingerprints cover distances, all dart arrays, faces, the rotation system, boundary, step counts and stats. They are identical between the cached path and the restored pre-cache path for 52 (radius, seed) cases: R=1–4 with seeds 0–11, and R=6 with 4 pilot seeds.
- **Agreement with the merged pilot.** Pilot seeds from PR #103 (R4 i<16, R6 i<8) reproduce their recorded vertices, edges, triangles, peel steps and free-fill steps.
- **Cache behaviour.** A cached table equals a fresh build. The cache evicts in LRU order, skips tables over budget, and the global cache stays within its budget.

## Benchmark (numerical observation, engineering)

Command: `scripts/uipt_table_cache_benchmark.py {cached,uncached}`, with one fresh process per mode. The modes ran sequentially, not interleaved, on the 2-vCPU cloud sandbox (Python 3.13). The seeds are the frozen pilot seeds R8 i<16, R10 i<10 and R12 i<6, and none of them hit a cap. Raw output is in `docs/experiments/2026-12-01-uipt-table-cache/`.

| R | samples | uncached total (s) | cached total (s) | ratio | fingerprints identical |
|---|---|---|---|---|---|
| 8 | 16 | 42.5 | 5.3 | 8.1× | yes |
| 10 | 10 | 42.3 | 6.1 | 6.9× | yes |
| 12 | 6 | 41.3 | 4.2 | 9.7× | yes |

- Peak RSS was 179 MiB cached and 128 MiB uncached. At the end of the run the cache held 464 tables, about 64 MiB estimated, against its 64 MiB budget. It recorded 448k hits and 3.4k misses.
- The extra ~50 MiB is a real memory cost within the 512 MiB S0 envelope. The byte estimate is heuristic and not an exact allocator measurement.

## Limitations

- These are single-sandbox, sequential wall-clock numbers with a cold cache at the start of the cached run, so they are indicative only. A small sample (32) was drawn from the frozen pilot namespace and reused, which is allowed because that namespace is reserved for engineering only.
- Byte identity is tested on finitely many seeds. The general argument is above.
- The cache does not address the heavy-tailed vertex-cap failures. That needs lazy finite-hole filling (still a hypothesis; see `docs/ISSUE37_UIPT_RESOURCE_PILOT_20261130.md`).
- The resource-pilot timing wrappers now time table *lookups*, which include misses. A re-run of the pilot must state this.
