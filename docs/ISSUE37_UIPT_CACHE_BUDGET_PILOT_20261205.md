# Issue #37 engineering: exact-table cache-budget pilot at R = 20 (2026-12-05)

**Status:** non-gated engineering pilot. It is **not** an Issue #37 measurement, preregistration of a scientific test, window freeze or power calculation. Issue #37 remains **UNDECIDABLE**. No ball-growth, return-probability or other scientific observable values are recorded or analysed.

## Frozen protocol (committed before execution)

**Background.** The raised-cap pilot (PR #108, `docs/ISSUE37_UIPT_RAISED_CAP_PILOT_20261204.md`) found that at R = 20 the binding resource is the wall-time tail: p90 154 s, max 256 s, against a 300 s timeout. 90–94 % of the time is spent in `uipt_transition_probabilities`, at boundary parameters m ≈ 1300–1800. PR #108 attributed this to a cold in-process cache and proposed a warm-cache design.

**Alternative explanation (reviewer, 2026-12-05; hypothesis, untested).** The per-m exact-table cache (PR #104) is an LRU with an estimated byte budget of 64 MiB (`TRANSITION_TABLE_CACHE_MAX_BYTES`). Table size grows roughly like m² bits; PR #104 gives ≈ 0.5 MB at m = 650. Extrapolating, one table at m ≈ 1500–1800 is ≈ 2.5–4 MB, and the cumulative size of all tables for m ≤ 1800 is of order 2 GB. A sample that walks m up and down over that range would therefore **evict and re-build** tables repeatedly. If that is the mechanism, warming the cache at the default budget would not help, while a larger budget would.

**Question.** For slow R = 20 seeds, how do the number of exact-table builds and the wall time depend on the cache budget (default 64 MiB vs 4096 MiB)? How do they compare between a cold pass and a warm pass in the same process?

**Code.** `scripts/uipt_cache_budget_pilot.py` (new; test `tests/test_uipt_cache_budget_pilot.py`). The sampler `src/emergence_lab/uipt_peeling.py` is unchanged from main 4b2c62b. The script sets the in-process `_TABLE_CACHE.max_bytes` for its own child process only. The library default is not changed.

**Configuration.**
- Mode: `fill="lazy"`, R = 20, caps `max_vertices = 200000`, `max_total_peel_steps = 1000000` (as in PR #108).
- Seeds: R = 20, indices i = 1 and i = 22 of the excluded pilot namespace `10**12 + R*10**6 + i`. These took 130.3 s and 105.4 s in PR #108. They were chosen in advance as slow but below the timeout, to bound compute; they are not a random sample of seeds.
- Arms: budgets 64 MiB (library default) and 4096 MiB. Each (seed, budget) runs in a fresh child process with a cleared cache. That process runs 2 passes of the same seed: pass 1 cold, pass 2 warm.
- Per pass:
  - timeout 400 s, recorded as censored;
  - address-space limit 6144 MiB per child; a `MemoryError` is recorded, not retried.
- Worst-case compute: 2 seeds × 2 budgets × 2 × 400 s ≈ 53 min. The expectation, from PR #108, is ≈ 10–15 min. Sequential, single process, 2-vCPU sandbox. No Lightsail or remote compute.

**Recorded per pass:**
- wall and CPU time;
- builder time and number of builds (= cache misses);
- distinct (kind, m) keys built;
- cache hits, misses, entries and estimated bytes;
- structural fields;
- peak RSS per child.

**Validity control (pre-stated).** For each seed, all four passes (2 budgets × 2 passes) must have identical structural fields: vertices, edges, triangles, peel, fill and total steps, boundary length and open holes. They must also equal the PR #108 row for that seed. Any mismatch invalidates the run.

**Pre-stated classification** (descriptive; two hand-picked seeds cannot establish a rate). Each criterion is evaluated per seed.
- **Eviction-dominated:**
  - at 64 MiB, pass-1 builds ≥ 2 × distinct keys built; **and**
  - pass-1 wall at 4096 MiB ≤ 0.5 × pass-1 wall at 64 MiB.
- **Construction-dominated:**
  - at 64 MiB, pass-1 builds < 1.2 × distinct keys built; **and**
  - pass-1 wall at 4096 MiB ≥ 0.8 × pass-1 wall at 64 MiB.
- **Mixed / undetermined:** anything else, including any censored or failed pass.
- Secondary (warm benefit at 4096 MiB): pass-2 wall ≤ 0.2 × pass-1 wall.

**Interpretation limits stated in advance.**
- Two hand-picked seeds at one radius. Wall times are single-sandbox and indicative only.
- The estimated cache bytes are the library's own estimate, not measured memory. RSS is reported separately.
- The outcome may motivate a separate, reviewed proposal to change the default budget or the cache policy, together with a memory bound. That would need its own frozen pilot over a seed sequence, not hand-picked seeds.
- Nothing here bears on the UIPT law, on lazy/full equivalence, or on Issue #37.

## Results (numerical observations)

**Run details**
- Executed 2026-12-05 00:51:52–≈01:03 UTC on code revision e3ff179 (the protocol commit), with `worktree_dirty: false`.
- Platform: 2-vCPU sandbox, Python 3.13.18, NumPy 2.5.3.
- Artifacts are in `docs/experiments/2026-12-05-uipt-cache-budget-pilot/`: `runs/` (manifest plus one JSON per seed and budget), `summary.json` and `log.txt`.
- Exactly the frozen configuration was run; nothing was re-run or dropped. Total compute was ≈ 12 min. No pass was censored or hit a memory error.

**Control: PASS.** For both seeds, all 4 passes reproduce every structural field of the PR #108 row exactly.

| seed (R = 20) | max m | distinct keys | builds 64 MiB pass 1 / 2 | builds ÷ distinct | wall 64 MiB pass 1 / 2 (s) | wall 4096 MiB pass 1 / 2 (s) | 4096 ÷ 64 (pass 1) | peak RSS 64 / 4096 (MiB) | classification |
|---|---|---|---|---|---|---|---|---|---|
| i = 1 | 1510 | 1699 | 4493 / 4473 | 2.64 | 155.6 / 158.8 | 55.6 / 3.5 | 0.36 | 265 / 2078 | **eviction-dominated** |
| i = 22 | 1600 | 1829 | 4038 / 4036 | 2.21 | 123.3 / 125.7 | 67.4 / 3.9 | 0.55 | 278 / 2387 | **mixed / undetermined** (0.55 > 0.5) |

**Observations**
- **The default budget does not let a warm pass help.** At 64 MiB, pass 2 rebuilt almost as many tables as pass 1 and took the same time. The cache held only 50 entries at the end (≈ 64 MiB estimated).
- **The large budget does.** At 4096 MiB, pass 1 built each key exactly once, and the warm pass 2 built nothing and took 3.5–3.9 s. That is 6 % of pass 1, so the secondary warm-benefit criterion is met for both seeds.
- **Memory is the price.** The estimated cache size reached 2.19 GB and 2.54 GB, with peak RSS of 2.08 and 2.39 GiB. That is more than half of the 4 GB shared Lightsail instance.
- **Time not captured by the builder timer.** The builder timer covers only the `_build_*` functions. Pass-1 wall time minus builder time minus warm wall time leaves ≈ 24 s (i = 1) and ≈ 31 s (i = 22) at 4096 MiB, and ≈ 69 s and ≈ 54 s at 64 MiB. This is derived by subtraction and was not timed directly. Its likely location is the per-miss work in `_cached_table` (`_cumulative_boundaries` and the `_fraction_bytes` estimate).
- **Run-to-run variability.** The 64 MiB pass-1 wall times are 17–19 % higher than the same seeds in PR #108 (130.3 s, 105.4 s), on the same code path and in the same kind of sandbox. Single-sandbox timings vary at least this much.

**Pre-stated classification applied.** Seed i = 1 is eviction-dominated. Seed i = 22 meets the builds criterion (2.21 ≥ 2) but misses the wall criterion (0.55 > 0.5), so it is **mixed / undetermined**. Neither seed is construction-dominated.

## Interpretation (engineering conclusions and hypotheses, not scientific results)

- **Engineering conclusion (two hand-picked seeds).** At R = 20 the 64 MiB LRU budget causes each needed table to be rebuilt ≈ 2.2–2.6 times per sample. A warm process at the default budget therefore gives no benefit. This **contradicts the warm-cache-at-default-budget design** suggested in PR #108's next step. A 4096 MiB budget cut cold wall time by 45–64 % and made warm samples ≈ 15–30× faster, at ≈ 2–2.4 GiB RSS.
- **Hypothesis (untested).** About half of the remaining cold cost may be per-miss bookkeeping outside the builder, i.e. the exact cumulative boundaries and the byte estimate. Timing that code directly would test this.
- **Hypothesis (untested).** A process that samples many seeds at one radius, with a cache budget large enough for all m up to the radius's typical maximum, would bring per-sample cost close to the warm values (≈ 4 s at R = 20). This needs a frozen pilot over a seed sequence. It must have an explicit memory ceiling that respects the shared-host limits; the 2–2.5 GiB observed here is too much for Lightsail alongside EatSleepFeel.
- **Not supported by this pilot:**
  - any rate or distribution over seeds;
  - R ≠ 20;
  - full mode;
  - any change to the library default, which is unchanged;
  - anything about the UIPT law or Issue #37.
