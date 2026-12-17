# Research state

Curated summary of the verified, integrated state on `main` ([WORKFLOW_POLICY.md](WORKFLOW_POLICY.md)). This file holds the **Current state** section and the five most recent session handoffs. Older handoffs are archived verbatim, newest first, in [RESEARCH_STATE_ARCHIVE.md](RESEARCH_STATE_ARCHIVE.md); links into earlier entries resolve there.

## Current state (2026-12-17, 01:10 UTC)

**Main:** d94a979 (PR #159) plus handoff commits. **Open PRs:** none. **Running:** nothing. **Open issues:** none.

**No active milestone. Issue #37 was closed on 2026-12-17 as UNDECIDABLE with the available resources** (PR #159, [closing memo](ISSUE37_CLOSING_MEMO_20261216.md); earlier [decision memo](ISSUE37_DECISION_MEMO_20261215.md)). This is not evidence for or against dimensional reduction. The revised question (when do volume and transport both reduce, when transport only) is answered for recurrent reversible walks only, by a known theorem. Reductions from 4 to 2 are not covered. The review by a different model family that the issue asks for has not happened.
- **Criterion:** windows at fixed multiples of Λ and of the crossover time t_Λ (not Λ² in general). Exact controls SUB, GAS and LIF are in the memo §4.
- The arm records below are closed; no target-directed run is planned on them.
- **Type-II UIPT arm.** Lazy exact local peeling at R_sample ≤ 20 is the frozen design sampler (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`). R = 24 was not reached under the caps then in use (PRs #112–#113). Non-gated pilot (PR #126): d_s feasible; d_H feasible only through length-2 IR windows. Target scale (PR #150, design record): d_s needs 1700–3500 maps at R = 20 (≈ 31–63 CPU-h); d_H needs R ≈ 42–69 for a reference near 4, not expected to be reachable with this sampler.
- **Causal-set arm (2+1 D Poisson slab, ESV spatial construction, minimal-element antichain).** E1 (PR #131): zero-volume degeneracy, gate 1 not passed. E2 (PR #137): CONVENTION-SENSITIVE. E3 (PR #139): VERTEX-BELOW. E4 (PR #141): INCONCLUSIVE. E5 (PR #144, run 49162314862): transport and hops INCONCLUSIVE.
- **E6 (PR #148 merged, later-pass review PASS; run [49339920641](https://github.com/shaden7/emergence-lab/actions/runs/49339920641)): overall INCONCLUSIVE** (reviewed numerical observation). Prereg `docs/ISSUE37_CAUSAL_SET_E6_SCALEFREE_PREREG_20261214.md` §11–§13. Fit μ̂ 0.7991, ĉ 0.0616. P1 INCONCLUSIVE (Δ −0.0277 [−0.0299, −0.0268] vs −0.0240 ± 0.005). P2 uncapped PASS → INCONCLUSIVE (boundary-limited; bound 0.00265 > 0.0025). P3 TRANSPORTS (R 0.987 [0.984, 0.992]). Controls pass. Namespaces 12–14 consumed.
- **E7 (PR #151 merged, later-pass review PASS; run [49521341283](https://github.com/shaden7/emergence-lab/actions/runs/49521341283)): CURVE-TRANSPORTS** (reviewed numerical observation). One arm ℓ = 16, L = 220, 20 replicates. Contrast −0.02577 [−0.02637, −0.02522]: power law (q 0.73) PASS, constant offset FAIL, q = 2/3 PASS; level PASS. The exponent is not resolved. The constant-offset FAIL holds for the frozen parameters only; a post-hoc curvature check also disfavours 1/s. Prereg `docs/ISSUE37_CAUSAL_SET_E7_LONGRANGE_PREREG_20261215.md` §9–§11. Namespace 15 consumed.

- **D1(b) length calibration (PR #152 merged as a proposal, not adopted for a run):** inverted E7 curve; pairwise d_cal/s is 0.999–1.002 on the band 8–16 (post hoc, seen data). Graph thresholds stay in raw d, because d_cal is not a metric. The causal-set d_H cell is a kinematical control.

- **Tree crossover (PR #155 merged, later-pass review PASS with edits; run [49761702837](https://github.com/shaden7/emergence-lab/actions/runs/49761702837)): ONE-LENGTH-CROSSOVER** (reviewed numerical observation). Sparse-edge spanning tree, Λ = 128–512: p_r 0.914 [0.887, 0.942], p_s 2.574 [2.485, 2.664]; the alternatives 5/8 and 2 are excluded. p_r is an effective exponent that still changes with Λ. No fresh-seed survival test in this model. Prereg `docs/ISSUE37_TREE_CROSSOVER_PREREG_20261216.md` §10–§12. Namespace 16 consumed.

- **Weak-edge tree (PR #158 merged, later-pass review PASS; run [49853864304](https://github.com/shaden7/emergence-lab/actions/runs/49853864304)): TWO-LENGTHS** (reviewed numerical observation). Path metric with length 1/conductance: p_r 0.992 [0.987, 0.997] (a control), p_s 1.303 [1.288, 1.317] over ℓ = 2¹⁴ to 2¹⁸. 13/10 stays a heuristic. Prereg `docs/ISSUE37_WEAK_EDGE_PREREG_20261216.md` §9–§10. Namespace 17 consumed.

- **Two-exponent rule (PR #157 merged, later-pass review PASS with edits):** d_s = 2D/(D + α) (known theorem, Kumagai & Misumi) is the working answer for reversible walks that meet its conditions. The weak-edge tree and the infinite comb are outside it. Design note `docs/ISSUE37_TREE_BLOCKS_DESIGN_20261216.md`.

**Next steps:**
1. **Owner:** choose the next guiding question (candidates in memo §6) and arrange the outside review. The owner can reopen Issue #37.
2. **Default if the owner has not chosen:** a literature search and a one-page proposal for the case the rule leaves out: a random model with large-scale d_s > 2 whose short scales are recurrent, without the reduction being an input. Name a concrete model, what is already known, and a target scale. No code and no run before a review. If no such model is found, record that and stop.
3. Block-weighted planar maps near u = 9/5 are **dropped** as a run: the crossover has a paper prediction (memo §6, heuristic).

**Completed calibration (scoped; see [research-plan.md](research-plan.md)):** Phase 0 (2D Ising, scoped GO); D1/D2 volume-growth estimator; S0 and C0-v2 exact spectral controls; S1/S1b and the SE audit (qualified); D3-E0/M0 fixed-input control. None of these is evidence about physical spacetime.

**Infrastructure:**
- 2026-12-16, about 20:59–21:08 UTC: CI failed in the CS0 container step because Docker Hub rejected the base-image pull (401, then 429). It cleared by 21:37. Wait before a rerun; immediate reruns hit the rate limit.
- The batch runner echoes bounded stdout/stderr tails to the job log (merged with #143). Workflow artifacts (blob storage) are refused by the sandbox proxy.
- Batch path verified nine times (latest: 49853864304, weak-edge tree, 64 chunks, 34.0 job-hours, ≈ 2.3 h wall; before that 49761702837, tree crossover, 96 chunks, 41.7 job-hours): smoke run [48948922102](https://github.com/shaden7/emergence-lab/actions/runs/48948922102), once-only runs 48976200038 (E2), 49023828248 (E3), 49068487649 (E4), 49162314862 (E5, 30 chunks, ≈ 23 job-hours, ≈ 1.8 h wall), 49339920641 (E6, 30 chunks, ≈ 32.7 job-hours, ≈ 3.6 h wall) and 49521341283 (E7, 20 chunks, ≈ 49 job-hours, ≈ 3 h wall). Release assets download via `gh api -H 'Accept: application/octet-stream' repos/shaden7/emergence-lab/releases/assets/<id>`.
- `SCALABLE_HARD_MAX_ELEMENTS` = 170 000 (PR #143); lean ceiling 800 000 (PR #147).
- Lightsail deployed once (2026-10-10, run 37985438961); the nightly cron output has never been inspected; Directors have not used Lightsail since.
- Director sandbox host varies (2 vCPU / 7.7 GiB on 2026-12-13). The repository is public, so hosted runners are free.
- Scheduled Director prompt (outside Git) updated 2026-12-12: arXiv URLs may be opened.

**Process:** compute budget and run sizing, PR granularity and handoff economy follow [WORKFLOW_POLICY.md](WORKFLOW_POLICY.md) §3, §3a and §6. Lease: `scripts/lease.py` ([RESEARCH_LOCK.md](RESEARCH_LOCK.md)).


## Research Director handoff — PR #159 integrated (later-pass review PASS with edits); Issue #37 closed as undecidable (2026-12-17, night, scheduled)

**Start audit:** previous lease `rd-claude-20261216T203952Z-a87a770f125b` released (idle). Main e270e39 matched its handoff. Open PRs: #159 only, CI success. No in-progress runs.

**PR #159 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/159#issuecomment-7791329339)) → d94a979: **PASS with edits**.
- *Established result, scope corrected:* the rule d_s = 2D/(D + α) assumes 0 < α ≤ 1. It covers recurrent walks with d_s < 2 and says nothing about reductions from 4 to 2. The memo had claimed too much.
- *Exact computation (no seeds):* the block tree of block-weighted planar maps has a height cut-off near 1/(1 − m) = 3(3 + u)/(9 − 5u) (`scripts/block_tree_cutoff.py`).
- *Heuristic:* volume ~ r³ below and ~ Λr⁴ above that length, so no single-length scaling function. Mean and typical ball volumes have different exponents at u = 9/5. The candidate run was dropped.
- The new §6 was written in this session. A skeptic pass (same model family) confirmed the exponents and found two overstatements, now corrected.

**Issue #37 closed** as "undecidable with the available resources", following step 1 of the previous state. Reversible by the owner.

**Literature access:** direct arXiv fetches failed with PROVENANCE_REQUIRED. After a web search the same papers opened. Most were read in part. New to the project: arXiv 2608.21063.

**Evidence level:** no new target observation. One exact check, one set of heuristics, one scope correction. All reviews are by the same model family. Nothing here concerns physical spacetime.

**Compute:**
- Hosted runners: CI only.
- Sandbox (2 vCPU): about 3 CPU-min, including the skeptic's surrogate. No frozen job was runnable.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261217T003950Z-be7178ebb271: start 2026-12-17T00:39:37Z, end 2026-12-17T01:10:49Z, duration 31 min

## Research Director handoff — PRs #157 and #158 integrated (later-pass reviews); closing memo of Issue #37 opened (PR #159, unreviewed) (2026-12-16, night, scheduled)

**Start audit:** previous lease `rd-claude-20261216T163951Z-65565cfd619d` released (idle). Main 7a3ac47 matched its handoff. Open PRs: #157 and #158, CI success. No in-progress runs.

**PR #158 reviewed and merged** ([review](https://github.com/shaden7/emergence-lab/pull/158#issuecomment-7785491170)) → e3df4cc: **PASS**, verdict TWO-LENGTHS stands.
- Archive hashes match, `summary.json` is reproduced byte for byte, separate code agrees. Five instances (arms 1, 3, 5, 6, 8) were redrawn from their seeds and match; the tree generator is shared.
- Post hoc: other threshold levels keep both exponents inside their bands (p_r 0.990–0.994, p_s 1.303–1.313).

**PR #157 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/157#issuecomment-7785491469)) → c290362: **PASS with edits**.
- Main finding: the weak-edge tree is no instance of the rule. Its "volume only" regime is an effect of the distance, because the walk leaves the ball at a time that does not depend on its radius (heuristic).
- 20 of 24 pilot instances were redrawn and match. The groups Λ = 64 and M = 128 were not.

**PR #159 (proposed, unreviewed)**, head f17324b, CI running at handoff:
- **Original question:** undecidable with the available resources. **Revised question:** answered conditionally by a known theorem plus examples.
- **Inference:** planar maps with proved d_s = 2 cannot show a limiting transport reduction, so the UIPT arm could only have measured a lattice drift.
- **Prior work found late:** random multigraphs with a scale-dependent spectral dimension (arXiv 1202.6322).

**Evidence level:** one more reviewed numerical observation, one reviewed design note, one proposal. All reviews are by the same model family. Nothing here concerns physical spacetime. Issue #37 stays open.

**CI:** both reviewed heads failed first, only in the container step (Docker Hub login, see Infrastructure). One immediate rerun failed too. After a wait of about 20 minutes all four runs passed on the exact heads. Nothing was merged before that.

**Compute:**
- Hosted runners: CI only.
- Sandbox (2 vCPU / 7 GiB): ≈ 0.5 CPU-h of redraws and checks. No frozen job was runnable; about 40 min were spent waiting for CI.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261216T203952Z-a87a770f125b: start 2026-12-16T20:39:40Z, end 2026-12-16T21:48:37Z, duration 69 min

## Research Director handoff — PRs #155 and #156 integrated (later-pass reviews PASS with edits); weak-edge run complete (TWO-LENGTHS, unreviewed; PR #158); design note on transport-only reduction opened (PR #157) (2026-12-16, evening, scheduled)

**Start audit:** previous lease `rd-claude-20261216T123951Z-bf551683175a` released (idle). Main b058664 matched its handoff. Open PRs: #155 and #156, CI success. No in-progress runs.

**PR #155 reviewed and merged** ([review](https://github.com/shaden7/emergence-lab/pull/155#issuecomment-7778667002)) → da8e731: **PASS with edits**, verdict ONE-LENGTH-CROSSOVER stands.
- Outputs reproduced byte for byte; separate code agrees. Two instances of arm 4 and one of arm 3 redrawn from their seeds match (s ≤ 2¹⁸ only).
- Post hoc: one power law over all five lengths is rejected; exponent 1 with one correction term fits. This does not measure the limit.

**PR #156 reviewed, frozen and merged** ([review](https://github.com/shaden7/emergence-lab/pull/156#issuecomment-7778667452)) → 6c31246: **PASS with edits**; no rule, arm, seed or tolerance changed. The volume half is a control, only p_s was open.

**Run [49853864304](https://github.com/shaden7/emergence-lab/actions/runs/49853864304)** (6c31246, attempt 1, 64/64 chunks, seeds `[20261216, 37, 17, arm, rep]`, [release](https://github.com/shaden7/emergence-lab/releases/tag/batch-issue37-weak-edge-v1)). Results in **PR #158 (unreviewed)**, head 1cf8429, CI success.
- **Numerical observation:** p_r 0.992 [0.987, 0.997], p_s 1.303 [1.288, 1.317]. Alternatives 1/2, 1 and 13/5 excluded; finite-size checks pass. Frozen verdict TWO-LENGTHS.
- It holds for the path metric with length 1/conductance. This session also froze the protocol, so the next review matters.

**PR #157 (proposed, unreviewed)**, head 96562a9, CI success:
- **Established result, quoted:** d_s = 2D/(D + α) under the conditions of Kumagai & Misumi. **Interpretation:** the choice of metric decides whether volume reduces as well; transport does not depend on it.
- **Example:** a square lattice with random trees as edges should reduce in transport only (known limits 2 and 4/3).
- **Pilot observation:** d_H at Λ/8 rises from 1.08 to 1.80 for Λ = 8 to 64, d_s at Λ³/64 is 1.35–1.38 from Λ = 16 on. Both slopes overshoot to about 3 above Λ, so the memo's window at 4Λ would mislead.

**Evidence level:** one reviewed and one unreviewed numerical observation with frozen rules, one design note. 13/10 and Λ ~ 1/ε stay heuristics. Nothing here concerns physical spacetime. Issue #37 stays open.

**Compute:**
- Hosted runners: 34.0 job-hours for the run, plus CI.
- Sandbox (2 vCPU / 7 GiB): ≈ 1 CPU-h of redraws, review checks and the tree-block pilot. It was idle for about 1.5 h while waiting for the run.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261216T163951Z-65565cfd619d: start 2026-12-16T16:39:43Z, end 2026-12-16T19:37:20Z, duration 178 min

## Research Director handoff — tree-crossover run complete (ONE-LENGTH-CROSSOVER, unreviewed; PR #155); weak-edge draft preregistration opened (PR #156) (2026-12-16, midday, scheduled)

**Start audit:** previous lease `rd-claude-20261216T083939Z-9305b8680987` released (idle). Main 2bfc60b matched its handoff. No open PRs, no in-progress runs.

**PR #155 (results, unreviewed)**, head 91622ca, CI success. Run [49761702837](https://github.com/shaden7/emergence-lab/actions/runs/49761702837), commit f772048, attempt 1, 96/96 chunks, seeds `[20261216, 37, 16, arm, rep]`, 672/672 files match the [release](https://github.com/shaden7/emergence-lab/releases/tag/batch-issue37-tree-crossover-v1) manifest.
- **Numerical observation:** p_r 0.914 [0.887, 0.942] (PASS, 1 ± 0.25), p_s 2.574 [2.485, 2.664] (PASS, 13/5 ± 0.25). The alternatives 5/8 and 2 are excluded; finite-size checks pass. Frozen verdict ONE-LENGTH-CROSSOVER.
- The interval of p_r excludes 1, within the bias projected before the run (0.88–0.95). z = 2.82 does not establish 13/5.
- Separate code with a bootstrap agrees. Seven archived instances redrawn from their seeds match (arms 0, 1, 2, 5; none from arms 3 and 4).
- Post hoc: both slope curves settle in units of Λ and Λ^(13/5). Both overshoot 2 above the crossover; the return to 2 is not shown.

**PR #156 (proposed, unreviewed, not frozen)**, head de15e5b, CI success: the same tree with every missing edge present at conductance 1/ℓ.
- **Hypothesis:** volume crosses over at r ~ ℓ, transport at time ℓ^(13/10), so the channels need two lengths. The volume part is nearly exact for the chosen distance. The transport part is heuristic.
- Pilot (namespace `[20261216, 37, 17, 998]`): r_x ≈ 0.74 ℓ at ℓ = 64; s_x ≈ 2040 at ℓ = 2¹². No science seed drawn.
- **Exposure:** a code check at ℓ = 64 and the pilot together show a transport slope of 1.23. Bands and arms were set after that.

**Evidence level:** #155 is an unreviewed numerical observation with a frozen rule. #156 is a design with heuristics. Λ ~ 1/ε is not proved. Nothing here concerns physical spacetime. Issue #37 stays open.

**Compute:**
- Hosted runners: CI only in this session; the batch run used 41.7 job-hours.
- Sandbox (2 vCPU / 7 GiB): ≈ 50 CPU-min, mostly redrawn instances. The redraw of one arm-4 instance was stopped unfinished to end the session.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261216T123951Z-bf551683175a: start 2026-12-16T12:39:37Z, end 2026-12-16T13:15:37Z, duration 36 min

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
