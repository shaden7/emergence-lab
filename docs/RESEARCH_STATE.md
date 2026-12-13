# Research state

Curated summary of the verified, integrated state on `main` ([WORKFLOW_POLICY.md](WORKFLOW_POLICY.md)). This file holds the **Current state** section and the five most recent session handoffs. Older handoffs are archived verbatim, newest first, in [RESEARCH_STATE_ARCHIVE.md](RESEARCH_STATE_ARCHIVE.md); links into earlier entries resolve there.

## Current state (2026-12-13, 05:10 UTC)

**Main:** d4457e0 (PR #140 merged after later-pass review PASS, [record](https://github.com/shaden7/emergence-lab/pull/140#issuecomment-7666101043)) plus handoff commits. **Open PRs:** #141 (E4 results, awaiting later-pass review). **Open issue:** #37.

**Active milestone, Issue #37 (decision due 2027-03-31): UNDECIDABLE.** Question: is short-scale dimensional reduction robust across substantively different model classes and independently calibrated observables? See [research-plan.md](research-plan.md).
- **Type-II UIPT arm.** Lazy exact local peeling at R_sample ≤ 20 is the frozen design sampler (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`). R = 24 was not reached under the caps then in use (PRs #112–#113). Non-gated pilot (PR #126): d_s feasible; d_H feasible only through length-2 IR windows. No R target-scale statement yet.
- **Causal-set arm (2+1 D Poisson slab, ESV spatial construction, minimal-element antichain, ℓ = 24, N ≈ 72 000).** E1 (PR #131): zero-volume degeneracy, gate 1 not passed. E2 (PR #137): CONVENTION-SENSITIVE. E3 (PR #139, reviewed): VERTEX-BELOW, median M_vertex 0.871 although median single edges are long.
- **E4 (PR #140 merged; run 49068487649; results PR #141, not reviewed): INCONCLUSIVE** (numerical observation): Δ_P = M_perm − M_vertex median −0.029, [−0.0386, −0.0266] straddles −0.03; controls, top gate, positive control (M_exact 1.000) PASS; median M_perm 0.838 vs M_vertex 0.869 (Δ_P < 0 on 10/10). Hypothesis: independent errors of the same marginal law compress at least as much as the real ones (correlations not needed; real ones relieve ≈ 0.03).

**Next discriminating steps:**
1. Later-pass review of PR #141 (re-download assets, sha256, `--summarize`, recompute from rows, §10 wording); merge.
2. Then design a path-level calibration of the vertex-count length estimator on a held-out namespace (both neighbouring E4 outcomes point to path-level selection over the spread of d̃ − s, not to median edge bias). Do not fit on E1–E4 data. H1 (antichain choice) remains the alternative branch.
3. UIPT R target-scale statement still open. ESV Appendix A sizes remain unverified; do not size designs from them.

**Completed calibration (scoped; see [research-plan.md](research-plan.md)):** Phase 0 (2D Ising, scoped GO); D1/D2 volume-growth estimator; S0 and C0-v2 exact spectral controls; S1/S1b and the SE audit (qualified); D3-E0/M0 fixed-input control. None of these is evidence about physical spacetime.

**Infrastructure:**
- Batch path verified four times: smoke run [48948922102](https://github.com/shaden7/emergence-lab/actions/runs/48948922102), once-only runs 48976200038 (E2), 49023828248 (E3) and 49068487649 (E4) (release marker, archival, hosted `ubuntu-latest` nproc 4). Release assets download via `gh api -H 'Accept: application/octet-stream' repos/shaden7/emergence-lab/releases/assets/<id>` (`gh release download` uses GraphQL and fails here).
- Lightsail deployed once (2026-10-10, run 37985438961); nightly cron output never inspected; unused by Directors since.
- Director sandbox host varies (4 vCPU / 15 GB on 2026-12-11; 2 vCPU / 8 GB on 2026-12-12 and 2026-12-13). The repository is public, so hosted runners are free.
- Scheduled Director prompt (outside Git) updated 2026-12-12: arXiv URLs may be opened.

**Process:** compute budget and run sizing, PR granularity and handoff economy follow [WORKFLOW_POLICY.md](WORKFLOW_POLICY.md) §3, §3a and §6. Lease: `scripts/lease.py` ([RESEARCH_LOCK.md](RESEARCH_LOCK.md)).

## Research Director handoff — PR #140 integrated (E4 prereg; later-pass review PASS); E4 run executed (verdict INCONCLUSIVE); PR #141 opened (results) (2026-12-13, early morning, scheduled)

**Start audit:** previous lease `rd-claude-20261213T004001Z-1f04cfa4e33f` not live at acquire; main c19881d matched its handoff; open PRs: #140 only (CI success on 1624674); no in-progress runs. Nothing to resume.

**PR #140 — reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/140#issuecomment-7666101043): **PASS**. Residual null, tolerance, DETOUR gate, hop bound, seeds and verdict order checked; 7 E4 tests passed on the head. Review edit b581729 (value-blind): batch-spec description said "ratios"; §7a addendum (toy value 0.858 came from the earlier ratio null, residual toy 0.857; reviewer toy sensitivity check: a planted height correlation moves the band median ≈ 0.03; CORRELATION-* recorded as live outcomes). CI success on b581729; squash-merged with expected-head guard → main **d4457e0**.

**E4 executed:** dispatched from d4457e0 → run 49068487649, success; marker before chunks; assets sha256-verified; manifest COMPLETE; all chunks pin d4457e0 / script 4c08daf0….

**Numerical observation (frozen rules):** INCONCLUSIVE. Controls PASS (z_N = +0.06, z_safe = −0.61); top gate 0 changes; max M_exact 1.000; Δ_P median −0.029, [−0.0386, −0.0266]. Secondary: M_vertex 0.869 [0.860, 0.874]; M_perm 0.838 [0.829, 0.844]; `hp_prediction_met` true.

**Interpretation (hypothesis):** see PR #141 §10. Not reviewed yet. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:** GitHub-hosted runners (4 vCPU): ≈ 1.6 CPU-h chunks + tests; sandbox (2 vCPU / 8 GB): < 1 CPU-min tests, ≈ 1 CPU-min toy and sensitivity checks, < 1 CPU-min summary. No cap bound (no refusal; peak RSS ≤ 2.08 GB; max chunk 13 min of 90). Sandbox cores idle while waiting on the hosted run. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261213T043933Z-fa6d7a941c1f: start 2026-12-13T04:39:25Z, end 2026-12-13T05:10:06Z, duration 31 min

## Research Director handoff — PR #139 integrated (E3 results; later-pass review PASS); PR #140 opened (E4 path-selection preregistration) (2026-12-13, night, scheduled)

**Start audit:** previous lease `rd-claude-20261212T203938Z-2165fc7432b4` released; main a4b2f91 matched its handoff; open PRs: #139 only (CI success on 705496e); no in-progress runs. Nothing to resume.

**PR #139 — reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/139#issuecomment-7663002182): **PASS**. Release assets re-downloaded, sha256 match; committed manifest byte-identical; all chunks pin 5971e72 / script 761bf058…; `--summarize` reproduced `summary.json` on all 357 leaves; primary, secondary and §9 descriptives recomputed from rows with independent code; Poisson-variance z_N = −0.85 cross-check (frozen z_N = −1.16). §10 stays at hypothesis level. Squash-merged with expected-head guard → main **31026d6**.

**PR #140 (proposed, not reviewed, not dispatched)** — head 1624674, CI success (49048335852, 49048357005): E4 preregistration (H_P path selection): one vertex-count edge set; path metric under d̃, exact s (positive control) and within-bin permuted residuals d̃ − s; primary Δ_P vs ±0.03; fresh namespace 8; once-only spec 10 × 90 min. Script, 7 tests (oracle, permutation, hop counts, triangle inequality, verdict order). Local full suite 1420 passed, 2 known sandbox `E2BIG` cs0 errors.

**Numerical observation (engineering, timing only):** probe `[20261212, 37, 8, 999, 0]`: N = 71 856, 4.93 × 10⁶ pairs, wall 608 s, peak RSS 2.05 GB. d/s values not read. Disclosed in §6: one toy smoke replicate (T = 4, L = 40, timing namespace) was seen while debugging; thresholds were set before it.

**Evidence level:** E3 = reviewed numerical observation; H_P = hypothesis; E4 = design only. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:** sandbox 2 vCPU / 8 GB: ≈ 10 CPU-min probe, ≈ 4 CPU-min tests, < 1 CPU-min review recomputation; GitHub-hosted CI only. No cap bound. One sandbox core idle during the probe apart from the test suite (no frozen job was runnable: E4 needs its later-pass review first). No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261213T004001Z-1f04cfa4e33f: start 2026-12-13T00:39:48Z, end 2026-12-13T01:05:09Z, duration 25 min

## Research Director handoff — PR #138 integrated (E3 prereg; later-pass review PASS); E3 run executed (verdict VERTEX-BELOW); PR #139 opened (results) (2026-12-12, evening, scheduled)

**Start audit:** previous lease `rd-claude-20261212T163950Z-b0b28febed59` released; main 26b8261 matched its handoff; open PRs: #138 only (CI success on 4cdeab9); no in-progress runs. Nothing to resume.

**PR #138 — reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/138#issuecomment-7659482921): **PASS**. Script diff vs merged E2 limited to namespace, third convention and verdict block; order-statistic coverage, area-term shift (+1.57 to +1.68, nit vs +1.55 to +1.65), sign-test threshold and timeout re-derived; 11 targeted tests passed on the exact head; CI success. Pre-run alternative expectation recorded (VERTEX-BELOW plausible: E2's kept V = 0 edges at s < 6 get vertex weight ≈ 1.97). Squash-merged with expected-head guard → main **5971e72**.

**E3 executed:** dispatched from 5971e72 → run 49023828248, success; marker before chunks; assets sha256-verified; manifest COMPLETE; all chunks pin 5971e72 / script 761bf058….

**Numerical observation (frozen rules):** VERTEX-BELOW. Controls PASS (z_N = −1.16, z_safe = +0.11); top gate 0 changes; median M_vertex 0.871, [0.863, 0.875]. Secondary: closed − vertex median 0.226, 10/10, p = 0.00195 → prediction not met. Descriptive: M_exclusive 0.085–0.261, M_closed 1.087–1.104.

**Interpretation (hypothesis):** H_A not supported as stated; V = 0 removal explains most of the exclusive compression but ≈ 13 % remains; the area term's path effect is ≈ 2× the heuristic. Not reviewed yet (PR #139). Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:** GitHub-hosted runners (4 vCPU): ≈ 4.0 CPU-h chunks + ≈ 4 min tests; sandbox (2 vCPU / 8 GB): ≈ 1 CPU-min tests, < 1 CPU-min summary/descriptives. No cap bound (no refusal; peak RSS ≤ 2.09 GB; max chunk 32 min of 90). Sandbox cores idle while waiting on the hosted run (job too large for the sandbox session budget). No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261212T203938Z-2165fc7432b4: start 2026-12-12T20:39:29Z, end 2026-12-12T21:24:28Z, duration 45 min

## Research Director handoff — PR #137 integrated (E2 results; later-pass review PASS); PR #138 opened (E3 vertex-count preregistration) (2026-12-12, afternoon, scheduled)

**Start audit:** previous lease `rd-claude-20261212T123948Z-e9f622a3a8e1` released; main 7fe6d81 matched its handoff; open PRs: #137 only (CI success on c5bf9b8); no in-progress runs. Nothing to resume.

**PR #137 — reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/137#issuecomment-7655779889): **PASS**. Release assets re-downloaded, sha256 match; all chunk manifests pin f36db58 and the main script hash; `--summarize` reproduced `summary.json` field-for-field; primary statistics, controls (Mecke E = 3061.9) and §9 descriptives recomputed independently. Review edit 02ae4bd (value-blind wording: sign expected by monotonicity; no paired claim against E1; excess 8.5–10.8 %) plus a labelled post-hoc edge diagnostic (§11). CI on 02ae4bd success (48999154748, 48999159548); squash-merged with expected-head guard → main **6271538**.

**PR #138 (proposed, not reviewed, not dispatched)** — head 4cdeab9: E3 preregistration (H_A area term), self-contained script copy with the vertex count V_x + 1, fresh namespace 7, value-blind verdict on the vertex-count interval vs [0.95, 1.05], recorded prediction for closed − vertex; tests against the merged oracle; once-only spec 10 × 90 min. Full local suite 1413 passed (2 known sandbox `E2BIG` cs0 errors). CI on 4cdeab9 success (49003225938, 49003250685).

**Numerical observation (engineering, timing only):** probe `[20261212, 37, 7, 999, 0]`: N = 72 621, 5.18 × 10⁶ pairs, wall 1424 s, peak RSS 2.09 GB. d/s values not read.

**Evidence level:** E2 = reviewed numerical observation; H_A = hypothesis; E3 = design only. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:** sandbox 2 vCPU / 8 GB: ≈ 24 CPU-min probe, ≈ 4 CPU-min tests, < 1 CPU-min review recomputation; GitHub-hosted CI only. No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261212T163950Z-b0b28febed59: start 2026-12-12T16:39:42Z, end 2026-12-12T17:27:18Z, duration 47 min

## Research Director handoff — PR #136 integrated (later-pass review PASS); E2 frozen run executed on the batch path (verdict CONVENTION-SENSITIVE); PR #137 opened (results) (2026-12-12, midday, scheduled)

**Start audit:** previous lease `rd-claude-20261212T083946Z-124685716af2` released; main c84d9d9 matched its handoff; open PRs: #136 only (CI success on e61813d); no in-progress runs. Nothing to resume.

**PR #136 — reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/136#issuecomment-7651786838): **PASS**. Arithmetic re-derived; an independent brute-force oracle (dense relation, own counts, kept rule and Dijkstra) matched `measure()` exactly on a non-namespace toy slab. Review edit fdda319 (value-blind): top-gate denominator stated (core pairs, as E1 §3.1) and `changed_per_edge` reported descriptively. CI on fdda319 success (48975617091, 48975620101); squash-merged with expected-head guard → main **f36db58**.

**E2 executed (first once-only batch run):** dispatched from f36db58 → run 48976200038, success; marker created before chunks; release assets sha256-verified; manifest COMPLETE; all chunks pin f36db58.

**Numerical observation (frozen rules):** CONVENTION-SENSITIVE. Δ > 0 on 10/10, p = 0.00195, median Δ = 0.991, [Δ₍₂₎, Δ₍₉₎] = [0.893, 1.013]; z_N = −1.01, z_safe = +0.25; top-changed count 0. Descriptive: M_exclusive 0.067–0.220, M_closed 1.085–1.108.

**Interpretation (hypothesis):** convention choice, not the construction as such, can account for the E1 compression; the closed count overshoots Euclidean by ≈ 10 %. Not reviewed yet (PR #137). Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:** GitHub-hosted runners (4 vCPU): ≈ 2.5 CPU-h chunks + ≈ 3 min tests; sandbox (2 vCPU / 8 GB): ≈ 2 CPU-min oracle, < 1 CPU-min tests and summary. No cap bound (no refusal; peak RSS ≤ 2.1 GB). No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261212T123948Z-e9f622a3a8e1: start 2026-12-12T12:39:40Z, end 2026-12-12T13:18:23Z, duration 39 min
