# Issue #37 engineering: non-reference-free check of the free Boltzmann filling law (2026-12-06)

**Status:** preregistered sampler-validation control (engineering). It is **not** an Issue #37 measurement, window freeze or power calculation. Issue #37 remains **UNDECIDABLE**.

## Frozen protocol (committed before execution)

**Motivation.**
- PR #116 (merged as e6867d9) extended reference-free lazy consistency support to R = 16 vs R′ = 20. Full/lazy law support exists at R ≤ 12 (PRs #105, #114, #115).
- Code inspection in this run found that `fill="full"` (`_fill_free_component`) and `fill="lazy"` (`_peel_hole_step`) both draw from the same `free_transition_probabilities` table and build triangles with the same `_add_triangle`. So **every** full/lazy and reference-free comparison so far is blind to an error in the free filling law, not only the reference-free ones.
- The only independent control of that law is `tests/test_uipt_peeling_independent.py`. It covers the 3-gon (m = 1) at n ≤ 3 inner vertices.
- Lazy holes at R = 16–20 have boundaries much longer than 3. This record tests the law at boundary lengths 8, 32 and 100 against an exact oracle that the sampler never uses.

**Question.** For a free Boltzmann Type-II triangulation of a simple (m+2)-gon, does the production filling code produce the exact law of the number n of inner vertices,
P(n) = φ(n, m) α^(−n) / Z_m, with φ(n, m) = 2^(n+1) (2m+1)! (2m+3n)! / (m!² n! (2m+2n+2)!) (Angel–Schramm enumeration) and α = 27/2?
Z_m is taken from the sampler's exact partition table. A wrong Z_m would therefore show up as a mismatch, because the tail mass becomes negative or the law becomes wrong.

**Code.**
- New script `scripts/uipt_free_filling_law.py` and mechanics tests `tests/test_uipt_free_filling_law.py`.
- The sampler `src/emergence_lab/uipt_peeling.py` is **unchanged**. A test-only subclass `_PolygonMap` replaces the initial root triangle by a simple (m+2)-gon whose other side is an inert `outer` face. Every row records the script and sampler sha256 values, and `analyze` refuses rows whose hashes differ from the frozen code.

**Paths** (fill code under test), for each m ∈ {6, 30, 98}:

| path | code exercised | role |
|---|---|---|
| `full` | `_fill_free_component` (full-mode filling) | primary |
| `lazy0` | repeated `_peel_hole_step(face, 0)` (lazy-mode hole step, fixed dart) | primary |
| `lazyrnd` | repeated `_peel_hole_step(face, k)`, k uniform over the current cycle from a separate RNG stream | primary; spatial-Markov peel-edge invariance |
| `mut` | `full` with a mutant kernel: p_new × 0.97, splits rescaled to sum to one (not a valid sampler) | negative control / gate |

**Sample sizes and seeds.**
- N = 20000 (m = 6), 4000 (m = 30) and 600 (m = 98) per path. N is fixed and is not extended.
- Seed = 51e12 + path_index·1e9 + m·1e6 + i, with RNG `random.Random(seed)`. `lazyrnd` draws its edge choice from `random.Random(seed + 5e11)`.
- Namespace 51e12 is new and must be excluded from any Issue #37 inventory. 97e12, 98e12 and 99e12 are throwaway test and timing namespaces.

**Caps and censoring (no conditioning).**
- Cutoffs: 1400 (m = 6), 5600 (m = 30), 20000 (m = 98).
- `max_vertices = (m+2) + cutoff − 1`, so a vertex-cap failure is exactly the event n ≥ cutoff. It is counted in the final bin, whose exact probability is 1 − Σ_{n<cutoff} P(n).
- Other caps are set out of reach (10⁹ steps, boundary parameter 10⁷). If one fires in a primary cell, the verdict is INVALID.

**Test.**
- Bins come from the exact law alone, before sampling: consecutive n are merged until each bin has expected count ≥ 10, and the last bin is n ≥ (last edge), tail included.
- Each (path, m) cell gets a chi-square goodness-of-fit test against the exact multinomial.
- Primary: 3 paths × 3 m = 9 tests. Bonferroni family α = 0.01 gives a per-test threshold of 1.11e-3.
- **Gate:** `mut` at m = 30 must be rejected at the same threshold; otherwise UNINFORMATIVE. `mut` at m = 6 and m = 98 is reported, not gated.

**Verdict rule.**
- INCOMPLETE while any of the 12 row files is missing.
- INVALID if a non-vertex cap fires in a primary cell.
- UNINFORMATIVE if the gate is not rejected.
- PASS if the minimum primary p is ≥ 1.11e-3; FAIL otherwise.

**Budget.** A timing probe on throwaway seeds gave ≈ 0.01–0.06 s per sample at m ≤ 30 and ≈ 0.06–0.6 s at m = 98 (heavy-tailed). The expected total is ≈ 30 CPU-min, run on two workers in the 2-vCPU sandbox with a 50-min wall stop. Cells not finished by then stay missing (INCOMPLETE); they are not truncated. No Lightsail, no remote compute.

**Interpretation limits stated in advance.**
- PASS means the free filling code reproduces the exact inner-vertex-count law at boundary lengths 8, 32 and 100, and the law is invariant to the peel-edge choice in the lazy hole step. This is numerical support, not a proof.
- It tests a single scalar marginal, the volume. A kernel error that preserves the volume law, such as a wrong split position or a T1/T2 orientation error inside free components, is **not** excluded by this test. A geometric observable with a known exact law, such as the boundary-vertex degree, would be needed.
- It does not test the UIPT (infinite) kernel, which is covered by the existing Angel–Schramm and choice-invariance controls. It also does not test the lazy eligibility and stopping rule, which is covered by the full/lazy comparisons at R ≤ 12 and the reference-free comparisons at 12→16 and 16→20.
- FAIL would show an error in the free filling law shared by full and lazy modes. It would invalidate all UIPT samples, not just the lazy ones, until explained.

## Results

**Execution.**
- Director run `rd-claude-20261206T123953Z-2e0cd16d9fe2` (lease verified), 13:39–13:52 UTC.
- Run from a clean worktree of the frozen protocol commit 5589a41, with `PYTHONPATH` set to that worktree's `src`. Every row file records `git_head` 5589a41, script sha256 `ffc542bc…`, sampler sha256 `58c82f59…` (unchanged sampler), Python 3.13.18 and NumPy 2.5.3. 2-vCPU sandbox, two workers (`run <dir> 0 2`, `run <dir> 1 2`) under a 50-min `timeout`. All 12 cells finished in ≈ 14 min wall.
- Disclosure: a first launch at 13:38:50 imported the sampler from another local worktree, whose sampler file is byte-identical (same sha256). It was killed after ≈ 10 s, before any cell file was written, and was relaunched with the frozen worktree's `src`.
- No statistic was computed before all 12 cells existed. `analyze` was run once.
- Exact-head CI on 5589a41: push [47656181695](https://github.com/shaden7/emergence-lab/actions/runs/47656181695) and PR [47656273499](https://github.com/shaden7/emergence-lab/actions/runs/47656273499), both completed-success.

**Artifacts** in `docs/experiments/2026-12-06-uipt-free-filling-law/`:
- `rows/rows_<path>_m<m>.json.gz`: gzip of the raw row files. `rows/SHA256SUMS` lists the sha256 of the uncompressed files.
- `result.json` (sha256 `e2168ee0543385ce916fa1db0060a94e836962fdb2d67e8d92ee1785536fab09`). Re-running `analyze` on the decompressed rows reproduces it byte-for-byte.
- `progress_w{0,1}.log`.

**Numerical observation: verdict PASS.**
- No `invalid_cap` in any cell. Vertex-cap (tail-bin) counts were recorded as observed versus exact expectation.

| cell | χ² / dof | p | tail obs / exp |
|---|---|---|---|
| full m=6 | 197.1 / 175 | 0.121 | 26 / 23.9 |
| lazy0 m=6 | 191.4 / 175 | 0.188 | 27 / 23.9 |
| lazyrnd m=6 | 172.4 / 175 | 0.542 | 28 / 23.9 |
| full m=30 | 319.4 / 329 | 0.637 | 47 / 44.7 |
| lazy0 m=30 | 316.0 / 329 | 0.687 | 42 / 44.7 |
| lazyrnd m=30 | 345.3 / 329 | 0.257 | 59 / 44.7 |
| full m=98 | 49.6 / 57 | 0.747 | 33 / 27.4 |
| lazy0 m=98 | 55.0 / 57 | 0.549 | 24 / 27.4 |
| lazyrnd m=98 | 70.0 / 57 | 0.116 | 24 / 27.4 |
| **mut m=30 (gate)** | 1094.0 / 329 | **7.0e-83** | 0 / 44.7 |
| mut m=6 (reported) | 526.1 / 175 | 8.1e-37 | 1 / 23.9 |
| mut m=98 (reported) | 671.5 / 57 | 8.5e-106 | 0 / 27.4 |

- Primary: 0/9 rejections; min p = 0.116 (`lazyrnd` m = 98), against a threshold of 1.11e-3.
- Gate: rejected.

**Interpretation (hypothesis-level; limits as stated in advance).**
- The production free filling code reproduces the exact Angel–Schramm inner-vertex-count law at boundary lengths 8, 32 and 100, through both the full-mode path and the lazy hole step, including with random peel-edge choice. A 3 % change in p_new is detected overwhelmingly.
- This removes one specific blind spot of the full/lazy and reference-free comparisons: a free-kernel error that changes the volume law. It does **not** exclude volume-law-preserving errors, such as wrong split positions or orientation inside free components.
- It is not a proof. It is an AI-mediated self-produced result that needs a later-pass review before merge. Issue #37 remains UNDECIDABLE.
