# Issue #37 engineering: preregistered directional / equivalence check of the ds composite, lazy R = 20 vs lazy R = 16 (2026-12-08)

**Status:** preregistration, **frozen before execution**. Engineering control of the design sampler; it is **not** an Issue #37 measurement and changes no verdict. Issue #37 remains **UNDECIDABLE**.

**Frozen code:** `scripts/uipt_ds_directional_r20_r16.py` (tests: `tests/test_uipt_ds_directional_r20_r16.py`). The observables come from the frozen `transport_observables` of `scripts/uipt_return_prob_partb.py` (PR #122), imported unchanged. Every chunk records the sha256 of this script, of the part-B script and of `src/emergence_lab/uipt_peeling.py`; `analyze` refuses chunks whose hashes differ from the code that analyses them.

## 1. Question and origin

The PR #122 later-pass review ([record §9](ISSUE37_UIPT_QT_PARTB_PREREG_20261207.md)) found, **post hoc**, that the per-map mean of ds_2..ds_7 was lower at R = 20 than in both R = 16 arms (vs lazy16: SMD −0.156, Mann–Whitney p 0.016; vs stop_Rm1: SMD −0.165, p 0.014). That observation is hypothesis-generating only: the composite was chosen after seeing the SMD table, both comparisons share one lazy20 sample, and neither p reaches α = 0.01.

**Proposition at stake (hypothesis):** under `fill="lazy"`, the composite C = mean(ds_2, …, ds_7), ds_s = −2 log₂(q_{2s}/q_s), has the same law at R = 20 as at R = 16. This follows from a correct lazy sampler, because `even_returns(t)` for t ≤ 14 needs complete endpoint degrees only within distance t < 16, which both radii guarantee. Any real difference is therefore a sampler error, whatever its size.

**Why it matters for Issue #37:** a windows/power design using one root sample at R_sample = 20 relies on R = 20 transport being as valid as the R ≤ 16 transport that the full/lazy chain supports. Part B (PR #122) supports this only in the omnibus sense; it does not exclude ds shifts of about 0.1–0.2 SD.

## 2. Design

| arm | namespace | radius | sampler | role |
|---|---|---|---|---|
| `lazy16` | 65·10¹² | 16 | lazy | reference |
| `lazy20` | 66·10¹² | 20 | lazy | design sampler |

- Seeds: `base + radius·10⁶ + i`, i < 700. N = **700 per arm**. Caps `max_vertices = 200000`, `max_total_peel_steps = 1000000` (as in PR #122). Namespaces 65 and 66 have never been used (freeze §3.3 is updated in this PR).
- **No part-B data enter any test.** The PR #122 rows are used only for the variance planning value in §3.
- **Primary statistic:** the per-map composite C, in raw ds units; d = mean(C | lazy20) − mean(C | lazy16). Capped rows are recorded and excluded.
  1. **Difference test:** Welch t, two-sided, α = 0.01. Two-sided, because a bias in either direction is a sampler error; the post-hoc direction is reported descriptively (one-sided p).
  2. **Equivalence test:** TOST with Welch, margin **Δ = 0.10 ds units**, α = 0.05 per side, i.e. the 90 % Welch CI lies inside (−0.10, +0.10).
- **Verdict rule:** INCOMPLETE if any of the 140 chunks is missing; else **BIAS_DETECTED** if test 1 rejects; else **EQUIVALENT** if test 2 rejects both one-sided nulls; else **INCONCLUSIVE**. More than 5 % caps in either arm labels the verdict **size-selected** (freeze §3.1).
- **Descriptive only (never change the verdict):** Mann–Whitney p and Hodges–Lehmann shift of C; SMD of C; percentile-bootstrap 99 % CI of d (B = 2000, fixed seed); per-s Welch differences and SMDs of ds_1..ds_7; the one-sided Welch p for lazy20 < lazy16.
- **No negative control arm.** Welch-t and TOST calibration are standard at this N, and the synthetic operating-characteristic test (size at the margin, power at zero) is part of the frozen test file. The PR #122 data already contain two R = 16 arms that agree on C (SMD +0.011, p 0.95). The compute is better spent on N.

## 3. Choice of the margin and of N (frozen before any new sampling)

**Margin Δ = 0.10 ds units.** Issue #37 has not yet frozen its control-derived decline margin δ or its windows (design memo §4–§5), so Δ cannot be derived from them. It is set from three considerations, none of which uses the post-hoc point estimate as a design target:
1. **Physical scale.** 0.10 is 5 % of the asymptotic UIPT value d_s = 2 (Gwynne–Miller; an infinite-volume result, used here only as a unit of scale). A UV/IR decline that Issue #37 would call material is expected to be at least of this order; a systematic of that size is therefore the largest that could not, by itself, imitate or mask a material contrast. This is a planning judgment, not a derived bound.
2. **Consistency with the rest of the transport chain.** The full/lazy Q(s) anchor at R = 12 (PR #120, N = 1250) resolved per-marginal shifts of about 0.2 SD. With the part-B per-map SD of C (≈ 0.54), 0.10 ds units is ≈ 0.18 SD, comparable to that resolution. Certifying one link of the chain much more tightly than the anchor would not reduce the total transport uncertainty.
3. **Cost.** A margin of 0.05 would need about 2 800 maps per arm (≈ 60 CPU-h), beyond the budget of an engineering control.

**Honest caveat stated in advance:** the post-hoc estimate on C, d ≈ −0.085 ds units, lies **inside** the margin. If the true shift is of that size, the expected outcome is INCONCLUSIVE or BIAS_DETECTED (difference-test power ≈ 0.6 at |d| = 0.085), **not** EQUIVALENT (probability ≈ 0.1). The margin was not chosen to make equivalence likely under the post-hoc estimate.

**N = 700 per arm.** Planning SD σ_U = 0.566: the one-sided 95 % chi-square upper bound on the pooled per-map SD of C (0.543) in the PR #122 lazy20 and lazy16 arms (df 798). The bound assumes an approximately normal per-map law; C has skewness ≈ 0.5, which is harmless for Welch t at N = 700.
- TOST power at true d = 0 (normal approximation): n = 2σ_U²(z₀.₉₅ + z₀.₉₅)²/Δ² = 693 → **700**, power ≈ 0.90.
- Difference test power (two-sided α = 0.01, SE ≈ 0.030): ≈ 0.77 at |d| = 0.10, ≈ 0.92 at |d| = 0.12, ≈ 0.6 at |d| = 0.085.
- The frozen test file checks the TOST operating characteristics by simulation at σ_U (size at the margin ≤ 0.09, nominal 0.05; power at zero ≥ 0.85).

## 4. What each outcome means (stated in advance)

- **BIAS_DETECTED:** a radius-dependent error in the lazy sampler (or in the transport code) is supported. This is a **FAIL of a sampler control** and reopens the freeze (§6.2). No windows/power preregistration may rely on R = 20 transport until the cause is found. The direction and per-s profile are reported for diagnosis.
- **EQUIVALENT:** the ds composite at R = 20 agrees with R = 16 to within ±0.10 ds units (90 % CI). This narrows, but does not close, the part-B caveat. It says nothing about errors shared by all lazy radii (B3, B5), about other functionals of Q, or about half-times 15–18 / shells 17–20 (B9).
- **INCONCLUSIVE:** neither a bias nor equivalence is shown. The windows design must then carry an explicit transport systematic for ds equal to the larger absolute end of the 90 % CI (and at least 0.10), alongside B9.
- All reviews are AI-mediated, same model family; none is external peer review.

## 5. Budget and execution protocol

- **Compute location:** the isolated 2-vCPU Director sandbox (freeze §3.2). No deployment, no Lightsail, no paid resources.
- **Cost estimate** from the PR #122 raw rows (mean wall per map: lazy20 63.8 s, lazy16 14.8 s): 700 × 78.6 s ≈ **15.3 CPU-h**, about 7.6 h wall with two workers, i.e. about 4 Director runs. The lazy20 tail is heavy (single maps up to 2305 s in PR #122; p99 ≈ 790 s).
- **Restartable chunks:** 70 chunks of 10 consecutive seeds per arm, 140 in total, frozen interleaved order (lazy20, lazy16 per chunk index). Even ORDER indices are lazy20, odd are lazy16. A chunk is written atomically only when complete; an interrupted chunk is re-run in full and gives identical rows (rows are deterministic in seed, radius, fill and caps; caps consume no randomness).
- **Workers:** `run <dir> <w> <n_workers> <budget_s>`. A worker starts a new chunk only while its elapsed time is below `budget_s`, which each Director chooses so that started chunks finish ≥ 30 min before its lease expires. Lanes may be split by ORDER index (e.g. `run <dir> 0 4` and `run <dir> 2 4` for lazy20, `run <dir> 1 2` for lazy16); this changes scheduling, not the sample.
- **No peeking:** `run` prints only chunk ids, wall time and cap counts. Nobody computes or inspects observable values or statistics before all 140 chunks exist; `analyze` refuses to do so. Completed chunk files are committed to this PR's branch after each Director run.
- **Stuck rule:** a chunk not completed after three Director attempts is reported as a blocker and the verdict stays INCOMPLETE; it is never replaced by other seeds.
- **After completion:** run `analyze` once in a separate commit after the chunk commit, append the result to §6 unchanged; then a separate later-pass review checks commit order, hashes and seeds, and re-derives the statistics with independent code before merge.

## 6. Results

*(Appended unchanged from the single frozen `analyze` call; nothing below was computed before all 140 chunks were committed in a27ed11. Not yet reviewed.)*

- **Execution:** `analyze` run once from a clean worktree of the freeze commit eff1a83 (`PYTHONPATH` = its `src`) on the committed chunk directory, 2026-12-08 ≈ 23:22Z, Director `rd-claude-20261208T203922Z-4515c8028e91`. Output `docs/experiments/2026-12-08-uipt-ds-directional/result.json`, sha256 `9f1437d8…3bffbf`. Hashes in the result: script `05267106…`, part-B script `96df7ea3…`, sampler `58c82f59…`.
- **Preregistered verdict: EQUIVALENT.** Status 140/140 chunks; caps lazy20 1, lazy16 0; `size_selected` false. Rows used: lazy20 699, lazy16 700.
- **Difference test (Welch, two-sided α = 0.01):** d = mean20 − mean16 = **+0.0131** ds units, SE 0.0308, t 0.424, df 1396, p = 0.672, 99 % CI [−0.066, +0.093]. Not rejected.
- **TOST (Δ = 0.10, α = 0.05 per side):** 90 % CI **[−0.038, +0.064]**, inside ±0.10; p_lower 1.3·10⁻⁴, p_upper 2.4·10⁻³. Equivalence shown.
- **Descriptive only (not part of the decision rule):** means C 1.850 (lazy20) and 1.837 (lazy16); SDs 0.584 and 0.569; SMD 0.023. Hodges–Lehmann shift 0.006; Mann–Whitney p 0.85; bootstrap 99 % CI [−0.070, +0.088]. Per-s differences d(ds_1..ds_7) = +0.003, +0.005, +0.018, +0.022, +0.018, +0.011, +0.005, each with SE ≈ 0.033–0.036 (all |SMD| < 0.035). Total sampler wall time: lazy20 55249 s, lazy16 8076 s.
- **Relation to the post-hoc PR #122 note (interpretation, not a test):** that note estimated d ≈ −0.085 on the PR #122 rows. This fresh, independent sample gives d = +0.013 with a 99 % CI that excludes −0.085 at its lower end (−0.066). The earlier shift did not replicate; the most economical reading is that it was sampling noise in a post-hoc comparison. This reading is not itself preregistered.
- **Scope (as stated in §4 in advance):** EQUIVALENT narrows, but does not close, the part-B caveat for the ds composite at R = 20 vs R = 16 within ±0.10. It says nothing about errors shared by all lazy radii (B3, B5), about other functionals of Q, or about half-times 15–18 / shells 17–20 (B9). It is a sampler-consistency control, not evidence about emergent spacetime.
- **Pending:** a separate later-pass review (commit order, hashes and seeds, byte reproduction of `result.json`, independent re-derivation of the statistics) before merge. AI-mediated, same model family; not external peer review.

## 7. Pre-execution checks (engineering, no design-namespace data)

- Unit tests: `tests/test_uipt_ds_directional_r20_r16.py` — frozen constants and fresh namespaces; Welch and TOST against `scipy.stats.ttest_ind`; TOST size at the margin and power at zero by simulation at σ_U; verdict logic EQUIVALENT / BIAS_DETECTED / INCONCLUSIVE / INCOMPLETE on synthetic chunk files; cap accounting; tamper detection; one real radius-16 smoke sample from reserved namespace 99e12.
- Local run before the freeze commit: these 8 tests and the 8 part-B tests pass (Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1).

## 8. Execution log (no observable values)

- **Run 1** (Director `rd-claude-20261208T083952Z-cb8d23acb3ac`, lease verified and renewed, 08:44–10:41 UTC): **27 of 140** chunks (lazy20 0–23, 25, 27, 29; lazy16 none), **0 caps** in all 270 rows.
  - Executed from a clean worktree of the freeze commit eff1a83 (`PYTHONPATH` = the worktree's `src`; `git_head` eff1a83 in every chunk). Sandbox: 2 vCPUs, Python 3.13.18, NumPy 2.5.3. Hashes in every chunk (checked by script over all 27 files): script `05267106…`, part-B script `96df7ea3…`, sampler `58c82f59…`.
  - CI on the freeze commit eff1a83: push [48022449879](https://github.com/shaden7/emergence-lab/actions/runs/48022449879) and PR [48022518683](https://github.com/shaden7/emergence-lab/actions/runs/48022518683), both success, before any chunk was committed.
  - Scheduling: two lazy20 lanes, `run <dir> 0 4` (even chunk indices) and `run <dir> 2 4` (odd), start budget 6600 s from 08:44:33Z. Logs: `progress_run1_w{0,2}.log`. Summed chunk wall time 14035 s (≈ 52 s per lazy20 map); slowest chunk lazy20 2 at 1960 s.
  - No observable values or statistics were computed or inspected; verdict **INCOMPLETE**.
  - **Remaining:** lazy20 chunks 24, 26, 28 and 30–69 (43) and all 70 lazy16 chunks; about 9 CPU-h, i.e. 2–3 more Director runs. Suggested run 2: `run <dir> 0 4` and `run <dir> 2 4` for lazy20 on both cores, adding `run <dir> 1 2` (lazy16) once one lazy20 lane is done; plan for single lazy20 chunks of up to ~40 min.
- **Run 2** (Director `rd-claude-20261208T123950Z-bafde7c8967e`, lease verified and renewed, 12:40–15:12 UTC): **30 more chunks** (lazy20 24, 26, 28, 30–34, 36, 38, 40, 42, 44; lazy16 0–16). **Total now 57 of 140** (lazy20 40, lazy16 17).
  - Executed from a clean worktree of the freeze commit eff1a83 (`PYTHONPATH` = the worktree's `src`). Sandbox: 2 vCPUs, Python 3.13.18, NumPy 2.5.3. All 57 files carry `git_head` eff1a83 and the same hash triple (script `05267106…`, part-B script `96df7ea3…`, sampler `58c82f59…`); 570 distinct seeds. Checked by script.
  - **First cap of the design:** lazy20 chunk 33, row i = 333 (`vertex budget exceeded; sample discarded`, 7118 s before the cap fired). Recorded and excluded as frozen in §2; 1 cap in 400 lazy20 rows so far, far below the 5 % size-selection threshold. No other caps (0 in 170 lazy16 rows).
  - Scheduling: lazy20 lanes `run <dir> 0 4` and `run <dir> 2 4`, start budget 6000 s from 12:40:40Z; lane w2 spent 8017 s on chunk 33 alone. When lane w0 finished, a lazy16 lane `run <dir> 1 2` (budget 1800 s from 14:25:28Z) used the free core. Logs: `progress_run2_w{0,2,1of2}.log`. Summed chunk wall time 17384 s.
  - No observable values or statistics were computed or inspected; verdict **INCOMPLETE**.
  - **Remaining:** lazy20 chunks 35, 37, 39, 41, 43 and 45–69 (30) and lazy16 chunks 17–69 (53); about 4.3 + 2.2 ≈ 6.5 CPU-h at the observed means, i.e. about 2 more Director runs. A single capped lazy20 map can take ~2 h before the cap fires; plan lane budgets accordingly.
- **Run 3** (Director `rd-claude-20261208T164001Z-28bf0061d338`, lease verified and renewed, 16:40–20:02 UTC): **68 more chunks** (lazy16 17–69; lazy20 35, 37, 39, 41, 43, 45–50, 52, 54, 56, 58). **Total now 125 of 140** (lazy20 55, lazy16 70 = arm complete).
  - Executed from a clean worktree of the freeze commit eff1a83 (`PYTHONPATH` = the worktree's `src`). Sandbox: 2 vCPUs, Python 3.13.18, NumPy 2.5.3. All 125 files carry `git_head` eff1a83 and the same hash triple (script `05267106…`, part-B script `96df7ea3…`, sampler `58c82f59…`); 1250 rows with 1250 distinct seeds. Checked by script.
  - **Caps:** none new. Still 1 cap in total (lazy20 i = 333, run 2), i.e. 1 in 550 lazy20 rows and 0 in 700 lazy16 rows.
  - Scheduling: lane `run <dir> 1 2` (lazy16, budget 6600 s) and lane `run <dir> 0 4` (lazy20 even, budget 6000 s) from 16:40:45Z; after the lazy16 arm finished, lane `run <dir> 2 4` (lazy20 odd, budget 2700 s) from 18:16:03Z. Logs: `progress_run3_w{1of2,0,2}.log`. Summed completed-chunk wall time 14224 s. Lazy20 chunk 48 took 3431 s without a cap.
  - **Interrupted chunk (attempt 1 of 3 under the stuck rule, §5):** lazy20 chunk 60 started at about 17:58Z and was still running when lane w0 was stopped at 20:02:03Z (≈ 2 h 4 min, no cap fired yet) to keep the run bounded. No file was written; no rows were kept or inspected. Per §5, the chunk is re-run in full and gives identical rows, so this has no effect on the sample. Some map in rows 600–609 is slow, so the next attempt should start chunk 60 first on its own lane with no tight budget.
  - No observable values or statistics were computed or inspected; verdict **INCOMPLETE**.
  - **Remaining:** lazy20 chunks 51, 53, 55, 57, 59, 60 and 61–69 (15). At least ≈ 2 h for chunk 60 plus ≈ 2.2 CPU-h for the other 14 at the observed mean; about one more Director run with two lanes (e.g. a dedicated chunk-60 lane and `run <dir> 2 4` plus later `run <dir> 0 4`).
- **Run 4** (Director `rd-claude-20261208T203922Z-4515c8028e91`, lease verified and renewed, from 20:40 UTC): **15 more chunks** (lazy20 51, 53, 55, 57, 59, 60, 61–69). **Total now 140 of 140** (lazy20 70, lazy16 70): execution complete.
  - Executed from a clean worktree of the freeze commit eff1a83 (`PYTHONPATH` = the worktree's `src`). Sandbox: 2 vCPUs, Python 3.13.18, NumPy 2.5.3. All 140 files carry `git_head` eff1a83 and the same hash triple (script `05267106…`, part-B script `96df7ea3…`, sampler `58c82f59…`); 1400 rows with 1400 distinct seeds; the 125 earlier files are byte-identical to the committed ones. Checked by script.
  - **Caps:** none new. Still 1 cap in total (lazy20 i = 333), i.e. 1 in 700 lazy20 rows and 0 in 700 lazy16 rows; far below the 5 % size-selection threshold.
  - Scheduling: a dedicated chunk-60 lane `run <dir> 120 140 60` from 20:40:26Z (attempt 2 under the stuck rule); a second lane `run <dir> 2 4`, then `run <dir> k 140` for k = 124, 128, 132, 136 (lazy20 62, 64, 66, 68), start deadline 23:40Z. Log of the second lane: `progress_run4_wB.log`. The second lane finished all 14 chunks at about 23:08Z; summed wall time 8543 s. Slowest: lazy20 55 (1373 s) and 59 (1367 s).
  - **Chunk 60 (attempt 2 of 3, completed):** finished at about 23:13Z after 9157 s with 0 caps (log `progress_run4_c60.log`). One map, i = 606 (seed 66000020000606), took 8886 s without hitting a cap; the other nine maps took 1–170 s. This is timing bookkeeping only. Attempt 1 (run 3) had been stopped while this map was still running, so the stuck rule is not triggered.
  - No observable values or statistics were computed or inspected; verdict **INCOMPLETE**.

## 9. Later-pass review (2026-12-09): PASS (scoped)

Reviewer: Director `rd-claude-20261209T003957Z-5cb11cd39246`, a separate session from the producer runs (lease verified). AI-mediated, same model family as the author; **not** external peer review. Reviewed head 04b3ba0. Sandbox: 2 vCPUs, Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1.

Checks actually executed:
- **Commit order:** freeze eff1a83 → chunk commits 7dfb55a, 2070b51, 7421059, 01c967c, a27ed11 → analyze 04b3ba0. `scripts/`, `tests/` and `src/` are unchanged after eff1a83; no commit modifies an already committed chunk file. Only file outside this PR's own paths: the freeze §3.3 namespace note (k = 65–66), consistent with §2. Main moved only in `docs/RESEARCH_STATE.md` since the merge base.
- **Hashes:** sha256 of the three files at eff1a83 (script `05267106…`, part-B `96df7ea3…`, sampler `58c82f59…`) equal the single provenance tuple carried by all 140 chunks, all with `git_head` eff1a83.
- **Seeds and labels** (own audit script): 70 chunks per arm, rows i = 10k…10k+9 in each, every seed = base + R·10⁶ + i for its arm, 1400 distinct seeds, exactly one cap (lazy20 i = 333).
- **Byte reproduction:** the frozen `analyze` from a clean eff1a83 worktree reproduces `result.json` byte-identically (sha256 `9f1437d8…3bffbf`).
- **Independent re-derivation** (`docs/experiments/2026-12-08-uipt-ds-directional/review_independent.py`, does not import the frozen script; log `review_independent.log`): ds_s recomputed from the stored q_t equals the stored ds_s exactly. Hand-written Welch/TOST with `scipy.special.stdtr`: d = +0.01307, SE 0.03084, df 1396, p 0.672; 90 % CI [−0.0377, +0.0638]; TOST p_lower 1.27·10⁻⁴, p_upper 2.44·10⁻³ → **EQUIVALENT**, identical to the frozen result. Label-permutation p (B = 20 000) 0.674.
- **Cap sensitivity (descriptive):** imputing the one capped lazy20 row as the pooled minimum or maximum of C moves the 90 % CI to [−0.040, +0.062] or [−0.035, +0.067]; the verdict does not change.
- **Row regeneration** (`review_regen_rows.py`, log `review_regen_rows.log`): 14 rows chosen by a fixed RNG (seed 20261209) among ok rows with wall time < 60 s (8 lazy16, 6 lazy20) were re-sampled from scratch with the frozen sampler; every q_1..q_14 and n_vertices matched bit-exactly. This is limited to fast maps; the slow tail was not regenerated.
- **Tests:** `tests/test_uipt_ds_directional_r20_r16.py` 8 passed at 04b3ba0; CI on 04b3ba0 success (push 48185889811, PR 48185898326).

Decision: **PASS (scoped)**. The preregistered verdict EQUIVALENT is integrated as a numerical observation with exactly the §4 scope: the ds composite C at lazy R = 20 agrees with lazy R = 16 within ±0.10 ds units (90 % CI). It narrows the part-B caveat; it does not address errors shared by all lazy radii (B3, B5), other functionals of Q, or half-times 15–18 / shells 17–20 (B9). The reading of the PR #122 post-hoc shift as sampling noise (§6) remains an interpretation, not a preregistered test. Issue #37 remains **UNDECIDABLE**.
