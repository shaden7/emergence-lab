# Issue #37 engineering: preregistered part B of freeze §3.4 — reference-free Q(t) check, lazy20 vs lazy16 (2026-12-07)

**Status:** preregistration, **frozen before execution**. Engineering control for the design sampler; it is **not** an Issue #37 measurement and changes no verdict. Issue #37 remains **UNDECIDABLE**.

**Frozen code:** `scripts/uipt_return_prob_partb.py` (tests: `tests/test_uipt_return_prob_partb.py`). The mutants come from the frozen `mutant_context` of `scripts/uipt_return_prob_full_lazy_n1250.py` (PR #120), imported unchanged. Every chunk records the sha256 of the script, of that base script and of `src/emergence_lab/uipt_peeling.py`; `analyze` refuses chunks whose hashes differ from the code that analyses them.

## 1. Question

Freeze record §3.4 (amendment of 2026-12-07) requires, before any windows/power preregistration, a frozen **reference-free** comparison of the return probability Q(s) = P^{2s}(ρ, ρ) between lazy sampling at R′ = 20 and lazy sampling at R = 16, for half-times up to 14. Part A (full/lazy at R = 12, s ≤ 5) was met in scoped form (PR #120). This record is part B.

**Proposition at stake (hypothesis):** for t ≤ 14, the joint law of (Q_1, …, Q_14) under `fill="lazy"` at radius 20 equals that at radius 16. Both samples have complete endpoint degrees within distance t for every t < 16 (`even_returns` requirement), so a correct lazy sampler implies equality in law.

## 2. Design

| arm | namespace | radius | sampler | role |
|---|---|---|---|---|
| `lazy16` | 61·10¹² | 16 | lazy | reference |
| `lazy20` | 62·10¹² | 20 | lazy | design sampler |
| `no_fill` | 63·10¹² | 16 | lazy, holes never peeled (invalid) | **gate** |
| `stop_Rm1` | 64·10¹² | 16 | lazy, holes peeled only while touching distance < 15 (invalid as a radius-16 sampler) | reported, not gating |

- Seeds: `base + radius·10⁶ + i`, i < 400. N = **400 per arm**. Caps `max_vertices = 200000`, `max_total_peel_steps = 1000000` in every arm. The namespaces 61–64 have never been used (freeze §3.3 is updated in this PR).
- **Observables (21):** q_1 … q_14 and ds_1 … ds_7 with ds_s = −2 log₂(q_{2s}/q_s).
- **Statistic (one test per comparison):** rank-Hotelling T² on the pooled ranks of the 21 observables, pooled within-group covariance, Moore–Penrose inverse. Two-sided by construction. **Permutation-calibrated:** B = 2000 label permutations, p = (1 + #{T*≥T})/(B + 1), fixed permutation seeds (20261209, 20261210, … in the frozen evaluation order). The p-value floor is 1/2001 ≈ 5·10⁻⁴ < α.
- **Primary:** lazy20 vs lazy16 at α = 0.01.
- **Gate:** no_fill vs lazy20 **must** have p < 0.01; otherwise the verdict is UNINFORMATIVE.
- **Reported (never gating):** stop_Rm1 vs lazy20; no_fill vs lazy16.
- **Descriptive (never change the verdict),** following the PR #121 review amendments: the 42-test marginal family (Mann–Whitney + KS, Bonferroni); q-block and ds-block T²; a ridge variant (S + 0.1·tr(S)/p·I); the share of T² carried by eigen-directions with eigenvalue < 1 % of the largest, with the condition number; SMDs and medians.
- **Verdict rule:** INCOMPLETE if any of the 160 chunks is missing; else UNINFORMATIVE if the gate is not rejected; else PASS if primary p ≥ 0.01; else FAIL. Capped rows are recorded and excluded from every test; more than 5 % caps in a primary arm labels the verdict **size-selected** (freeze §3.1) and it must then not be read as support for the unconditional law.
- **FAIL** reopens the freeze (§6.2). A FAIL whose T² share sits mostly in near-degenerate directions (ridge variant not rejected) is still a FAIL; the decomposition is reported for diagnosis only.

## 3. Deviations from the freeze amendment and from the sizing record, with reasons

1. **Gate type.** The §3.4 amendment names a "`stop_Rm1`-type gate". For Q(t) with t ≤ 14 at R = 16 such a gate is expected to be **blind by construction** (hypothesis, from the same spatial-Markov argument that underlies lazy filling): with holes peeled while touching distance < 15, every vertex within distance 14 still has complete degree, and Q_t for t ≤ 14 depends only on the ball of radius t with its degrees. The mutant is then effectively a valid lazy sampler for these 21 observables, so a gate built on it would make the design UNINFORMATIVE regardless of the sampler. Consistent with this, boundary-local mutants were not detected by Q tests at R = 12 (PR #119: stop_Rm3 rank-T² p 0.67; stop_Rm6 p 0.052). The gate is therefore `no_fill`, which the sizing record (PR #121) showed to be detectable with rank-T² at N = 240 (p 4·10⁻¹⁰, permutation p at the floor, robust to ridge regularisation per the PR #121 review).
   - `stop_Rm1` is kept as a **reported** arm. Its expected outcome (hypothesis) is no rejection; it thus acts as a second reference-free comparison. A rejection would contradict the argument above and must be investigated before any reliance on the sampler.
   - Same-seed checks at R = 8–12 (reserved test seeds, 99e12) showed that a stop_Rm-k mutant is **not** seed-identical to lazy at R−k or at R (the random streams diverge), so this hypothesis cannot be settled by a fingerprint test; it is a law-level statement.
2. **Optional `stop_Rm3`** (sizing record) is dropped: by the same argument it differs from a valid sampler only in q_13, q_14 and ds_7, and PR #119 already showed such boundary-local Q effects to be undetectable at this N. Its compute is better spent elsewhere.

## 4. What this check can and cannot show (stated in advance)

- **PASS** means: no detectable joint difference (rank-T² over 21 observables) between lazy20 and lazy16 in Q_t, t ≤ 14, at N = 400, while the design detects `no_fill`. It extends reference-free transport support to R = 16 vs 20 and partly addresses blind spot **B1** (joint law), restricted to these observables.
- PASS does **not** prove law equivalence. It **cannot detect errors shared by all lazy radii** (B3, B5), and it says nothing about shells 17–20 or half-times 15–18 (**B9** stays open; the windows design must still run its with/without sensitivity analysis).
- **Power at R = 16/20 is not measured.** The sizing evidence is from R = 12 with 15 observables (no_fill power ≈ 0.99 at n = 200). The binding gate is the only safeguard: if no_fill is not rejected, the verdict is UNINFORMATIVE, not PASS.
- Shifts of about 0.05–0.1 SD in individual observables are not excludable at N = 400 (cf. PR #120 at N = 1250: ≈ 0.2 SD per marginal).
- All reviews are AI-mediated, same model family; none is external peer review.

## 5. Budget and execution protocol

- **Compute location:** the isolated 2-vCPU Director sandbox (freeze §3.2: R = 20 runs are not done on Lightsail). No deployment, no Lightsail, no paid resources.
- **Cost estimate** (mean wall per map from the PR #116 raw rows: lazy20 42.0 s, lazy16 12.5 s, stop_Rm1 9.0 s; no_fill at R = 16 from a timing-only pilot on reserved test seeds, see §7): 400 × (42.0 + 12.5 + 14.5 + 9.0) s ≈ **8.7 CPU-hours**, i.e. about 4.3 h wall with two workers, or 3–4 Director runs. The lazy20 tail is heavy (single maps up to ≈ 21 min in PR #116).
- **Restartable chunks:** 40 chunks of 10 consecutive seeds per arm, 160 in total, frozen interleaved order (lazy20, lazy16, no_fill, stop_Rm1 per chunk index). A chunk is written atomically only when complete; an interrupted chunk is re-run in full and gives identical rows (rows are deterministic in seed, radius, fill, variant and caps; caps consume no randomness).
- **Workers:** `run <dir> <w> 2 <budget_s>` for w = 0, 1. A worker starts a new chunk only while its elapsed time is below `budget_s`, which each Director chooses so that all started chunks finish ≥ 30 min before its lease expires (at least 100 % headroom over the expected chunk time). Extra processes may be started on missing chunks of a lagging worker (as in PR #116); this changes scheduling, not the sample.
- **No peeking:** `run` prints only chunk ids, wall time and cap counts. Nobody computes or inspects observable values or tests before all 160 chunks exist; `analyze` refuses to do so. Completed chunk files are committed to this PR's branch after each Director run.
- **Stuck rule:** a chunk not completed after three Director attempts is reported as a blocker and the verdict stays INCOMPLETE; it is never replaced by other seeds.
- **After completion:** run `analyze` once, append the result to §6 unchanged, then a separate later-pass review checks commit order (freeze commit before any chunk; chunks before the result), hashes, and re-derives the statistics with independent code before merge.

## 6. Results

`analyze` was run **once**, on 2026-12-08 at about 02:51 UTC, from the clean 944af9b worktree, after the chunks were committed in b15046b. Output: `docs/experiments/2026-12-07-uipt-qt-partb/result.json` (sha256 `8b169d4a…c9511`), copied here without changes in value. This is a **numerical observation** and is **not yet reviewed**; a separate later-pass review must re-derive it and must explicitly accept or reject the gate deviation (§3.1) before the result is used.

**Preregistered verdict: PASS** (not size-selected). Caps 0 in every arm, n_ok = 400 per arm. All tests are permutation rank-T², B = 2000, α = 0.01.

| comparison | role | T² | permutation p |
|---|---|---|---|
| lazy20 vs lazy16 | **primary** | 21.50 | **0.457** |
| no_fill vs lazy20 | **gate** | 133.94 | **5.0·10⁻⁴** (floor) |
| no_fill vs lazy16 | reported | 141.30 | 5.0·10⁻⁴ (floor) |
| stop_Rm1 vs lazy20 | reported | 23.80 | 0.342 |

Descriptive (never change the verdict):
- **Primary, lazy20 vs lazy16:**
  - q block p 0.644 and ds block p 0.121; ridge variant p 0.080.
  - Condition number 3.98·10⁵; 57 % of T² lies in eigen-directions below 1 % of λ_max.
  - 42-test marginal family: min p 0.0079 (ds_4, KS), above the Bonferroni threshold 2.4·10⁻⁴; not rejected.
  - Largest |SMD| is 0.156 (ds_4).
- **Gate, no_fill vs lazy20:**
  - Ridge variant p 5.0·10⁻⁴ (floor), so the gate rejection is not carried only by near-degenerate directions; 61 % low-eigenvalue share; condition number 3.88·10⁵.
  - Marginal family rejected: min p 8.4·10⁻⁶ (ds_1, Mann–Whitney).
- Summed wall time per arm: lazy20 25521 s, lazy16 5919 s, no_fill 3694 s, stop_Rm1 3962 s.

**Reading (stated in §4 in advance; hypothesis-level, not proof):**
- The design detects `no_fill` and finds no detectable joint difference in Q_t, t ≤ 14, between lazy sampling at R = 20 and at R = 16 at N = 400.
- `stop_Rm1` is not rejected, consistent with the §3.1 argument that it is effectively valid for these observables. This is consistent with that argument; it does not prove it.
- PASS does not prove law equivalence. Errors shared by all lazy radii (B3, B5) remain undetectable, shells 17–20 and half-times 15–18 (B9) are untested, and per-observable shifts of ≈ 0.1–0.2 SD are not excluded at this N. The ds-block and ridge p-values (0.12, 0.08) are noted as non-significant descriptive values, not as evidence either way.
- Issue #37 stays **UNDECIDABLE**; this is an engineering control of the sampler.

## 7. Pre-execution checks (engineering, no design-namespace data)

- Unit tests: `tests/test_uipt_return_prob_partb.py` (frozen constants and fresh namespaces; permutation determinism and null behaviour on synthetic data; verdict logic PASS/FAIL/UNINFORMATIVE/INCOMPLETE on synthetic chunk files; tamper detection; mutant restore; one real radius-16 smoke sample from reserved namespace 99e12).
- 2000-permutation rank-T² on 400×21 synthetic data: 0.7 s.
- Timing-only pilot at R = 16 on 12 reserved test seeds (99e12 + 779·10⁶ + i; observables computed but not inspected; not part of any inventory): no_fill mean 14.5 s (median 2.4 s, max 104 s), stop_Rm1 mean 2.8 s (max 7.8 s), lazy16 mean 3.7 s (max 14.4 s). The lazy16 and stop_Rm1 means are below the PR #116 means because 12 seeds rarely hit the heavy tail; the budget uses the PR #116 values and the pilot value for no_fill.

## 8. Execution log (no observable values)

- **Run 1** (Director `rd-claude-20261207T163943Z-f203248d65e9`, lease verified, 16:59–18:17 UTC): 43 of 160 chunks (lazy16 16, stop_Rm1 16, lazy20 6, no_fill 5), 0 caps.
  - Executed from a clean worktree of the freeze commit 944af9b (`git_head` in every chunk). Sandbox: 2 vCPUs, Python 3.13.18, NumPy 2.5.3. Hashes in every chunk: script `96df7ea3…`, base script `e20160b0…`, sampler `58c82f59…`.
  - Workers `0 2` and `1 2`, start budget 4500 s each. Logs: `progress_run1_w{0,1}.log`. Summed chunk wall time 9251 s; the slowest chunk was lazy20 chunk 5 at 1434 s.
  - **Imbalance:** the frozen order puts every lazy20 and no_fill chunk on even indices, so worker `0 2` holds all the expensive chunks. Later runs should add processes on the missing even chunks, for example `run <dir> 0 4` (lazy20 only) and `run <dir> 2 4` (no_fill only), as in PR #116. This changes scheduling, not the sample.
  - **Remaining cost estimate:** about 6.8 CPU-h, i.e. about 3 more Director runs.
- **Run 2** (Director `rd-claude-20261207T203944Z-85865760a1b7`, lease verified and renewed, 20:40–23:04 UTC): +89 chunks, now **132 of 160** (lazy16 40/40, no_fill 40/40, stop_Rm1 34/40, lazy20 18/40), **0 caps** in all 1320 rows so far.
  - Same clean worktree setup of 944af9b (`PYTHONPATH` = the worktree's `src`); every chunk carries `git_head` 944af9b and the hashes above (script `96df7ea3…`, base script `e20160b0…`, sampler `58c82f59…`), Python 3.13.18, NumPy 2.5.3.
  - Scheduling: lane A `run <dir> 0 4` (lazy20 only); lane B `2 4` → `1 4` → `3 4` (no_fill, then lazy16, then stop_Rm1), common start budget 7200 s from 20:40:45Z. Logs: `progress_run2_w{0,1}.log` (w0 = lane A, w1 = lane B). Summed chunk wall time 15834 s.
  - **Heavy lazy20 tail:** lazy20 chunk 17 took 2684 s (new slowest chunk); the 12 lazy20 chunks of this run averaged 717 s. No chunk was interrupted.
  - Still no observable values inspected and no analysis run; verdict remains **INCOMPLETE**.
  - **Remaining:** lazy20 chunks 18–39 (22) and stop_Rm1 chunks 34–39 (6); about 4.6 CPU-h. Suggested split for run 3: `run <dir> 0 8` and `run <dir> 4 8` (lazy20 even / odd chunk indices) in parallel, with `run <dir> 3 4` (stop_Rm1) first on one of the two lanes. Plan for single lazy20 chunks of up to ~45 min.
- **Run 3** (Director `rd-claude-20261208T003939Z-5a8a4c68c902`, lease verified and renewed, 00:40–02:49 UTC): +28 chunks, now **160 of 160** (every arm 40/40), **0 caps** in all 1600 rows.
  - Same clean worktree setup of 944af9b; all 160 chunk files checked by script: one `git_head` (944af9b), one hash triple (script `96df7ea3…`, base script `e20160b0…`, sampler `58c82f59…`), Python 3.13.18, NumPy 2.5.3, 10 rows each.
  - Scheduling, part a (from 00:40:32Z, start budget 8400 s): lane A `run <dir> 0 8`; lane B `3 4` then `4 8`. Logs `progress_run3_w{0,1}.log`. **Interruption:** a sandbox restart at about 01:02Z killed both workers. Twelve chunks had been written (lazy20 18–23, stop_Rm1 34–39); all were complete atomic files (no `.tmp` left), committed as an interim in 38e18bf. The chunks in progress at the kill were re-run in full, as §5 allows.
  - Part b (from 01:04:01Z, start budget 6000 s): `run <dir> 0 8` and `run <dir> 4 8`. Logs `progress_run3b_w{0,1}.log`. Summed logged chunk wall time of run 3: 14029 s over 28 chunks (excludes the killed partial work).
  - Heavy tail: lazy20 chunk 32 took 2107 s; lazy20 chunks 25, 29, 37 took 1006–1494 s.
  - No observable values were inspected before this commit; `analyze` is run only after it, in a separate commit.

## 9. Later-pass review (2026-12-08, Director `rd-claude-20261208T043956Z-5e476acf0910`)

**Decision: PASS — merge as a reviewed preregistered engineering control, with the scoping below.** AI-mediated, same model family as the author, separate session; not external peer review.

Checks actually executed:
- **Commit order:** the freeze commit 944af9b precedes every chunk commit (d0ddd33, 045fb62, 38e18bf, b15046b); `result.json` appears only in a8c1b0a. After 944af9b, no file under `scripts/`, `tests/` or `src/` changed; post-freeze record edits touch only §6 and §8. Script sha256 is `96df7ea3…`.
- **Provenance:** all 160 chunks carry one tuple: `git_head` 944af9b, script `96df7ea3…`, sampler `58c82f59…`, base script `e20160b0…`, Python 3.13.18, NumPy 2.5.3. Arm and chunk labels, row indices and seeds (`base + R·10⁶ + i`) all match. There are 1600 distinct seeds and 0 caps. Every ds_s recomputed from q equals the stored value exactly, and every q_t lies in (0, 1].
- **Byte reproduction:** re-running the frozen `analyze` from a clean 944af9b worktree gives a byte-identical `result.json` (sha256 `8b169d4a…c9511`).
- **Independent re-derivation:** `review_independent.py` does not import the frozen script. It uses pandas average ranks, an eigen-decomposition pseudo-inverse, and a different RNG (PCG64DXSM, B = 4000).
  - It reproduces every T² to the printed precision (21.495, 133.936, 23.796, 141.298).
  - Permutation p-values: primary 0.459 (frozen 0.457); gate 2.5·10⁻⁴ (floor); stop_Rm1 vs lazy20 0.327 (0.342); no_fill vs lazy16 2.5·10⁻⁴.
- **Different multivariate tests (descriptive, not preregistered):** an energy-distance permutation test on standardized ranks (B = 500) and a 5-fold cross-validated logistic-regression AUC (100 label permutations). Output: `review_independent.json` (sha256 `d10ed0e4…23db4`).
  - Gate: energy p 0.004 and AUC 0.68 with p 0.0099, both at their permutation floors.
  - Primary: energy p 0.066 and AUC 0.55 with p 0.059.
  - stop_Rm1 vs lazy20: energy p 0.074 and AUC 0.56 with p 0.030.
  - None of these reaches α = 0.01 for a non-gate comparison.
- **Tests:** `tests/test_uipt_return_prob_partb.py` passes locally (8 passed). CI was green on a8c1b0a (runs 47974032017 and 47974043349).

**Gate deviation (§3.1): accepted, scoped.** §3.4 asks for a gate that "shows the comparison has power".
- A stop_Rm1 gate at R = 16 is expected, by the spatial-Markov argument, to leave the joint law of the ball of radius ≤ 14 with its degrees unchanged. It would then be uninformative by construction.
- The data are consistent with this. stop_Rm1 is not rejected against lazy20 (T²) and is indistinguishable from lazy16 in the post-hoc composite below (p 0.95). This is consistent with the argument; it does not prove it.
- no_fill therefore meets the purpose of the gate. **Limitation:** no_fill shifts the observables by about 0.18–0.35 SD. The gate certifies power only against effects of that size, not against shifts of about 0.15 SD.

**Post-hoc observation (hypothesis-generating only; chosen after seeing the frozen SMD table):**
- All ds SMDs of lazy20 vs lazy16 share one sign: −0.035, −0.10, −0.14, −0.16, −0.15, −0.15, −0.13.
- The per-map mean of ds_2..ds_7 is lower at R = 20 than in **both** R = 16 arms. Against lazy16: SMD −0.156, Mann–Whitney p 0.016. Against stop_Rm1: SMD −0.165, p 0.014. The two R = 16 arms agree (SMD +0.011, p 0.95).
- This is not a rejection.
  - The composite was chosen post hoc.
  - Both small p-values share the same lazy20 sample, so they are not independent. One ≈ 2 SE fluctuation of that sample explains both.
  - The ds_s are strongly correlated functions of q, so the common sign is roughly one degree of freedom, not seven.
  - Neither p reaches α = 0.01.
- It is nevertheless exactly the kind of radius-dependent bias that §4 said this design cannot exclude: shifts of about 0.1–0.2 SD.

**What the merge means:**
- The preregistered PASS is correct, reproducible and integrated.
- Freeze §3.4 part B is met **in the preregistered, omnibus sense**. It does **not** establish that lazy sampling at R = 20 and R = 16 agree to within about 0.15 SD in ds.
- Issue #37 stays **UNDECIDABLE**.

**Recommendation, not binding until preregistered:** before a windows/power preregistration relies on R = 20 ≡ R = 16 transport for ds, run a small, frozen, **directional** confirmatory check on fresh namespaces. The test would be the mean of ds_2..ds_7, lazy20 vs lazy16, with the effect size and N chosen from this record's SMD before any new sampling.
