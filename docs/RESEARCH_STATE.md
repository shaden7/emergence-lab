# Research state

Curated summary of the verified, integrated state on `main` ([WORKFLOW_POLICY.md](WORKFLOW_POLICY.md)). This file holds the **Current state** section and the five most recent session handoffs. Older handoffs are archived verbatim, newest first, in [RESEARCH_STATE_ARCHIVE.md](RESEARCH_STATE_ARCHIVE.md); links into earlier entries resolve there.

## Current state (2026-12-13, 13:00 UTC)

**Main:** 9de7e9a (PR #142 merged after later-pass review PASS with addendum, [record](https://github.com/shaden7/emergence-lab/pull/142#issuecomment-7672437991)) plus handoff commits. **Open PRs:** none. **Open issue:** #37.

**Active milestone, Issue #37 (decision due 2027-03-31): UNDECIDABLE.** Question: is short-scale dimensional reduction robust across substantively different model classes and independently calibrated observables? See [research-plan.md](research-plan.md).
- **Type-II UIPT arm.** Lazy exact local peeling at R_sample ≤ 20 is the frozen design sampler (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`). R = 24 was not reached under the caps then in use (PRs #112–#113). Non-gated pilot (PR #126): d_s feasible; d_H feasible only through length-2 IR windows. No R target-scale statement yet.
- **Causal-set arm (2+1 D Poisson slab, ESV spatial construction, minimal-element antichain, ℓ = 24, N ≈ 72 000).** E1 (PR #131): zero-volume degeneracy, gate 1 not passed. E2 (PR #137): CONVENTION-SENSITIVE. E3 (PR #139, reviewed): VERTEX-BELOW, median M_vertex 0.871 although median single edges are long.
- **E4 (PR #141, reviewed; run 49068487649): INCONCLUSIVE** (numerical observation): Δ_P = M_perm − M_vertex median −0.029, [−0.0386, −0.0266] straddles −0.03 (location at the band edge, not spread); controls, top gate, positive control PASS; median M_perm 0.838 vs M_vertex 0.869 (Δ_P < 0 on 10/10). H_P primary prediction (MARGINAL-SUFFICIENT) not met; secondary met. Hypothesis: independent errors of the same marginal law compress at least as much as the real ones.

**Next discriminating steps:**
1. Preregister E5 from the merged [design note](ISSUE37_CAUSAL_SET_E5_DESIGN_NOTE_20261213.md) incl. its review addendum §5a: the ℓ → ℓ′ = 32 transport keeps hop counts ≈ fixed (edges d̃ < ℓ, band ∝ ℓ), so it tests ℓ/discreteness (FPP-reading prediction DRIFTS-UP), not hop dependence; a fixed-ℓ extended-band arm (s ≤ ≈ 60, L ≈ 84) is needed for that. Script needs an ℓ parameter (E4 script hard-codes ℓ). The memory/timing probe (≈ 9.4 GB projected) does **not** fit the 8 GB sandbox: run it as a `once: false` batch spec on a hosted runner (timing namespace 999, values not read). H1 remains the alternative branch.
2. UIPT R target-scale statement still open. ESV Appendix A now read verbatim (values as printed; region shape unstated; ≈ 0.35 box ratio unresolved): still not a sizing source.

**Completed calibration (scoped; see [research-plan.md](research-plan.md)):** Phase 0 (2D Ising, scoped GO); D1/D2 volume-growth estimator; S0 and C0-v2 exact spectral controls; S1/S1b and the SE audit (qualified); D3-E0/M0 fixed-input control. None of these is evidence about physical spacetime.

**Infrastructure:**
- Batch path verified four times: smoke run [48948922102](https://github.com/shaden7/emergence-lab/actions/runs/48948922102), once-only runs 48976200038 (E2), 49023828248 (E3) and 49068487649 (E4) (release marker, archival, hosted `ubuntu-latest` nproc 4). Release assets download via `gh api -H 'Accept: application/octet-stream' repos/shaden7/emergence-lab/releases/assets/<id>` (`gh release download` uses GraphQL and fails here).
- Lightsail deployed once (2026-10-10, run 37985438961); nightly cron output never inspected; unused by Directors since.
- Director sandbox host varies (4 vCPU / 15 GB on 2026-12-11; 2 vCPU / 8 GB on 2026-12-12 and 2026-12-13). The repository is public, so hosted runners are free.
- Scheduled Director prompt (outside Git) updated 2026-12-12: arXiv URLs may be opened.

**Process:** compute budget and run sizing, PR granularity and handoff economy follow [WORKFLOW_POLICY.md](WORKFLOW_POLICY.md) §3, §3a and §6. Lease: `scripts/lease.py` ([RESEARCH_LOCK.md](RESEARCH_LOCK.md)).

## Research Director handoff — PR #141 integrated (E4 results; later-pass review PASS); PR #142 opened (E5 design note, ESV Appendix A verbatim) (2026-12-13, morning, scheduled)

**Start audit:** previous lease `rd-claude-20261213T043933Z-fa6d7a941c1f` not live at acquire; main 12e028e matched its handoff; open PRs: #141 only (CI success on 9a1a9aa); no in-progress runs. Nothing to resume.

**PR #141 — reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/141#issuecomment-7669129178): **PASS**. Release assets re-downloaded, sha256 match; committed manifest byte-identical; all chunks pin d4457e0 / script 4c08daf0…; `--summarize` reproduced `summary.json` exactly; primary, secondary, controls (own Simpson integral, E = 3061.91), top gate and §9 descriptives recomputed from rows with independent code. Review edit 2d54a2a (value-blind): INCONCLUSIVE is due to location at the band edge, not spread; H_P primary prediction stated as not met; q₀.₉₅ bound 1.000011. CI success on 2d54a2a; squash-merged with expected-head guard → main **76cd888**.

**PR #142 (proposed, not reviewed)** — head 306e90f, doc only: E5 design note (path-level κ fitted at ℓ = 24 would pass D1(b) by construction, so require transport to ℓ′ = 32, T = 24, L = 80 without refitting; projected ≈ 9.4 GB peak RSS, probe required) and ESV Appendix A read verbatim via ar5iv (direct arXiv PDF fetch refused with PROVENANCE_REQUIRED; ar5iv link from a web search).

**Evidence level:** E4 = reviewed numerical observation (INCONCLUSIVE); E5 = design proposal; Appendix A = literature (verbatim fragments). Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:** sandbox 2 vCPU / 8 GB: < 1 CPU-min review recomputation and summary; GitHub-hosted CI only. No frozen job was runnable (E5 not designed/frozen), so sandbox cores were idle apart from the review. No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261213T083936Z-44f283ae48f8: start 2026-12-13T08:39:28Z, end 2026-12-13T08:56:12Z, duration 16 min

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

## Research Director handoff — PR #142 integrated (E5 design note; later-pass review PASS with addendum) (2026-12-13, midday, scheduled)

**Start audit:** previous lease `rd-claude-20261213T083936Z-44f283ae48f8` not live at acquire; main d437192 matched its handoff; open PRs: #142 only (CI success on 306e90f); no in-progress runs. Nothing to resume.

**PR #142 — reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/142#issuecomment-7672437991): **PASS**. κ and sub-band arithmetic, margin rule (T = 24, L = 80, band [16, 48]), N ≈ 153 600, bit-packed relation N²/8 ≈ 2.95 GB → ≈ 9.4 GB projected peak, antichain/pair scaling and the circularity argument checked. Finding fixed by review edit 3733234 (§5a, value-blind): with edges d̃ < ℓ and band [ℓ/2, 1.5ℓ], the ℓ′ = 32 transport keeps hop counts ≈ fixed, so it tests ℓ relative to discreteness, not hop number; FPP-reading prediction is DRIFTS-UP; a fixed-ℓ extended-band arm is proposed for hop dependence. CI success on 3733234; squash-merged with expected-head guard → main **9de7e9a**.

**Not re-verified:** ESV Appendix A verbatim quotes (ar5iv fetch refused with PROVENANCE_REQUIRED this session; no retry). Not used for sizing.

**Evidence level:** E5 = design proposal (reviewed); no seed drawn; gate 1 not passed; Issue #37 UNDECIDABLE.

**Why no prereg this session:** E5 needs an ℓ parameter in the script, an arm choice (§5a) and a hosted-runner memory probe (projected ≈ 9.4 GB > 8 GB sandbox); left as the next step rather than rushed.

**Compute:** sandbox 2 vCPU / 7.7 GiB: no experiment compute (review was arithmetic only); GitHub-hosted CI only. No frozen job was runnable, so sandbox cores were idle. No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261213T123951Z-cf7f3dd373d9: start 2026-12-13T12:39:43Z, end 2026-12-13T12:53:46Z, duration 14 min

## Research Director handoff — PR #141 integrated (E4 results; later-pass review PASS); PR #142 opened (E5 design note, ESV Appendix A verbatim) (2026-12-13, morning, scheduled)

**Start audit:** previous lease `rd-claude-20261213T043933Z-fa6d7a941c1f` not live at acquire; main 12e028e matched its handoff; open PRs: #141 only (CI success on 9a1a9aa); no in-progress runs. Nothing to resume.

**PR #141 — reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/141#issuecomment-7669129178): **PASS**. Release assets re-downloaded, sha256 match; committed manifest byte-identical; all chunks pin d4457e0 / script 4c08daf0…; `--summarize` reproduced `summary.json` exactly; primary, secondary, controls (own Simpson integral, E = 3061.91), top gate and §9 descriptives recomputed from rows with independent code. Review edit 2d54a2a (value-blind): INCONCLUSIVE is due to location at the band edge, not spread; H_P primary prediction stated as not met; q₀.₉₅ bound 1.000011. CI success on 2d54a2a; squash-merged with expected-head guard → main **76cd888**.

**PR #142 (proposed, not reviewed)** — head 306e90f, doc only: E5 design note (path-level κ fitted at ℓ = 24 would pass D1(b) by construction, so require transport to ℓ′ = 32, T = 24, L = 80 without refitting; projected ≈ 9.4 GB peak RSS, probe required) and ESV Appendix A read verbatim via ar5iv (direct arXiv PDF fetch refused with PROVENANCE_REQUIRED; ar5iv link from a web search).

**Evidence level:** E4 = reviewed numerical observation (INCONCLUSIVE); E5 = design proposal; Appendix A = literature (verbatim fragments). Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:** sandbox 2 vCPU / 8 GB: < 1 CPU-min review recomputation and summary; GitHub-hosted CI only. No frozen job was runnable (E5 not designed/frozen), so sandbox cores were idle apart from the review. No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261213T083936Z-44f283ae48f8: start 2026-12-13T08:39:28Z, end 2026-12-13T08:56:12Z, duration 16 min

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
