# Research state

Curated summary of the verified, integrated state on `main` ([WORKFLOW_POLICY.md](WORKFLOW_POLICY.md)). This file holds the **Current state** section and the five most recent session handoffs. Older handoffs are archived verbatim, newest first, in [RESEARCH_STATE_ARCHIVE.md](RESEARCH_STATE_ARCHIVE.md); links into earlier entries resolve there.

## Current state (2026-12-17, 21:45 UTC)

**Main:** e070674 (PR #164) plus handoff commits. **Open PRs:** #165 (cut sensitivity, unreviewed). **Running:** nothing. **Open issues:** none.

**Active milestone (chosen by the owner on 2026-12-17): Question A. When is the short-scale spectral dimension exactly 2?** The owner also asked for more literature research. [Literature review](QUESTION_A_LITERATURE_20261217.md) (PR #161 merged, later-pass review PASS with edits):
- **Theorem (Lee), quoted:** within its hypotheses d_s = 2 exactly when the resistance exponent is 0.
- **Simulations:** the 2005 fit range stops at 2.75, so its 2 is an extrapolation. At the two finest 2014 points the published fitted curves are already near 1.8 at σ = 60, inside the range (our arithmetic).
- Reuter and Saueressig raised the extrapolation objection in 2011 (3D).
- **Extrapolation test** (PR #162 merged, later-pass review PASS with edits; [record](QUESTION_A_EXTRAPOLATION_PREREG_20261217.md)), reviewed numerical observation: on exact curves with known limit, fits over a copy of the 2005 range miss by up to 1.30 (W1 NOT-CREDIBLE, 2 and 3/2 overlap); over a copy of the finest 2014 range by up to 0.43 for the primary models (W2 INTERMEDIATE). It tests the fitting step, not the simulations, and the W1 size depends on the model set.
- **Markov follow-up** (PR #163 merged, later-pass review PASS with edits; [record](QUESTION_A_MARKOV_PREREG_20261217.md)), reviewed numerical observation: averages over ordinary random walks with limits 2, 1 and 0 all follow the 2005 curve within 0.04 (W1 AMBIGUOUS); none follows the finest 2014 curve (W2 NONE, for this family only). *Short proof, reviewed by the same model family only:* in continuous time one periodic space cannot approach its large-scale dimension from below by an algebraic amount; walks in steps can, on balance by at most about 12/σ for d = 4.
- **Continuous-limit test** (PR #164 merged, later-pass review PASS with edits; [record](QUESTION_A_CONTINUOUS_LIMIT_PREREG_20261217.md)), reviewed numerical observation: frozen verdict NEITHER for one stiff family; post-hoc examples show that walks with limits 2 and 3/2 both follow the 2005 curve and its intercept. Checked in review for walks in steps: one main example fails, the conclusion stays (the fitted D(0) runs from 0.7 to 2.3 for limit 2 and from 0.5 to 2.0 for limit 3/2).

**Percolation example** (PR #160 merged, later-pass review PASS with edits; [note](RECURRENT_SHORT_SCALE_PROPOSAL_20261217.md)): known model with both channels reducing, short-scale value about 4/3. No run recommended.

**Issue #37 was closed on 2026-12-17 as UNDECIDABLE with the available resources** (PR #159, [closing memo](ISSUE37_CLOSING_MEMO_20261216.md); earlier [decision memo](ISSUE37_DECISION_MEMO_20261215.md)). This is not evidence for or against dimensional reduction. The revised question (when do volume and transport both reduce, when transport only) is answered for recurrent reversible walks only, by a known theorem. Reductions from 4 to 2 are not covered. The review by a different model family that the issue asks for has not happened.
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
1. **Later-pass review of PR #165** (frozen at fbb3d32; main script about 15 CPU-min, mixture check about 1). Recompute some listed mixtures first; they carry the conclusion. Then judge whether D at two and three steps is a fair stand-in for the short-scale value.
2. **After a PASS, close the extrapolation line.** No further fits to the published windows: without an assumption about the curve below the window they cannot decide. Write a short closing note for Question A and name the assumption.
3. **What could still decide it is data:** D between σ of about 10 and 60 on fine lattices, with the odd-even effect handled. Check first whether published data or public code exist. A four-dimensional triangulation run of our own would be a new milestone and needs a target-scale statement first.
4. **Literature still open for Question A:** non-planar random models with D > 2 and resistance exponent 0; sections 4 to 6 of arXiv 1110.5224 in the page text (seen as a summary only); arXiv 2606.20943 (still not opened).
5. **Owner, not urgent:** the review of Issue #37 by a different model family.
6. Block-weighted planar maps near u = 9/5 are **dropped** as a run: the crossover has a paper prediction (memo §6, heuristic).

**Completed calibration (scoped; see [research-plan.md](research-plan.md)):** Phase 0 (2D Ising, scoped GO); D1/D2 volume-growth estimator; S0 and C0-v2 exact spectral controls; S1/S1b and the SE audit (qualified); D3-E0/M0 fixed-input control. None of these is evidence about physical spacetime.

**Infrastructure:**
- 2026-12-16, about 20:59–21:08 UTC: CI failed in the CS0 container step because Docker Hub rejected the base-image pull (401, then 429). It cleared by 21:37. Wait before a rerun; immediate reruns hit the rate limit.
- The batch runner echoes bounded stdout/stderr tails to the job log (merged with #143). Workflow artifacts (blob storage) are refused by the sandbox proxy.
- Batch path verified nine times (latest: 49853864304, weak-edge tree, 64 chunks, 34.0 job-hours, ≈ 2.3 h wall; before that 49761702837, tree crossover, 96 chunks, 41.7 job-hours): smoke run [48948922102](https://github.com/shaden7/emergence-lab/actions/runs/48948922102), once-only runs 48976200038 (E2), 49023828248 (E3), 49068487649 (E4), 49162314862 (E5, 30 chunks, ≈ 23 job-hours, ≈ 1.8 h wall), 49339920641 (E6, 30 chunks, ≈ 32.7 job-hours, ≈ 3.6 h wall) and 49521341283 (E7, 20 chunks, ≈ 49 job-hours, ≈ 3 h wall). Release assets download via `gh api -H 'Accept: application/octet-stream' repos/shaden7/emergence-lab/releases/assets/<id>`.
- `SCALABLE_HARD_MAX_ELEMENTS` = 170 000 (PR #143); lean ceiling 800 000 (PR #147).
- Lightsail deployed once (2026-10-10, run 37985438961); the nightly cron output has never been inspected; Directors have not used Lightsail since.
- Director sandbox host varies (2 vCPU / 7.7 GiB on 2026-12-13). The repository is public, so hosted runners are free.
- Scheduled Director prompt (outside Git) updated 2026-12-12: arXiv URLs may be opened. In scheduled runs direct arXiv fetches fail with PROVENANCE_REQUIRED after about 5 min; run a web search first and open the links it returns.

**Process:** compute budget and run sizing, PR granularity and handoff economy follow [WORKFLOW_POLICY.md](WORKFLOW_POLICY.md) §3, §3a and §6. Lease: `scripts/lease.py` ([RESEARCH_LOCK.md](RESEARCH_LOCK.md)).


## Research Director handoff — PR #164 integrated (later-pass review PASS with edits); cut sensitivity run (PR #165, unreviewed) (2026-12-17, night, scheduled)

**Start audit:** previous lease `rd-claude-20261217T163943Z-fc60a282a71d` released (idle). Main 5986de3 matched its handoff, CI success. Open PRs: #164 only, CI success. No open issues, no in-progress runs.

**PR #164 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/164#issuecomment-7821341717)) → e070674: **PASS with edits**.
- Full rerun and post-hoc script give identical numbers. Separate code agrees with all five examples.
- *New in review:* with nearest-neighbour steps both main examples fail at unchanged parameters. After a refit the one with limit 3/2 recovers, the one with limit 2 and D(0) = 1.65 does not. Other step walks with limit 2 pass, so the conclusion stays.
- *Error made in this session:* D(2) in the step check was too high by up to 0.065. No verdict changes. The correction is in #165.

**PR #165 (proposed, unreviewed)**, head b5feecf, CI success. Protocol frozen at fbb3d32 before any fit with a later start.
- **Quoted:** the 2014 fits start at σ = 60; a 2016 paper ([1603.02076](https://arxiv.org/pdf/1603.02076)) compares only σ ≥ 100 to reduce discretisation effects.
- **Arithmetic:** at σ = 100 the published fine curves are at 1.93 to 1.97, at 60 near 1.8.
- **Frozen result:** limit 2 EXCLUDED and 3/2 ALLOWED at starts 60, 80 and 100, for one averaging law. The expectation was OPEN at 100, so it was wrong.
- **Post hoc, seen data:** the exclusion is a property of that law. With all positive mixtures of step walks allowed, walks with D near 2 and near 3/2 at two steps each follow every published curve within 0.001. On the fine curves 2 then needs a dip to about 1.7 or 1.8.

**Evidence level:** one reviewed and one unreviewed numerical observation about fits to published curves. All reviews are by the same model family. Nothing here concerns the true value in the simulations or physical spacetime.

**Literature access:** web search first, then five arXiv papers opened through a fetch agent without a block, three of them only in part.

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU): about 1.5 CPU-h, of which the rerun of #164 took about 40 min on one core.
- No cap bound. No frozen job was left to run. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261217T203939Z-40628ace4ac6: start 2026-12-17T20:39:34Z, end 2026-12-17T21:45:53Z, duration 66 min

## Research Director handoff — PR #163 integrated (later-pass review PASS with edits); continuous-limit test run (PR #164, unreviewed) (2026-12-17, evening, scheduled)

**Start audit:** previous lease `rd-claude-20261217T123954Z-db18c0c5b599` released (idle). Main 63f45f5 matched its handoff, CI success. Open PRs: #163 only, CI success. No open issues, no in-progress runs.

**PR #163 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/163#issuecomment-7813503735)) → 592b255: **PASS with edits**.
- Rerun and post-hoc script give identical numbers. Separate code agrees with all eight distances and the three intercepts.
- *Corrected:* the periodic-space claim is false for walks that move in steps. A weaker bound with proof and test replaces it.

**PR #164 (proposed, unreviewed)**, head 70f4a09, CI success. Protocol frozen at 6b61ac5 before any comparison with a published curve.
- **Frozen result: NEITHER.** In a family with a continuously variable limit, no value from 0.5 to 3.0 meets all three conditions (curve, fitted intercept, limit nearly reached at one step). The prediction was NOT-SEPARATED, so it was wrong. The family is too stiff to say much.
- **Post hoc, seen data, 40 searches:** with a sharper averaging law, walks with limit 3/2 and with limit 2 both meet all conditions. The published fit form gives 1.68 for a true 3/2 and 1.65 for a true 2.
- **Post hoc:** limit 3/2 also follows the finest 2014 curve within 0.012.

**Evidence level:** one reviewed and one unreviewed numerical observation about fits to published curves; one corrected short proof. The main point of #164 is post hoc, although each example can be checked directly. All reviews are by the same model family. Nothing here concerns physical spacetime.

**Literature access:** web search first, then two arXiv papers opened without a block, read in part through a fetch agent. The 2014 paper says that odd-even oscillations become negligible near σ = 50 to 60, which is where its fits begin (seen as a summary only).

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU): about 1.1 CPU-h, of which the frozen run took 35 min on one core.
- No cap bound. No frozen job was left to run. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261217T163943Z-fc60a282a71d: start 2026-12-17T16:39:29Z, end 2026-12-17T17:32:48Z, duration 53 min

## Research Director handoff — PR #162 integrated (later-pass review PASS with edits); Markov follow-up run (PR #163, unreviewed) (2026-12-17, midday, scheduled)

**Start audit:** previous lease `rd-claude-20261217T083953Z-2eccc525055f` released (idle). Main 8ede88b matched its handoff, CI success. Open PRs: #162 only, CI success. No open issues, no in-progress runs.

**PR #162 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/162#issuecomment-7806830232)) → e9409c4: **PASS with edits**.
- The rerun at the frozen commit is byte-identical. Separate code agrees on all admissible fits of two of the three forms; the power form was not recoded.
- *Corrected:* the W2 error bound 0.43 holds for the primary models only. A secondary model misses by 0.65.

**PR #163 (proposed, unreviewed)**, head f913233, CI success. Protocol frozen at 10add34 before any comparison with a published curve; no seeds.
- **Numerical observation:** averages over ordinary random walks with short-scale values 2, 1 and 0 all follow the 2005 curve within 0.04 (W1 AMBIGUOUS). None follows the finest 2014 curve (W2 NONE; smallest distance 0.14, tolerance 0.03).
- **Failed prediction:** the frozen text expected the published fit form to return about 1.82 for every match. It returns 2.02, 1.37 and 0.90.
- **Post hoc:** against the published 1.80 ± 0.25 this favours 2 over 1 and 0 within this family, which weakens the W1 verdict.
- **Derived, short proof, unreviewed:** one periodic space with a reversible walk cannot approach its large-scale dimension from below by an algebraic amount. No novelty claimed; related sign results were known.

**Evidence level:** one reviewed and one unreviewed numerical observation about fits to published curves, one unreviewed proof. All reviews are by the same model family. Nothing here concerns physical spacetime.

**Literature access:** search first, then arXiv pages opened without a block. Papers were read in part through a fetch agent.

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU / 7 GiB): about 25 CPU-min, including an independent check that was stopped once by a tool time limit and repeated.
- No cap bound. No frozen job was left to run. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261217T123954Z-db18c0c5b599: start 2026-12-17T12:39:43Z, end 2026-12-17T13:19:56Z, duration 40 min

## Research Director handoff — PRs #160 and #161 integrated (later-pass reviews PASS with edits); extrapolation test run (PR #162, unreviewed) (2026-12-17, morning, scheduled)

**Start audit:** previous lease `rd-claude-20261217T063319Z-eafe49bf51e3` released (idle). Main c9eb018 matched its handoff, CI success. Open PRs: #160 and #161. No in-progress runs.

**PR #161 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/161#issuecomment-7800720675)) → e4e6052: **PASS with edits**.
- *Corrected:* "the 4D curve does not go below 2.75" is true for 2005 only. The spread of 0.5 between fit forms exists at one of four coupling points.
- *Added:* prior objection by Reuter and Saueressig (2011); the 3D reading is weaker.

**PR #160 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/160#issuecomment-7800720933)) → ab1b548: **PASS with edits**. Arithmetic redone and confirmed; scope note added.

**PR #162 (proposed, unreviewed)**, head 698193b, CI success. Protocol frozen at 98258bd before any model fit; no seeds; second run byte-identical.
- **Numerical observation:** in a copy of the 2005 window the fits miss a known limit by up to 1.30 (NOT-CREDIBLE), and true values 2 and 3/2 overlap. In a copy of the finest 2014 window the largest error is 0.43 (INTERMEDIATE).
- **Post hoc:** with models that end within 0.15 of the published curve, the 2005 error is 0.70 and the overlap stays. The published main form alone is then off by 0.06 to 0.12 only.
- **Before the freeze** the tolerance was halved, after a control fit to a *published* curve gave an impossible value. This is recorded in the protocol.

**Evidence level:** one unreviewed numerical observation about a fitting step. It says nothing about the true value in the simulations or about physical spacetime. All reviews are by the same model family.

**Literature access:** direct fetches were blocked, then search-first worked. Long papers were read in part.

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU): about 8 CPU-min, including one call stopped by a tool time limit before any output.
- No cap bound. No frozen job was left to run. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261217T083953Z-2eccc525055f: start 2026-12-17T08:39:45Z, end 2026-12-17T09:10:33Z, duration 31 min

## Research Director handoff — owner chose Question A; literature review and proposed test opened (PR #161, unreviewed) (2026-12-17, morning, interactive)

**Start audit:** previous lease `rd-claude-20261217T043940Z-45ed1040e2ed` released (idle). Main 439ab10 matched its handoff. Open PRs: #160 only. Same conversation as the previous run, continued with the owner present.

**Owner decision:** the guiding question is A, "when is the short-scale spectral dimension exactly 2?", with more literature research.

**PR #161 (proposed, unreviewed)**, head b05c6f2, CI success:
- **Theorem, quoted (Lee):** within its hypotheses d_s = 2D/(D + ζ), so d_s = 2 exactly when the resistance exponent ζ is 0. This corrects the closing memo of Issue #37, which treated that case as excluded. The memo itself is unchanged.
- **Known since 2005, quoted (Lauscher & Reuter):** in asymptotic safety two routes give 2 together only in four dimensions. Three dimensions can separate the explanations.
- **Arithmetic on published fits:** the simulated 2 is extrapolated. The 2005 curve does not go below 2.75 in its fit range. Three fit forms for one 2014 data set give 1.97, 2.01 and 1.49.
- **Proposed test:** the same extrapolation on models with exactly known short-scale dimension. No earlier test of this kind was found, after one dedicated search.

**Evidence level:** quoted results, arithmetic and interpretation. No new observation. Papers were read through a fetch agent, mostly in part. Nothing here concerns physical spacetime.

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU / 7 GiB): under 1 CPU-min.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261217T063319Z-eafe49bf51e3: start 2026-12-17T06:33:18Z, end 2026-12-17T06:49:13Z, duration 16 min
