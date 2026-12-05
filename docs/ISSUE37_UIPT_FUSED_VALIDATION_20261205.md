# Issue #37 engineering: fuse the sum-to-one check with the cumulative boundaries (2026-12-05)

**Status:** cost-only library change with byte-identity tests. It is **not** an Issue #37 measurement, preregistration, window freeze or power calculation. Issue #37 remains **UNDECIDABLE**. No ball-growth, return-probability or other scientific observable values are recorded.

## Motivation (from merged evidence)

PR #110 (merged as 727b74f) found that at R = 20 the exact prefix sums in `_cumulative_boundaries` cost ≈ 0.75 × the builder time per cache miss. Re-reading the code shows why: each builder already ended with `sum(outcome.probability for outcome in outcomes) != 1`, i.e. the same m exact `Fraction` additions, and `_cached_table` then repeated them to build the cumulative boundaries. A micro-benchmark on main (GC off, min of 3) confirms that the builder's own sum check is ≈ 0.75–0.8 of builder time (uipt m = 1600: builder 0.057 s, of which sum ≈ 0.045 s; cumulative 0.045 s).

A first idea from PR #110, integer prefix sums over the least common denominator, was tried in a micro-benchmark and **rejected**: it is 1.1–3× slower than the current loop (uipt m = 1600: 0.139 s vs 0.045 s), because the LCM of the denominators is large (≈ 3,200 bits) and each boundary still needs a gcd reduction.

## Change

- New helper `_validated_table(outcomes, message)` computes the exact prefix sums once, raises `ArithmeticError(message)` if the total is not exactly 1, and returns an `_ExactTable` carrying `_cumulative`.
- Both builders return `_validated_table(...)` with their previous error messages, instead of a separate `sum` check.
- `_cached_table` reuses the builder's `_cumulative`; for a builder that returns a plain tuple it still validates with the generic message.
- No value, draw procedure, cache key or byte estimate changes, so the cache's eviction sequence is unchanged.

## Pre-stated checks (written before the A/B timing run)

1. **Byte identity.** 22 same-seed sample fingerprints (R = 2, 4 full and lazy; R = 8, 12 lazy pilot-namespace seeds), computed on main 727b74f before the change, must match after it (`tests/test_uipt_fused_validation.py`).
2. **Exact values.** For m = 0…79 and both kinds, the attached prefix sums equal an independent `accumulate` reference and end at exactly 1.
3. **One prefix-sum pass per miss**, verified by counting `_cumulative_boundaries` calls.
4. **Unchanged error behaviour** for invalid tables, with both builder-specific and generic messages.
5. **Cold-process A/B** (`docs/experiments/2026-12-05-uipt-fused-validation/bench.py`): seeds i = 1, 22 at R = 20, lazy, default 64 MiB budget, PR #110 caps, one fresh process per arm, alternating old (main 727b74f) / new. Structure and miss counts must be identical between arms; any difference invalidates the change. Wall time is descriptive only: single runs in this sandbox vary by ≥ 10–35 % (PR #109/#110 reviews), so only a reduction well beyond that, e.g. ≥ 25 %, would be read as a real effect. Expected from the micro-benchmark: roughly 25–35 % shorter cold samples at 64 MiB.

## Results

**Run details.** Protocol and code frozen in 13a7fda and pushed before the A/B run. A/B executed 2026-12-05 08:59:12–09:08:21 UTC in the 2-vCPU sandbox (Python 3.13.18, NumPy 2.5.3), old arm = main 727b74f from a separate git worktree, new arm = 13a7fda. Raw output: `docs/experiments/2026-12-05-uipt-fused-validation/ab.json`. Exactly the pre-stated 4 runs; nothing dropped or repeated.

**Checks 1–4: PASS.** Full suite on 13a7fda: 1,192 passed + 65 subtests (1,164 before, + 28 new), plus the 2 known sandbox-only `Errno 7` errors. All 22 pre-change fingerprints match.

**Check 5, cold-process A/B** (R = 20, lazy, 64 MiB, one run per arm):

| seed | misses (old = new) | structure old = new | wall old (s) | wall new (s) | reduction |
|---|---|---|---|---|---|
| i = 1 | 4493 | identical | 183.0 | 113.6 | 38 % |
| i = 22 | 4038 | identical | 145.9 | 104.9 | 28 % |

Miss counts equal PR #109 pass 1 and PR #110, and all structural fields equal the PR #108–#110 rows.

## Interpretation (engineering, not scientific)

- **Numerical observation.** In one paired run per seed, the cold R = 20 lazy sample was 28–38 % faster with identical output. This matches the micro-benchmark expectation (one of two exact prefix-sum passes removed per miss), but with one run per arm and sandbox variability of ≥ 10–35 %, the size of the gain is uncertain; the old-arm wall for i = 1 (183 s) is above the earlier observations (138–156 s).
- **Correctness** rests on the byte-identity and exact-value tests, not on the timing.
- The PR #110 miss-cost script now times `_cumulative_boundaries` inside the builder wrappers, so its `other_miss_net_s` would be double-subtracted on the new code. It remains valid for the frozen PR #110 revision; reuse on later code needs an adjusted decomposition.
- Not addressed: GC overhead (PR #110: ≈ 14–28 % of non-builder time); `gc.freeze()` or untracking would be a separate, later change.
- Nothing here bears on the UIPT law, on lazy/full equivalence, or on Issue #37.
