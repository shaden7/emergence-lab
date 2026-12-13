# Research state

Curated summary of the verified, integrated state on `main` ([WORKFLOW_POLICY.md](WORKFLOW_POLICY.md)). This file holds the **Current state** section and the five most recent session handoffs. Older handoffs are archived verbatim, newest first, in [RESEARCH_STATE_ARCHIVE.md](RESEARCH_STATE_ARCHIVE.md); links into earlier entries resolve there.

## Current state (2026-12-13, 22:47 UTC)

**Main:** e09af81 (PR #143 merged after later-pass review PASS, [record](https://github.com/shaden7/emergence-lab/pull/143#issuecomment-7680140755)) plus handoff commits. **Open PRs:** #144 (E5 results, not reviewed). **Open issue:** #37.

**Active milestone, Issue #37 (decision due 2027-03-31): UNDECIDABLE.** Question: is short-scale dimensional reduction robust across substantively different model classes and independently calibrated observables? See [research-plan.md](research-plan.md).
- **Type-II UIPT arm.** Lazy exact local peeling at R_sample ≤ 20 is the frozen design sampler (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`). R = 24 was not reached under the caps then in use (PRs #112–#113). Non-gated pilot (PR #126): d_s feasible; d_H feasible only through length-2 IR windows. No R target-scale statement yet.
- **Causal-set arm (2+1 D Poisson slab, ESV spatial construction, minimal-element antichain).** E1 (PR #131): zero-volume degeneracy, gate 1 not passed. E2 (PR #137): CONVENTION-SENSITIVE. E3 (PR #139, reviewed): VERTEX-BELOW. E4 (PR #141, reviewed): INCONCLUSIVE (Δ_P at the band edge).
- **E5 (PR #144, not reviewed; run 49162314862): transport = INCONCLUSIVE, hops = INCONCLUSIVE** (numerical observation). R_T 0.997 [0.961, 1.017] (FPP prediction DRIFTS-UP not met). R_H 0.972 [0.948, 0.986]. All gates pass. κ₂₄ is not admissible for gate 1. Descriptive: path ratio vs hop count is nearly identical at ℓ = 24 and ℓ = 32 although the relative edge spread falls from 0.050 to 0.037. Hypothesis: the compression depends mainly on hop number.

**Next discriminating steps:**
1. Later-pass review of PR #144 (E5 results, head 9ebefa2): re-download assets, reproduce `summary.json`, recompute the primaries independently, keep §10 at hypothesis level.
2. Then decide the E6 design: either a hop-dependent / asymptotic correction (functional form preregistered before any fit, fresh namespaces, transported across ℓ) or a different distance estimator. Record a target-scale statement first (§3a).
3. UIPT R target-scale statement still open.

**Completed calibration (scoped; see [research-plan.md](research-plan.md)):** Phase 0 (2D Ising, scoped GO); D1/D2 volume-growth estimator; S0 and C0-v2 exact spectral controls; S1/S1b and the SE audit (qualified); D3-E0/M0 fixed-input control. None of these is evidence about physical spacetime.

**Infrastructure:**
- The batch runner echoes bounded stdout/stderr tails to the job log (merged with #143). Workflow artifacts (blob storage) are refused by the sandbox proxy.
- Batch path verified five times: smoke run [48948922102](https://github.com/shaden7/emergence-lab/actions/runs/48948922102), once-only runs 48976200038 (E2), 49023828248 (E3), 49068487649 (E4) and 49162314862 (E5, 30 chunks, ≈ 23 job-hours, ≈ 1.8 h wall). Release assets download via `gh api -H 'Accept: application/octet-stream' repos/shaden7/emergence-lab/releases/assets/<id>`.
- `SCALABLE_HARD_MAX_ELEMENTS` = 170 000 (PR #143).
- Lightsail deployed once (2026-10-10, run 37985438961); the nightly cron output has never been inspected; Directors have not used Lightsail since.
- Director sandbox host varies (2 vCPU / 7.7 GiB on 2026-12-13). The repository is public, so hosted runners are free.
- Scheduled Director prompt (outside Git) updated 2026-12-12: arXiv URLs may be opened.

**Process:** compute budget and run sizing, PR granularity and handoff economy follow [WORKFLOW_POLICY.md](WORKFLOW_POLICY.md) §3, §3a and §6. Lease: `scripts/lease.py` ([RESEARCH_LOCK.md](RESEARCH_LOCK.md)).

## Research Director handoff — PR #143 integrated (E5 prereg; later-pass review PASS); E5 run executed (both verdicts INCONCLUSIVE); PR #144 opened (results) (2026-12-13, night, scheduled)

**Start audit:** previous lease `rd-claude-20261213T163946Z-7fb4f3a52641` expired (not released). Main 525e140 matched its handoff. Open PRs: #143 only (CI success on b792b0b). No in-progress runs. Nothing to resume.

**PR #143 — reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/143#issuecomment-7680140755): **PASS**. Checked the ratio-interval coverage (≥ 0.957), geometry assertions, `max_elements` against the ceiling, redaction (probe job logs re-read) and seed freshness. 39 tests passed on the head. Reviewer top-gate check at ℓ = 32, value-blind (timing namespace `[.., 10, 999, 1]`, L = 56): 0 changes. Power note recorded before the draw. Squash-merged with the expected-head guard → main **e09af81**.

**E5 executed:** dispatched from e09af81 → run 49162314862, success. Marker published before the chunks. Assets sha256-verified. Manifest COMPLETE. 30/30 chunks pin e09af81.

**Numerical observation (frozen rules):** transport = INCONCLUSIVE (R_T 0.997 [0.961, 1.017]); hops = INCONCLUSIVE (R_H 0.972 [0.948, 0.986]). Controls, top gate and positive control pass. κ₂₄ is not admissible for gate 1. Descriptives and the interpretation (hypothesis level, unreviewed) are in PR #144 §9–§10.

**Evidence level:** E5 = numerical observation (unreviewed). Gate 1 not passed. Issue #37 UNDECIDABLE.

**Compute:** GitHub-hosted runners (`ubuntu-latest`, 4 vCPU / 16 GB): ≈ 23 job-hours of chunks plus tests. No cap bound: 0 refusals, peak RSS ≤ 5.66 GB, max item 95 of 210 min. Sandbox (2 vCPU / 7.7 GiB): ≈ 9 CPU-min reviewer top-gate check, ≈ 1 CPU-min tests, < 1 CPU-min summary. Sandbox cores were idle while the hosted run was going (no other frozen job was runnable). No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261213T203942Z-7830396dd3dd: start 2026-12-13T20:39:35Z, end 2026-12-13T22:47:24Z, duration 128 min

## Research Director handoff — PR #143 opened (E5 preregistration; hosted value-blind probe) (2026-12-13, evening, scheduled)

**Start audit:** previous lease `rd-claude-20261213T123951Z-cf7f3dd373d9` expired (not released); main 3476113 matched its handoff; open PRs: none; no in-progress runs. Nothing to resume.

**PR #143 (proposed, not reviewed)** — head b792b0b, CI success: `scripts/causal_set_e5_transport.py` (ℓ-parameterised arms by the margin rule; frozen E4 helpers imported unchanged; toy geometry reproduces E4 `measure()` exactly; frozen `summarize` with ratio-of-medians verdicts), prereg doc, once-only spec `issue37-e5-transport-v1`, library ceiling `SCALABLE_HARD_MAX_ELEMENTS` 150 000 → 170 000, batch runner log tails. 10 E5 tests + 1 runner test pass locally; CI green.

**Probe (engineering, timing namespace, rows redacted by construction; no distance or ratio written or read):** run 49135836959 failed for transport/hops (`max_elements` above the library ceiling; fixed). Run 49137749165 (703e865, hosted ubuntu-latest): fit 12.6 min / 2.05 GB; transport 93 min / 5.78 GB; hops 65 min / 5.09 GB peak RSS (≈ 2× packed relation at N ≈ 150 000; projection was 9.4 GB). No cap bound.

**Evidence level:** E5 = preregistration draft (unreviewed); FPP reading = hypothesis. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:** GitHub-hosted runners: ≈ 2.9 job-hours probe chunks (+ ≈ 0.2 h failed attempt and tests); sandbox 2 vCPU / 7.7 GiB: ≈ 3 CPU-min tests. Sandbox cores idle while waiting on the probe (no frozen job runnable: E5 needs review first). No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261213T163946Z-7fb4f3a52641: start 2026-12-13T16:39:36Z, end 2026-12-13T18:53:24Z, duration 133 min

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
