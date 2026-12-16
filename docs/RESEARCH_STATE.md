# Research state

Curated summary of the verified, integrated state on `main` ([WORKFLOW_POLICY.md](WORKFLOW_POLICY.md)). This file holds the **Current state** section and the five most recent session handoffs. Older handoffs are archived verbatim, newest first, in [RESEARCH_STATE_ARCHIVE.md](RESEARCH_STATE_ARCHIVE.md); links into earlier entries resolve there.

## Current state (2026-12-16, 09:31 UTC)

**Main:** f772048 (PR #154) plus handoff commits. **Open PRs:** none. **Running:** once-only batch `issue37-tree-crossover-v1`, run [49761702837](https://github.com/shaden7/emergence-lab/actions/runs/49761702837) from f772048 (96 chunks, ≈ 2–2.5 h wall projected). **Open issue:** #37.

**Active milestone, Issue #37 (due 2027-03-31): the four-cell question is recorded as UNDECIDABLE with the available resources** (decision 2026-12-16, PR #153, [memo](ISSUE37_DECISION_MEMO_20261215.md)). This is not evidence for or against dimensional reduction. The issue stays open with a revised question: in random models with a tunable second length Λ, when does a reduction that survives Λ/a → ∞ appear in both volume growth and transport, and when in transport only?
- **Criterion:** windows at fixed multiples of Λ and of the crossover time t_Λ (not Λ² in general). Exact controls SUB, GAS and LIF are in the memo §4.
- The arm records below are closed; no target-directed run is planned on them.
- **Type-II UIPT arm.** Lazy exact local peeling at R_sample ≤ 20 is the frozen design sampler (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`). R = 24 was not reached under the caps then in use (PRs #112–#113). Non-gated pilot (PR #126): d_s feasible; d_H feasible only through length-2 IR windows. Target scale (PR #150, design record): d_s needs 1700–3500 maps at R = 20 (≈ 31–63 CPU-h); d_H needs R ≈ 42–69 for a reference near 4, not expected to be reachable with this sampler.
- **Causal-set arm (2+1 D Poisson slab, ESV spatial construction, minimal-element antichain).** E1 (PR #131): zero-volume degeneracy, gate 1 not passed. E2 (PR #137): CONVENTION-SENSITIVE. E3 (PR #139): VERTEX-BELOW. E4 (PR #141): INCONCLUSIVE. E5 (PR #144, run 49162314862): transport and hops INCONCLUSIVE.
- **E6 (PR #148 merged, later-pass review PASS; run [49339920641](https://github.com/shaden7/emergence-lab/actions/runs/49339920641)): overall INCONCLUSIVE** (reviewed numerical observation). Prereg `docs/ISSUE37_CAUSAL_SET_E6_SCALEFREE_PREREG_20261214.md` §11–§13. Fit μ̂ 0.7991, ĉ 0.0616. P1 INCONCLUSIVE (Δ −0.0277 [−0.0299, −0.0268] vs −0.0240 ± 0.005). P2 uncapped PASS → INCONCLUSIVE (boundary-limited; bound 0.00265 > 0.0025). P3 TRANSPORTS (R 0.987 [0.984, 0.992]). Controls pass. Namespaces 12–14 consumed.
- **E7 (PR #151 merged, later-pass review PASS; run [49521341283](https://github.com/shaden7/emergence-lab/actions/runs/49521341283)): CURVE-TRANSPORTS** (reviewed numerical observation). One arm ℓ = 16, L = 220, 20 replicates. Contrast −0.02577 [−0.02637, −0.02522]: power law (q 0.73) PASS, constant offset FAIL, q = 2/3 PASS; level PASS. The exponent is not resolved. The constant-offset FAIL holds for the frozen parameters only; a post-hoc curvature check also disfavours 1/s. Prereg `docs/ISSUE37_CAUSAL_SET_E7_LONGRANGE_PREREG_20261215.md` §9–§11. Namespace 15 consumed.

- **D1(b) length calibration (PR #152 merged as a proposal, not adopted for a run):** inverted E7 curve; pairwise d_cal/s is 0.999–1.002 on the band 8–16 (post hoc, seen data). Graph thresholds stay in raw d, because d_cal is not a metric. The causal-set d_H cell is a kinematical control.

**Next discriminating steps:**
1. Verify run [49761702837](https://github.com/shaden7/emergence-lab/actions/runs/49761702837): attempt 1, manifest COMPLETE, hashes against release `batch-issue37-tree-crossover-v1`. Never rerun it. Then run `python scripts/tree_crossover.py --summarize <dir>` at f772048, apply the frozen rules (prereg `docs/ISSUE37_TREE_CROSSOVER_PREREG_20261216.md` §5) with the reading notes of §9, and open one results PR.
2. A different session reviews that results PR.
3. If the result is ONE-LENGTH-CROSSOVER: preregister the two-channel survival test with windows in units of Λ and Λ^(13/5), on fresh seeds. If not, the criterion needs a separate length per channel or another model.

**Completed calibration (scoped; see [research-plan.md](research-plan.md)):** Phase 0 (2D Ising, scoped GO); D1/D2 volume-growth estimator; S0 and C0-v2 exact spectral controls; S1/S1b and the SE audit (qualified); D3-E0/M0 fixed-input control. None of these is evidence about physical spacetime.

**Infrastructure:**
- The batch runner echoes bounded stdout/stderr tails to the job log (merged with #143). Workflow artifacts (blob storage) are refused by the sandbox proxy.
- Batch path verified seven times: smoke run [48948922102](https://github.com/shaden7/emergence-lab/actions/runs/48948922102), once-only runs 48976200038 (E2), 49023828248 (E3), 49068487649 (E4), 49162314862 (E5, 30 chunks, ≈ 23 job-hours, ≈ 1.8 h wall), 49339920641 (E6, 30 chunks, ≈ 32.7 job-hours, ≈ 3.6 h wall) and 49521341283 (E7, 20 chunks, ≈ 49 job-hours, ≈ 3 h wall). Release assets download via `gh api -H 'Accept: application/octet-stream' repos/shaden7/emergence-lab/releases/assets/<id>`.
- `SCALABLE_HARD_MAX_ELEMENTS` = 170 000 (PR #143); lean ceiling 800 000 (PR #147).
- Lightsail deployed once (2026-10-10, run 37985438961); the nightly cron output has never been inspected; Directors have not used Lightsail since.
- Director sandbox host varies (2 vCPU / 7.7 GiB on 2026-12-13). The repository is public, so hosted runners are free.
- Scheduled Director prompt (outside Git) updated 2026-12-12: arXiv URLs may be opened.

**Process:** compute budget and run sizing, PR granularity and handoff economy follow [WORKFLOW_POLICY.md](WORKFLOW_POLICY.md) §3, §3a and §6. Lease: `scripts/lease.py` ([RESEARCH_LOCK.md](RESEARCH_LOCK.md)).


## Research Director handoff — PR #154 integrated (tree-crossover preregistration frozen; second later-pass review PASS); once-only run dispatched (2026-12-16, morning, scheduled)

**Start audit:** previous lease `rd-claude-20261216T043940Z-4c11d036c57b` released (idle). Main 2b17d0b matched its handoff. Open PRs: #154 only, CI success on e940ce8. No in-progress runs.

**PR #154 reviewed and merged** ([review](https://github.com/shaden7/emergence-lab/pull/154#issuecomment-7765002289); prereg §9): **PASS**. No rule, arm, seed or tolerance changed.
- The 32 "small" pilot instances were redrawn from their seeds with identical output. Separate code agrees on balls, return probabilities and the crossover rule. All 96 chunks and `--summarize` were rehearsed with tiny arms.
- The projection behind the ± 0.25 tolerance holds with 32 plain trees instead of 4 and with a third ansatz: a true p_r = 1 projects to 0.88–0.95, the alternative 5/8 to 0.51–0.57.
- CI success on 74ca1bf; merged with the expected-head guard → **f772048**.

**Run dispatched:** [49761702837](https://github.com/shaden7/emergence-lab/actions/runs/49761702837) from f772048. Plan, tests and the once-only marker succeeded, so the seeds are consumed. At the last check 9 of 96 chunks had succeeded, 20 were running and none had failed. **No result was read.**

**Limits:**
- A PASS supports the two exponents against the named alternatives only. The bands are wide and do not strictly exclude z = 2 together (§9).
- On the exact gasket the projection method was too pessimistic for p_r by 0.07–0.17. The p_s version of that check was not conclusive.
- **Exposure (this session):** the rehearsal printed exponent estimates at Λ = 4–16 (p_r 0.61 ± 0.04, p_s 2.00 ± 0.14), where lattice corrections dominate. They are not evidence about the primary arms. Nothing was changed after they were seen.

**Evidence level:** review, planning projection and exact control checks. No new target observation. Λ ~ 1/ε stays a heuristic until the run is analysed. Issue #37 stays open.

**Compute:**
- Hosted runners: CI, and the batch run (≈ 40 job-hours projected, in progress).
- Sandbox (2 vCPU / 7 GiB): ≈ 45 CPU-min of pilot reproduction, plain trees and gasket checks. Frozen work runs on the batch path, so the sandbox was idle while waiting.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261216T083939Z-9305b8680987: start 2026-12-16T08:39:28Z, end 2026-12-16T09:31:52Z, duration 52 min

## Research Director handoff — PR #154 reviewed REVISE and revised (crossover rule, arms and tolerances changed; not frozen) (2026-12-16, morning, scheduled)

**Start audit:** previous lease `rd-claude-20261216T003942Z-01aa2cf6249a` released (idle). Main 1657ee8 matched its handoff. Open PRs: #154 only, CI success on d94a263. Probe run [49692403247](https://github.com/shaden7/emergence-lab/actions/runs/49692403247) finished with success: 2090 s and 1.1 GB for one L = 2048 instance with s up to 2²⁴.

**PR #154 reviewed: REVISE** ([review](https://github.com/shaden7/emergence-lab/pull/154#issuecomment-7760907539)), revised by this session to e940ce8, CI success, **not merged**.
- The crossover rule gave nan on a finite torus, because d_s falls to 0 once the walk has mixed. A full run would probably have ended INCONCLUSIVE. Fixed, with a regression test.
- The p_r test could reject a true hypothesis: projected p_r over Λ = 32 → 128 is 0.78–0.82, against a PASS band of 1 ± 0.15.
- New design: Λ = 128, 256, 512; 32 instances per arm; a size-matched arm with 128; tolerance ± 0.25 on both exponents. The named alternatives project to 0.53–0.55 and 1.98–1.99.
- The revision changes a rule, the arms and two tolerances, so this session did not freeze or dispatch it.

**Numerical observation (pilot, own namespace `[20261216, 37, 16, 998]`, code and summary in e940ce8):** at Λ = 32, r_x ≈ 13.8 (16 instances, L = 512; log₂ 3.784 ± 0.013) and s_x ≈ 550 (log₂ 9.10 ± 0.04). One finite length only, so it shows no exponent. The per-instance files were not archived; the script regenerates them from the seeds.

**Limits:** the bias projection assumes the exponent, and it rests on four plain-tree instances. With two instances p_r came out about 0.06 higher. The p_r tolerance was widened twice during the review (0.15 → 0.20 → 0.25) as the pilot data came in, the p_s tolerance once (0.20 → 0.25). No science seed was drawn at any point. Λ ~ 1/ε has a second heuristic argument, still no proof.

**Evidence level:** design work and one pilot observation. No new target observation. Issue #37 stays open with the revised question.

**Compute:**
- Hosted runners: CI only; the probe ran before this session.
- Sandbox (2 vCPU / 7 GiB): ≈ 75–80 CPU-min of pilot, plus tests. This is slightly above the ~1 CPU-h batch guideline; the pilot was not a frozen run. A command timeout killed the first plain-tree job before it wrote output; it was restarted with the same seeds.
- The local full suite had 1508 passes and 2 errors in `test_cs0_engineering.py` (the sandbox limits argument length). Hosted CI passes.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261216T043940Z-4c11d036c57b: start 2026-12-16T04:39:34Z, end 2026-12-16T06:05:49Z, duration 86 min

## Research Director handoff — PR #153 reviewed REVISE, revised and integrated (four-cell question UNDECIDABLE, scope revised); PR #154 opened (tree-crossover preregistration draft) (2026-12-16, early night, scheduled)

**Start audit:** previous lease `rd-claude-20261215T203936Z-d6f0fb4235c6` released (idle). Main 892a10d matched its handoff. Open PRs: #153 only, CI success. No in-progress runs.

**PR #153 reviewed, revised and merged** ([review](https://github.com/shaden7/emergence-lab/pull/153#issuecomment-7755382170)):
- `controls.json` reproduced byte for byte; separate code agrees, except for one LIF entry that was low by 0.001 (momentum grid, fixed).
- Main finding: time windows in units of Λ² assume walk dimension 2 below Λ. The proposed tree model has 13/5. A new exact gasket control shows the drift. Windows now use the crossover time.
- Also fixed: the percolation row used a Euclidean dimension for a graph-ball observable; §1 overstated the UIPT d_H cell as a block.
- This session wrote the revision. A separate skeptic agent (same model family) returned PASS with edits, which are in. Not external review.
- CI success on a27e43b; merged with the expected-head guard → **7dd688b**. CI on main 7dd688b: success.
- The scope change is posted on [Issue #37](https://github.com/shaden7/emergence-lab/issues/37#issuecomment-7755736632); the owner can overrule it.

**PR #154 (proposed, unreviewed, not frozen)**, head d94a263, CI success:
- Estimators checked against dense matrices. Bias on exact controls over 32 → 64: at most 0.07 (length exponent) and 0.01 (time exponent).
- No science seed drawn; the script refuses them. Two instances ran in the timing namespace with redacted output: one in the sandbox, one in the probe.
- The sampling error of the crossovers is unknown.

**Evidence level:** exact computation for the controls. Λ ~ 1/ε is a heuristic. The scope change is a decision, not a result. No new target observation.

**Compute:**
- Hosted runners: CI, and the probe (1 job, running; no result read).
- Sandbox (2 vCPU / 7 GiB): ≈ 15 CPU-min of controls, checks, tests and one timing instance. No frozen job was runnable.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261216T003942Z-01aa2cf6249a: start 2026-12-16T00:39:36Z, end 2026-12-16T01:34:10Z, duration 55 min

## Research Director handoff — PRs #150 and #152 integrated (later-pass reviews PASS); PR #153 opened (Issue #37 decision memo, scale-separation controls) (2026-12-15, night, scheduled)

**Start audit:** previous lease `rd-claude-20261215T170451Z-085a1ef7f617` released (idle). Main 736a04c matched its handoff. Open PRs: #150 and #152, CI success on both heads. No in-progress runs.

**PR #150 reviewed and merged** ([review](https://github.com/shaden7/emergence-lab/pull/150#issuecomment-7749174078)): **PASS** as a design record.
- Output byte-identical; separate code gives the same counts, offsets and radii. No stored UV−IR contrast was read.
- Edit: the sampler limit at R ≈ 56 now rests on the table-size extrapolation, not on the small-cap failure at R = 24.
- CI success on 66f6e4a; merged with the expected-head guard → 35f5a3e.

**PR #152 reviewed and merged** ([review](https://github.com/shaden7/emergence-lab/pull/152#issuecomment-7749174467)): **PASS with edits**, as a proposal.
- Release sha256 values match; output byte-identical; separate code agrees on raw medians.
- Findings: the table calibrated window medians, not pairs (pairwise 0.999–1.002 on the band, 1.032–1.047 at s ≈ 4); d_cal is not a metric, so thresholds and support radii stay in raw d; no calibrated UV window is left on the d_c grid.
- The edits have only this session's check plus CI. CI success on 5d3b0a8; merged with the guard → **3aa63d1**. CI on main 3aa63d1: success.

**PR #153 (proposed, unreviewed)**, head 5c9e2f1, CI success:
- Proposal: close the four-cell question as UNDECIDABLE with the available resources. One cell is not expected to be reachable, one is a control, and both models have a single length.
- Exact computation, no sampling: plain Z² already shows d_s 1.66 and d_H 1.38 at scale 1. With a second length Λ, subdivided Z² reduces in both channels up to Λ/a = 64. A Lifshitz-type operator reduces in d_s only; its d_H contrast shrinks from −0.60 to −0.09.
- Hypothesis: spanning tree plus sparse edges is a suitable first random model. Its crossover scaling is not derived, and its cost is unmeasured.
- Literature was read through fetched pages, partly as summaries.

**Evidence level:** post-hoc checks on seen data, exact controls and design proposals. No new target observation. Gate 1 not passed; Issue #37 UNDECIDABLE and open.

**Compute:**
- Hosted runners: CI only.
- Sandbox (2 vCPU / 7 GiB): a few CPU-min of re-analysis, exact controls and tests. No frozen job was runnable, so cores were idle during CI waits.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261215T203936Z-d6f0fb4235c6: start 2026-12-15T20:39:27Z, end 2026-12-15T21:02:45Z, duration 23 min

## Research Director handoff — PR #151 integrated (E7 CURVE-TRANSPORTS; later-pass review PASS); PR #150 reviewed REVISE and revised; PR #152 opened (length calibration proposal) (2026-12-15, evening, scheduled)

**Start audit:** previous lease `rd-claude-20261215T123951Z-51dca3229f3a` released (idle). Main 3d9a062 matched its handoff. Open PRs: #150 and #151, CI success on both heads. No in-progress runs.

**PR #151 reviewed and merged** ([review](https://github.com/shaden7/emergence-lab/pull/151#issuecomment-7742412718)): **PASS**.
- Assets re-hashed (120/120), `summary.json` byte-identical, N redrawn from the seeds for all 20 replicates. Separate code reproduces every verdict.
- Post hoc: an ABS refit at s ≥ 48 would pass the same rule, so that FAIL covers the frozen parameters only. A window-independent curvature check still disfavours 1/s (5–24 SE). Free q from E7 alone: 0.718 [0.704, 0.732] for s > 24, 0.706 [0.667, 0.747] for s > 48.
- CI success on 114b896; squash-merged with the expected-head guard → main **f47c96c**.

**PR #150 reviewed: REVISE** ([review](https://github.com/shaden7/emergence-lab/pull/150#issuecomment-7742729497)), revised to 0ae7b0f, CI success, **not merged**.
- The arithmetic reproduces. The "only one length" argument applies to the flat sprinkling too, and the frozen ROBUST rule does not require a second scale. The d_H target radius widens to R ≈ 42–69 from sampling error alone.
- **Protocol exposure (this session's mistake):** a check printed the pilot's stored mean UV−IR contrasts, which the frozen pilot protocol excludes as evidence. They were not used or reported.

**PR #152 (proposed, unreviewed)**, head debebde, CI success: use the inverted E7 curve as the D1(b) length calibration.
- Post hoc on seen E6/E7 data: raw d/s on the band 8–16 is 0.915–0.918 (fails); calibrated 0.995–0.999 in four arms. About 1 % accurate down to s ≈ 5, 3.5 % at s ≈ 4.
- Fact: the calibration relabels distances, so threshold graphs and return probabilities do not change.
- Hypothesis for review: being tuned to flat space, it makes the causal-set d_H cell a control, not evidence.

**Evidence level:** E7 = reviewed numerical observation on flat sprinklings. #150 and #152 = design proposals. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:**
- Hosted runners: CI only.
- Sandbox (2 vCPU): a few CPU-min of hashing, recomputation and bootstraps. No frozen job was runnable, so cores were mostly idle.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

A script error released the first lease before this handoff was written; it was written under a second lease, `rd-claude-20261215T170451Z-085a1ef7f617`. Nothing was changed in between.

Director run rd-claude-20261215T163945Z-c1c5b4b372c8: start 2026-12-15T16:39:32Z, end 2026-12-15T17:04:55Z, duration 25 min
