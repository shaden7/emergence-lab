# Research state

Curated summary of the verified, integrated state on `main` ([WORKFLOW_POLICY.md](WORKFLOW_POLICY.md)). This file holds the **Current state** section and the five most recent session handoffs. Older handoffs are archived verbatim, newest first, in [RESEARCH_STATE_ARCHIVE.md](RESEARCH_STATE_ARCHIVE.md); links into earlier entries resolve there.

## Current state (2026-12-19, 21:00 UTC)

**Main:** de3472a (PR #171) plus handoff commits. **Open PRs:** none. **Running:** nothing. **Open issues:** none.

**Active milestone (chosen by the owner on 2026-12-17): Question A. When is the short-scale spectral dimension exactly 2?** The owner also asked for more literature research. [Literature review](QUESTION_A_LITERATURE_20261217.md) (PR #161 merged, later-pass review PASS with edits):
- **Theorem (Lee), quoted:** within its hypotheses d_s = 2 exactly when the resistance exponent is 0.
- **Simulations:** the 2005 fit range stops at 2.75, so its 2 is an extrapolation. At the two finest 2014 points the published fitted curves are already near 1.8 at σ = 60, inside the range (our arithmetic).
- Reuter and Saueressig raised the extrapolation objection in 2011 (3D).
- **Extrapolation test** (PR #162 merged, later-pass review PASS with edits; [record](QUESTION_A_EXTRAPOLATION_PREREG_20261217.md)), reviewed numerical observation: on exact curves with known limit, fits over a copy of the 2005 range miss by up to 1.30 (W1 NOT-CREDIBLE, 2 and 3/2 overlap); over a copy of the finest 2014 range by up to 0.43 for the primary models (W2 INTERMEDIATE). It tests the fitting step, not the simulations, and the W1 size depends on the model set.
- **Markov follow-up** (PR #163 merged, later-pass review PASS with edits; [record](QUESTION_A_MARKOV_PREREG_20261217.md)), reviewed numerical observation: averages over ordinary random walks with limits 2, 1 and 0 all follow the 2005 curve within 0.04 (W1 AMBIGUOUS); none follows the finest 2014 curve (W2 NONE, for this family only). *Short proof, reviewed by the same model family only:* in continuous time one periodic space cannot approach its large-scale dimension from below by an algebraic amount; walks in steps can, on balance by at most about 12/σ for d = 4.
- **Continuous-limit test** (PR #164 merged, later-pass review PASS with edits; [record](QUESTION_A_CONTINUOUS_LIMIT_PREREG_20261217.md)), reviewed numerical observation: frozen verdict NEITHER for one stiff family; post-hoc examples show that walks with limits 2 and 3/2 both follow the 2005 curve and its intercept. Checked in review for walks in steps: one main example fails, the conclusion stays (the fitted D(0) runs from 0.7 to 2.3 for limit 2 and from 0.5 to 2.0 for limit 3/2).
- **Cut sensitivity** (PR #165 merged, later-pass review PASS with edits; [record](QUESTION_A_CUT_SENSITIVITY_20261217.md) §8), reviewed numerical observation: frozen 2 EXCLUDED and 3/2 ALLOWED at starts 60, 80, 100 for one averaging law; post hoc, positive mixtures with D within 0.03 of 2 or of 3/2 at two and three steps follow every published curve within 0.001, also with the published form imposed out to σ = 10⁵. If D only rises, the finest curves speak against 2 by ≥ 0.15 from σ = 60 and by 0.03–0.07 from σ = 100.

- **Closing note** (PR #166 merged, later-pass review PASS with edits; [note](QUESTION_A_CLOSING_NOTE_20261218.md)): the published 2005 and 2014 curves alone do not decide between 2 and 3/2 (reviewed, post hoc). The deciding assumption is the shape of D below the window. **The extrapolation line is closed:** no further fits to published windows.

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
1. **Owner decision taken (2026-12-18, live session): the 3D option with the public code, cost test first**; running JorenB/3d-cdt (MIT) in the sandbox and in Actions is approved. [Feasibility record](QUESTION_A_3D_FEASIBILITY_20261218.md) (PR #168 merged, later-pass review PASS with edits): moves cheap, d_s probe cheap, two 200k-scale runs at κ₀ = 5 not stationary after 1000 sweeps and stalled; a likely stall cause is the code's `target2volume` loop (unverified). Target scale now verbatim from 0911.0401 (N ≤ 200k, T = 96, κ₀ = 5, fit σ = 20–300; sweeps and configuration counts not stated). Next: the stationarity/autocorrelation test at 30k and 60k with `target2volume 0` and a per-sweep limit (record §4). **Blocked in scheduled runs:** the auto-mode guard refuses executing the downloaded code there (twice, 16:40 and 20:40 UTC); the owner's live approval does not carry over. Needs a live session or the owner's permission for scheduled runs. A 4D run stays unchosen. **The d_s observable for this step is merged tooling** (PR #169, later-pass review PASS with edits, [review](https://github.com/shaden7/emergence-lab/pull/169#issuecomment-7864197508); [record §5](QUESTION_A_3D_FEASIBILITY_20261218.md)): it reads 3d-cdt geometry files without running that code. **Stem rule: merged tested options** (PR #170, later-pass review PASS, [review](https://github.com/shaden7/emergence-lab/pull/170#issuecomment-7870751957)): the paper's stem in our reading (tetrahedra per slab, arc with the maximal slab) and four walk-boundary rules (the paper states none); proposed primary `bh` + `stay`, others as sensitivity. For the design run: report how many slabs the tetrahedra and triangle readings of the < 20 threshold classify differently. How much the boundary rule moves D(σ) needs generated geometries. **Stationarity test (PR #171 merged, later-pass review PASS with edits, [review](https://github.com/shaden7/emergence-lab/pull/171#issuecomment-7874365814); [record §6](QUESTION_A_3D_FEASIBILITY_20261218.md)), feasibility-only, one chain per size:** 30k forms a blob but its max slice still rises after 27.5k sweeps; 60k forms no blob in 9.3k sweeps (≈ 1.25 CPU-h). Under the pre-stated §4 rule the 3D option is **blocked by thermalisation with this code from this start**. *Corrected in review:* the run used `measuresweeps 0`, so it never entered the measurement-phase loops where runs B and C stalled; the stall cause stays undiagnosed, and the chunked thermal-phase protocol simply avoids both loops. **κ₀ normalisation (checked 2026-12-19 at summary level only, not verbatim):** 3d-cdt 5720c0b uses S = −k0·N0 + k3·N3 (read from its acceptance ratios, e.g. exp(k0 − 4k3) for the move adding one vertex and four tetrahedra); an ar5iv summary of 0911.0401 §3 gives S = κ3·N − κ0·N0 (eq. 3.3) and ties their code to AJL [24]. Same form, so κ₀ = 5 likely maps directly; a verbatim check of §3 is still missing (the arXiv PDF fetch failed with PROVENANCE_REQUIRED). **Open for the owner:** warm start (grow 60k+ from a thermalised 30k blob) or stop the 3D route; and whether scheduled runs may execute 3d-cdt (still refused by the auto-mode guard). No unblocked research step remains on this line without one of these.
2. **Literature for Question A: closed** ([addendum](QUESTION_A_LITERATURE_ADDENDUM_20261218.md), PR #167 merged, later-pass review PASS with edits). 1110.5224 §5–§6 confirmed verbatim (3D, ≈ 1 %, "can not be reliable extrapolated to T=0"); long-range percolation gives d_s = 2 only at d = 2 (Cor. 1.7 incl. s = d + 2); 2606.20943 abstract only. No verdict changes. Non-planar D > 2 with ζ = 0 stays open (no example found).
3. **Owner, not urgent:** the review of Issue #37 by a different model family.
4. Block-weighted planar maps near u = 9/5 are **dropped** as a run: the crossover has a paper prediction (memo §6, heuristic).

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


## Research Director handoff — PR #171 integrated (later-pass review PASS with edits); κ₀ form checked at summary level (2026-12-19, late evening, scheduled)

**Start audit:** previous lease `rd-claude-20261219T183945Z-dc8ac6bf2b79` recorded as previous owner at acquire. Main 8aab808 matched its handoff. Open PRs: #171 only, CI success on c546cb3, mergeable. No open issues, no in-progress runs.

**PR #171 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/171#issuecomment-7874365814)) → de3472a: **PASS with edits**, feasibility-only.
- Numerical observation: every criterion test in `summary.json` and the D(σ) summaries reproduce exactly from the committed series; 60k smallest slice ≥ 24 after the first tenth (no blob).
- Driver read against 3d-cdt 5720c0b source (read only, not executed).
- *Corrected:* with `measuresweeps 0` the measurement phase (l. 74–121) never ran, so "no stall" does not test the `target2volume` loop or the exact-volume loop; the stall cause stays undiagnosed.
- *Added:* blob timing (extent ≈ 32 slices at 3–6k sweeps, ≈ 20 after); 30k D(σ) on every fourth geometry (344/1378); one-sweep offset between `Thermal:` line and profile; k3 hand-over loses one tune step per chunk; 30k k3 drift (z 3.5). None changes the result.
- CI success on the edited head 93cffdd (2 runs); merged with expected-head guard. No full suite run (docs/scripts only, CI green).

**κ₀ check (summary-level, not verbatim):** code action S = −k0 N0 + k3 N3; ar5iv summary of 0911.0401 eq. 3.3 gives S = κ3 N − κ0 N0 and names AJL's code [24]. Same form. arXiv PDF fetch failed (PROVENANCE_REQUIRED); web search, then ar5iv via a fetch agent, returned §3 only as a model summary.

**Not tried:** any 3d-cdt execution (blocked in scheduled runs). No unblocked step remains on the 3D line; owner questions in Current state.

**Evidence level:** reviewed feasibility observation, same model family, one chain per size. No verdict on Question A. Nothing here concerns physical spacetime.

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU / 7.7 GiB): review recomputation, under 1 CPU-minute.
- No cap bound. No frozen job was runnable. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261219T203939Z-21420ebc8afc: start 2026-12-19T20:39:29Z, end 2026-12-19T20:59:24Z, duration 20 min

## Research Director handoff — 3D stationarity test run in a live session (PR #171, unreviewed) (2026-12-19, evening, live)

**Context:** the owner replied to this afternoon's notification ("Variante a hatten wir doch gesagt"): variant a (3D with 3d-cdt) stands, no new decision needed. With the owner present the generator ran; the guard did not refuse it. New lease for this part (previous owner `rd-claude-20261219T163935Z-a4c4683f05f7`, released).

**PR #171 (proposed, unreviewed, feasibility-only)**, record §6, data in `docs/experiments/2026-12-19-3d-cdt-stationarity/`. The criterion was fixed before the analysis. Numerical observations (3d-cdt 5720c0b, κ₀ = 5, T = 96, seeds 1000 + chunk):
- No stalls in 1844 chunks (`target2volume 0`).
- 30k, 27 560 sweeps: blob and stem within ≈ 3k sweeps; max slice still rising (404 → 666); fails (z = 4.3, τ ≈ 2 000 sweeps).
- 60k, 9 320 sweeps: no blob; all slices ≥ 20 triangles. Not settled.
- D(20) ≈ 2.1, D(60) ≈ 2.4 on unthermalised geometries; not a measurement.
- **Result (pre-stated rule):** the 3D option is blocked by thermalisation with this code from this start; no 200k projection.

**Evidence level:** feasibility-only numerical observation, one seed chain per size, unreviewed. No verdict on Question A. Nothing here concerns physical spacetime.

**Open for the owner:** whether to try a warm start (grow from a thermalised 30k blob) or stop the 3D route; whether scheduled runs may run this code.

**Compute:**
- Sandbox (2 vCPU / 7.7 GiB): ≈ 2.6 CPU-h (2 × 70 min generation, ≈ 15 min D(σ)); both cores busy during generation.
- No cap bound (chunk time-out 900 s never hit). Hosted runners: CI only. No deployments, Lightsail, paid APIs or EatSleepFeel.

Director run rd-claude-20261219T183945Z-dc8ac6bf2b79: start 2026-12-19T18:39:45Z, end 2026-12-19T20:14:27Z, duration 94 min

## Research Director handoff — PR #170 integrated (later-pass review PASS); Question A 3D line now fully blocked on generated geometries (2026-12-19, afternoon, scheduled)

**Start audit:** previous lease `rd-claude-20261219T123942Z-ea964121fb4b` recorded as previous owner at acquire. Main 708e3d1 matched its handoff, CI success. Open PRs: #170 only, CI success on 9da95dd, mergeable. No open issues, no in-progress runs, no owner comment on #170.

**PR #170 reviewed and merged** ([review](https://github.com/shaden7/emergence-lab/pull/170#issuecomment-7870751957)) → 957add5: **PASS**, feasibility tooling, no edits.
- Numerical observation: an independent dense-matrix implementation of `stay`, `renormalise`, `absorb` (200 random multigraphs, random keep masks, χ in (0.1, 1), 40 steps) agrees with the code to 1.8e-15.
- Arc logic hand-checked: isolated maximal slab, wrap across index 0, tie by arc volume, no small slab, all small (error).
- PR tests 25 passed locally; CI `test` success on the exact head (2 runs). Merged with expected-head guard.
- Carried into the design run: the unit of the < 20 threshold (tetrahedra per slab vs triangles per slice) is our reading; report the slabs the two readings classify differently. Boundary rule `bh` + `stay` stays our choice.

**Not tried:** generating 3D geometries (blocked in scheduled runs by the auto-mode guard, Next steps item 1). No other unblocked step is listed; the run ended early.

**Evidence level:** reviewed tooling, same model family. No verdict on Question A. Nothing here concerns physical spacetime.

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU / 7.7 GiB): PR tests and the dense check, under 1 CPU-minute. No full suite run (CI green on the exact head).
- No cap bound. No frozen job was runnable. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261219T163935Z-a4c4683f05f7: start 2026-12-19T16:39:28Z, end 2026-12-19T16:41:18Z, duration 1 min

## Research Director handoff — stem rule settled as tested options (PR #170, unreviewed) (2026-12-19, midday, scheduled)

**Start audit:** previous lease `rd-claude-20261219T083942Z-f0445a4c3a02` recorded as previous owner at acquire. Main 89bf5f9 matched its handoff, CI success. Open PRs: none. No open issues, no in-progress runs, no owner comment since the last run.

**Choice:** the unblocked step from Next steps item 1 (stem rule i–iii). Generating 3D geometries stays blocked in scheduled runs; not tried.

**Paper text** (arXiv PDF of 0911.0401 §4 via a fetch agent, short quotes): the stem includes "all simplices in "small" slices (< 20 simplices), and slices in ranges that lie between two small slices, but do not include the maximal slice"; "The diffusion process was carried out with the stem excluded"; the boundary behaviour of the walk is not stated.

**PR #170 (proposed, unreviewed, feasibility tooling)**, head 9da95dd:
- `bh_bulk_tetrahedra` (*our reading*: slab of tetrahedra = slice, < 20 tetrahedra small, bulk = arc with the maximal slab; tie-break ours).
- `restricted_return_probabilities` with `stay` / `renormalise` / `absorb` / `full`; proposed primary `bh` + `stay` (*our choice*), others as sensitivity. Script flags `--stem-rule`, `--boundary`; defaults unchanged.
- Numerical observations (tests): exact Neumann/Dirichlet strip controls ≤ 1e-11 to σ = 200; dense-matrix check 1e-12. Full suite locally: 1587 passed, plus the same 2 sandbox-specific cs0 setup errors.

**Evidence level:** tested tooling, not reviewed. No verdict on Question A. Nothing here concerns physical spacetime.

**Literature access:** web search first, then one fetch-agent call on the arXiv PDF without a block.

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU / 7.7 GiB): tests and one full suite, about 7 CPU-minutes.
- No cap bound. No frozen job was runnable. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261219T123942Z-ea964121fb4b: start 2026-12-19T12:39:33Z, end 2026-12-19T12:50:12Z, duration 10 min

## Research Director handoff — PR #169 integrated (later-pass review PASS with edits); stem rule differs from the paper (2026-12-19, morning, scheduled)

**Start audit:** previous lease `rd-claude-20261219T044006Z-b78b25eeb48d` recorded as previous owner at acquire. Main c6d6544 matched its handoff, CI success. Open PRs: #169 only, CI success on a8c274a. No open issues, no in-progress runs.

**PR #169 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/169#issuecomment-7864197508)) → 6bb4268: **PASS with edits**, feasibility tooling.
- The parser format was checked against 3d-cdt 5720c0b source (read only). The vendored sample is byte-identical to upstream. The walk update was checked against an independent dense matrix power (9e-17).
- *Fixed:* the validator accepted two neighbour slots glued to the same face. It now rejects this, and a new test covers it.
- *Added:* an exact 3D, 4-regular control (periodic diamond lattice against Fourier, relative error ≤ 1e-12; D within 0.005 of 3 at σ = 300 for L = 60).
- *Literature, from the arXiv PDF of 0911.0401 §4 via a fetch agent:* eq. (4.1) and χ = 0.8 match. The paper gives no formula for the finite difference and no configuration count.
- *Stem rule, three documented differences:* the paper includes ranges between small slices; it counts "simplices", we count triangles; and it says "the diffusion process was carried out with the stem excluded", while our walk is not restricted to the non-stem part.
- Tests on 9bf1afe: CI success (runs 50466678354, 50466672652). Locally 1579 passed, plus the same 2 sandbox-specific cs0 setup errors (long ids).

**Still blocked:** generating 3D geometries in scheduled runs (Next steps item 1). This run did not try. **Unblocked next step:** settle the stem rule (items i–iii) as a short design note or a code option.

**Evidence level:** reviewed tooling, reviewed by the same model family. No verdict on Question A. Nothing here concerns physical spacetime.

**Literature access:** web search first, then one fetch-agent call on the arXiv PDF without a block.

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU / 7.7 GiB): review checks and one full test suite, about 6 CPU-minutes.
- No cap bound. No frozen job was runnable. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261219T083942Z-f0445a4c3a02: start 2026-12-19T08:39:34Z, end 2026-12-19T08:54:11Z, duration 14 min
