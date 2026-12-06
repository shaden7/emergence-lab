# Issue #37 engineering: reference-free lazy radius-consistency check at R = 16 vs R′ = 20 (2026-12-06)

**Status:** preregistered sampler-validation control (engineering), **restartable across Director runs**. It is **not** an Issue #37 measurement, window freeze or power calculation. Issue #37 remains **UNDECIDABLE**.

## Frozen protocol (committed before execution)

**Background.**
- `fill="lazy"` is the only mode affordable at the radii an Issue #37 design would need. R = 20 is the recommended maximum design radius (PR #113).
- Lazy/full law equivalence is a **hypothesis**. It has distributional support at R ≤ 5 (PR #105), R = 8, 10 (PR #114) and R = 12 (PR #115, merged as 4cf3e7c).
- Full mode is unaffordable at R ≥ 16 (PR #107: vertex caps), so no full reference exists here.
- PR #115 calibrated the **reference-free** check at R = 12 vs R′ = 16. Lazy at 12, lazy at 16 restricted to 12, and full at 12 were indistinguishable in 16 marginals at N = 240. The check rejected the subtle `stop_Rm1` error (p = 7.8e-30). Its later-pass review ([#6208620133](https://github.com/shaden7/emergence-lab/pull/115#pullrequestreview-6208620133)) reproduced this.

**Question.** At R = 16, are the laws of the radius-16 observables indistinguishable between lazy mode at R = 16 and lazy mode at R′ = 20 restricted to radius 16? And does the comparison still detect the `stop_Rm1` error at this radius?

**Code.**
- New script `scripts/uipt_lazy_radius_consistency_r16.py` (this commit) with mechanics tests `tests/test_uipt_lazy_radius_consistency_r16.py`.
- Reused unchanged from `scripts/uipt_lazy_radius_consistency.py` (PR #115): `compare` (frozen chi-square helper + two-sided Mann–Whitney U), `observables` (PR #114 definitions) and the negative-control monkeypatch.
- The sampler `src/emergence_lab/uipt_peeling.py` is unchanged (main 4cf3e7c). Every chunk records the sha256 of the script, the base script and the sampler. The analysis refuses any chunk whose hashes differ from the frozen code.

**Arms.** Fresh namespaces, never used before. Seed = namespace + (sampling radius)·1e6 + i, with i = 0 … 239, so N = 240 per arm. Caps in every arm: `max_vertices = 200000`, `max_total_peel_steps = 1000000`. Cap failures are recorded, never retried.

| arm | namespace | mode | sampling radius |
|---|---|---|---|
| `lazy16` | 46e12 | lazy | 16 |
| `lazy20` | 47e12 | lazy | 20 (observables at radius 16) |
| `stop_Rm1` | 48e12 | lazy, holes peeled only while touching distance < 15 (validation disabled; not a valid sampler) | 16 |

These namespaces, and the reviewer namespaces 42e12 and 44e12 used in the PR #115 review, are excluded from any Issue #37 gated inventory. Their observable values must not be used for Issue #37 window selection, fitting or power.

**Observables** at radius 16, with the definitions of PR #114: `n_r` for r = 1 … 16; `ball_R`; `deg_root`; `E_in`; `maxdeg_in`. That is 20 observables.

**Tests.**
- **Primary comparison:** `lazy20` vs `lazy16`, chi-square and Mann–Whitney per observable, 40 tests. Bonferroni family α = 0.01 gives a per-test threshold of 2.5e-4.
- **Gate:** `stop_Rm1` vs `lazy20` **must** be rejected at the same threshold. Otherwise the verdict is UNINFORMATIVE.
- **Reported, not gated:** `stop_Rm1` vs `lazy16`.

**Verdict rule.**
- INCOMPLETE while any of the 72 chunks is missing.
- Otherwise UNINFORMATIVE if the gate is not rejected.
- Otherwise PASS if the minimum primary p is ≥ 2.5e-4, and FAIL otherwise.
- If any arm has caps, the comparison is of the laws conditioned on no cap; that caveat must be stated. If more than 5 % of any arm are caps, the result is additionally labelled **size-selected** and must not be read as support for the unconditional law.

**Restartable execution (the reason this is a separate design).**
- Expected cost is ≈ 3.5 CPU-hours: lazy R = 20 ≈ 30 s/sample after PR #111, lazy R = 16 ≈ 11 s/sample, and `stop_Rm1` is similar to lazy R = 16. That exceeds one 2-hour Director lease.
- Each arm is split into 24 chunks of 10 consecutive seeds. The frozen chunk order interleaves the arms (lazy20, lazy16, stop_Rm1 for chunk 0, then chunk 1, …).
- Every row is a deterministic function of (seed, radius, fill, caps), and caps never consume randomness (PR #108 control). Chunk files are written atomically only when complete. An interrupted chunk is discarded and later re-run in full with identical rows. Scheduling, worker count and interruption therefore cannot select the sample.
- **No peeking / no optional stopping.**
  - `run` prints only chunk ids, wall time and cap counts.
  - `analyze` returns INCOMPLETE without computing any statistic until all 72 chunks exist.
  - Directors must not compute or inspect observable summaries from partial chunks.
  - N is fixed at 240; it is not extended or reduced based on results.
- **Per Director run:** acquire the lease, then check out the PR branch head. Run two workers concurrently:
  ```
  python scripts/uipt_lazy_radius_consistency_r16.py run <chunk_dir> 0 2 <budget_s>
  python scripts/uipt_lazy_radius_consistency_r16.py run <chunk_dir> 1 2 <budget_s>
  ```
  Set the budget so that the last chunk finishes well before the lease expires; one lazy20 chunk takes ≈ 5–10 min. Write to a scratch directory, then copy the completed chunk files to `docs/experiments/2026-12-06-uipt-lazy-radius-consistency-r16/chunks/`, commit them to the PR branch and renew the heartbeat. Remote compute and Lightsail are **not** used.
- **When all chunks exist:**
  ```
  python scripts/uipt_lazy_radius_consistency_r16.py analyze <chunks> <dir>/result.json
  ```
  Append the results to this record. A separate later-pass review then follows before merge.
- **Stuck rule:** a chunk that has not completed after three Director attempts is reported as a blocker; the verdict stays INCOMPLETE. The chunk is never replaced by other seeds.

**Interpretation limits stated in advance.**
- **PASS** means lazy at R = 16 and lazy at 20 restricted to 16 are indistinguishable in these 20 marginals at N = 240, and the design still detects `stop_Rm1`. It extends **reference-free** consistency support to R = 16 vs 20.
- PASS does **not** prove law equivalence. It does not test the joint ball law. It **cannot detect errors shared by all lazy radii**, such as an error in the free Boltzmann filling law. Full/lazy support remains limited to R ≤ 12.
- The gate shows power against a boundary-local error in the smaller-radius arm. An error of that kind in `lazy20` would lie outside the radius-16 window.
- With N = 240, only marginal shifts of roughly ≥ 0.35–0.4 SD are likely to be detected after Bonferroni.
- **FAIL** would indicate a radius-dependent lazy defect (or a defect that grows with radius) between 16 and 20, and would block lazy mode as the R = 20 design sampler until explained.

## Results

**Execution.**
- Run 1 (Director `rd-claude-20261206T043941Z-49056be9ded8`, 05:05–05:56 UTC): 30/72 chunks, committed in 9084b29.
- Run 2 (Director `rd-claude-20261206T083951Z-795e3010b5c6`, lease verified, 08:40–10:16 UTC): the remaining 42 chunks.
  - Executed from a clean worktree of the frozen protocol commit 9d1267e (`git_head` recorded in every chunk), 2-vCPU sandbox, Python 3.13.18 / NumPy 2.5.3 (the same versions as run 1).
  - Workers: the two preregistered workers (`0 2`, `1 2`, budget 4200 s). Worker 0 lagged (heavy-tailed lazy20 chunks of up to ≈ 22 min), so two additional processes were started on the still-missing even chunks (`2 4` and `0 4`). They only skip chunks whose files already exist; the set of seeds is fixed by the chunk id, so this changes scheduling, not the sample. Logs: `progress_run2_w{0,1,2,3}.log`.
  - Incidental determinism check: `lazy20` chunk 14 was computed twice (by worker 0 and by the `2 4` process). All 10 rows were identical in every field except `wall_s`.
  - No observable values or statistics were inspected before all 72 chunks existed.
- Total recorded sampler time: lazy20 ≈ 168 CPU-min, lazy16 ≈ 50 CPU-min, stop_Rm1 ≈ 36 CPU-min.

**Analysis** (`analyze`, frozen script, run once after 72/72): `result.json` (sha256 6e89740b7049fbe13ac1f608be4e037072ca828ec4955e4e46fabe5b0de0578d).

**Numerical observation: verdict PASS.**
- N = 240 rows in every arm; **caps: 0** in every arm (so no conditioning caveat applies).
- **Primary** (`lazy20` restricted to 16 vs `lazy16`, 40 tests): 0 rejections. Minimum p = 0.079 (`chi2:n_3`); next 0.083 (`chi2:n_6`), 0.096 (`chi2:n_16`).
- **Gate** (`stop_Rm1` vs `lazy20`): rejected, p = 1.6e-39 (`mwu:n_16`; `chi2:n_16` p = 4.6e-22). All other gate observables have p ≥ 0.057: the `stop_Rm1` error is visible only in the outermost shell, as at R = 12.
- **Reported, not gated** (`stop_Rm1` vs `lazy16`): min p = 3.9e-40 (`mwu:n_16`).

**Interpretation (hypothesis-level; limits as stated in advance).**
- Reference-free consistency support now covers R = 16 vs R′ = 20: lazy at 16 and lazy at 20 restricted to 16 are indistinguishable in these 20 marginals at N = 240, and the design detects the boundary-local `stop_Rm1` error at this radius.
- This is **not** a proof of lazy/full law equivalence, does not test the joint ball law, and **cannot detect errors shared by all lazy radii** (e.g. in the free filling law). Full/lazy support remains limited to R ≤ 12.
- With N = 240 only marginal shifts of roughly ≥ 0.35–0.4 SD are likely to be detected.
- Self-produced; a separate later-pass review is required before merge.
