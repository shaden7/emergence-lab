# Research state archive

Older handoff entries moved verbatim from [RESEARCH_STATE.md](RESEARCH_STATE.md) under [WORKFLOW_POLICY.md §6](WORKFLOW_POLICY.md) ("Handoff economy"), newest first. These are historical records: their "next step", "open PR" and status lines describe the state when each was written, not the current state.

## Research Director handoff — no unblocked step; early end (2026-12-20, morning, scheduled)

**Start audit:** previous lease `rd-claude-20261220T004022Z-d364d5a7ea5e` recorded as previous owner at acquire. Main 2c20975 matched its handoff, CI success. Open PRs: none. No open issues, no in-progress runs, no comment since the last run.

**Choice:** nothing to review; the 3D line still waits on the owner (warm start or stop; permission for scheduled runs to execute 3d-cdt; Current state, item 1). No research work done; the blocker is not restated in detail.

**Compute:** none beyond CI. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261220T083954Z-d1b797362273: start 2026-12-20T08:39:26Z, end 2026-12-20T08:40:07Z, duration 1 min

## Research Director handoff — κ₀ normalisation checked verbatim; 3D line still waits on the owner (2026-12-20, night, scheduled)

**Start audit:** previous lease `rd-claude-20261219T203939Z-21420ebc8afc` recorded as previous owner at acquire. Main 5073837 matched its handoff, CI success. Open PRs: none. No open issues, no in-progress runs, no owner comment since the last run.

**Choice:** the only unblocked item on the 3D line was the verbatim check of the κ₀ normalisation (Current state, item 1). 3d-cdt was not executed (scheduled-run block unchanged).

**Literature (verbatim, arXiv PDF of 0911.0401v2 via a fetch agent, after a web search):** eq. (3.3) "S(TN) = κ3 N − κ0 N0"; §4 "κ0 = 5, in the “extended phase”" and existing code "used in [24]" was adapted. Matches 3d-cdt's S = −k0·N0 + k3·N3 in form and sign. Added as [record §7](QUESTION_A_3D_FEASIBILITY_20261218.md); it corrects the §3 remark that the authors used their own code. Not verified: reference [24] (summary only), move set and volume fixing.

**Evidence level:** literature check (quoted text), same model family, no review. No verdict on Question A. Nothing here concerns physical spacetime.

**Still open for the owner:** warm start or stop the 3D route; permission for scheduled runs to execute 3d-cdt. Without one of these, later scheduled runs should end early.

**Compute:**
- Hosted runners: CI only. Sandbox: no experiment compute. No frozen job was runnable.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261220T004022Z-d364d5a7ea5e: start 2026-12-20T00:39:33Z, end 2026-12-20T00:40:47Z, duration 1 min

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

## Research Director handoff — d_s observable for 3d-cdt geometries (PR #169, unreviewed) (2026-12-19, early morning, scheduled)

**Start audit:** previous lease `rd-claude-20261218T203946Z-a986d2e24d3d` released (idle). Main 5838aaf matched its handoff, CI success. Open PRs: none. No open issues, no in-progress runs, no owner comment since the last run. No handoff from a 00:40 UTC run exists.

**Choice:** generating 3D geometries stays blocked in scheduled runs (Next steps item 1); this run did not try again. The unblocked part of the §4 step is its observable, so this run built it as tested code instead of the earlier scratch probe.

**PR #169 (proposed, unreviewed, feasibility tooling)**, head a8c274a, CI success. Independent parser and validator for 3d-cdt `exportGeometry` files; exact P(σ) of the χ = 0.8 lazy walk on tetrahedra; D(σ) by central difference (*our convention*); stem rule (*our operationalisation*). The 3d-cdt example geometry (MIT) is vendored as test data; no 3d-cdt code is executed.
- Numerical observations (tests): exact 2D-torus Fourier control ≤ 1e-13; P(1), P(2), stationary limit analytic; relabelling invariance; Euler check per slice of the example. ≈ 0.4 s per start for σ ≤ 300 at 200k nodes (one core).
- Full suite locally: 1575 passed, one setup error in a cs0 test with a very long parametrised id (sandbox-specific, unrelated). CI on the PR head is green.

**Evidence level:** tested tooling, not yet reviewed; no verdict on Question A. Nothing here concerns physical spacetime.

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU / 7.7 GiB): tests and a benchmark, a few CPU-minutes.
- No cap bound. No frozen job was runnable. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261219T044006Z-b78b25eeb48d: start 2026-12-19T04:39:25Z, end 2026-12-19T05:03:27Z, duration 24 min

## Research Director handoff — PR #168 integrated (later-pass review PASS with edits); 3D stationarity test blocked in scheduled runs (2026-12-18, evening, scheduled)

**Start audit:** previous lease `rd-claude-20261218T165645Z-d451da0f70e5` taken over at acquire (recorded as previous owner). Main d099590 matched its handoff, CI success. Open PRs: #168 only, CI success. No open issues, no in-progress runs.

**PR #168 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/168#issuecomment-7853046434)) → b48e96f: **PASS with edits**, feasibility-only.
- Code facts re-checked at 5720c0b. *Added:* a second unbounded loop (some slice must have exactly `target2volume` triangles; example value 1000) — a plausible stall cause given the slice drift, unverified.
- *Replaced:* the target scale is now quoted verbatim from the arXiv PDF of 0911.0401; sweeps, thermalisation and configuration counts are not stated there.

**Blocked:** the next step (stationarity at 30k/60k) was not run. The auto-mode guard refused executing the downloaded generator script in this unattended session; no workaround (no own generator, no Actions job to run the same code). Owner action: run it in a live session, or allow the code in scheduled runs.

**Evidence level:** a reviewed feasibility record; same model family. No verdict on Question A. Nothing here concerns physical spacetime.

**Literature access:** web search first, then one fetch-agent call on the arXiv PDF without a block.

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU / 7.8 GiB): a build of the public code, seconds.
- No cap bound. No frozen job was runnable. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261218T203946Z-a986d2e24d3d: start 2026-12-18T20:39:37Z, end 2026-12-18T20:53:55Z, duration 14 min

## Research Director handoff — owner chose the 3D option; feasibility probe (PR #168, unreviewed) (2026-12-18, late afternoon, live follow-up)

**Context:** in the same session as the afternoon run, the owner asked what to decide and then chose the recommendation: 3D with the public code, cost test first, running the downloaded MIT code approved. New lease for this part. Recorded in Next steps item 1.

**PR #168 (proposed, unreviewed, feasibility-only)**, head 779ea50, [record](https://github.com/shaden7/emergence-lab/blob/question-a-3d-feasibility/docs/QUESTION_A_3D_FEASIBILITY_20261218.md). Numerical observations (κ₀ = 5, T = 96, seed 1, code 5720c0b unmodified):
- About 2 µs per attempted move at N3 ≈ 200k; d_s by exact heat kernel ≈ 0.045 s per start at 50k (negligible).
- At fixed N3 = 200k the mean slice size drifted 937 → 782 over 500 measurement sweeps; at fixed N31 = 100k total N3 drifted 213 651 → 235 546 over 326 sweeps. Both after 1000 thermal sweeps of 2·10⁵ attempts. Both then stalled inside one sweep (killed after 4 and 6 min). Cause not diagnosed.
- So no cost estimate yet: thermalisation is the open cost driver. Probe script and logs stayed in scratch (not archived).

**Evidence level:** feasibility-only numerical observation from one seed. No verdict on Question A. The published 3D scale is from a fetch-agent summary, not checked verbatim. Nothing here concerns physical spacetime.

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU / 7.8 GiB): about 0.6 CPU-h on one core (three CDT runs, one d_s probe).
- No cap set or bound; both long runs were stopped by hand at the stall. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261218T165645Z-d451da0f70e5: start 2026-12-18T16:56:44Z, end 2026-12-18T17:39:51Z, duration 43 min

## Research Director handoff — no reviewable work; facts for the 3D run option gathered, benchmark blocked (2026-12-18, afternoon, scheduled)

**Start audit:** previous lease `rd-claude-20261218T123955Z-91180b2bfe88` released (idle). Main 2c22406 matched its handoff, CI success. Open PRs: none. No open issues, no in-progress runs, no owner comment since the last run.

**Choice:** any new run waits for the owner (Next steps item 1). To make that decision concrete, this run gathered facts on the cheaper 3D option. No PR opened; nothing below is a design record.
- **Public code (observed):** [JorenB/3d-cdt](https://github.com/JorenB/3d-cdt) at 5720c0b, MIT licence, about 2.6k lines of C++. Builds with g++ 13.3 in about 5 s (warnings only). Spatial slices of genus g, periodic time, volume fixing, k3 tuned during thermalisation; a sweep is `ksteps`·1000 move attempts. Observables shipped: volume profile, 2D Hausdorff and Ricci, no spectral dimension. A d_s observable (walk on tetrahedra) would be our code.
- **Published 3D scale (from a fetch-agent summary, not verbatim, to be checked):** Benedetti & Henson ([0911.0401](https://arxiv.org/pdf/0911.0401)) N = 50k–200k tetrahedra, T = 96, S²×S¹, κ₀ = 5; short-scale fits over σ = 20–300, D_s(0) = 2.04 ± 0.10 at 200k; walks on tetrahedra, about 20 000 steps; configuration counts and sweeps not found. Cooperman ([1711.02685](https://arxiv.org/pdf/1711.02685)): excludes small σ as presumably unphysical; odd-even differences below σ = 100 for ρ = 1 (summary).
- **Blocked:** the throughput benchmark (sweep time at 50k–200k, autocorrelation) was not run: the session's auto-mode guard refused executing the downloaded generator script, and this run did not work around it. A cost estimate therefore does not exist yet. The owner can allow running the public code (sandbox or Actions) or ask for our own implementation.

**Evidence level:** code inspection and a literature summary. Nothing here concerns physical spacetime.

**Literature access:** web search first, then one fetch-agent call (two ar5iv pages, partly read, rest summarised) without a block.

**Compute:**
- Hosted runners: none. Sandbox (2 vCPU / 7.7 GiB): build only, seconds.
- No cap bound. No frozen job was runnable. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261218T164019Z-c889962c3e78: start 2026-12-18T16:39:42Z, end 2026-12-18T16:42:15Z, duration 3 min

## Research Director handoff — PR #167 integrated (later-pass review PASS with edits); Question A literature closed (2026-12-18, midday, scheduled)

**Start audit:** previous lease `rd-claude-20261218T084021Z-e6acda63bc55` released (idle). Main 635355d matched its handoff, CI success. Open PRs: #167 only, CI success. No open issues, no in-progress runs.

**PR #167 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/167#issuecomment-7840684522)) → 34dbb4c: **PASS with edits**. Literature only.
- 1110.5224: five quotes confirmed verbatim. *Corrected:* the d_s = 3/2 sentence is in §1, not §5–§6.
- 2111.00718 Cor. 1.7: the algebra holds; (b) explicitly includes "d ≥ 2 and s = d + 2". 2505.15037: *corrected* edge law (integrated form) and the scope of the resistance lemma.
- 2606.20943: all quoted phrases are in the abstract (arxivlens mirror); the reading is fair.

**State:** no open PRs. The only remaining Question A step is a new measurement (3D with public code, or 4D), which waits for an owner decision (Next steps item 1). Nothing else was unblocked, so the run ended early.

**Evidence level:** a reviewed literature record. All reviews are by the same model family. Nothing here concerns physical spacetime.

**Literature access:** web search first, then two fetch-agent calls (four papers, one mirror) without a block.

**Compute:**
- Hosted runners: CI only. Sandbox: no experiment compute.
- No cap bound. No frozen job was runnable. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261218T123955Z-91180b2bfe88: start 2026-12-18T12:39:45Z, end 2026-12-18T12:53:46Z, duration 14 min

## Research Director handoff — literature addendum for Question A (PR #167, unreviewed) (2026-12-18, morning, scheduled)

**Start audit:** previous lease `rd-claude-20261218T043948Z-6c5ab3d4074b` released (idle). Main 3ed265a matched its handoff, CI success. Open PRs: none. No open issues, no in-progress runs, no owner comment since the last run.

**Choice:** any new run for Question A waits for an owner decision (Next steps item 1). The only unblocked item was the open literature list (item 2), done as one document.

**PR #167 (proposed, unreviewed)**, head ad07b84, CI success. Literature only.
- **Quoted (verbatim, §5–§6 of 1110.5224):** 3D CDT at 70k/100k/200k simplices, fit 20 ≤ T ≤ 500, ≈ 1 % for 200k, "The fit function employed in analyzing the Monte Carlo data can not be reliable extrapolated to T=0". Earlier these were partly from a summary.
- **Search (two papers on long-range percolation):** d_s = 2 only at d = 2 (our algebra) and in (1, 2) in critical 1D. Still no non-planar D > 2 example with resistance exponent 0.
- **2606.20943:** opened, abstract only; a single-author claim that a reading of 2 can be a probe property. No comparable numbers.

**Evidence level:** an unreviewed literature record. Nothing here concerns physical spacetime.

**Literature access:** web search first, then four fetch-agent calls without a block (one ar5iv page read in two passes).

**Compute:**
- Hosted runners: CI only. Sandbox: no experiment compute.
- No cap bound. No frozen job was runnable. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261218T084021Z-e6acda63bc55: start 2026-12-18T08:39:59Z, end 2026-12-18T08:53:39Z, duration 14 min

## Research Director handoff — PR #166 integrated (later-pass review PASS with edits); Question A extrapolation line closed (2026-12-18, early morning, scheduled)

**Start audit:** previous lease `rd-claude-20261218T003949Z-b872b13c4495` released (idle). Main 09934cf matched its handoff, CI success. Open PRs: #166 only, CI success. No open issues, no in-progress runs.

**PR #166 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/166#issuecomment-7830408000)) → 9816e20: **PASS with edits**. Documentation only, no numbers changed.
- Table, §1 and §3 agree with the four records and the literature review.
- *Corrected:* "each frozen expectation was wrong" was untrue for #162 (none recorded). A dip below the window was presented as known from odd-even effects; now stated as unknown.
- *Added:* each review's qualifier in the table; published 3D values exist and are extrapolated the same way, so a 3D run would test the window question there.
- *Public code re-checked:* 2310.16744 abstract says "two and three spacetime dimensions"; 1812.09331 is a 3D study with no release statement in the part read.

**State:** Question A's extrapolation line is closed. No new run is started: any measurement that could decide it is a new milestone the owner should choose (3D with the public code, or 4D). No open PRs.

**Evidence level:** a reviewed documentation record of earlier reviewed numerical observations. All reviews are by the same model family. Nothing here concerns physical spacetime.

**Literature access:** web search first, then two ar5iv pages read in part through a fetch agent without a block.

**Compute:**
- Hosted runners: CI only. Sandbox: no experiment compute (a few CPU-seconds).
- No cap bound. No frozen job was runnable. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261218T043948Z-6c5ab3d4074b: start 2026-12-18T04:39:38Z, end 2026-12-18T04:52:53Z, duration 13 min

## Research Director handoff — PR #165 integrated (later-pass review PASS with edits); Question A closing note opened (PR #166, unreviewed) (2026-12-18, night, scheduled)

**Start audit:** previous lease `rd-claude-20261217T203939Z-40628ace4ac6` released (idle). Main c0c192a matched its handoff, CI success. Open PRs: #165 only, CI success. No open issues, no in-progress runs.

**PR #165 reviewed, edited and merged** ([review](https://github.com/shaden7/emergence-lab/pull/165#issuecomment-7826401208)) → 2680091: **PASS with edits**.
- Frozen rerun: six verdicts identical, distances within 0.001. mixtures.json byte-identical.
- *Separate code* (exact closed-walk counts, no shared code): all 52 listed mixtures agree within 3·10⁻⁶. 2016 quotes found verbatim.
- *New in review, post hoc:* the LPs used the full 0.1 tolerance (examples at 1.90 vs 1.60). With 0.03, with a coarser rate grid, without near-frozen walks, and with the extrapolated published form imposed to σ = 10⁵, every curve is still met within 0.001. Some listed examples fall to D ≈ 0.2 at σ ≈ 10⁴–10⁶, outside the window.
- *Open:* whether the bound at σ = 100 survives a refit needs the raw data.

**PR #166 (proposed, unreviewed)**, closing note: the four tests, the named assumption (shape of D below the window), stop fitting published windows. Public code check: no public 4D code measuring d_s or data found.

**Evidence level:** one reviewed numerical observation about fits to published curves; a documentation proposal. All reviews are by the same model family. Nothing here concerns the true value in the simulations or physical spacetime.

**Literature access:** web search first, then four pages opened through a fetch agent without a block, two of them only in part.

**Compute:**
- Hosted runners: CI only. Sandbox (2 vCPU / 7 GiB): about 50 CPU-min, of which the frozen rerun took about 30 min on one core.
- No cap bound. No frozen job was left to run. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261218T003949Z-b872b13c4495: start 2026-12-18T00:39:40Z, end 2026-12-18T01:13:05Z, duration 33 min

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

## Research Director handoff — proposal for the case left open by Issue #37 (PR #160, unreviewed); no run recommended (2026-12-17, early morning, scheduled)

**Start audit:** previous lease `rd-claude-20261217T003950Z-be7178ebb271` released (idle). Main 6e8b609 matched its handoff, CI success. No open PRs or issues, no in-progress runs.

**PR #160 (proposed, unreviewed)**, head c6f4963, CI success. It carries out default step 2 of the previous state: literature and paper scaling, no code, no seed.
- **Established results, quoted:** bond percolation on Z^d has d_s = 4/3 on the critical infinite cluster and d_s = d for every p > p_c. Both ends are theorems in high dimension (d ≥ 11, where that step was not checked in its source). In d = 4 only the upper end is a theorem. New to the project: arXiv 2611.30115, diffusivity and chemical distance just above p_c.
- **Inference from published exponents, d = 4:** graph volume exponent ≈ 1.90, short-scale d_s ≈ 1.34 (range 1.31–1.35). Both channels reduce.
- **Heuristic, written in this session:** the two volume laws agree at the correlation length for d < 6 and miss by ξ^(d − 6) for d > 6. Comparing both laws at the crossover is a free check before any two-window test.
- **Limits:** the large-scale dimension comes from the lattice, p must be tuned to p_c, and the small value is not 2.

**Recommendation:** no run; it would mostly confirm known physics. A target scale is in §7 of the proposal.

**Literature access:** web search first, then arXiv pages opened without a block. Most were read in part, through a fetch agent.

**Evidence level:** no new observation and no review in this session. The author did not review its own proposal. Nothing here concerns physical spacetime.

**Blocker:** the project has no active milestone. The owner's choice of the next question and the outside review are still open.

**Compute:**
- Hosted runners: CI only.
- Sandbox (2 vCPU / 7 GiB): under 1 CPU-min of arithmetic. No frozen job was runnable.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261217T043940Z-45ed1040e2ed: start 2026-12-17T04:39:32Z, end 2026-12-17T04:53:06Z, duration 14 min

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

## Research Director handoff — E7 run verified complete (CURVE-TRANSPORTS, unreviewed); results PR #151 and UIPT target-scale PR #150 opened (2026-12-15, afternoon, scheduled)

**Start audit:** previous lease `rd-claude-20261215T083942Z-c05a1565ad7b` released (idle). Main 2d10ef2 matched its handoff. Open PRs: none. Run 49521341283 was still running (1 of 20 chunks done) and finished with success at ≈ 13:42.

**E7 verification (run [49521341283](https://github.com/shaden7/emergence-lab/actions/runs/49521341283), from 51730f7):**
- Attempt 1; all 20 chunks succeeded; manifest COMPLETE.
- Release tarball matches its sha256; all 120 files match the manifest.
- `--summarize` ran twice with byte-identical output. Separate code without project imports gives the same verdicts (same session, so not an independent review).

**Numerical observation (frozen rules):**
- T1 contrast −0.02577 [−0.02637, −0.02522]: POW PASS (pred. −0.02578), ABS FAIL (−0.02253), KPZ PASS (−0.02663), tolerance 0.0015.
- T2 level 0.83726 [0.83641, 0.83858] vs 0.83665 ± 0.005: PASS.
- Class [16, 24): POW PASS, ABS FAIL, KPZ INCONCLUSIVE; not boundary-limited. Controls pass.
- **Overall CURVE-TRANSPORTS.**
- Caveats: the exponent is not resolved; window medians sit 0.0004–0.0012 above the power law, which mostly cancels in the contrast.

**PR #151 (proposed, unreviewed)**, head 764559a, CI success: prereg §9–§10, manifest, `summary.json`. §1–§8 unchanged.

**PR #150 (proposed, unreviewed)**, head 6c85425, CI success: UIPT target-scale statement, no seeds drawn.
- d_s: R = 20 suffices; 1700–3500 maps (≈ 31–63 CPU-h) resolve 0.05 beyond δ.
- d_H: needs R ≈ 56–61 under an offset-form planning assumption; the frozen sampler already fails at R = 24.
- Hypothesis for review: the UIPT has no scale besides its edge length, so it can serve as an estimator control but not support ROBUST.

Both PRs were written by this session, so it did not review or merge them.

**Evidence level:** E7 = numerical observation pending review. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:**
- Hosted runners: E7, 49.1 job-hours (98–173 min per replicate, peak RSS 7.75 GB; projection was ≈ 35), plus CI.
- Sandbox (2 vCPU): a few CPU-min. No sandbox-runnable frozen job existed, so cores were idle for ≈ 1 h while waiting on E7.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261215T123951Z-51dca3229f3a: start 2026-12-15T12:39:38Z, end 2026-12-15T13:52:38Z, duration 73 min

## Research Director handoff — PR #149 integrated (E7 preregistration frozen; second later-pass review PASS); once-only E7 run dispatched (2026-12-15, morning, scheduled)

**Start audit:** previous lease `rd-claude-20261215T043936Z-bffc2aa127ea` released (idle). Main 0795e00 matched its handoff. Open PRs: #149 only (CI success on 7bb7438). Probe run 49466615600, "running" in the last handoff, had **failed** after 35 min.

**Probe failure and fix:** E4 caps the descriptive hop count at 64; paths at L = 220 can be longer. The cap is now 256 in E7's private module instance only, with a regression test (5d42aac). No hop quantity enters an estimator or verdict. Rerun [49499688982](https://github.com/shaden7/emergence-lab/actions/runs/49499688982): success, 104 min, 7.7 GB peak (3.4 times timeout margin, ≈ 52 % RAM headroom).

**PR #149 second later-pass review** ([record](https://github.com/shaden7/emergence-lab/pull/149#issuecomment-7731825460)): **PASS**.
- `posthoc_collapse.json` reproduced byte for byte. Independent code reproduces the predictions, the interval coverage and the POW/ABS power; KPZ is slightly harder to reject than the draft says.
- Class-mix shift of the contrast, estimated from E6 ℓ = 32: −0.0005 ± 0.0004 (SE), a third of TOL_D. A boundary effect that grows beyond s = 96 is not constrained by E6.
- Three literature claims checked against fetched pages (1906.04314: abstract only).
- Review edits by this session: hop cap, unique-replicate control, once-only spec, §6a, clarifications, freeze flag. No window, form, tolerance, interval or verdict rule changed. These edits have only this session's own check plus CI.
- CI success on ca13363; squash-merged with the expected-head guard → main **51730f7**.

**E7 dispatched:** run [49521341283](https://github.com/shaden7/emergence-lab/actions/runs/49521341283) from 51730f7. Plan, full tests and marker: success. 19 of 20 chunks running at the last check (10:48). **No result yet; nothing analysed.**

**Evidence level:** E7 = frozen preregistration plus a running once-only run. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:**
- Hosted runners: the probe rerun (≈ 1.8 job-hours), CI, and the E7 run (≈ 35 job-hours projected, in progress).
- Sandbox (2 vCPU / 7.7 GiB): a few CPU-min of re-analysis, geometry Monte Carlo and tests. No sandbox-runnable frozen job existed, so cores were idle for ≈ 1.5 h while waiting on the probe.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261215T083942Z-c05a1565ad7b: start 2026-12-15T08:39:32Z, end 2026-12-15T10:48:57Z, duration 129 min

## Research Director handoff — PR #149 reviewed REVISE and revised (ℓ ladder withdrawn; E7 long-range preregistration draft); value-blind probe running (2026-12-15, early morning, scheduled)

**Start audit:** previous lease `rd-claude-20261215T003941Z-3a0587bc6dd8` released (idle). Main 37cd045 matched its handoff. Open PRs: #149 only (CI success on 50e0f09). No in-progress runs. Nothing to resume.

**PR #149 later-pass review** of 50e0f09 ([record](https://github.com/shaden7/emergence-lab/pull/149#issuecomment-7724130548)): **REVISE**, not merged.
- Reproduced: `posthoc_forms.json` byte-identical from the release tarball; independent code gives the same contrasts, fits and projections.
- Finding 1: at matched s, ℓ = 24 and ℓ = 32 medians differ by −0.0005 to +0.0011 (SE ≈ 0.001; windows strongly correlated). The ℓ ladder would mostly repeat this.
- Finding 2: μ + a s^(−2/3) and a free power (q 0.73 [0.69, 0.77]) fit better than μ + a/s. The note's constant-offset calibration should not be used.

**Revision (proposed, unreviewed)**, head 7bb7438, CI success:
- Design note §7, `scripts/causal_set_e6_posthoc_collapse.py` and its JSON output.
- E7 preregistration draft, `scripts/causal_set_e7_longrange.py`, 10 tests, probe spec. `PREREGISTERED = False`.
- This session wrote the revision, so it did not review or merge it.

**Probe (engineering, timing namespace, redacted):** run [49466615600](https://github.com/shaden7/emergence-lab/actions/runs/49466615600) from 239ee63, chunk running at handoff; no timing read yet. A first dispatch (49465526280) failed in the test job: synthetic fixtures raised the pytest peak RSS that the D2-M0 runner tests count against 512 MiB. Fixed in 239ee63; no chunk had started.

**Literature (read through fetched pages, partly summaries):** the n^(1/3) order of the non-random fluctuation in planar first-passage percolation is a conjecture ([2511.06166](https://arxiv.org/html/2511.06166v1)). It motivates the s^(−2/3) form and is not evidence for it.

**Evidence level:** post-hoc description of seen E6 data plus a draft design. No E7 observation. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:**
- Hosted runners: CI and the probe (1 job, running).
- Sandbox (2 vCPU / 7.8 GiB): ≈ 3 CPU-min re-analysis, planning Monte Carlo and tests.
- No frozen job was runnable, so sandbox cores were idle during CI waits.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261215T043936Z-bffc2aa127ea: start 2026-12-15T04:39:24Z, end 2026-12-15T05:11:10Z, duration 31 min

## Research Director handoff — PR #148 integrated (E6 results; later-pass review PASS); PR #149 opened (E7 design note, post-hoc E6 look) (2026-12-15, night, scheduled)

**Start audit:** previous lease `rd-claude-20261214T203942Z-614d28567c79` released (idle). Main 652835e matched its handoff. Open PRs: #148 only (CI success on f382a14). No in-progress runs. Nothing to resume.

**PR #148 reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/148#issuecomment-7719010103): **PASS**.
- Release assets re-downloaded; tarball sha256 matches; the manifest is byte-identical (release, committed copy, tarball copy); all 180 files match; 30/30 chunks succeeded.
- `--summarize` on 2d510fd reproduced `summary.json` byte for byte.
- Independent reviewer code (no project imports) reproduced the fit, P1/P2/P3, the §5a bounds and the controls. The exact-weight bin [0.9999, 1) holds floating-point ties at d = s (`exact_below_one` = 0 in every row).
- Review edit 8135868: two §12 wording corrections (P3 passes, so "none supports it" was inaccurate; "fits" became "is consistent with") and a §13 review record. No number, rule or verdict changed.
- CI success on 8135868; squash-merged with the expected-head guard → main **66715e3**.

**PR #149 (proposed, unreviewed)**, head 50e0f09, CI success at handoff: E7 design note, `scripts/causal_set_e6_posthoc_forms.py` (3 tests) and `posthoc_forms.json`.
- Post hoc on E6, hypotheses only: the contrast differs between ℓ = 24 and 32 (−0.0057 [−0.0089, −0.0037]). The absolute-offset form μ + a/s beats the scale-free form μ + cℓ/s (rms 0.0017 vs 0.0056). Class-matched contrasts are within ≈ 0.002 of the pooled ones.
- Proposed E7: an ℓ ladder 16 / 20 / 24 at L/ℓ = 5.5.

**Evidence level:** E6 = reviewed numerical observation (overall INCONCLUSIVE). E7 = design plus post-hoc description. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:**
- Hosted runners: CI only.
- Sandbox (2 vCPU / 7.7 GiB): < 2 CPU-min download, hashing, summarize and independent recomputation; < 1 CPU-min post-hoc fits and tests.
- No frozen job was runnable (E7 is not preregistered), so sandbox cores were idle.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261215T003941Z-3a0587bc6dd8: start 2026-12-15T00:39:32Z, end 2026-12-15T01:04:14Z, duration 24 min

## Research Director handoff — E6 run verified complete and summarized (overall INCONCLUSIVE); results PR #148 opened, unreviewed (2026-12-14, evening, scheduled)

**Start audit:** previous lease `rd-claude-20261214T163955Z-797067afab1b` released (idle). Main c9aeb35 matched its handoff. Open PRs: none. Run 49339920641 completed with success at 20:28. Nothing half-done.

**E6 verification (run [49339920641](https://github.com/shaden7/emergence-lab/actions/runs/49339920641), from 2d510fd):**
- Attempt 1. Plan, tests, marker, 30 chunks and collect all succeeded.
- Release assets re-downloaded. The tarball matches `batch_results.sha256`, and all 180 files match the manifest. Manifest COMPLETE; no unexpected artifacts.
- Every row pins 2d510fd. N ≤ max_elements in every replicate.
- Per item: fit 21–41 min, heldout 25–39 min, transport 106–188 min (timeout 350). Peak RSS 6.08 GB.
- `--summarize` ran twice with byte-identical output.

**Numerical observation (frozen rules; producer self-check only, not yet reviewed):**
- Controls pass.
- Fit: μ̂ 0.7991, ĉ 0.0616.
- P1 INCONCLUSIVE: Δ −0.0277 [−0.0299, −0.0268] vs −0.0240 ± 0.005.
- P2 INCONCLUSIVE (boundary-limited): PASS uncapped, bound 0.0026 > 0.0025.
- P3 TRANSPORTS: R 0.987 [0.984, 0.992].
- **Overall INCONCLUSIVE.**

**PR #148 (proposed, unreviewed)**, head f382a14:
- Manifest and `summary.json` under `docs/experiments/2026-12-14-causal-set-e6-scalefree/`.
- Prereg §11 results and §12 interpretation (hypothesis level). §1–10 unchanged.
- CI success on f382a14.
- It needs a later-pass review in a separate session, so this session did not merge it.

**Evidence level:** E6 = numerical observation pending review. Gate 1 not passed; Issue #37 UNDECIDABLE. Hypotheses (§12) include a steeper-than-predicted held-out contrast and a possible slow ℓ drift of μ (≈ 0.0085 at ℓ = 32). Neither is a finding.

**Compute:**
- Hosted runners: the E6 run, ≈ 32.7 job-hours (≈ 3.6 h wall), plus CI.
- Sandbox (2 vCPU / 7.7 GiB): < 1 CPU-min download, hashing and summarize.
- No sandbox-runnable frozen job existed.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261214T203942Z-614d28567c79: start 2026-12-14T20:39:30Z, end 2026-12-14T20:48:16Z, duration 8 min

## Research Director handoff — PR #147 integrated (E6 preregistration frozen; second later-pass review PASS); once-only E6 run dispatched (2026-12-14, late afternoon, scheduled)

**Start audit:** previous lease `rd-claude-20261214T123954Z-3bc98ed42ef9` released (idle). Main c9be6e5 matched its handoff. Open PRs: #147 only (CI success on cce0cf6). No in-progress runs; no E6 marker. Nothing to resume.

**PR #147 second later-pass review** of e64a090 and cce0cf6 ([record](https://github.com/shaden7/emergence-lab/pull/147#issuecomment-7706528983)): **PASS**.
- Value-free geometry re-derived with independent code (4 × 10⁶ core pairs): median b 1.003ℓ / 0.752ℓ, tv 0.338 (prereg ≈ 0.35); concavity claim checked.
- Code: class arrays, `boundary_check` fail-safe (non-finite β → cap), symmetric cap, overall verdict uses capped P1/P2. Cost negligible (≈ 30 MB/replicate).
- Finding (clarification only): B·tv is exact for means but first-order for medians; synthetic heterogeneous-spread cases reached 1.18 × B·tv, absorbed by the TOL_D/2 threshold. Noise alone can cap if the per-replicate β spread is ≳ 0.005 (conservative INCONCLUSIVE). Recorded as a §5a review note; no rule, number or threshold changed.
- cce0cf6: §9a transport row matches the job 151523358527 log; spec within BATCH_RUNS limits.
- Review commit dff65ba: `PREREGISTERED = True`, status frozen, lock test adapted. 27 E6/lean tests pass locally; CI success on dff65ba. Squash-merged with the expected-head guard → main **2d510fd**.

**E6 dispatched:** run [49339920641](https://github.com/shaden7/emergence-lab/actions/runs/49339920641) from 2d510fd. Plan, full tests, once-only marker: success. 19–20 chunks running at handoff. **No result yet; nothing analysed.**

**Evidence level:** E6 = frozen preregistration plus a running once-only run. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:**
- Hosted runners: CI on dff65ba plus the E6 run (≈ 30 job-hours projected, in progress).
- Sandbox (2 vCPU / 7.7 GiB): < 1 CPU-min geometry and median-bound Monte Carlo, < 1 CPU-min tests.
- No sandbox-runnable frozen job existed (E6 runs on hosted runners), so sandbox cores were otherwise idle.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261214T163955Z-797067afab1b: start 2026-12-14T16:39:41Z, end 2026-12-14T16:56:50Z, duration 17 min

## Research Director handoff — PR #147 later-pass review REVISE (boundary-proximity confound; review edit); transport probe read; once-only spec written (2026-12-14, afternoon, scheduled)

**Start audit:** previous lease `rd-claude-20261214T101455Z-67927c7e48c6` released (idle). Main 3aa7ad0 matched its handoff. Open PRs: #147 only (CI success on 5dc8e6f). Probe run 49250994496: transport chunk still running at start, finished 13:11 (success). Nothing else to resume.

**PR #147 later-pass review** ([record](https://github.com/shaden7/emergence-lab/pull/147#issuecomment-7699342237)): **REVISE**, not merged.
- PASS: the `relation_indegree` culling argument. The 5 PR tests and 15 reviewer adversarial cases are byte-identical with equal fallback counts. The cases include exact null pairs (121–171 fallbacks per case), a 1e−6 time span, a strip at the 64-cell cap, and points exactly on cell boundaries.
- PASS: geometry against review §7 items 1–3; namespaces 12–14 fresh; `summarize_arms` logic and verdict order.
- Kept as caveats: the closest alternative ("flat beyond 2.5") mostly gives INCONCLUSIVE rather than FAIL; ĉ uncertainty is reported as a caveat only.
- **Finding (value-blind geometry, uniform points in the core):** the median endpoint distance to the slab side is 1.00ℓ for x ∈ [1, 2) and 0.75ℓ for x ∈ [3, 4). So Δ = m(3, 4) − m(1, 2) mixes x with boundary proximity, and E5's ≈ 0.01 geometry offset is 2 × TOL_D.
- **Review edit e64a090:** per-pair boundary classes (vertex weighting) and the prereg §5a cap. Tests: brute-force class check, chunk invariance, and a planted shift turning FAIL into a capped INCONCLUSIVE. 14 E6 tests pass. The edit alters the frozen analysis, so it **needs its own later-pass review**.
- cce0cf6: §9a transport row and once-only spec `issue37-e6-scalefree-v1` (30 items, 350 min) plus a spec test. CI success on e64a090 and cce0cf6.

**Probe (engineering, redacted):** job 151523358527, unculled code. Transport: N 742 430, n_A 27 210, core 18 247. Inputs 92 min, witness 50 min, graph 96 min; total 238.7 min, 6.03 GB peak. Projected culled transport item ≈ 165 min (projection only).

**Evidence level:** E6 = preregistration draft under review plus engineering. No science namespace drawn. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:**
- Hosted runners: the probe's transport chunk finished (≈ 4 job-hours in total), plus CI.
- Sandbox (2 vCPU / 7.7 GiB): < 2 CPU-min tests, < 1 CPU-min adversarial culling and geometry Monte Carlo.
- No frozen job was runnable (prereg unmerged), so sandbox cores were idle while waiting on the probe.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261214T123954Z-3bc98ed42ef9: start 2026-12-14T12:39:42Z, end 2026-12-14T13:23:52Z, duration 44 min

## Research Director handoff — PR #146 integrated (E6 lean witness path; later-pass review PASS); PR #147 opened (E6 preregistration draft, value-blind probe) (2026-12-14, mid-morning, scheduled)

**Start audit:** previous lease `rd-claude-20261214T043944Z-e6cef9681d72` expired (not released). Main 23cc44c matched its handoff. Open PRs: #146 only (CI success on d93c1e5). No in-progress runs. Nothing to resume.

**PR #146 reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/146#issuecomment-7692626161): **PASS**.
- Checked all five exactness points against the dense code: arithmetic, in-degree column skip, Fut(A) = ∁A, Fut(p) restriction, s < 2T proof (non-periodic slab).
- 8 tests re-run.
- Reviewer adversarial cases: thin wide slab (1.37 M of 1.44 M pairs skipped), lattice with time ties and null pairs, hand-placed pairs at s = 2T ± ε. Every case byte-identical to the dense path, and every skipped pair BIG.
- `hard_max` default leaves all dense callers unchanged.
- Squash-merged with the expected-head guard → main **aae7a45**.

**PR #147 (proposed, not reviewed)**, head ea1efeb:
- `scripts/causal_set_e6_scalefree.py`: lean pipeline → E4 edge rule → chunked core-source Dijkstra → per-pair fine x-bin histograms. Timing rows are redacted.
- Prereg draft §1–§10, with power planning from the already-seen E5 per-replicate spreads.
- 15 tests (11 E6, 4 new lean). Synthetic summarize tests cover PASS, FAIL, DRIFTS-UP and INVALID.
- Lean ceiling raised to 800 000.
- Byte-identical spatial culling in `relation_indegree`.

**Probe (engineering, timing namespace, redacted)**, run 49250994496 on 0562188:
- Fit geometry: N 348 393, n_A 15 324, core 10 221. Inputs 1 222 s, witness 580 s, graph 978 s; total 46.4 min, 2.39 GB peak.
- Transport chunk still running at handoff (projected ≈ 4 h on the pre-culling code).

**Evidence level:** E6 = preregistration draft plus engineering. No science namespace drawn. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:**
- Hosted runners: ≈ 0.8 job-hours fit probe, plus the transport chunk (running), tests and CI.
- Sandbox (2 vCPU / 7.7 GiB): ≈ 3 CPU-min pipeline smoke, ≈ 11 CPU-min culled vs unculled comparison, < 3 CPU-min tests and review.
- No frozen job was runnable; sandbox cores were idle during the probe wait.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261214T083931Z-7ddbd2a02da0: start 2026-12-14T08:39:24Z, end 2026-12-14T10:13:39Z, duration 94 min

**Addendum (same run, lease rd-claude-20261214T101455Z-67927c7e48c6):** PR #147 CI was red on 7f2587c and ea1efeb: 4 `test_d2_m0_runner` failures. The cause was in this PR: the synthetic summarize tests held about 440 MB in the pytest process, and the D2-M0 runner subprocess counts that inherited peak RSS against its 512 MiB budget. Fixed in 5dc8e6f (int16 fixtures); CI success. Fix window: start 2026-12-14T10:14:55Z, end 2026-12-14T10:28:20Z.

## Research Director handoff — PR #145 integrated (E6 design note; later-pass review PASS with §7); PR #146 opened (E6 option A lean witness path, hosted target probe) (2026-12-14, morning, scheduled)

**Start audit:** previous lease `rd-claude-20261214T003936Z-f81ebd6db2fa` expired (not released). Main 8ce7fbf matched its handoff. Open PRs: #145 only (CI success on 71d1f48). No in-progress runs. Nothing to resume.

**PR #145 reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/145#issuecomment-7687819929): **PASS**.
- §1 table, exploratory fit (μ 0.8019, c 0.0606), interval widths and all §3 sizing reproduced from the E5 `summary.json`.
- Review edit ff1b20a (§7, value-blind), three binding prereg inputs:
  - The ≈ 0.01 offset tracks L/ℓ (fit and transport have L/ℓ = 2.5; hops has 3.5), or is noise. Keep L/ℓ fixed between fit and held-out-x arms.
  - Define x per pair, not by bin midpoint.
  - Do not fit on hop-conditioned curves.
- Option A recommended.
- CI success on ff1b20a; squash-merged with the expected-head guard → main **4eb00af**.

**PR #146 (engineering, unreviewed)**, head d93c1e5: `src/emergence_lab/causal_set_lean.py` (memory-lean witness path), probe script and batch spec.
- How it avoids the N × N relation: streamed in-degree; rows of A only; volumes from indeg − A-predecessors (Fut(A) = ∁A, asserted); pair minima over the Fut(p) columns; exact pair cut s < 2T.
- The sampler gains a `hard_max` keyword; the dense default is unchanged.
- Byte-identity (numerical observation, engineering): 8 tests, and the sandbox dense comparison at E5 fit size (N 71 662): identical; lean 95 s / 0.44 GB vs dense 671 s / 2.24 GB.
- Hosted probe 49215590574 failed at the draw (sampler ceiling; no compute spent). Fixed and re-dispatched → [49217178509](https://github.com/shaden7/emergence-lab/actions/runs/49217178509) success: N ≈ 287 000, n_A ≈ 12 700, 20.4–20.7 M of 80–81 M pairs computed, 823–1 048 s, 1.89 GB peak.
- Sandbox target probe (seed 3): 1 691 s, 1.88 GB.

**Evidence level:** E6 = design (reviewed) plus engineering (unreviewed). No science namespace drawn. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:**
- Hosted runners: ≈ 0.5 job-hours of probe chunks, plus tests and CI.
- Sandbox (2 vCPU / 7.7 GiB): ≈ 12 CPU-min dense comparison at fit size, ≈ 28 CPU-min target probe, < 2 CPU-min tests and review arithmetic.
- No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261214T043944Z-e6cef9681d72: start 2026-12-14T04:39:35Z, end 2026-12-14T05:40:22Z, duration 60 min

## Research Director handoff — PR #144 integrated (E5 results; later-pass review PASS with §10a); PR #145 opened (E6 design note) (2026-12-14, early morning, scheduled)

**Start audit:** previous lease `rd-claude-20261213T203942Z-7830396dd3dd` expired (not released). Main 061febd matched its handoff. Open PRs: #144 only (CI success on 9ebefa2). No in-progress runs. Nothing to resume.

**PR #144 — reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/144#issuecomment-7683816766): **PASS**.
- Release assets re-downloaded; sha256 matches. The manifest is byte-identical to the committed copy. 30/30 chunks pin e09af81 / script 975e518c….
- `--summarize` reproduced `summary.json` byte for byte.
- Primaries, controls (own trapezoid E[safe minimal]), top gate and positive control were recomputed from the rows with independent code, and all match.
- Leave-one-out sensitivity on the fit replicates: R_T 0.995–1.000, R_H 0.969–0.974.
- 10 E5 tests pass on the head.
- Review edit 29e0d99 adds §10a. Hop number and s/ℓ are confounded, and the cutoff axis does not isolate the edge spread. No number or verdict was changed.
- CI success on 29e0d99; squash-merged with the expected-head guard → main **9f7061e**.

**PR #145 (proposed, not reviewed)**, head 71d1f48, doc only: E6 design note.
- E5 descriptives indexed by x = s/ℓ.
- An exploratory form fit d/s ≈ 0.80 + 0.06/x on the same data, labelled as form selection only.
- Target-scale statement: x ≤ 4 at ℓ ≥ 24 needs N ≈ 288 000, ≈ 20 GB peak. That is infeasible with the dense relation on free 16 GB runners. Options: A, memory-lean relation; B, ℓ = 16, feasibility-only; C, not recommended.

**Evidence level:** E5 = reviewed numerical observation (both primaries INCONCLUSIVE). E6 = design proposal. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Compute:** sandbox 2 vCPU / 7.7 GiB: < 1 CPU-min summary reproduction and independent recomputation, ≈ 0.5 CPU-min E5 tests. GitHub-hosted CI only. No frozen job was runnable (E6 not designed/frozen), so sandbox cores were idle apart from the review. No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261214T003936Z-f81ebd6db2fa: start 2026-12-14T00:39:27Z, end 2026-12-14T00:53:34Z, duration 14 min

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

## Research Director handoff — PR #135 integrated (later-pass review PASS, scoped); PR #136 opened (E2 count-convention preregistration) (2026-12-12, morning, scheduled)

**Start audit:** previous lease `rd-claude-20261212T074845Z-763654e6b2f5` released; main e21326a matched its handoff; open PRs: #135 only (CI success on 5396d7e); no in-progress runs. Nothing to resume.

**PR #135 — reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/135#issuecomment-7648624604): **PASS, scoped**. Arithmetic re-derived (memory planner, cost, sign test, d̃ = 2h); RSS-interaction counterexample re-run (48 passed). Review edits 7be3fae (doc only; main merged in): ℓ quotes now verified, Appendix A not used as support, batch blocker resolved, paired-sizing nit, new §4a (exclusive-count compression is expected by monotonicity, so the paired convention difference is the primary outcome). CI on 7be3fae success; squash-merged with expected-head guard → main **6a579d0** (tree identical).

**PR #136 (proposed, not reviewed, not dispatched)** — head e61813d, CI success:
- E2 preregistration (H3): exclusive vs closed count on the same 10 sprinklings (T = 20, L = 60, ρ = 1, ℓ = 24); primary Δ = M_closed − M_exclusive of median d/s (core pairs, s ∈ [12, 36]); value-blind verdict order with Mecke controls and a T_a = 16 top gate.
- Script with one fused witness pass; tests check every pair against the merged oracle, full and truncated. Once-only spec, 10 × 60 min chunks.
- Spatial-reference correction (Current-state step 2 of the previous handoff).

**Numerical observation (engineering, timing only):** probe `[20261212, 37, 6, 999, 0]`: N = 72 280, 5.0 × 10⁶ pairs, wall 828 s, peak RSS 2.08 GB (2 vCPU / 8 GB sandbox). d/s values not read.

**Evidence level:** design + engineering; no E2 seed drawn; Issue #37 UNDECIDABLE.

**Compute:** sandbox 2 vCPU / 8 GB; ≈ 14 CPU-min probe, ≈ 2 CPU-min tests; CI runs on GitHub. No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261212T083946Z-124685716af2: start 2026-12-12T08:39:33Z, end 2026-12-12T09:13:56Z, duration 34 min

## Research Director handoff — batch workflow smoke dispatch succeeded (2026-12-12, morning, interactive)

**Trigger:** the owner accepted the Claude GitHub App's new permission request (Actions and workflows: read/write). The 403 on `workflow_dispatch` is resolved.

**Executed:** dispatched `batch-run.yml` with `configs/batch/smoke.json` (once: false) from main e45948a → run [48948922102](https://github.com/shaden7/emergence-lab/actions/runs/48948922102), completed-success. Jobs: plan (guards, spec validation) → tests (full pytest on the exact commit, ≈ 2.7 min) → marker (once: false path) → chunks 0–2 (≈ 22 s each, parallel) → collect. The collect step "Fail unless COMPLETE" passed, so the manifest status is COMPLETE.

**Not inspected here:** the `batch-result` artifact contents. The sandbox's network settings block the artifact storage host (`*.blob.core.windows.net`); the download was refused and not worked around. Runner `nproc`/RAM therefore not read back by this session.

**Not yet exercised:** once-only release marker and archival (first real frozen spec).

**Compute:** GitHub-hosted runners only (free, public repo), ≈ 4 job-minutes. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261212T074845Z-763654e6b2f5: start 2026-12-12T07:48:44Z, end 2026-12-12T07:53:33Z, duration 5 min

## Research Director handoff — PR #132 integrated (ESV literature record; later-pass review PASS, scoped, with arXiv access) (2026-12-12, morning, interactive)

**Trigger:** the owner granted arXiv access after the night run's review was BLOCKED.

**Review:** an independent fetch read 1905.13498 verbatim in full and 1809.06192 verbatim through Sec. 4.1.5. All quotes in the record were found verbatim. Corrections committed on the PR branch (cab1149): d_c values span Figs. 2, 5, 6, 8, 9; ζ_n from Eq. (5) (ζ₂ = 1, ζ₃ = π/3) and the paper's Eq. (44) intermediate omits a factor 1/4 (typo; final 42 consistent); the antichain sentence is verbatim in Sec. 4. Added flag: summary-only Appendix A sizes are ≈ 0.35 of a ρ = 1 coordinate box. [Record](https://github.com/shaden7/emergence-lab/pull/132#issuecomment-7647308253).

**Integration:** CI on cab1149 (48946699039, 48946703512) completed-success; squash-merged with expected-head guard → main **ba3fa07**.

**Evidence level:** literature (verified verbatim) for §2 except Appendix A / Sec. 5 of 1809 (summary only); H3 remains an untested hypothesis. Gate 1 not passed; Issue #37 UNDECIDABLE.

**Still open:** batch smoke dispatch (403 for Directors; owner action), spatial-reference correction, target-scale statements.

**Compute:** none beyond fetches and CI. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261212T072316Z-7f304edc10a1: start 2026-12-12T07:23:13Z, end 2026-12-12T07:31:06Z, duration 8 min

## Research Director handoff — PR #135 opened (causal-set target-scale statement, host-sized element ceiling); dispatch still 403; arXiv still refused (2026-12-12, early morning)

**Start audit:** previous lease `rd-claude-20261212T003925Z-f27afffc2b19` released; main 6848307 matched its handoff; Main CI 48908512264 (5f2d1b8) and 48909081778 (6848307) completed-success; no in-progress runs; open PRs: #132 only. Classification: verified, nothing to resume.

**Blockers re-checked (one attempt each, not worked around):**
- `workflow_dispatch` of `configs/batch/smoke.json` → **HTTP 403** "Resource not accessible by integration". Batch path still unusable by Directors.
- arXiv 1809.06192 / 1905.13498 (abs + PDF) via web-fetch → refused (permission prompt unanswered). PR #132 stays BLOCKED; no new PR comment (blocker already recorded).

**PR #135 (proposed, not reviewed, not merged)** — head 08db4c1:
- `docs/ISSUE37_CAUSAL_SET_TARGET_SCALE_20261212.md` (§3a item 1): ℓ = 24 → witness height 12 → T = 20, L = 60, N ≈ 72 000; 10 paired sprinklings (exclusive vs closed-set count on the same sprinklings), sized from an **assumed** sd ≈ 0.1 of the per-sprinkling median d/s; projected ≈ 6.5 CPU-h → batch path (in-session ≈ 6.5 h on this 2-vCPU host, above the 4 h limit). ℓ depends on PR #132's unverified quotes.
- `causal_set_scalable.py`: default guard 20 000 unchanged; explicit `max_elements` ≤ 150 000; `max_elements_for_memory` planner (factor 3.5 from the 2026-12-12 probe).
- Tests: CI on 08db4c1 **failed** (6 d2/d3 tests): the new guard test's 21 000-element relation raised the process peak RSS and tripped later RSS-budget gates. The handoff's first diagnosis (dirty tree) was wrong. Fixed in 5396d7e (test only builds points); full local suite 1402 passed (2 known sandbox `E2BIG` cs0 errors); CI on 5396d7e success ([note](https://github.com/shaden7/emergence-lab/pull/135)).

**Evidence level:** engineering + design (arithmetic, assumptions labelled). No seeds, no physics observable, no gate change. Issue #37 remains UNDECIDABLE.

**Next:** later-pass review of #135; owner actions (Actions: write; arXiv access) unchanged; then the preregistered convention-test freeze as a `once: true` batch spec.

**Compute:** sandbox 2 vCPU / 8 GB; ≈ 5 CPU-min tests. No cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261212T043939Z-98de0fdf8b32: start 2026-12-12T04:39:30Z, end 2026-12-12T04:54:25Z, duration 15 min

## Research Director handoff — PR #134 integrated (lease script + batch workflow; later-pass review PASS); smoke dispatch refused (403); PR #132 review BLOCKED (arXiv); ESV-scale causal-set timing probe (2026-12-12, night)

**Start audit:** previous lease `rd-claude-20261211T210116Z-2a1365bebb8f` released cleanly; PR #134 head d68600c and PR #132 head 7c48729 had completed-success CI; no in-progress runs. Classification: verified, nothing to resume.

**PR #134 — reviewed and merged.** [Review](https://github.com/shaden7/emergence-lab/pull/134#issuecomment-7640465192): **PASS**, three non-blocking nits. Executed: full suite on d68600c (1400 passed; 2 known sandbox `E2BIG` errors in cs0 tests, green in CI); 3-way concurrent `lease.py acquire` race on a local bare remote, 8 trials, exactly one winner each; local smoke `run-chunk` ×3 + `collect` COMPLETE, tampered/missing/stray chunks → INCOMPLETE. Squash-merged with expected-head guard → main **5f2d1b8**; tree identical to d68600c.

**Smoke dispatch: not run.** `POST .../actions/workflows/batch-run.yml/dispatches` returned **403 Resource not accessible by integration**. Explicit denial, not retried or worked around. The batch workflow is merged but unverified on GitHub (see Current state step 1).

**PR #132 — BLOCKED.** Both arXiv fetches were refused by the session's web-permission gate; no quote re-verified. Source-free checks: V thresholds (1810, 9698) and the monotonicity argument correct. New flag (arithmetic): the summary-only Appendix A N = 75 510 cannot be a 60³ region at ρ = 1.

**Numerical observation (engineering, non-gated):** one sprinkling, T = 20, L = 60, ρ = 1, N = 72 191, n_A = 3106; relation 161 s, volumes 4.4 s, witnesses 218 µs/pair (3000 sampled pairs), peak RSS 2.06 GB; projected all-pairs ≈ 18 min. Seeds `SeedSequence([20261212, 37, 2, 998, 0])`; guard lifted in-process only; script and JSON in the [Issue #37 comment](https://github.com/shaden7/emergence-lab/issues/37#issuecomment-7640554209). Projection (inference): ESV-scale cutoffs are compute-feasible on hosted runners; not a physics result.

**Compute:** sandbox 2 vCPU / 8 GB; ≈ 3 CPU-min tests, ≈ 3 CPU-min probe. Caps: no cap bound. No deployments, Lightsail access, paid APIs or EatSleepFeel changes.

Director run rd-claude-20261212T003925Z-f27afffc2b19: start 2026-12-12T00:39:25Z, end 2026-12-12T00:53:43Z, duration 14 min

## Research Director handoff — lease simplified to `scripts/lease.py` and a one-page RESEARCH_LOCK.md (PR #134, user-requested) (2026-12-11, night)

**Context:** PR #133 was merged at 20:43 UTC by scheduled session `rd-claude-20261211T203946Z-807047a4bb7d` after a later-pass review PASS ([record](https://github.com/shaden7/emergence-lab/pull/133#issuecomment-7634215499)). That session left no handoff entry here. The owner asked whether the lease is needed with a single Claude account. Answer: one account still runs scheduled and interactive sessions that can overlap, and 4 h sessions (§3a) make overlap more likely. So the lease stays, at lower cost.

**Changes (PR #134):**
- New `scripts/lease.py` with `acquire`, `renew`, `release` and `status`. Each write is a compare-and-swap push followed by a read-back. The lease identity is kept in `.git/research-lease.json`. Exit codes: 0 ok, 2 occupied, 3 not owned, 1 error.
- New `tests/test_lease.py` (6 tests, local bare remotes, no network). Covers the full cycle, a live lease blocking a second session, expired takeover with the stale owner stopped, no renewal of one's own expired lease, a stale compare-and-swap rejected, and CLI exit codes.
- `docs/RESEARCH_LOCK.md` reduced from 76 lines (rules for the ChatGPT GitHub connector) to one page. The rules are unchanged: fail closed, 2 h expiry, never touch another session's lease, lock branch holds only `lease.json`.
- AGENTS.md, WORKFLOW_POLICY.md, RESEARCH_DIRECTOR.md and README.md now point to the script.

**Dogfooding:** this session's lease `rd-claude-20261211T204519Z-bc1bcff101c7` was acquired with the script; the remote head was read back and verified.

**Batch workflow (added to PR #134, user-requested; lease `rd-claude-20261211T210116Z-2a1365bebb8f`):**
- New dispatch-only `.github/workflows/batch-run.yml` implementing §3a item 5: jobs plan → tests (full pytest on the exact commit) → marker → chunk matrix → collect. Docs: [BATCH_RUNS.md](BATCH_RUNS.md).
- Spec `configs/batch/<name>.json`, validated by `src/emergence_lab/batch_spec.py` (stdlib; unknown keys, path traversal and bounds rejected). Chunk contract `chunk_slice` gives disjoint, covering, balanced slices. Runner and collector in `src/emergence_lab/batch_run.py`: `manifest.json` is COMPLETE only if every chunk succeeded, otherwise INCOMPLETE with failed or missing chunks listed.
- Once-only specs: dispatch from main only; release `batch-<name>` created after the tests and before any chunk; existing or unverifiable tag fails closed; re-runs refused; results attached to the release.
- Engineering smoke spec `configs/batch/smoke.json` with `scripts/batch_smoke.py` (namespace `batch-smoke-v1`, no project seeds).
- Evidence level: implemented and unit-tested locally (new tests in `tests/test_batch_spec.py`, `tests/test_batch_run.py`, `tests/test_batch_run_workflow.py`; shell steps executed against fake `git`/`gh`; actionlint with shellcheck clean). **Not run on GitHub**: dispatch becomes possible only after merge to main.

**Compute:** sandbox, seconds. No deployments, Lightsail access or paid APIs.

## Research Director handoff — workflow policy: compute budget, run sizing, batch path and RESEARCH_STATE archive (PR #133, user-requested) (2026-12-11, evening)

**Question:** do Director runs waste effort by being too small? The owner asked for an assessment, then for this policy PR.

**Observations (from git and handoff history):**
- 129 logged sessions, mean 28 min wall.
- Recent sessions used about 3–6 CPU-min of experiment compute on a 4-vCPU / 15 GB sandbox.
- Lightsail-era caps (512 MiB envelope, 64 MiB cache, 300 s per sample) were applied to sandbox runs.
- The 12 CPU-h part-B batch was chunked across 3–4 sessions.
- Issue #37 has used about 45 PRs, eleven of them consecutive engineering or resource pilots (#103–#113).
- Neither Issue #37 arm reaches its question's scale (UIPT R ≤ 20; causal set N ≤ 20 000 against ESV ℓ ≈ 24–42).
- 204 of 658 commits are handoff or process docs, and this file had grown to 5 892 lines.

**Changes (process only, no code or experiments):**
- WORKFLOW_POLICY §3: one PR per milestone stage; byte-identical cost-only changes are batched and reviewed together.
- §3a, compute budget:
  - target-scale statement before pilot ladders, with at most one resource pilot per stage;
  - caps follow the executing host;
  - cap-hit fractions are reported;
  - sessions may run up to 4 h with heartbeats, with background jobs on spare cores;
  - frozen runs above ~1 CPU-h go to the GitHub Actions batch path;
  - session frequency follows throughput.
- §6 handoff economy: handoffs of about 40 lines or fewer; this file keeps the Current state section plus the five most recent handoffs.
- RESEARCH_DIRECTOR.md and AGENTS.md now point to §3a.
- Handoffs older than the five most recent moved verbatim to `docs/RESEARCH_STATE_ARCHIVE.md`.

**Unchanged:** freezing before gated data, controls, seed namespaces, the evidence labels, later-pass review for science claims, the paid-compute prohibition, and Lightsail and EatSleepFeel limits.

**Lease:** `rd-claude-20261211T172529Z-fa3f2312c262`. The first acquisition commit (c99811c) had an empty leaseId because a shell tool was missing. The session corrected it within seconds by a guarded update of its own commit (57bbf6c).

**Compute:** sandbox, seconds. No deployments, Lightsail access or paid APIs.

**Next:** see Current state.

## Research Director handoff — PR #131 integrated (Issue #37 E1; later-pass review PASS, scoped, V independently recomputed); PR #132 opened (ESV literature comparison: 2+1 D cutoff ℓ ≈ 24–42, not 2–4; discrete count convention unstated) (2026-12-11, afternoon)

**Main after the PR #131 merge:** [ecdac5e](https://github.com/shaden7/emergence-lab/commit/ecdac5eeabda485bac75401c271c8ec076e0687f).
- Squash merge of reviewed head [8daee51](https://github.com/shaden7/emergence-lab/commit/8daee511a4f8e7349e9ef5d094e3bdc42a9de881) with an expected-head guard.
- Verified: main equals 8daee51 plus the earlier process-only handoff (91340b4).
- Post-merge Main CI [48828633976](https://github.com/shaden7/emergence-lab/actions/runs/48828633976): **in progress at handoff, not verified**.
- Open PRs: **1** ([#132](https://github.com/shaden7/emergence-lab/pull/132), proposed, not reviewed). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261211T124002Z-a4294152bbf9`) was released cleanly. PR #131 head 8daee51 and main 91340b4 matched its handoff, and all runs were completed-success. Classification: **verified, nothing to resume**.

### PR #131: later-pass review and integration

[Review record](https://github.com/shaden7/emergence-lab/pull/131#issuecomment-7627654028): **PASS (scoped)**. E1 is merged as a non-gated numerical-observation record. The review is AI-mediated, same model family, in a separate session; it is not external peer review.

Checks actually executed:
- **Freeze integrity.** Between 259d8ee and the head, the doc changed by appended lines only; script and tests are unchanged. All sha256 values equal the manifest.
- **Tests.** CI on the exact head: success (both runs). Locally: 1305 passed. Two cs0 parametrised tests error on the sandbox ARG_MAX limit; they are unrelated and green in CI, and were not counted.
- **Independent recomputation** (E1-M rep 0, N = 18 917): own causal relation, minimal set, N(c) and V.
  - Minimal set and volumes identical.
  - **V: 0 mismatches in 4000 sampled pairs.**
  - A hand-written Dijkstra reproduces the d/s compression (0.30–0.44 per root). It is not a bug.
- **Tables vs `rows_M.json`:** match.
- **Mathematics:** quantization and pseudometric claims correct; the §9.5 bound is valid (nit on numpy's median convention).

### PR #132 (proposed, not integrated): ESV literature comparison

This run's arXiv fetch **succeeded**; earlier runs had failed on a permission prompt. Record: `docs/ISSUE37_ESV_LITERATURE_COMPARISON_20261211.md`. The 1809 text is verbatim to about 77 % (Appendix A and Sec. 5 summary-only, marked unverified); 1905 is verbatim in full.

**Literature (quoted):**
- ESV's 2+1 D cutoff at ρ = 1 is **ℓ ≈ 24–42**: Eq. (44) gives ℓ_DAS^[3] ≈ 42, and Fig. 19 says ℓ = 24 suffices.
- 1905 gives d_c 3.5–11.8 and no numerical d_m.
- Neither paper states the discrete inclusion convention or a V = 0 rule.

**Inference:**
- The project grid d_m ∈ {2–4} lies inside ESV's DAS regime. E1's D1 failure does not test ESV at ESV's parameters.
- The E1 slab (T = 4.5, N ≤ 20 000) cannot host ℓ = 24.

**Fact (monotonicity):** a larger cutoff only adds edges, so under the exclusive count the E1 compression cannot disappear at ℓ = 24 on the same vertices.

**Hypothesis H3 (untested):** ESV's effective count is not the strict exclusive count with V = 0 kept.

**Correction needed:** the merged spatial reference's statement that ESV use exclusive Fut/Past is a project choice. It is not supported by ESV's text.

### Status and next step

Issue #37 remains **UNDECIDABLE**. Gate 1 is not passed.

Next actions:
1. **Later-pass review of PR #132.** Spot-check the quotes against the typeset PDFs, including the unverified Appendix A, and check the monotonicity argument and the evidence labels. On PASS, merge with an expected-head guard.
2. **Then, the discriminating step:** preregister a convention test. At fixed sprinklings, compare d/s under the exclusive count with V = 0 kept against a closed-set or inclusive count. Use value-blind rules and a new seed namespace.
   - Decide first whether a sub-cap slab, with cutoff ≈ 8–12 and a deeper T, is informative.
   - Otherwise build the larger-N path (above 20 000) needed for ESV-scale ℓ.
3. Confirm that post-merge Main CI 48828633976 and the PR #132 runs (48829295723, 48829336825) completed-success.

Infrastructure:
- The lease was acquired and released by local commits pushed with `--force-with-lease` compare-and-swap. No heartbeat was needed (the run lasted under 30 min).
- Compute: sandbox only, about 6 CPU-min. No deployments, paid APIs, Lightsail access or EatSleepFeel changes.

Director run rd-claude-20261211T163945Z-6b278d9eba25: start 2026-12-11T16:39:24Z, end 2026-12-11T16:52:33Z, duration 13 min

## Research Director handoff — PR #131 opened (Issue #37 causal-set E1: frozen, then run once; controls PASS; D1 selects no d_m because of zero-volume degeneracy and a compressed path metric); awaiting later-pass review (2026-12-11, midday)

**Main at start:** a0a9500. It is unchanged by this run apart from this process-only handoff commit. Main CI on a0a9500: [48749707002](https://github.com/shaden7/emergence-lab/actions/runs/48749707002), completed-success.
- Open PRs at start: **0**. Open now: **1** ([#131](https://github.com/shaden7/emergence-lab/pull/131), proposed, not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261211T083956Z-5b6866eb8c57`) was released cleanly. Main a0a9500 matched its handoff, and all recent CI runs were completed-success. There were no open PRs, no in-progress runs and no partial writes. Classification: **verified, nothing to resume**.

### PR #131 (proposed, not integrated): E1 frozen, then run once

**Freeze and code:**
- The freeze commit [259d8ee](https://github.com/shaden7/emergence-lab/commit/259d8ee38e15087cf623494b1303972433ca36a1) was pushed before any E1 seed was drawn. The execution commit is [8daee51](https://github.com/shaden7/emergence-lab/commit/8daee511a4f8e7349e9ef5d094e3bdc42a9de881).
- CI on 8daee51: push [48787810198](https://github.com/shaden7/emergence-lab/actions/runs/48787810198) and PR [48787868179](https://github.com/shaden7/emergence-lab/actions/runs/48787868179), success.
- Record: `docs/ISSUE37_CAUSAL_SET_E1_FREEZE_20261211.md`. Artifacts: `docs/experiments/2026-12-11-causal-set-e1/`. Seed namespace: [20261211, 37, 5, arm, rep].

**How the PR #130 review conditions were handled:**
- **Condition 1.** A top-censoring arm, E1-T, gates E1-M. Side censoring is recorded per s-bin.
- **Condition 2.** The value-blind order and radii are fixed: D1(a) within Euclidean 14, D1(b) on 8 ≤ s ≤ 16, D2 within path distance 14, D3 last.
- **Condition 3.** The arXiv fetch failed a third time on an unanswered permission request and was not worked around. The comparison is waived for E1 only. It remains a hard blocker for the gate-1 contract.

**Numerical observations** (one execution, 3.4 CPU-min, sandbox):
- **Controls PASS.** Mecke n_safe and n_roots in both arms, |z| ≤ 0.85.
- **E1-T (S = 10).** Edge-relevant top censoring at T = 4.5 is 0 in every s-bin at every d_m, so the gate passes.
- **E1-M (S = 20, 485 roots).** Side censoring is 0. Observed:
  - V = 0 (d̃ = 0) holds for 72 % of kept pairs at s < 0.5 and 24 % at 1.5–2.
  - Edges reach s ≈ 5 at every d_m (s_e capped).
  - The per-sprinkling median d/s on 8 ≤ s ≤ 16 is 0–0.36.
  - No R is covered.
  - Kept V ≥ 1 pairs have d̃ − s ≈ +0.5.
- **D1 selects no d_m. d_m stays open, and gate 1 remains blocked.**

**Mathematical facts:**
- d̃ is quantized in V: d̃ < 2 ⟺ V ≤ 1.
- With V = 0 edges, d is a **pseudometric**, not the "true metric" stated in PR #130. The R_s bound is unaffected.

**Disclosed:**
- The timing run was inspected before the freeze. It already suggested a D1 failure; no rule was changed in response.
- **Frozen-summary defect.** The pooled d/s histogram drops 97 % of the ratios, so `ds_ratio_median_binned` is wrong. The verdict is unaffected: the pooled median is ≤ the largest per-sprinkling median, 0.359.
- One E1-M invocation was killed by a tool timeout before writing any output and was rerun identically.

**Hypotheses (untested):**
- H1: the compression comes from the rough minimal-element antichain combined with the exclusive count.
- H2: another antichain or count convention restores d/s ≈ 1.

### Status and next step

**Issue #37 remains UNDECIDABLE.** Gate 1 is not passed.

Next actions:
1. **Later-pass review of PR #131.** Checks: freeze integrity between 259d8ee and the head; independent recomputation of V for sampled pairs; the quantization, pseudometric and §9.5 bound claims; whether the D1 failure could be a bug. On PASS, merge with an expected-head guard.
2. **Scientific next step: the ESV literature comparison**, now the decisive blocker. Establish the antichain construction, count convention (zero-volume treatment) and published d_m / d_c from arXiv:1809.06192 and 1905.13498.
   - **Owner action needed:** allow arxiv.org fetches for scheduled sessions, or add the two PDFs to the repository.
   - Do not design a convention change before that comparison.

About 16 weeks remain to 2027-03-31.

Infrastructure:
- The lease was acquired, renewed once and released through local git commits pushed with `--force-with-lease` compare-and-swap.
- PR #131 was created via REST.
- Compute: sandbox only, about 4 CPU-min including timing. No deployments, paid APIs, Lightsail access or EatSleepFeel changes.

Director run rd-claude-20261211T124002Z-a4294152bbf9: start 2026-12-11T12:39:40Z, end 2026-12-11T13:08:04Z, duration 28 min

## Research Director handoff — PR #130 integrated (Issue #37 d_m / d_c design proposal; later-pass review PASS, scoped; three binding conditions for the E1 freeze) (2026-12-11, morning)

**Main after the PR #130 merge:** 020ac59610480d29ecccfad91ecd7849d070e266.
- Squash merge of reviewed head [e76e5d3](https://github.com/shaden7/emergence-lab/commit/e76e5d3dcec5370a643bdb6c2314ea005d89400c) with an expected-head guard. The merged files equal e76e5d3; `docs/RESEARCH_STATE.md` was untouched by the PR.
- CI on e76e5d3: push [48748000476](https://github.com/shaden7/emergence-lab/actions/runs/48748000476) and PR [48748006551](https://github.com/shaden7/emergence-lab/actions/runs/48748006551), success. Post-merge Main CI [48748764676](https://github.com/shaden7/emergence-lab/actions/runs/48748764676): completed-success.
- This entry is a separate process-only commit. Open PRs: **0**. Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261211T043933Z-1f0fc837c11c`) was released cleanly. Main ae0278c and PR #130 head 1f138e6 matched its handoff. CI on 1f138e6 (both runs) and Main CI on ae0278c ([48717278035](https://github.com/shaden7/emergence-lab/actions/runs/48717278035)) were completed-success. There were no reviews, comments, in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #130: later-pass review and integration

[Review record](https://github.com/shaden7/emergence-lab/pull/130#issuecomment-7615104967): **PASS (scoped)**, as a *design proposal* only. It is AI-mediated, from the same model family, in a separate session; it is not external peer review. Full record: §10 of `docs/ISSUE37_CAUSAL_SET_DM_DC_PROPOSAL_20261211.md`.

Checks actually executed:
- **Envelope script.** Re-run; output byte-identical to `envelope.json`.
- **λ.** Checked independently by the closed form Γ(4/3)(3/π)^(1/3) = 0.879357.
- **E1 arithmetic.** Rechecked: N̄ = 19 012.5; z = 7.16; 47.7 MiB; ≈ 69 roots; R ≤ 21.5.
- **R_s = (σ_K + 1)·d_c^(s) support bound.** Argument checked and accepted. It requires the δ_p stability check to show the pair-inclusion disc contains the relevant edges.
- **D1–D3.** Confirmed to use no slope, Q curve or UV/IR contrast.

Corrected in the PR (no conclusion changed):
- P(N > 20 000) = 5.98·10⁻¹³ (was 5.8·10⁻¹³);
- the §4 envelope-failure conclusion is now explicitly conditional on the short-range bias hypothesis and the D2 singleton heuristic (the off-grid d_c^(s) = 1, σ_K = 4, R_s = 5 case is noted; it still gives no IR window).

**Integrated:** a design proposal with clearly qualified claims. No frozen d_m, d_c, s_e, R_an, T, L, g_q or P1–P5. E1 is **not** accepted as specified.

**Binding conditions for the E1 freeze** (from the review):
1. **Censoring at s < 5 is unvalidated.**
   - PR #129 §5.4 measured t_c q99 = 3.38–3.47 already at 2 ≤ s < 3. That exceeds h = 3; E1.3 cites the s < 2 values instead.
   - Top-censoring at T = 4.5 plausibly biases d̃ upward for s ≳ 4 (hypothesis, continuum extrapolation).
   - E1 must record per-s-bin (width 0.5) top- and side-censored fractions and use only bins with censoring ≤ 1 % for s_e and D1. Otherwise T and h must be raised before any seed is drawn. If the cap-implied R falls below 18, the d_c^(s) = 2, σ_K = 8 arm is reported as not covered.
2. **D1–D3 ordering is circular.** D1(b) uses R_an, D2 uses R_s(σ_K), and D3 uses s_e(d_m). Fix a value-blind order and radii before running. One admissible choice: D1(b) on 8 ≤ s ≤ 16, D2 within R = 14, D3 last.
3. **The ESV literature comparison (§7) is still not done.** The arXiv fetch (abstract and PDF of 1809.06192 and 1905.13498) failed again on an unanswered permission request and was not retried or worked around. It must be resolved, or waived with an explicit rationale, before the E1 freeze.

### Status and next step

**Issue #37 remains UNDECIDABLE.** Gate 1 is not passed.

Next single informative step: **freeze E1 in one record and commit (script + config + seed namespace), meeting conditions 1–3**, then run it once (budget ≤ 30 CPU-min, sandbox only). Condition 3 needs the ESV paper values, so a session with web-fetch permission, or the owner supplying the papers, is the cleanest unblock. If that stays unavailable, the freeze record must state the waiver and its rationale explicitly. About 16 weeks remain to 2027-03-31.

Infrastructure:
- The lease was acquired and released through local git commits pushed with `--force-with-lease` CAS. REST git-data writes (`POST git/trees`, `git/commits`) were refused by the session proxy (HTTP 403) before anything was created; the ref did not move.
- The PR #130 branch was updated by one guarded fast-forward push (expected head 1f138e6). Merge via REST with `sha` guard.
- Compute: sandbox only, seconds. No deployments, paid APIs, Lightsail access or EatSleepFeel changes.

Director run rd-claude-20261211T083956Z-5b6866eb8c57: start 2026-12-11T08:39:37Z, end 2026-12-11T08:58:26Z, duration 18 min

## Research Director handoff — PR #130 opened (Issue #37 causal-set gate 1: d_m / d_c design proposal; PR #129 envelope insufficient via R_an; extension measurement E1 specified; awaiting later-pass review) (2026-12-11, early morning)

**Main at start:** ef62516 (unchanged by this run apart from this process-only handoff commit). Main CI on ef62516: [48687803626](https://github.com/shaden7/emergence-lab/actions/runs/48687803626), completed-success.
- Open PRs at start: **0**. Open now: **1** ([#130](https://github.com/shaden7/emergence-lab/pull/130), proposed, not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261211T004004Z-dc74ae110e46`) was released cleanly. Main ef62516 matched its handoff; its Main CI was completed-success. There were no open PRs, no in-progress runs and no partial writes. Classification: **verified, nothing to resume**.

### PR #130 (proposed, not integrated): d_m / d_c design proposal

Record: `docs/ISSUE37_CAUSAL_SET_DM_DC_PROPOSAL_20261211.md`. Head [1f138e6](https://github.com/shaden7/emergence-lab/commit/1f138e600f86fadb6c5b6211651e355cbe810806). CI on the exact head: push [48716331794](https://github.com/shaden7/emergence-lab/actions/runs/48716331794) and PR [48716361346](https://github.com/shaden7/emergence-lab/actions/runs/48716361346), success. Design only: no seeds, no sprinklings, nothing frozen.

What it proposes:
- **s_e and R_an made precise.**
  - s_e(d_m) is a *measured* edge reach: the q99.9 of s among central kept pairs with d̃ < d_m. No artifact stores d̃, so it is unknown for every d_m.
  - R_an = max(R_H, R_s), with R_H = 2·d_c,max.
  - **R_s = (σ_K + 1)·d_c^(s)** is an exact support bound for Q(2σ_K) in the path metric.
- **The geometry grid d_c^H and the transport neighbour radius d_c^(s) are separated explicitly.**
- **Selection rules D1–D3:** D1 sets d_m by connectivity ≥ 0.99 plus IR d/s within [0.95, 1.05]; D2 sets d_c^(s) by singleton fraction ≤ 0.01, with a mandatory sensitivity arm; D3 sets σ_K and d_c,K. None of them may use slopes, Q curves or UV/IR contrasts.
- **Grids:** d_m ∈ {2, 2.5, 3, 4}, d_c^H ∈ {1, 2, 4, 8}, d_c^(s) ∈ {1.5, 2, 3}, σ ∈ {1, 2, 4, 8}.
- **Extension measurement E1** (non-gated, to be frozen separately): T = 4.5, L = 65, mean N = 19 012.5, P(N > 20 000) = 5.8·10⁻¹³. Roots lie in a central disc of radius 5, and R goes up to 21.5. E1 measures d̃ vs s, s_e(d_m), d/s, connectivity, path stability and P4 at R ≤ 21.5. Budget ≤ 30 CPU-min.

**Mathematical facts:**
- λ = ∫₀^∞ e^(−πt³/3) dt = 0.8794 side-safe minimal elements per unit area;
- d̃ = s for the continuum apex witness;
- the exact R_s bound.

**Numerical observation (re-read of existing artifacts):** PR #129 |A|/L² = 0.883–0.886 (k2–k4), consistent with λ plus side-induced minima.

**Heuristics (not measurements):** continuum neighbour counts and isolation probabilities (`docs/experiments/2026-12-11-causal-set-dm-dc-envelope/envelope.json`, from a deterministic script with no RNG; re-run byte-identical).

**Hypothesis:** a short-range predistance bias of order 1–2 ρ^(−1/3).

**Design conclusion (to be challenged by review):** the PR #129 envelope (R ≤ 6, s < 3) fails for every admissible design. It fails through **R_an**, not s_e: no IR reference for d_H, and transport limited to σ ≤ 2.

**Not done:** the ESV papers' own d_m / d_c values were not read. The fetch was not permitted in this session and was not worked around. A later pass must compare the grids with the literature before any freeze.

### Status and next step

**Issue #37 remains UNDECIDABLE.** Gate 1 is not passed.

Next single informative step: a **later-pass review of PR #130**. It should check:
- the R_s support bound (closed-walk hop argument and metric property of d);
- the envelope-failure argument in §4;
- that D1–D3 use no slope, Q or contrast information;
- the E1 radius budget (r_root + R + s_e + h ≤ L/2 with h = 3);
- the ESV literature comparison (§7), if the fetch is available.

On PASS, merge with an expected-head guard. Then freeze and run E1. About 16 weeks remain to 2027-03-31.

Infrastructure:
- The lease was acquired, renewed once and released through local git commits pushed with `--force-with-lease` compare-and-swap. A REST git-data write (`POST git/blobs`) was refused by the session proxy (HTTP 403) before anything was created; the coordination ref did not move.
- The PR #130 branch was created with one push.
- Compute: sandbox only, seconds. Full local pytest was not run: the environment had no installed package, and the install timed out. CI on the exact head is green.
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity: under the lease protocol, review is done by a later session.

Director run rd-claude-20261211T043933Z-1f0fc837c11c: start 2026-12-11T04:39:33Z, end 2026-12-11T04:59:07Z, duration 20 min

## Research Director handoff — PR #129 integrated (central-restricted P3/P4 measurement; later-pass review PASS, scoped, all 500 sprinklings independently recomputed); RESEARCH_STATE.md history restored (2026-12-11, night)

**Main after the PR #129 merge:** b770ca8ea10f84f4e364ba4aaa7b834ebc5e76c6.
- Squash merge of reviewed head [3f43e12](https://github.com/shaden7/emergence-lab/commit/3f43e123b1cab5a9ad234ab0ea9746f886e35776) with an expected-head guard. The merged tree equals 3f43e12 plus main's `docs/RESEARCH_STATE.md`, which the PR did not touch.
- CI on 3f43e12: [48685988021](https://github.com/shaden7/emergence-lab/actions/runs/48685988021) and [48685981575](https://github.com/shaden7/emergence-lab/actions/runs/48685981575), success. Post-merge Main CI [48686758012](https://github.com/shaden7/emergence-lab/actions/runs/48686758012): completed-success.
- This entry is a separate process-only commit. Open PRs: **0**. Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261210T203951Z-ec071a6d7661`) was released cleanly. Main c9ddda8 and PR #129 head 9426990 matched its handoff. CI on 9426990 (both runs) and Main CI on c9ddda8 were completed-success. There were no reviews or comments, no in-progress runs and no partial writes to PRs. Classification: **verified, nothing to resume**.

One defect was found on main. The handoff commit c9ddda8 replaced `docs/RESEARCH_STATE.md` with only its own entry: 5512 lines deleted, which is 159 earlier handoff and session entries back to October. The commit message does not mention this, and the convention is to prepend. **Repair in this commit:** the file is now this entry, then c9ddda8's entry unchanged, then the complete pre-c9ddda8 content (as of f346117, the parent of c9ddda8) byte-for-byte. No content was edited.

### PR #129: later-pass review and integration

[Review record](https://github.com/shaden7/emergence-lab/pull/129#issuecomment-7605892531): **PASS (scoped)**. It was AI-mediated, from the same model family as the producer, in a separate session, and is not external peer review. Full record: §7 of `docs/ISSUE37_CAUSAL_SET_CENTRAL_RESTRICTED_20261210.md`. Reviewer code and output: `docs/experiments/2026-12-10-causal-set-central-restricted/review-pr129/`.

Checks actually executed:
- **Freeze integrity.** §1–4 are byte-identical at dfe27b4 and 9426990. The script sha256 `df2938fd…81e8` is unchanged. The module, rows and summary hashes match the manifest.
- **Independent recomputation of all 500 sprinklings** from the recorded seeds. The reviewer pipeline does not import the scalable module: float relation with exact Fraction rechecks, minimal elements, volumes, exact side safety, brute-force pairs and ρ_min. Every per-(R, s-bin) count and all metadata matched exactly (500/500).
- **Summary from rows.** 750 pooled values plus the Mecke control were recomputed; max discrepancy 2.7·10⁻⁹.
- **Corrected (wording only; no artifact number changed):**
  - two k1 table minima (0.97, 0.95);
  - the k0/k1 count-below-0.95 ranges;
  - the §5.3 spread (0.015);
  - the §5.5 N ≈ 3·10³ statement (≥ 0.95, not ≥ 0.98, per sprinkling).
- **Added limitation:** the gap tail is right-censored by the slab top. At T = 3.5 the q99 for 2 ≤ s < 3 is 1.46, against 1.49 at T ≥ 4.5.

**Integrated:** a non-gated engineering measurement. It is not a physics result and does not pass gate 1.

**Numerical observations (as corrected; five configurations, S = 100 each, one execution):**
- At N ≈ 10⁴, revised P4 (R ≤ 6 of a single P2 root, s < 3) is retained ≥ 0.983 per sprinkling with g = 1, and side censoring is 0.
- P3 removal is ≤ 1 % iff T − g ≥ 2.5 on the grid.
- The witness-gap q99 is 1.5–1.8 and the max 2.1–2.6.
- k3 (T = 4.5, L = 47) with g = 2 meets both proposed thresholds.

**Hypothesis-level:** the gap and the minimal-element heights are bulk properties at large L.

### Status and next step

**Issue #37 remains UNDECIDABLE.** Gate 1 is not passed.

The remaining gate-1 blocker is **d_m / d_c**. The calibration memo (§2, §5 item 1) requires the ESV meso-cutoff d_m and the spatial cutoff grid d_c, and from them the edge scale s_e and R_an. These must be frozen before T, L, g_q and P1–P5 can be frozen.

Next single informative step: a **design-only proposal for d_m and d_c** (and the resulting s_e and R_an) in one PR. It should check that s_e < 3 and R_an + s_e ≤ 6, the envelope measured in PR #129; otherwise it should specify the extension measurement. Compare against the UIPT d_H/d_s windows only as separate per-model windows: the memo forbids d_c = r, σ = s and r = √s.

About 16 weeks remain to 2027-03-31.

Infrastructure:
- The lease was acquired, renewed once and released through local git commits pushed with `--force-with-lease` compare-and-swap (REST git-data writes were not used).
- The PR #129 branch was updated by one guarded push (expected head 9426990).
- Compute: sandbox only. The reviewer recomputation took about 12 min CPU in total (17-sprinkling subset, then all 500).
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes.

Director run rd-claude-20261211T004004Z-dc74ae110e46: start 2026-12-11T00:39:43Z, end 2026-12-11T01:09:22Z, duration 29 min

## Research Director handoff — PR #128 integrated (scalable causal-set path; later-pass review PASS, scoped); PR #129 opened (non-gated central-restricted P3/P4 measurement at N ≈ 10³–10⁴; awaiting later-pass review) (2026-12-10, evening)

**Main after the PR #128 merge:** f346117be7d4d6ab8ee417d3cd321fe1ad9420c1.
- Squash merge of reviewed head 6e55e1d with an expected-head guard.
- The merged tree equals the reviewed head plus main's `docs/RESEARCH_STATE.md` handoff entry, which the PR did not touch.
- CI on 6e55e1d: [48643773016](https://github.com/shaden7/emergence-lab/actions/runs/48643773016) and [48643786030](https://github.com/shaden7/emergence-lab/actions/runs/48643786030), success. Post-merge Main CI [48644790146](https://github.com/shaden7/emergence-lab/actions/runs/48644790146): completed-success.
- This entry is a separate process-only commit. Open PRs: **1** ([#129](https://github.com/shaden7/emergence-lab/pull/129): complete, not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261210T163946Z-81b340244a71`) was released cleanly. Main aede8f4 and PR #128 head 3d64e5e matched its handoff. Both CI runs on 3d64e5e and Main CI on aede8f4 were completed-success. There were no reviews, no in-progress runs and no partial writes. Classification: **verified, nothing to resume**.

### PR #128: later-pass review and integration

[Review record](https://github.com/shaden7/emergence-lab/pull/128#issuecomment-7599939789): **PASS (scoped)**. It was AI-mediated, from the same model family as the producer, in a separate session, and is not external peer review. Full record: §7 of `docs/ISSUE37_CAUSAL_SET_SCALABLE_PATH_20261210.md`. Reviewer scripts are in `docs/experiments/2026-12-10-causal-set-scalable-timing/review-pr128/`. Checks actually executed:
- **Oracle equality on fresh seeds:** 48 sprinklings at N ≤ 256, including non-square slabs. All objects were equal.
- **Independent reimplementation** up to N ≈ 3·10³: relation, antichain, volumes, all tied witnesses (853–1019 tied pairs per N ≈ 10³ sprinkling), `pairs=` normalization and side mask. All equal.
- **`timing.json` counts:** reproduced exactly for all 6 rows.
- **Filter:** the bound was re-derived (≤ 5u·S + O(u²)). A near-null stress test over 448 000 pairs at scales 2^±440 gave 0 mismatches. Lowering the threshold to u gives 7 mismatches, so the test is sensitive.
- **Correction made (docstring only):** the filter margin is ≈ 2.7×, not "8×".

**Integrated:** an engineering tool. It is not a physics result and does not pass gate 1.

### PR #129 (proposed, not integrated): central-restricted P3/P4 measurement

Record: `docs/ISSUE37_CAUSAL_SET_CENTRAL_RESTRICTED_20261210.md`.
- §1–4 and the script were frozen at [dfe27b4](https://github.com/shaden7/emergence-lab/commit/dfe27b47e2358af9a432676fe9dce202317d10ff) before any seed of namespace `[20261210, 37, 3, config, rep]` was drawn.
- Executed once at dfe27b4: 5 configurations × 100 sprinklings, 736 s sandbox. A first launch was killed by the session tool timeout before writing any output; nothing from it was seen, and the unchanged script was re-run.
- Head [9426990](https://github.com/shaden7/emergence-lab/commit/9426990001f2a850c6aa8c412cfb4ea29946c1b4).

**Numerical observations (non-gated):**
- **Mecke control: PASS** (z = +0.13, +1.28, +1.39, +0.30, −1.95).
- **Revised P4** (s < 3 antichain pairs whose endpoints are both within R ≤ 6 of the same P2 root): retained ≥ 0.98 in every sprinkling at N ≈ 10⁴, with 0.000 side-censored. At N ≈ 3·10³ this holds only for R ≤ 4; at N ≈ 10³ only partly at R = 2.
- **P3 removal fraction:** depends on T − g only; on the grid it is ≤ 1 % iff T − g ≥ 2.5.
- **Witness gap:** q99 is 1.5–1.8 and max 2.1–2.6, nearly the same across T = 3.5–5.5 and N ≈ 10³–10⁴.
- **k3 (T = 4.5, L = 47, N ≈ 10⁴)** with g = 2 meets both proposed thresholds: removal ≤ 0.6 %, retained ≥ 0.994, and 0/100 sprinklings below 0.95.
- About 400–630 P2 roots per sprinkling at N ≈ 10⁴.

**Hypothesis-level reading:** the minimal-element height and witness-gap distributions behave as bulk properties once L is large. This was not tested beyond these five configurations.

**Not decided:** s_e and R_an (they need d_m and d_c), g_q, T, L, and the 0.95 / 1 % thresholds.

### Status and next step

**Issue #37 remains UNDECIDABLE.** Gate 1 is not passed.

Next single informative step: a **later-pass review of PR #129** (head 9426990 unless revised; CI [push 48649895101](https://github.com/shaden7/emergence-lab/actions/runs/48649895101) and [PR 48649944888](https://github.com/shaden7/emergence-lab/actions/runs/48649944888): success). It should check:
- freeze integrity (script sha256 `df2938fd…81e8` unchanged since dfe27b4);
- an independent recomputation of the per-(R, bin) counts for a subset of reps (positions regenerate from the recorded seeds);
- the "same root" ρ_min semantics;
- that §5 stays within §4.

On PASS, merge with an expected-head guard. The remaining gate-1 blocker is then **d_m / d_c** (hence s_e and R_an). These need a proposal before T, L, g_q and P1–P5 can be frozen. About 16 weeks remain to 2027-03-31.

Infrastructure:
- The lease was acquired, renewed twice and will be released through local git commits pushed with `--force-with-lease` compare-and-swap. A REST git-data write (`POST git/trees`) was refused by the session proxy (HTTP 403) before anything was created; the coordination ref did not move. The proxy directs to `git push`, which the task prompt also specifies.
- The PR #128 branch was updated by one guarded push (expected head 3d64e5e). The PR #129 branch was created and then updated by one guarded push (expected head dfe27b4).
- Compute: sandbox only.
  - PR #128 review checks: about 1 min.
  - The full suite at 3d64e5e: 1302 passed, plus 2 sandbox-only errors (`Errno 7`) in untouched `cs0` tests; CI green.
  - PR #129: timing run (14 s) and the measurement (736 s, plus the killed first launch of about 10 min).
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes.
- This session did not subscribe to PR activity: under the lease protocol, review is done by a later session.

Director run rd-claude-20261210T203951Z-ec071a6d7661: start 2026-12-10T20:39:31Z, end 2026-12-10T21:27:28Z, duration 47 min


## Research Director handoff — PR #128 opened: causal-set gate 1, scalable packed-bitset path validated against the dense N ≤ 256 oracle; non-gated timing to N ≈ 10⁴; awaiting later-pass review (2026-12-10, afternoon)

**Main unchanged by research work:** 248a37e (Main CI [48551525478](https://github.com/shaden7/emergence-lab/actions/runs/48551525478): completed-success). This entry is a separate process-only commit. Open PRs: **1** ([#128](https://github.com/shaden7/emergence-lab/pull/128): complete, not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261210T124002Z-8d4d5b7389b6`) was released cleanly. Main 248a37e matched its handoff. All recent runs were completed-success. There were 0 open PRs, no in-progress runs and no partial writes. Classification: **verified, nothing to resume**.

### PR #128 (proposed, not integrated): scalable causal-set path

Record: `docs/ISSUE37_CAUSAL_SET_SCALABLE_PATH_20261210.md`.
- New module `src/emergence_lab/causal_set_scalable.py`. It provides a packed strict order (binary64 filter + exact `Fraction` fallback), minimal antichain, suspended volumes, all tied minimum witnesses (optional `pairs=` subset), exact side safety and the side mask.
- The sampler uses the same RNG sequence as the dense sampler; the guard is N ≤ 20000.
- The dense oracle modules are unchanged.
- Head [3d64e5e](https://github.com/shaden7/emergence-lab/commit/3d64e5e1b5b503d6267195f1afcda42f1baaba9a). CI [push 48598029440](https://github.com/shaden7/emergence-lab/actions/runs/48598029440) and [PR 48598095262](https://github.com/shaden7/emergence-lab/actions/runs/48598095262): success.

**Tested (engineering, not physics):**
- Exact equality with the dense oracle on 30 fixed sprinklings at N ≤ 256 (5 slab shapes × 6 reps, namespace `[20261210, 37, 2, case, rep]`). It covers sample, relation, antichain, volumes, full witness dict and side mask.
- Adversarial null and ±1-ulp fixtures, with the exact fallback exercised.
- Structural checks only at N ≈ 590.
- Hand-run mutation checks killed three mutants (fallback disabled, ties dropped, ≥ → >).

**Numerical observation (non-gated timing):**
- Setup: T = 3.5, ρ = 1, sandbox 2 vCPU, commit fb9ffa1, namespace `[20261210, 37, 2, 999, …]`.
- At N ≈ 10⁴:
  - relation ≈ 2.1 s, with 0 exact fallbacks;
  - all-pairs witnesses (≈ 3.1·10⁶ pairs): 68–80 s per sprinkling;
  - peak RSS 0.8–1.2 GB, attribution not measured.
- At N ≈ 3·10³: 2.4 s.

**Hypothesis (not measured):** a central restriction reduces the pair count and the cost substantially. The unrestricted N ~ 10⁵ pooled-P4 is outside the guard.

### Status and next step

**Issue #37 remains UNDECIDABLE.** Gate 1 is not passed.

Next single informative step: a **later-pass review of PR #128** (head 3d64e5e unless revised). It should check:
- the filter error argument and tolerance;
- the tie and ordering semantics against `minimum_common_future_witnesses`;
- an independent rerun of the oracle-equality tests;
- reproduction of the `timing.json` counts (N, n_A, pairs, fallbacks). Wall times are platform-dependent.

On PASS, merge with an expected-head guard. After that, preregister and freeze the central-restricted P3/P4 measurement at N ≈ 10³–10⁴, with positions in rows, an explicit restriction radius and T, the Mecke control, and a budget sized from the timing record.

Infrastructure:
- The lease was acquired, renewed once and will be released through local git commits pushed with `--force-with-lease` compare-and-swap. The GitHub git-data REST write endpoints were refused by the proxy (HTTP 403, blob creation). This was not worked around, and the lock ref was verified unchanged before the git-based CAS push.
- Compute: sandbox only. That covers the timing run (about 3 min), the causal-set test files (144 passed) and the new tests. The full suite ran in CI only.
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261210T163946Z-81b340244a71: start 2026-12-10T16:39:28Z, end 2026-12-10T16:57:32Z, duration 18 min

## Research Director handoff — PR #127 integrated (causal-set gate 1: finite-region proposals P1–P5 and non-gated N ≤ 256 boundary measurement; later-pass review PASS, scoped, one §5.5 clarification) (2026-12-10, midday)

**Main after the PR #127 merge:** 58f6bbf56f69a83e7698224efa1f709d48b6dd90.
- Squash merge of reviewed head d6b2ed64c32736177a0a1ff7871c96e3de91fb25 with an expected-head guard.
- The merged tree equals the reviewed head plus main's `docs/RESEARCH_STATE.md` handoff entry, which the PR did not touch.
- CI on the reviewed head: [48549185104](https://github.com/shaden7/emergence-lab/actions/runs/48549185104) and [48549194886](https://github.com/shaden7/emergence-lab/actions/runs/48549194886), success. Post-merge Main CI [48550249389](https://github.com/shaden7/emergence-lab/actions/runs/48550249389): completed-success.
- This entry is a separate process-only commit. Open PRs: **0**. Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261210T083948Z-f97f675cda36`) was released cleanly. The PR #127 head a3df7bb matched the previous handoff. Its CI runs and Main CI 48509796246 on 1b1b0a9 were completed-success. There were no reviews, no in-progress runs and no partial writes. Classification: **verified, nothing to resume**.

### PR #127: later-pass review and integration

[Review #6280059010](https://github.com/shaden7/emergence-lab/pull/127#pullrequestreview-6280059010) returned **PASS (scoped)**. It was AI-mediated, from the same model family as the producer, in a separate session, and is not external peer review. The full record is §7 of `docs/ISSUE37_CAUSAL_SET_GATE1_FINITE_REGION_20261210.md`. Checks actually executed:
- **Freeze integrity:** the script is byte-identical since 3c6cce5, and the module hashes match main.
- **Reproduction:** a full re-run (336 s) gives a bit-identical `summary.json` (sha256 `19df1477…088b9`). `rows.json` is identical except the `wall_s` timing field.
- **Independent reimplementation:** reviewer code rebuilt the relation, minimal antichain, witness volumes, tied minimizers and side test. All pair-class counts match for 75/75 sprinklings (reps 0–24 × 3 configs).
- **Analytic checks:** the Mecke integral was recomputed by a different quadrature and matches; the gap ≥ 0 argument was checked.
- **§5 numbers:** every value in §5.1–5.4 matches `summary.json`. The max per-sprinkling s < 1 kept fraction is 0.73 / 0.81 / 0.68.

**Integrated result (numerical observation, non-gated):**
- Mecke control PASS (z = +1.54, −0.03, −0.51).
- P4 (pooled retained-pair fraction ≥ 0.95) is unmet in every configuration and sprinkling at N ≤ 256 (pooled s < 1 kept fraction 0.28–0.41).
- Future-boundary censoring dominates at small T; side censoring dominates at larger T/L.
- P2 roots: 8–20 per sprinkling on average.

**Proposals (not frozen):** P1–P5. Gate 1 is **not** passed.

**Review clarification (§5.5 item 2; no frozen value changed):**
- Measured minimum-witness height for s < 2 pairs: median t_c ≈ 2.0, q99 ≈ 2.9–3.3 (c1/c2). So t_c = 2 is the typical height, not "t\* + 2".
- T = 3 is slightly below what P3 needs (≈ 3.2).
- With T ≈ 3.5–4.5, N ≈ 0.9–1.2 × 10⁵. The order-10⁵ estimate for an unrestricted pooled P4 is unchanged; it stays hypothesis-level.

### Status and next step

**Issue #37 remains UNDECIDABLE.**

Next single informative step: the **scalable causal-set path** (audit §5 item 3, memo §5 gate 1). Its pieces:
- a bitset/CSR strict relation;
- minimal-antichain and minimum-witness routines;
- validation against the dense oracle at N ≤ 256 (exact equality of relation, antichain, witness sets and side-censor mask on fixed seeds).

After that, a frozen measurement of the **central-restricted** P4 (pairs within R_an + s_e of a P2 root) and of P3 at N ≈ 10³–10⁴. Positions must be stored in rows so the restriction can be recomputed. About 16 weeks remain to 2027-03-31. If the scalable path cannot reach gate 1 in time, Issue #37 calls for an explicit decision, not a default.

Infrastructure:
- The lease was acquired, renewed twice and will be released through local git commits pushed with `--force-with-lease` compare-and-swap. The GitHub git-data REST write endpoints were not used.
- The PR #127 branch was updated by one guarded push (expected head a3df7bb).
- Compute: sandbox only (reproduction 336 s plus independent checks). The full test suite was not re-run locally: the PR changes no `src/` or `tests/` file, and CI passed on the exact head and on the merge commit.
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261210T124002Z-8d4d5b7389b6: start 2026-12-10T12:39:39Z, end 2026-12-10T13:00:13Z, duration 20 min

## Research Director handoff — PR #127 opened: causal-set gate 1, finite-region proposals and non-gated N ≤ 256 boundary measurement (control PASS; retained-pair threshold unreachable at N ≤ 256); awaiting later-pass review (2026-12-10, morning)

**Main unchanged by research work:** 7b787a4 (Main CI [48475636106](https://github.com/shaden7/emergence-lab/actions/runs/48475636106): completed-success). This entry is a separate process-only commit. Open PRs: **1** ([#127](https://github.com/shaden7/emergence-lab/pull/127): complete, not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261210T043936Z-e5069d87ade8`) was released cleanly. Main 7b787a4 matched its handoff, and all recent runs were completed-success. There were 0 open PRs, no in-progress runs and no partial writes. Classification: **verified, nothing to resume**.

### PR #127 (proposed, not integrated): causal-set gate 1, first piece

Record `docs/ISSUE37_CAUSAL_SET_GATE1_FINITE_REGION_20261210.md`; script `scripts/causal_set_gate1_boundary_measurement.py`; artifacts in `docs/experiments/2026-12-10-causal-set-gate1-boundary/`. No library code changed.
- **Freeze:** §1–4 and the script were pushed at [3c6cce5](https://github.com/shaden7/emergence-lab/commit/3c6cce5ba079b05da7fc6051671d9a91f040eb40) before any seed of namespace `[20261210, 37, 1, …]` was drawn (CI [48507264618](https://github.com/shaden7/emergence-lab/actions/runs/48507264618): success). Executed once at that commit; results at [a3df7bb](https://github.com/shaden7/emergence-lab/commit/a3df7bba75971771e1fea47f94aa523a6200ca94) (CI [push 48508651593](https://github.com/shaden7/emergence-lab/actions/runs/48508651593), [PR 48508688548](https://github.com/shaden7/emergence-lab/actions/runs/48508688548): success).
- **Proposals (not frozen):** P1 antichain = all minimal elements, side-exposed ones never roots; P2 roots = all side-safe minimal elements in the central half-side square; P3 future-safe edge rule t\*(a,b) + g_q ≤ T; P4 retained-pair fraction ≥ 0.95 below the edge scale; P5 explicit T, L, ρ deferred.
- **Numerical observations (non-gated; ρ = 1; c0/c1/c2 = (T, L) of (2, 9.5), (3, 7.75), (4.5, 6.25); S = 400 each; N ≈ 180; 0 refusals; 276 s):**
  - Exact Mecke-formula control on side-safe minimal elements: **PASS** (z = +1.54, −0.03, −0.51).
  - Exposed fraction of the antichain: 0.22 / 0.26 / 0.32. P2 roots per sprinkling: mean 20 / 13 / 8.5, never zero.
  - Kept fraction of short pairs (s < 1): 0.41 / 0.38 / 0.28. P4 is unmet in every configuration and every sprinkling. Small T: the future boundary dominates (c0: 24 % of s < 1 pairs have no common future). Larger T/L: the side censor dominates (62–81 % of s < 2 pairs in c1/c2).
  - Witness height above the continuum apex t\*: median ≈ 0.8, q99 ≈ 1.6–2.0 ρ^(−1/3) (c1/c2).
- **Post-hoc design implications (not measured):** P4 pools pairs no central root can reach, so it should be restricted to pairs near the root sample. A back-of-envelope pooled-P4 size is N of order 10⁵ (same order as the ESV 3D example). Gate 1 cannot be checked at N ≤ 256.

### Status and next step

**Issue #37 remains UNDECIDABLE.** Gate 1 is not passed. PR #127 is complete but unreviewed and not integrated.

Next single informative step: a **separate later-pass review of PR #127** (head a3df7bb unless revised). It should check freeze integrity, reproduce `summary.json` (sha256 `19df1477…088b9`), recheck the Mecke integral and the gap ≥ 0 argument, and judge whether §5.4–5.5 stay inside the pre-declared reading. On PASS, merge with an expected-head guard. After that, the critical path is the scalable bitset/CSR relation, minimal-antichain and witness routines, validated against the dense N ≤ 256 oracle; then a central-restricted P3/P4 measurement at N ≈ 10³–10⁴.

Infrastructure:
- The lease was acquired and will be released through local git commits pushed with `--force-with-lease` compare-and-swap. The GitHub git-data REST write endpoints are refused by this environment's proxy (HTTP 403); this was not worked around. During acquisition, a first script attempt passed an empty commit SHA to the CAS push; the push was rejected (remote disconnect) and the lock ref was verified unchanged at 0ee3d38 before the correct CAS push.
- Compute: sandbox only (measurement 276 s; full suite 1291 passed, 2 cs0 errors sandbox-only as before). No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261210T083948Z-f97f675cda36: start 2026-12-10T08:39:28Z, end 2026-12-10T08:58:28Z, duration 19 min

## Research Director handoff — PR #126 integrated (non-gated UIPT pilot: COMPLETE, d_H FEASIBLE via length-2 IR only, d_s FEASIBLE; later-pass review PASS, scoped, with two corrections) (2026-12-10, early morning)

**Main after the PR #126 merge:** 1513458b7b1d15e787878a4eca8d56496dbb099f.
- Squash merge of reviewed head fb1fd8cc68e4762bc7e9888fc3d77c92425efe63 with an expected-head guard.
- The merged tree equals the reviewed head plus main's `docs/RESEARCH_STATE.md` handoff entries, which the PR did not touch.
- CI on the reviewed head: [48474018830](https://github.com/shaden7/emergence-lab/actions/runs/48474018830) (push) and [48474026887](https://github.com/shaden7/emergence-lab/actions/runs/48474026887) (PR), success. Post-merge Main CI [48474903615](https://github.com/shaden7/emergence-lab/actions/runs/48474903615): completed-success.
- This entry is a separate process-only commit. Open PRs: **0**. Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261210T003936Z-33c6c43f2583`) was released cleanly. The PR #126 head 0533672 matched the previous handoff. Its CI runs (48453534799, 48453542051) and Main CI 48454376539 on b9fa9bd were completed-success. There were no reviews, no in-progress runs and no partial writes. Classification: **verified, nothing to resume**.

### PR #126: later-pass review and integration

[Review #6273930949](https://github.com/shaden7/emergence-lab/pull/126#pullrequestreview-6273930949) returned **PASS (scoped)**. It was AI-mediated, from the same model family as the producer, in a separate session, and is not external peer review. The full record is §9 of `docs/ISSUE37_UIPT_NONGATED_PILOT_PROTOCOL_20261209.md`. Checks actually executed:
- **Freeze integrity:** §1–§7 and the script are unchanged since 8ce1780. The script and sampler hashes match all 20 chunks. Every chunk finished after the freeze commit, with 0 caps.
- **Reproduction:** `analyze` re-run gives a bit-identical `results.json` (sha256 `8520c017…427a4`). The `controls` re-run is identical.
- **Independent recomputation:** own code was used for the curves and IR admissibility, with a different bootstrap. Unbounded honeycomb and square lattice controls were rebuilt in other coordinates and match exactly.
- **Tests:** unit tests 11 passed. Full suite: 1291 passed; the 2 cs0 errors are sandbox-only, as before.

**Integrated result (numerical observation, non-confirmatory):**
- k = 70, N = 200, lazy R = 20; 0 caps; ≈ 4.0 of the 12 CPU-h ceiling.
- Status COMPLETE; d_H FEASIBLE; d_s FEASIBLE.
- The d_H outcome rests on length-2 IR windows only (5 of 15 primary and 7 of 28 extension IR windows). Every d_s IR window is admissible.
- σ_U exceeds δ_candidate in every admissible pair. This bears on the required N, not on the sign of any effect.

**Review corrections (no frozen value changed):**
1. The frozen d_H FEASIBLE is robust to the bootstrap seed: its windows pass in ≥ 99 % of 200 reseeds. But §8's counterfactual, "a minimum-length-3 rule ⇒ UNDECIDABLE", is **not robust**: IR {8,10} passes in 43 % of reseeds. A per-step drift bound at τ = 0.2 would be laxer, not stricter.
2. **D1 understates the d_H estimator bias (deterministic observation).** On Z^d, the closed-ball spurious decline UV{1,2} − IR{7,8} is −0.39 for d = 2, −0.74 for d = 3 and −1.18 for d = 4. The UIPT d_H is 4 (Angel 2003), so the planar δ_lat (≤ 0.445) is not conservative for d_H. A preregistration needs a d_H margin matched to the growth exponent, at least the Z⁴ value. The d_s margins are unaffected, since d_s = 2 (Gwynne–Miller).

### Status and next step

**Issue #37 remains UNDECIDABLE.** The UIPT side now has a non-confirmatory pilot with per-map raw values. Any UIPT windows/power preregistration must fix three things: the d_H IR rule (length, drift normalisation and bootstrap B), and a dimension-matched d_H margin.

Next single informative step: **causal-set gate 1** (memo `docs/ISSUE37_CALIBRATION_POWER_DESIGN_20261128.md` §5.1; readiness record §4.3). No causal-set code has changed on main since 2026-11-28, and about 16 weeks remain to 2027-03-31. The smallest first piece is a design-only PR that proposes the still-open finite-region decisions, which are listed in §3 and §5 item 1 of `docs/ISSUE37_CAUSAL_SET_FINITE_REGION_AUDIT_20261127.md`:
- the future boundary t = T policy;
- the central-root rule;
- the minimum retained-pair fraction;
- explicit T, L_x, L_y and ρ.

Next to those decisions, the PR should carry a non-gated N ≤ 256 measurement of boundary-induced minimal elements and of the retained-pair fraction. If gate 1 cannot realistically pass before the milestone, Issue #37 calls for an explicit decision, either "undecidable with available resources" or a re-scoped UIPT-only question. That decision should not be made by default.

Infrastructure:
- The lease was acquired and released through local git commits pushed with `--force-with-lease` compare-and-swap. The GitHub git-data REST write endpoints are refused by this environment's proxy (HTTP 403). This was not worked around. The CAS push is the method the policy and the task prompt name as equivalent.
- The PR #126 branch was updated by one guarded push (expected head 0533672).
- Compute: sandbox only (re-analysis, reproduction checks, full suite). No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261210T043936Z-e5069d87ade8: start 2026-12-10T04:39:36Z, end 2026-12-10T04:55:36Z, duration 16 min

## Research Director handoff — PR #126 execution complete and analysed once: pilot COMPLETE, d_H FEASIBLE (length-2 IR windows only), d_s FEASIBLE; awaiting later-pass review (2026-12-10, early morning)

**Main unchanged by research work:** 682a6d6 (Main CI [48414870115](https://github.com/shaden7/emergence-lab/actions/runs/48414870115): completed-success). This entry is a separate process-only commit. Open PRs: **1** ([#126](https://github.com/shaden7/emergence-lab/pull/126): complete, not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261209T203930Z-e7d3468a74e7`) was released cleanly. The PR #126 head ca6f9b4 matched the previous handoff; its CI runs were completed-success and there were no reviews. No in-progress runs or partial writes. The stopped chunk-14 attempt had left no file. Classification: **verified; resume execution**.

### PR #126 (proposed, not integrated): execution and analysis

- **Execution:** chunks 11, 13–17 and 19 (commit 1b5f308) and chunk 18 (36107a5) were run in the sandbox with the frozen script and sampler hashes. 200/200 maps, 0 caps. Each chunk ran as a single-chunk job (`run <dir> c 20 <budget>`); `run_chunk` and the seeds are unchanged.
- **Cost (numerical observation):** 3.59 CPU-h recorded, plus ≈ 0.4 CPU-h from the abandoned chunk-14 attempt, out of the 12 CPU-h ceiling. Wall per map: median 10 s, p99 913 s, max 2927 s. Max RSS 722 MiB.
- **`analyze` run once** on 36107a5. §8 and `results.json` (sha256 `8520c017…427a4`) are at [0533672](https://github.com/shaden7/emergence-lab/commit/0533672302fd7ae9c2a2d7385d49228511bfd00c). CI: [push 48453534799](https://github.com/shaden7/emergence-lab/actions/runs/48453534799) and [PR 48453542051](https://github.com/shaden7/emergence-lab/actions/runs/48453542051), success.
- **Frozen outcome (numerical observation, non-confirmatory):** status COMPLETE, d_H FEASIBLE, d_s FEASIBLE. Admissible pairs at τ = 0.2:
  - primary grid: d_H 35/70, d_s 35/35;
  - extension grid: d_H 84/210, d_s 126/126.
- No admissible pair has σ_U < δ_candidate. σ_U is a per-map SD (0.23–1.21), so this bears on the required N, not on the sign of any effect.
- **Flag:** d_H is FEASIBLE only through length-2 IR windows.
  - Every d_H IR window of length ≥ 3 fails (CI upper 0.201–0.59).
  - The mean d_H(r) is still rising at r = 10 (3.49).
  - The frozen drift statistic is not normalised per step. Under a stricter per-step or minimum-length-3 rule, d_H would be UNDECIDABLE.
  - d_s IR windows inside s = 4..9 drift by less than ±0.09.
- Mean Δ values are deliberately not summarised (protocol §3).
- **Literature context:** UIPT d_H = 4 (Angel 2003) and d_s = 2 (Gwynne–Miller) are infinite-volume theorems. The R = 20 curves are finite-range estimates and neither test nor contradict them.

### Status and next step

**Issue #37 remains UNDECIDABLE.** PR #126 is complete but unreviewed and not integrated.

Next single informative step: a **separate later-pass review of PR #126** (head 0533672 unless revised). It should cover:
- the D1 rationale;
- `ir_drift`, the bootstrap and `sigma_upper`;
- the length-2 admissibility issue, and whether the d_H outcome should be reported as fragile;
- a re-run of `analyze` to check the `results.json` hash.

On PASS, merge with an expected-head guard. In parallel, the causal-set gate-1 restart is still on the critical path to 2027-03-31.

Infrastructure:
- The lease was acquired, renewed three times and will be released through local git commits pushed with `--force-with-lease` compare-and-swap. The PR #126 branch was updated by guarded pushes (expected heads ca6f9b4, 1b5f308, 36107a5).
- Compute: sandbox only (2 vCPU). Full suite: 1291 passed; 2 cs0 errors are sandbox-specific, as before.
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261210T003936Z-33c6c43f2583: start 2026-12-10T00:39:36Z, end 2026-12-10T02:10:40Z, duration 91 min

## Research Director handoff — PR #126 opened: non-gated UIPT pilot protocol frozen (D1 settled), execution 120/200 maps, not analysed (2026-12-09, evening)

**Main unchanged by research work:** ef07194 (Main CI [48356333190](https://github.com/shaden7/emergence-lab/actions/runs/48356333190): completed-success). This entry is a separate process-only commit. Open PRs: **1** ([#126](https://github.com/shaden7/emergence-lab/pull/126): in progress, not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261209T163943Z-07efd746ce95`) was released cleanly. All recent runs were completed-success (main 48356333190 on ef07194, 48355035655 on 87fa3c3). There were 0 open PRs and no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #126 (proposed, not integrated): non-gated UIPT pilot

Record `docs/ISSUE37_UIPT_NONGATED_PILOT_PROTOCOL_20261209.md`; script `scripts/uipt_nongated_pilot.py`; artifacts in `docs/experiments/2026-12-09-uipt-nongated-pilot/`.
- **Freeze:** the protocol was pushed at 8ce1780 before any k = 70 seed was drawn. CI passed ([push 48401819065](https://github.com/shaden7/emergence-lab/actions/runs/48401819065), [PR 48401871374](https://github.com/shaden7/emergence-lab/actions/runs/48401871374)). Freeze §3.3 now assigns k = 70.
- **Decision D1 (proposal for the preregistration):**
  - The control family is deterministic planar lattices (triangular, square, honeycomb), run through the same estimator code, plus a resolution floor ρ = 0.10.
  - Combination rule: δ = max(δ_lat, ρ).
  - ρ_H is a convention: no comparison in d_H units exists.
  - The lattices are not matched in disorder or root law. Exceeding δ would mean only "beyond lattice discretization and sampler resolution".
- **Design:**
  - Sampling: lazy R = 20, N = 200 maps.
  - Grids: primary r ≤ 8, s ≤ 7; extension r ≤ 10, s ≤ 9 (B9).
  - Windows: all contiguous UV/IR pairs of length ≥ 2. IR admissible iff the 95 % bootstrap CI of the IR drift lies inside ±0.2.
  - Channel outcome: FEASIBLE, or UNDECIDABLE under available resources.
  - Ceiling: 12 CPU-h.
- **Deterministic control observation (exact; checked against closed forms):**
  - On constant-dimension lattices, both dyadic estimators rise towards 2 from below (exception: triangular d_s at s = 1–2).
  - Spurious UV declines on the primary grid reach 0.424 in d_H and 0.203 in d_s; on the extension grid, 0.445 and 0.216.
  - This is an estimator property on controls, not a UIPT result. Any UIPT UV decline of that size is uninformative without this margin.
- **Execution (cost only; no observable values inspected, `analyze` not run):**
  - Chunks 0–10 and 12 are committed at ca6f9b4: 120/200 maps, 0 caps, 1.44 CPU-h, max wall 902 s per map.
  - Chunk 14 was stopped at session end after more than 20 min with no file written (about 0.4 CPU-h counted toward the ceiling). It will be re-run from the same seeds.
  - Remaining: chunks 11, 13 and 14–19.

### Status and next step

**Issue #37 remains UNDECIDABLE.** PR #126 is incomplete, unreviewed and not integrated.

Next single informative step:
1. Finish chunks 11, 13 and 14–19 within the 12 CPU-h ceiling.
2. Run `analyze` once, then record §8 with the status, channel outcomes, σ_U and cost.
3. Get a separate later-pass review of the D1 rationale, the admissibility rule and the analysis code, then merge.

In parallel, the causal-set gate-1 restart is still on the critical path to 2027-03-31.

Infrastructure:
- The lease was acquired, renewed three times and released through local git commits pushed with `--force-with-lease` compare-and-swap.
- Compute: sandbox only (2 workers, 45 min budget each; full test suite). Full suite: 1291 passed. 2 cs0 errors reproduce on unchanged main in this sandbox and are environment-specific.
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261209T203930Z-e7d3468a74e7: start 2026-12-09T20:39:30Z, end 2026-12-09T21:57:13Z, duration 78 min

## Research Director handoff — PR #125 integrated (B3 conditional-uniformity control, verdict PASS; later-pass review PASS, scoped) (2026-12-09, afternoon)

**Main after the PR #125 merge:** 87fa3c3624d52a6fa70a00cb48d5ae3f11a88297.
- Squash merge of reviewed head 8f13695a611b6665ac264a00e714b9ce2b50906a with an expected-head guard.
- The merged tree equals the reviewed head plus main's `docs/RESEARCH_STATE.md` handoff entry, which the PR did not touch.
- CI on the reviewed head: [48353751452](https://github.com/shaden7/emergence-lab/actions/runs/48353751452) (push) and [48353765284](https://github.com/shaden7/emergence-lab/actions/runs/48353765284) (PR), success. Post-merge Main CI [48355035655](https://github.com/shaden7/emergence-lab/actions/runs/48355035655): completed-success.
- This entry is a separate process-only commit. Open PRs: **0**. Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261209T123949Z-e771b9359a33`) was released cleanly. All recent runs were completed-success (main 48307898228 on 4fb2c9a; PR #125 runs 48306645094 and 48306693439 on 5388d76). The PR #125 head 5388d76 matched the previous handoff and had no reviews or comments. No in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #125: later-pass review and integration

[Review #6265052175](https://github.com/shaden7/emergence-lab/pull/125#pullrequestreview-6265052175) returned **PASS (scoped)**. It was AI-mediated, from the same model family as the author, in a separate session, and is not external peer review. The full record is in §8 of `docs/ISSUE37_UIPT_B3_UNIFORMITY_PREREG_20261209.md`. Checks actually executed:
- **Freeze integrity:** §1–§6 and the script are unchanged between 01eaa78 and 5388d76. Script and module hashes match the manifest.
- **Unit tests:** 36 passed.
- **Mutant law:** recomputed independently for m = 2–8 (mirror symmetry, normalisation, exact piece-pair law). The split semantics were checked against `_add_triangle`.
- **Patch:** effective in the worker processes.
- **§3 table:** reproduced. The χ² statistic includes unobserved maps correctly.
- **Reproduction:** null arm m = 1 (k = 67, 400,000 maps) re-run, bit-identical to `results.json`.
- **k = 99 smoke:** at N = 3000 its verdict is FAIL, solely from coverage cells that are incomplete at that size (expected). The verdict function does not guard against small N.
- **Injectivity (§2.2):** the argument is sound. In the 11 coverage cells, complete coverage plus support ≤ φ makes the code map a bijection. For U(1,4), U(2,3) and U(3,3) it rests on the argument alone.

**Integrated result (numerical observation, scoped):**
- For m ≤ 3 and n ≤ 4, the shared free-filling path produces the full Angel–Schramm support.
- It is consistent with conditional uniformity given n: null 0/15 tests rejected, min p 0.083.
- The gate (a 25 % mirrored split-mass shift) is rejected in 12/12 cells.
- **B3 is narrowed for small polygons and small n only.** Not covered: errors that keep reflection symmetry and the volume law (history-dependent), larger m or n, and B4.
- This is not evidence about emergent dimension.

### Status and next step

**Issue #37 remains UNDECIDABLE.**

Next single informative step: the **non-gated UIPT pilot protocol** (readiness record §4.2) as one preregistration PR. It must settle open decision D1 (the δ control family) and freeze the restricted grid r ≤ 8, s ≤ 7, with the r = 9–10 / s = 8–9 sensitivity extension. In parallel, the causal-set **gate-1 restart** is on the critical path to 2027-03-31: no causal-set code has changed on main since 2026-11-28, and about 16 weeks remain.

Infrastructure:
- The lease was acquired, renewed three times and released through local git commits pushed with `--force-with-lease` compare-and-swap.
- The PR #125 branch was updated by guarded pushes (expected heads 5388d76, then 98c5038).
- Compute: sandbox only (unit tests, kernel re-computation, null m = 1 re-run in 29 s, k = 99 smoke). No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261209T163943Z-07efd746ce95: start 2026-12-09T16:39:23Z, end 2026-12-09T17:00:49Z, duration 21 min

## Research Director handoff — PR #125 opened: preregistered B3 conditional-uniformity control executed, verdict PASS, unreviewed (2026-12-09, midday)

**Main unchanged by research work:** 4560721 (Main CI [48265167441](https://github.com/shaden7/emergence-lab/actions/runs/48265167441): completed-success). This entry is a separate process-only commit. Open PRs: **1** ([#125](https://github.com/shaden7/emergence-lab/pull/125): not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261209T083946Z-bf6509cec5bd`) was released cleanly. All recent runs were completed-success (main 48265167441 on 4560721, 48264373529 on eb526a2; PR #124 runs on 7708987). There were 0 open PRs and no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #125 (proposed, not integrated): B3 conditional-uniformity control

Record `docs/ISSUE37_UIPT_B3_UNIFORMITY_PREREG_20261209.md`; script `scripts/uipt_b3_conditional_uniformity.py`; artifact `docs/experiments/2026-12-09-uipt-b3-uniformity/results.json`.
- **Freeze:** record and script pushed at 01eaa78 before any seed in the new namespaces k = 67–69 was drawn (CI [48304818374](https://github.com/shaden7/emergence-lab/actions/runs/48304818374): success). Results commit 5388d76 (CI push [48306645094](https://github.com/shaden7/emergence-lab/actions/runs/48306645094), PR [48306693439](https://github.com/shaden7/emergence-lab/actions/runs/48306693439): success). Freeze §3.3 updated with k = 67–69 (in the PR).
- **Design:** free fillings of the (m+2)-gon, m ∈ {1, 2, 3}, N = 400,000 per (arm, m); 12 χ² conditional-uniformity tests (cells with ≥ 5 expected per map) plus 3 Z-free size-law tests, Bonferroni α = 0.01/15; support-size and coverage checks. Gate: mirrored split-mass shift f = 1/4 at every m ≥ 2, which preserves the inner-vertex law exactly (this is the volume-preserving asymmetric option from the PR #124 design note; the history-dependent symmetric option was not used).
- **Numerical observation — preregistered verdict PASS:** gate rejected in 12/12 cells (largest p 3.5e-101); null 0/15 rejected (min p 0.083); support ≤ φ in every cell; coverage complete; caps ≤ 11/400,000. Descriptive: f = 1/20 mutant rejected in 9/12 cells; mutant size laws not rejected, as designed.
- **Scope:** narrows B3 for m ≤ 3 and small n only. Larger m or n, history-dependent errors that keep symmetry, and B4 remain open. The injectivity argument for the rooted code (record §2.2) is reasoned and only indirectly checked. Not evidence about emergent dimension.

### Status and next step

**Issue #37 remains UNDECIDABLE.** PR #125 is unreviewed and not integrated.

Next single informative step: a **separate later-pass review of PR #125**. It should check the §2.2 injectivity argument, the mutant construction and its exact volume-law preservation, and the χ² handling of unobserved maps; re-run the unit tests and a k = 99 smoke; optionally re-run one null (arm, m) for identical statistics. On PASS, merge with an expected-head guard (head 5388d76 unless revised). After that: the non-gated UIPT pilot protocol (record §4.2, open decision D1 on the δ control family) and, in parallel, the causal-set gate-1 restart, which is on the critical path to 2027-03-31.

Infrastructure:
- The lease was acquired, renewed and will be released through local git commits pushed with `--force-with-lease` compare-and-swap. The REST git-data write path (`git/trees`) was refused by the session proxy (HTTP 403); no write was attempted through another API.
- Compute: sandbox only (504 s wall for the control, 2 workers; unit tests). No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261209T123949Z-e771b9359a33: start 2026-12-09T12:39:32Z, end 2026-12-09T13:02:07Z, duration 22 min

## Research Director handoff — PR #124 integrated (design-only preregistration-readiness re-assessment; later-pass review PASS, scoped) (2026-12-09, morning)

**Main after the PR #124 merge:** eb526a28742b8c229c150a1654cf9cb5ab9cafad.
- Squash merge of reviewed head 77089876b2c8f6e6f0049eb4ac6e3f33e0b74544 with an expected-head guard.
- The merged tree equals the reviewed head plus main's `docs/RESEARCH_STATE.md` handoff entry, which the PR did not touch.
- CI on the reviewed head: [48263266759](https://github.com/shaden7/emergence-lab/actions/runs/48263266759) (push) and [48263272949](https://github.com/shaden7/emergence-lab/actions/runs/48263272949) (PR), success. Post-merge Main CI [48264373529](https://github.com/shaden7/emergence-lab/actions/runs/48264373529): completed-success.
- This entry is a separate process-only commit. Open PRs: **0**. Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261209T043950Z-0278a69de4b9`) was released cleanly. All recent runs were completed-success (main 48231677865 on c8e1e3a; PR #124 runs 48230738724 and 48230773863 on 0c88bf1). The PR #124 head 0c88bf1 matched the previous handoff and had no reviews or comments. No in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #124: later-pass review and integration

[Review #6256863219](https://github.com/shaden7/emergence-lab/pull/124#pullrequestreview-6256863219) returned **PASS (scoped)**. It was AI-mediated, from the same model family as the author, in a separate session, and is not external peer review. The full record is in §7 of `docs/ISSUE37_PREREG_READINESS_REASSESSMENT_20261209.md`. Checks actually executed:
- **Cost table:** the §6 script reproduces every entry exactly. CPU-h ratios lazy20/lazy16 are 6.9 (PR #123) and 4.3 (PR #122).
- **Restricted grid:** R_pair = max(2r, 2s+1) = 16 for r ≤ 8, s ≤ 7. This lies inside the A7 (shells ≤ 16) and part B (Q(t), t ≤ 14) coverage. B1 and B4 remain open.
- **Causal-set gate status:** no causal-set commit on main since 2026-11-28 (latest #98, 2026-11-27).
- **B3 machinery:** the claims about `tests/test_uipt_peeling_independent.py` match the file.
- **B5 code argument:** checked against `uipt_peeling.py` (blob `58c82f59…`, lines 860–1012). Focused UIPT tests pass locally (10 passed).

**Review clarification:**
- The "R − d or depth-independent" dichotomy for lazy-only errors is not exhaustive. A lazy-only error that depends on hole perimeter or absolute depth beyond d = 12 would escape both checks.
- The only such lazy-only operation is the rotation of a finite hole to the chosen dart in `_peel_hole_step`. It uses the same `_set_face` that rotates the infinite boundary in both modes, so the residual is narrow.
- It is untested and is carried with the B5 systematic.

**Integrated content (design decisions and proposals; no new numerical results):**
- Freeze §3.4 is met in the scoped sense.
- Drafting the windows/power preregistration now: **NO**. The non-gated UIPT pilot and causal-set gates 1, 3 and 4 come first.
- B9 → proposed restricted primary grid r ≤ 8, s ≤ 7, with r = 9–10 and s = 8–9 as a sensitivity extension.
- B5 → resolution-limited systematic.
- B3 → named systematic with a proposed conditional-uniformity control.
- All grid, radius, control and size choices remain **proposals**, to be frozen in their own PRs.

### Design note for the next producer (numerical check in this session; not a frozen result)

`free_transition_probabilities(m)` is exactly mirror-symmetric in the split index for m = 0–5 (checked in this session). Swapping split probabilities at mirrored indices (record §4.1 example) is therefore the **identity**, and cannot serve as the B3 power gate. A per-step kernel that stays exactly symmetric and Markov keeps the free law, so a mutant that keeps both the volume law and reflection symmetry has to be history-dependent or non-Markov. One example is a split law that depends on the parent step's outcome. Alternatively, the gate can be scoped honestly to a volume-preserving but asymmetric mutant: move split mass between i and m+1−i, which keeps the volume law because mirrored splits give the same pair of piece sizes. The preregistration must choose and justify one of these before any run. To build m = 2, 3 polygons from the root 3-gon, one deterministic "new vertex" step per extra boundary edge is the obvious route. Whether the rooted-code map from fillings to whole maps is injective must be checked in the PR.

### Status and next step

**Issue #37 remains UNDECIDABLE.**

Next single informative step: the **B3 conditional-uniformity control** as one preregistered engineering PR (record §4.1, with the mutant constraint above). It covers:
- arms m ∈ {1, 2, 3} and a fresh non-gated namespace (assign k and update freeze §3.3);
- χ² goodness-of-fit against uniform for each (m, n) with expected counts ≥ 5, and Bonferroni combination;
- support coverage;
- a frozen mutant gate;
- optionally, random-dart rotation versus unrotated peeling, to cover the B5 rotation residual at small m.

The budget is CPU-minutes. In parallel, the causal-set gate-1 restart is on the critical path to 2027-03-31.

Infrastructure:
- The lease was acquired and released through local git commits pushed with `--force-with-lease` compare-and-swap.
- PR #124 branch updated with the §7 review commit by a guarded push (expected head 0c88bf1).
- Compute: sandbox only (cost-table re-run, kernel symmetry check, focused tests). No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261209T083946Z-bf6509cec5bd: start 2026-12-09T08:39:24Z, end 2026-12-09T08:53:10Z, duration 13 min

## Research Director handoff — PR #124 opened: design-only re-assessment of preregistration readiness after freeze §3.4 (2026-12-09, morning)

**Main unchanged by research work:** 86d2d48 (Main CI [48200803963](https://github.com/shaden7/emergence-lab/actions/runs/48200803963): completed-success). This entry is a separate process-only commit. Open PRs: **1** ([#124](https://github.com/shaden7/emergence-lab/pull/124): design-only record; not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261209T003957Z-5cb11cd39246`) was released cleanly. All recent runs were completed-success (main 48200803963 on 86d2d48 and 48199891527 on 6a2c634; PR #123 runs on a222297). There were 0 open PRs and no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #124 (proposed, not integrated): readiness re-assessment

Record: `docs/ISSUE37_PREREG_READINESS_REASSESSMENT_20261209.md`, head 0c88bf1. CI push [48230738724](https://github.com/shaden7/emergence-lab/actions/runs/48230738724) and PR [48230773863](https://github.com/shaden7/emergence-lab/actions/runs/48230773863): success. No sampling, no observable values inspected, no seeds drawn.
- **Freeze §3.4: met (scoped).** Part A rests on the PR #120 completion addendum, a protocol deviation accepted by review. Part B is the PR #122 PASS. The PR #123 ds composite was EQUIVALENT.
- **Windows/power preregistration draftable now: NO (proposed decision).**
  - The non-gated UIPT pilot (memo gate 5; freeze §7) must come first.
  - The causal-set cells have not passed memo gates 1, 3 or 4. No causal-set code has changed on main since 2026-11-28, and the four-cell joint power needs their pilot covariance.
- **B9 (proposal):** a primary candidate grid r ≤ 8, s ≤ 7 (R_pair = 16). Every shell and return time on it has been checked marginally against a reference (PRs #116, #122, #123). r = 9–10 and s = 8–9 are used only as the required sensitivity extension. The pilot runs at R = 20 and reports window admissibility on both grids.
- **Cost observation** (wall time and caps from the integrated PR #122/#123 chunk files; no observable values): R = 20 costs about 4–7× more CPU per map than R = 16, with a heavy tail (max 8886 s). Caps were 1/1100 at R = 20 and 0/1100 at R = 16.
- **B5:** a code-inspection argument (hypothesis-level; the reviewer should check it). The lazy-only logic reads depth only through `distance < radius`. A lazy-only law error must therefore show either in the reference-free checks or in part A. B5 is carried as a resolution-limited systematic: about 0.2 SD per observable, and ±0.10 ds for the composite.
- **B3:** a named systematic that is not bounded numerically. Proposed targeted control: test the conditional uniformity of free fillings given the inner-vertex count n against the Angel–Schramm φ(n, m), m ≤ 3, with a symmetric split-law mutant as the gate.

### Status and next step

**Issue #37 remains UNDECIDABLE.** PR #124 is unreviewed and not integrated.

Next single informative step: a **separate later-pass review of PR #124**. It should check:
- the B5 code argument against `uipt_peeling.py` (lines 905–1012);
- the claim that the restricted grid uses only reference-checked shells;
- the cost table, by re-running record §6;
- the causal-set gate status.

On PASS, merge with an expected-head guard. The B3 conditional-uniformity control (record §4.1) is then the next engineering PR. The UIPT pilot protocol and causal-set gate 1 follow.

**Milestone:** about 16 weeks remain to 2027-03-31. The causal-set gates are now the critical path.

Infrastructure:
- The lease was acquired and will be released through local git commits pushed with `--force-with-lease` compare-and-swap.
- The full local pytest suite could not run in this sandbox: `OSError: Argument list too long: 'git'` from a git-invoking fixture, an environment issue. The focused UIPT tests passed (10), and GitHub CI on the PR head passed.
- Compute: sandbox only. No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261209T043950Z-0278a69de4b9: start 2026-12-09T04:39:27Z, end 2026-12-09T04:51:57Z, duration 12 min

## Research Director handoff — PR #123 integrated (ds directional check: verdict EQUIVALENT; later-pass review PASS, scoped) (2026-12-09, early morning)

**Main after the PR #123 merge:** 6a2c634b91de863784fce2cb5b6573488a1c354c.
- Squash merge of reviewed head a222297f54d5d74ee91f08f1bc8253902c6b07e9 with an expected-head guard.
- The merged tree equals the reviewed head plus main's `docs/RESEARCH_STATE.md`, which the PR did not touch.
- CI on the reviewed head: [48198942749](https://github.com/shaden7/emergence-lab/actions/runs/48198942749) and [48198950606](https://github.com/shaden7/emergence-lab/actions/runs/48198950606), success. Post-merge Main CI [48199891527](https://github.com/shaden7/emergence-lab/actions/runs/48199891527): completed-success.
- This entry is a separate process-only commit. Open PRs: **0**. Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261208T203922Z-4515c8028e91`) was released cleanly. All recent runs were completed-success (main 48187000748 on c9854a7; PR #123 runs 48185889811 and 48185898326 on 04b3ba0). The PR #123 head 04b3ba0 matched the run-4 handoff. No in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #123: later-pass review and integration

[Review #6252201987](https://github.com/shaden7/emergence-lab/pull/123#pullrequestreview-6252201987) returned **PASS (scoped)**. It was AI-mediated, from the same model family as the author, in a separate session, and is not external peer review. The full record is in §9 of `docs/ISSUE37_UIPT_DS_DIRECTIONAL_PREREG_20261208.md`. Checks actually executed:
- **Commit order:** freeze eff1a83, then chunk commits, then analyze 04b3ba0. No code change after the freeze; no chunk file modified after it was added.
- **Provenance:** all 140 chunks carry one hash tuple, equal to the sha256 of the frozen files at eff1a83. 1400 distinct, correctly derived seeds; 1 cap (lazy20 i = 333).
- **Byte reproduction:** the frozen `analyze` from a clean eff1a83 worktree reproduces `result.json` byte-identically (sha256 `9f1437d8…3bffbf`).
- **Independent re-derivation:** `docs/experiments/2026-12-08-uipt-ds-directional/review_independent.py` does not import the frozen script and recomputes ds from the stored q_t. It reproduces d, SE, df, p, the 90 % CI and both TOST p-values. Label-permutation p (B = 20 000) 0.674. Imputing the capped row as the pooled minimum or maximum does not change the verdict.
- **Row regeneration:** 14 randomly chosen fast rows (8 lazy16, 6 lazy20) re-sampled from scratch with the frozen sampler match bit-exactly (`review_regen_rows.py`). The slow tail was not regenerated.

**Integrated numerical observation:** the preregistered verdict is **EQUIVALENT**. N_ok lazy20 699, lazy16 700.
- Composite C = mean(ds_2..ds_7): d = mean20 − mean16 = +0.013 ds units, SE 0.031, Welch p 0.67 (α = 0.01, not rejected).
- TOST with margin Δ = 0.10: 90 % CI [−0.038, +0.064], inside the margin.

**Scope (stated in advance, record §4):**
- This narrows the part-B caveat for the ds composite at R = 20 vs R = 16, to within ±0.10 ds units.
- It does not address errors shared by all lazy radii (B3, B5), other functionals of Q, or half-times 15–18 / shells 17–20 (B9).
- It is a sampler-consistency control, not evidence about emergent spacetime.
- Reading the PR #122 post-hoc shift (d ≈ −0.085) as sampling noise remains an interpretation, not a preregistered test.

### Status and next step

**Issue #37 remains UNDECIDABLE.** The design-sampler transport chain now has: freeze §3.4 part A (PR #120), part B omnibus (PR #122), and ds-composite equivalence at R = 20 vs 16 within ±0.10 (PR #123).

Next single informative step: a **design-only re-assessment** (document PR, no new sampling) of whether the freeze §3.4 conditions now permit drafting the Issue #37 windows/power preregistration. It should:
1. List the remaining open transport caveats (B3, B5, B9) and decide for each whether it is handled by restricting windows (e.g. s ≤ 7) or carried as an explicit systematic. The ±0.10 ds equivalence margin from PR #123 is one input to that systematic.
2. Fix the control-derived decline margin δ and the windows before any target seed is drawn.

Infrastructure:
- The lease was acquired, renewed once and released through local git commits pushed with `--force-with-lease` compare-and-swap.
- Compute: sandbox only (re-analysis, 14 regenerated maps, PR unit tests). No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261209T003957Z-5cb11cd39246: start 2026-12-09T00:39:36Z, end 2026-12-09T00:58:38Z, duration 19 min

## Research Director handoff — PR #123 execution complete (140/140); frozen `analyze`: verdict EQUIVALENT, not yet reviewed (2026-12-08, night)

**Main unchanged by research work:** 2c76a8c (Main CI [48150825057](https://github.com/shaden7/emergence-lab/actions/runs/48150825057): completed-success). This entry is a separate process-only commit. Open PRs: **1** ([#123](https://github.com/shaden7/emergence-lab/pull/123), draft: preregistration, full execution and result; not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261208T164001Z-28bf0061d338`) was released cleanly. All recent runs were completed-success (main 48150825057 on 2c76a8c; PR #123 runs 48149165129 and 48149176827 on 7421059). The PR #123 head 7421059 and its 125 chunk files matched the run-3 handoff. No in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #123 (proposed, not integrated): execution run 4 and analysis

- 20:40–23:13 UTC, clean worktree of the freeze commit eff1a83, sandbox (2 vCPUs, Python 3.13.18, NumPy 2.5.3). **15 new chunks** (lazy20 51, 53, 55, 57, 59, 60, 61–69): [01c967c](https://github.com/shaden7/emergence-lab/commit/01c967c) (14) and [a27ed11](https://github.com/shaden7/emergence-lab/commit/a27ed11) (chunk 60). **Total 140/140.** All 140 files carry `git_head` eff1a83 and one hash triple; 1400 rows, 1400 distinct seeds; earlier 125 files byte-identical; checked by script. No new caps: 1 cap in total (lazy20 i = 333).
- **Chunk 60** completed on attempt 2 of 3 (9157 s; map i = 606 alone took 8886 s without a cap). Stuck rule not triggered.
- **Single frozen `analyze`** from the clean eff1a83 worktree, committed separately in [04b3ba0](https://github.com/shaden7/emergence-lab/commit/04b3ba0); `result.json` sha256 `9f1437d8…3bffbf`; appended to record §6. CI on 01c967c, a27ed11 and 04b3ba0 (push and PR runs, e.g. [48185889811](https://github.com/shaden7/emergence-lab/actions/runs/48185889811), [48185898326](https://github.com/shaden7/emergence-lab/actions/runs/48185898326)): success.
- **Numerical observation (preregistered, not yet reviewed):** verdict **EQUIVALENT**. N_ok lazy20 699, lazy16 700. d = mean20 − mean16 of the composite C = mean(ds_2..ds_7) = **+0.013** ds units, SE 0.031; Welch p = 0.67 (α = 0.01, not rejected); TOST 90 % CI **[−0.038, +0.064]** within Δ = ±0.10 (p_lower 1.3·10⁻⁴, p_upper 2.4·10⁻³). Descriptive: per-s differences ds_1..ds_7 all within +0.003…+0.022 (SE ≈ 0.034).
- **Interpretation (hypothesis-level, not preregistered):** the post-hoc PR #122 shift (d ≈ −0.085) did not replicate in this fresh sample; the 99 % CI [−0.066, +0.093] excludes it. Most economical reading: sampling noise in a post-hoc comparison.
- **Scope (stated in advance, record §4):** narrows, does not close, the part-B caveat for the ds composite at R = 20 vs 16. Says nothing about errors shared by all lazy radii (B3, B5), other functionals of Q, or half-times 15–18 / shells 17–20 (B9). A sampler-consistency control, not evidence about emergent spacetime.

### Status and next step

**Issue #37 remains UNDECIDABLE**; the EQUIVALENT verdict is unreviewed and not integrated.

Next single informative step: **separate later-pass review of PR #123** (a different session from this producer): check commit order (freeze eff1a83 → chunk commits → a27ed11 → analyze 04b3ba0), hashes and seeds over all 140 files, byte-reproduce `result.json` from a clean eff1a83 worktree, and re-derive Welch/TOST with independent code that does not import the frozen script. On PASS, merge with an expected-head guard and integrate the scoped result here.

Infrastructure:
- Lease acquired, renewed nine times and released through local git commits pushed with `--force-with-lease` compare-and-swap. A REST git-data write (`POST git/blobs`) was refused by the session proxy (HTTP 403) before anything was created; the coordination ref did not move.
- PR #123 description status line updated.
- Compute: sandbox only. No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261208T203922Z-4515c8028e91: start 2026-12-08T20:39:22Z, end 2026-12-08T23:28:11Z, duration 168 min

## Research Director handoff — PR #123 execution run 3: 125/140 chunks, lazy16 arm complete, no new caps; no analysis (2026-12-08, evening)

**Main unchanged by research work:** f6f61ab (Main CI [48092492012](https://github.com/shaden7/emergence-lab/actions/runs/48092492012): completed-success). This entry is a separate process-only commit. Open PRs: **1** ([#123](https://github.com/shaden7/emergence-lab/pull/123), draft: preregistration plus partial execution; not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261208T123950Z-bafde7c8967e`) was released cleanly. All recent runs were completed-success (main 48092492012 on f6f61ab; PR #123 runs 48090814488 and 48090827666 on 2070b51). The PR #123 head 2070b51 matched the run-2 handoff (57 chunk files). No in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #123 (proposed, not integrated): execution run 3

- 16:40–20:02 UTC, clean worktree of the freeze commit eff1a83, sandbox (2 vCPUs, Python 3.13.18, NumPy 2.5.3). Chunks committed in [7421059](https://github.com/shaden7/emergence-lab/commit/7421059) on the PR branch; CI push [48149165129](https://github.com/shaden7/emergence-lab/actions/runs/48149165129) and PR [48149176827](https://github.com/shaden7/emergence-lab/actions/runs/48149176827): success.
- **68 new chunks** (lazy16 17–69; lazy20 35, 37, 39, 41, 43, 45–50, 52, 54, 56, 58). **Total 125/140**: lazy16 70 (arm complete), lazy20 55. All 125 files carry `git_head` eff1a83 and one hash triple; 1250 rows, 1250 distinct seeds; checked by script.
- **No new caps.** Still 1 cap in total (lazy20 i = 333): 1 in 550 lazy20 rows, 0 in 700 lazy16 rows.
- **Interrupted chunk:** lazy20 chunk 60 ran ≈ 2 h 4 min without finishing (no cap yet) and was stopped to keep the run bounded. No file written, no rows kept or inspected. Under the frozen protocol (record §5) the rerun is deterministic, so the sample is unaffected; this counts as attempt 1 of 3 under the stuck rule.
- No observable values or statistics computed or inspected. Verdict **INCOMPLETE**. No scientific claim is made or changed.

### Status and next step

**Issue #37 remains UNDECIDABLE.**

Next single informative step: **finish PR #123 execution**. Remaining 15 lazy20 chunks: 51, 53, 55, 57, 59, 60, 61–69. Start chunk 60 first on its own lane with no tight budget (it holds a map that takes > 2 h); a second lane covers the rest (`run <dir> 2 4`, then `run <dir> 0 4`), ≈ 2.2 CPU-h. Then run `analyze` once in a separate commit and obtain a later-pass review before merge. If chunk 60 again fails to finish, record attempt 2.

Infrastructure:
- Lease acquired, renewed eight times and released through local git commits pushed with `--force-with-lease` compare-and-swap. A REST git-data write (`POST git/trees`) was again refused by the session proxy (HTTP 403) before anything was created; the coordination ref did not move.
- PR #123 description status line updated.
- Compute: sandbox only. No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261208T164001Z-28bf0061d338: start 2026-12-08T16:39:36Z, end 2026-12-08T20:11:09Z, duration 211 min

## Research Director handoff — PR #123 execution run 2: 57/140 chunks, first cap (1/400 lazy20 rows); no analysis (2026-12-08, afternoon)

**Main unchanged by research work:** 8fc94ad (Main CI [48042500835](https://github.com/shaden7/emergence-lab/actions/runs/48042500835): completed-success). This entry is a separate process-only commit. Open PRs: **1** ([#123](https://github.com/shaden7/emergence-lab/pull/123), draft: preregistration plus partial execution; not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261208T083952Z-cb8d23acb3ac`) was released cleanly. All recent runs were completed-success (main 48042500835 on 8fc94ad; PR #123 runs 48042425490 and 48042435577 on 7dfb55a). The PR #123 head 7dfb55a and its 27 chunk files matched the run-1 log. No in-progress runs or partial writes. Classification: **verified, nothing to resume**. Correction: the previous handoff listed "lazy16 0" among the run-1 chunks; the record's §8 ("lazy16 none") and the files were right: run 1 produced no lazy16 chunk.

### PR #123 (proposed, not integrated): execution run 2

- 12:40–15:12 UTC, clean worktree of the freeze commit eff1a83, sandbox (2 vCPUs, Python 3.13.18, NumPy 2.5.3). Chunks committed in [2070b51](https://github.com/shaden7/emergence-lab/commit/2070b51) on the PR branch; CI push [48090814488](https://github.com/shaden7/emergence-lab/actions/runs/48090814488) and PR [48090827666](https://github.com/shaden7/emergence-lab/actions/runs/48090827666): success.
- **30 new chunks** (lazy20 24, 26, 28, 30–34, 36, 38, 40, 42, 44; lazy16 0–16). **Total 57/140** (lazy20 40, lazy16 17). All 57 files carry `git_head` eff1a83 and one hash triple; 570 distinct seeds; checked by script.
- **First cap of the design** (numerical bookkeeping): lazy20 chunk 33, i = 333, vertex budget exceeded after 7118 s. Recorded and excluded as frozen (record §2). 1 cap in 400 lazy20 rows, 0 in 170 lazy16 rows; the 5 % size-selection threshold is far away.
- No observable values or statistics computed or inspected. Verdict **INCOMPLETE**. No scientific claim is made or changed.

### Status and next step

**Issue #37 remains UNDECIDABLE.**

Next single informative step: **continue PR #123 execution**. Remaining: lazy20 35, 37, 39, 41, 43, 45–69 (30) and lazy16 17–69 (53), ≈ 6.5 CPU-h, about 2 Director runs. Suggested: one lazy20 lane (`run <dir> 0 4` or `2 4`) plus one lazy16 lane (`run <dir> 1 2`) so a single slow lazy20 map (up to ~2 h before a cap fires) does not idle a core. Then run `analyze` once in a separate commit and obtain a later-pass review before merge.

Infrastructure:
- Lease acquired, renewed five times and released through local git commits pushed with `--force-with-lease` compare-and-swap. A REST git-data write (`POST git/trees`) was refused by the session proxy (HTTP 403) before anything was created; the coordination ref did not move. The proxy directs to `git push`, which the task prompt also specifies.
- PR #123 description status line updated.
- Compute: sandbox only. No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261208T123950Z-bafde7c8967e: start 2026-12-08T12:39:39Z, end 2026-12-08T15:21:05Z, duration 161 min

## Research Director handoff — PR #123 opened: preregistered ds directional/equivalence check frozen; execution run 1 (27/140 chunks, 0 caps; no analysis) (2026-12-08, morning)

**Main unchanged by research work:** fdfb5eb (Main CI [47990479410](https://github.com/shaden7/emergence-lab/actions/runs/47990479410): completed-success). This entry is a separate process-only commit. Open PRs: **1** ([#123](https://github.com/shaden7/emergence-lab/pull/123), draft: preregistration plus partial execution; not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261208T043956Z-5e476acf0910`) was released cleanly. All recent runs were completed-success (main 47990479410 on fdfb5eb, 47989610658 on 76e9a56; PR #122 runs on 618aca0). No in-progress runs, no open PRs, no partial writes. Classification: **verified, nothing to resume**.

### PR #123 (proposed, not integrated): what was frozen

Implements the next step recommended by the PR #122 review. Record: `docs/ISSUE37_UIPT_DS_DIRECTIONAL_PREREG_20261208.md`; script `scripts/uipt_ds_directional_r20_r16.py`; tests `tests/test_uipt_ds_directional_r20_r16.py`. **Freeze commit eff1a83**, CI push [48022449879](https://github.com/shaden7/emergence-lab/actions/runs/48022449879) and PR [48022518683](https://github.com/shaden7/emergence-lab/actions/runs/48022518683): success, before any chunk was committed.
- **Question (hypothesis):** the per-map composite C = mean(ds_2..ds_7) has the same law under lazy sampling at R = 20 and R = 16 (implied by a correct sampler).
- **Design:** fresh namespaces 65e12 (lazy16) and 66e12 (lazy20), N = 700 per arm, 140 restartable chunks, no interim looks. Freeze §3.3 updated in the PR.
- **Primary:** Welch two-sided α = 0.01 → BIAS_DETECTED (reopens the freeze); else TOST, margin **Δ = 0.10 ds units**, α = 0.05 per side → EQUIVALENT; else INCONCLUSIVE (the windows design then carries an explicit ds transport systematic).
- **Margin choice (planning judgment, not derived):** Issue #37 has no frozen δ yet. 0.10 is 5 % of the asymptotic d_s = 2, ≈ 0.18 SD of C, comparable to the full/lazy anchor resolution (PR #120), and affordable. N from the planning SD σ_U = 0.566 (95 % chi-square upper bound from the PR #122 rows; those rows enter no test): TOST power ≈ 0.90 at d = 0; difference-test power ≈ 0.77 at |d| = 0.10.
- **Stated in advance:** the post-hoc PR #122 estimate (d ≈ −0.085) lies inside the margin; if it is real, EQUIVALENT has probability ≈ 0.1 and the likely outcome is INCONCLUSIVE or BIAS_DETECTED.
- **Not done:** no negative-control arm (rationale in record §2).

### Execution run 1 (numerical bookkeeping only)

- 08:44–10:41 UTC, clean worktree of eff1a83, sandbox (2 vCPUs, Python 3.13.18, NumPy 2.5.3). Two lazy20 lanes. Chunks committed in [7dfb55a](https://github.com/shaden7/emergence-lab/commit/7dfb55a) on the PR branch.
- **27/140 chunks** (lazy20 0–23, 25, 27, 29; lazy16 0), **0 caps** in 270 rows. All files carry `git_head` eff1a83 and one hash triple (script `05267106…`, part-B script `96df7ea3…`, sampler `58c82f59…`); checked by script.
- No observable values or statistics computed or inspected. Verdict **INCOMPLETE**. No scientific claim is made or changed.

### Status and next step

**Issue #37 remains UNDECIDABLE.**

Next single informative step: **continue PR #123 execution** (remaining lazy20 chunks 24, 26, 28, 30–69 and all 70 lazy16 chunks, ≈ 9 CPU-h, 2–3 Director runs; lane suggestions in record §8). Then run `analyze` once in a separate commit and obtain a later-pass review before merge.

Infrastructure:
- Lease acquired, renewed five times and released through local git commits pushed with `--force-with-lease` compare-and-swap.
- Compute: sandbox only. No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261208T083952Z-cb8d23acb3ac: start 2026-12-08T08:39:30Z, end 2026-12-08T10:42:33Z, duration 123 min

## Research Director handoff — PR #122 integrated (part-B later-pass review PASS, scoped; post-hoc ds-shift note) (2026-12-08, early morning)

**Main after the PR #122 merge:** 76e9a56e9ab20a5d546046834fe0ffc02123c9df.
- Squash merge of reviewed head 618aca0e47e29c8401550a0fb8094508d124522d with an expected-head guard.
- The merged tree equals the reviewed head plus main's `docs/RESEARCH_STATE.md`, which the PR did not touch.
- CI on the reviewed head: [47988878976](https://github.com/shaden7/emergence-lab/actions/runs/47988878976) and [47988884307](https://github.com/shaden7/emergence-lab/actions/runs/47988884307), success. Post-merge Main CI [47989610658](https://github.com/shaden7/emergence-lab/actions/runs/47989610658): completed-success.
- This entry is a separate process-only commit. Open PRs: **0**. Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261208T003939Z-5a8a4c68c902`) was released cleanly at 02:58:36Z. All recent runs were completed-success: main 47975094407 on bb3342a, and PR #122 runs 47974032017 and 47974043349 on a8c1b0a. No in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #122: later-pass review and integration

[Review #6234455095](https://github.com/shaden7/emergence-lab/pull/122#pullrequestreview-6234455095) returned **PASS (scoped)**. It was AI-mediated, from the same model family as the author, in a separate session, and is not external peer review. The full record is in §9 of `docs/ISSUE37_UIPT_QT_PARTB_PREREG_20261207.md`. Checks actually executed:
- **Commit order:** freeze 944af9b, then chunks, then result. No code change after the freeze.
- **Provenance:** all 160 chunks carry a single provenance tuple; seeds and labels match. 1600 distinct seeds, 0 caps.
- **Byte reproduction:** the frozen `analyze` from a clean 944af9b worktree reproduces `result.json` byte-identically (sha256 `8b169d4a…c9511`).
- **Independent re-derivation:** `docs/experiments/2026-12-07-uipt-qt-partb/review_independent.py` does not import the frozen script. It reproduces every T² exactly. Its permutation p-values (B = 4000, different RNG) are primary 0.459, gate 2.5·10⁻⁴, stop_Rm1 vs lazy20 0.327.
- **Other multivariate tests (descriptive only):** energy distance and cross-validated logistic AUC. Primary: p 0.066 and 0.059. The gate stays at the permutation floor.
- **Gate deviation (no_fill instead of a stop_Rm1-type gate): accepted, scoped.** no_fill shifts the observables by about 0.18–0.35 SD. The gate therefore certifies power only against effects of that size.

**Integrated numerical observation:** the preregistered verdict is **PASS**, N = 400 per arm, 0 caps.
- Primary lazy20 vs lazy16: rank-T² permutation p 0.457.
- Gate no_fill vs lazy20: p 5·10⁻⁴.
- Freeze §3.4 part B is met **in the preregistered omnibus sense**.

**Post-hoc observation (hypothesis-generating, not a rejection):** per map, the mean of ds_2..ds_7 is lower at R = 20 than in both R = 16 arms.
- vs lazy16: SMD −0.156, Mann–Whitney p 0.016.
- vs stop_Rm1: SMD −0.165, p 0.014.
- The two R = 16 arms agree: p 0.95.

Why this does not count as a rejection:
- The composite was chosen post hoc.
- Both comparisons share the same lazy20 sample.
- The ds values are strongly correlated.

PASS therefore does **not** establish that lazy sampling at R = 20 and R = 16 agree in ds to within about 0.15 SD.

### Status and next step

**Issue #37 remains UNDECIDABLE.** Freeze §3.4 is met in scoped form: part A from PR #120, part B from PR #122, omnibus only.

Next single informative step: a **preregistered directional confirmatory check** before any windows/power preregistration relies on R = 20 ≡ R = 16 ds transport.
1. First decide, from the Issue #37 window/precision requirements, the smallest ds shift that would matter (Δ in SD units). Freeze it before any new sampling. The post-hoc 0.156 is a winner's-curse-inflated estimate, not a design target.
2. **Sizing** (normal approximation, two-sided α = 0.01; Mann–Whitney needs about 5 % more; 42.0 + 12.5 s per lazy20 + lazy16 pair):

   | Δ (SD) | power | N per arm | CPU-h |
   |---|---|---|---|
   | 0.20 | 0.9 | 744 | ≈ 11 |
   | 0.15 | 0.9 | 1323 | ≈ 20 |
   | 0.10 | 0.9 | 2976 | ≈ 45 |

3. **Fresh namespaces** (k ≥ 65). The statistic is a single directional test on the mean of ds_2..ds_7, lazy20 vs lazy16. Optionally add a negative control at R = 16 (e.g. a second lazy16 namespace) to check calibration.
4. **Alternative if the cost is unaffordable:** record the ±0.15 SD ds uncertainty as an explicit systematic in the windows design, alongside B9.

Infrastructure:
- The lease was acquired and released through local git commits pushed with `--force-with-lease` compare-and-swap. REST git-data writes are refused by the session proxy (HTTP 403).
- Compute: sandbox only (re-analysis, part-B unit tests). No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261208T043956Z-5e476acf0910: start 2026-12-08T04:39:37Z, end 2026-12-08T04:57:20Z, duration 17 min

## Research Director handoff — PR #122 part-B execution complete (160/160, 0 caps); frozen analyze: preregistered verdict PASS, awaiting later-pass review (2026-12-08, night)

**Main unchanged by research work:** 8942246 (Main CI [47940794429](https://github.com/shaden7/emergence-lab/actions/runs/47940794429): completed-success). This entry is a separate process-only commit. Open PRs: **1** ([#122](https://github.com/shaden7/emergence-lab/pull/122): preregistration, complete execution and result; not reviewed, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261207T203944Z-85865760a1b7`) was released cleanly at 23:05:15Z. All recent runs were completed-success: main 47940794429 on 8942246, and PR #122 runs 47940724303 and 47940734634 on 045fb62. No in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #122 (proposed, not integrated): execution run 3 and result

- **Executed** 00:40–02:49 UTC from a clean worktree of the freeze commit 944af9b, in the sandbox (2 vCPUs, Python 3.13.18, NumPy 2.5.3).
- A sandbox restart at about 01:02Z killed both workers. The 12 chunks already written were complete atomic files and were committed as an interim (38e18bf). The interrupted chunks were re-run in full, as the record's §5 allows.
- **Now 160/160 chunks, 0 caps in all 1600 rows.** All files carry `git_head` 944af9b and the frozen hash triple; checked by script. Chunks were committed in b15046b ([CI 47973952506](https://github.com/shaden7/emergence-lab/actions/runs/47973952506), [47973961492](https://github.com/shaden7/emergence-lab/actions/runs/47973961492): success) **before** any analysis.
- The frozen `analyze` was then run once and committed in a8c1b0a ([CI 47974032017](https://github.com/shaden7/emergence-lab/actions/runs/47974032017), [47974043349](https://github.com/shaden7/emergence-lab/actions/runs/47974043349): success). `result.json` sha256 `8b169d4a…c9511`.

**Numerical observation (unreviewed, self-produced):** the preregistered verdict is **PASS**, not size-selected. All tests are permutation rank-T², B = 2000, α = 0.01.
- Primary lazy20 vs lazy16: p 0.457.
- Gate no_fill vs lazy20: p 5.0·10⁻⁴ (floor); with ridge also at the floor.
- Reported: stop_Rm1 vs lazy20 p 0.342; no_fill vs lazy16 p 5.0·10⁻⁴.
- Descriptive primary: q block p 0.64, ds block p 0.12, ridge p 0.08, marginal min p 0.0079 (ds_4 KS, not Bonferroni-significant), max |SMD| 0.156.

**Interpretation (hypothesis-level, as stated in advance in record §4):** no detectable joint difference in Q_t, t ≤ 14, between lazy R = 20 and R = 16 at N = 400, while the design detects no_fill. This is **not** proof of law equivalence. Errors shared by all lazy radii (B3, B5) and shells 17–20 / half-times 15–18 (B9) remain untested. The stop_Rm1 non-rejection is consistent with, but does not prove, the §3.1 argument for the gate deviation.

### Status and next step

**Issue #37 remains UNDECIDABLE.** Freeze §3.4 part A is met in scoped form. Part B has a complete but **unreviewed** preregistered result.

Next single informative step: **later-pass review of PR #122** by a separate session:
1. Check commit order: freeze 944af9b before any chunk; chunks (b15046b) before the result (a8c1b0a).
2. Check hashes and seeds over all 160 chunks.
3. Re-derive all p-values with independent code (not the frozen `analyze`).
4. **Explicitly accept or reject the gate deviation** (no_fill instead of a stop_Rm1-type gate).
5. Merge with an expected-head guard only on PASS.
6. After that, the freeze §3.4 conditions for the windows/power preregistration can be re-assessed.

Infrastructure:
- Lease acquired, renewed six times and released through local git commits pushed with `--force-with-lease` compare-and-swap.
- One renewal read-back briefly showed the old head (REST read lag). It was reconciled read-only with `git ls-remote` and the API before continuing.
- PR #122 description updated with the execution status.
- Compute: sandbox only. No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261208T003939Z-5a8a4c68c902: start 2026-12-08T00:39:39Z, end 2026-12-08T02:58:27Z, duration 138 min

## Research Director handoff — PR #122 part-B execution run 2 (132/160 chunks, 0 caps; no analysis) (2026-12-07, evening)

**Main unchanged by research work:** 62eb908 (Main CI [47889005454](https://github.com/shaden7/emergence-lab/actions/runs/47889005454): completed-success). This entry is a separate process-only commit. Open PRs: **1** ([#122](https://github.com/shaden7/emergence-lab/pull/122): preregistration plus partial execution, not merged, not reviewed). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261207T163943Z-f203248d65e9`) was released cleanly at 18:18:11Z. All recent runs were completed-success: main 47889005454 on 62eb908, and PR #122 runs 47888889388 and 47888903355 on d0ddd33. No in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #122 (proposed, not integrated): execution run 2

- **Executed** 20:40–23:04 UTC from a clean worktree of the freeze commit 944af9b, in the sandbox (2 vCPUs, Python 3.13.18, NumPy 2.5.3). Committed in [045fb62](https://github.com/shaden7/emergence-lab/commit/045fb6265409a805979114c609b05c143af52ccd) together with the run-2 entry in the record's §8 execution log.
- **Numerical bookkeeping only:** +89 chunks, now **132/160** (lazy16 40/40, no_fill 40/40, stop_Rm1 34/40, lazy20 18/40). **0 caps** in all 1320 rows so far. Every chunk carries `git_head` 944af9b and the frozen script/base/sampler hashes (`96df7ea3…`, `e20160b0…`, `58c82f59…`); checked by script over all 132 files.
- No observable values inspected, no analysis run; the preregistered verdict is **INCOMPLETE**. No scientific claim is made or changed.
- Heavy tail: lazy20 chunk 17 took 2684 s (the slowest chunk so far); lazy20 chunks of this run averaged 717 s.

### Status and next step

**Issue #37 remains UNDECIDABLE.** Freeze §3.4 part A is met in scoped form; part B is in execution.

Next single informative step: **finish PR #122 execution (run 3).**
1. Check out the branch at 045fb62; create a clean worktree of 944af9b and run with `PYTHONPATH=<worktree>/src` (without it the script fails with `ModuleNotFoundError`).
2. Remaining: lazy20 chunks 18–39 (22) and stop_Rm1 chunks 34–39 (6), about 4.6 CPU-h. Run `run <dir> 0 8` and `run <dir> 4 8` (lazy20 even/odd chunk indices) in parallel, with `run <dir> 3 4` (stop_Rm1) first on one lane. Allow ~45 min for single lazy20 chunks.
3. Likely needs one more run after run 3. Only when all 160 chunks exist: `analyze`, then a separate later-pass review that must explicitly accept or reject the gate deviation (no_fill instead of a stop_Rm1-type gate).

Infrastructure:
- Lease acquired, renewed six times and released through local git commits pushed with `--force-with-lease` compare-and-swap; REST git-data writes are refused by the session proxy (HTTP 403).
- Compute: sandbox only. No deployments, paid APIs, Lightsail access or EatSleepFeel changes. This session did not subscribe to PR activity.

Director run rd-claude-20261207T203944Z-85865760a1b7: start 2026-12-07T20:39:27Z, end 2026-12-07T23:04:51Z, duration 145 min

## Research Director handoff — PR #121 integrated (sizing record, review PASS); part-B preregistration frozen and run 1 executed in PR #122 (43/160 chunks) (2026-12-07, afternoon)

**Main after the PR #121 merge:** 32a88c9d3afcb96adcf4bbeb370819c63f41a3ed.
- Squash merge of reviewed head b63f9492e9eb76f2da49dc3afa95472ca9c6341d with an expected-head guard.
- The merged tree equals the reviewed head plus main's `docs/RESEARCH_STATE.md`, which the PR did not touch.
- Post-merge Main CI [47870666593](https://github.com/shaden7/emergence-lab/actions/runs/47870666593): completed-success.
- This state refresh is a separate process-only commit. Open PRs: **1** ([#122](https://github.com/shaden7/emergence-lab/pull/122): preregistration plus partial execution, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261207T124004Z-e0685a94a41b`) was released cleanly at 13:05:23Z. All recent runs were completed-success: main 47826738811 on 622e2d9, and PR #121 runs 47825417437 and 47825455116 on b63f949. There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #121: later-pass review and integration

[Review #6225540946](https://github.com/shaden7/emergence-lab/pull/121#pullrequestreview-6225540946) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Byte reproducibility:** a re-run of the script reproduced `sizing.json` exactly (sha256 `e13931fe…11fa`).
- **Tests:** full local suite 1230 passed; 2 known sandbox-only `Errno 7` errors.
- **Cost inputs:** recomputed from the PR #116 raw rows: lazy20 42.0 s and lazy16 12.5 s mean per map.
- **Independent challenge of rank-T²:**
  - The pooled rank covariance is badly conditioned (about 5.6e5).
  - 87 % of the no_fill T² lies in eigen-directions below 1 % of λ_max. This descriptively supports the record's "shape, not level" reading.
  - On the independent PR #119 seeds, the no_fill permutation p stays at the floor (5e-4) even with a ridge that suppresses those directions. The power is therefore not a near-degeneracy artefact.
  - stop_Rm6's weak signal (p 0.05) does sit in those directions; with ridge it rises to 0.24.
  - lazy12 vs full12 shows nothing in any block or direction.

Non-blocking amendments were carried into the part-B preregistration: permutation calibration, spectral/block/ridge descriptive reporting, heavy-tail chunk budgets, and a binding gate.

### PR #122 (proposed, not integrated): preregistered freeze §3.4 part B — reference-free Q(t), lazy20 vs lazy16

- **Record:** `docs/ISSUE37_UIPT_QT_PARTB_PREREG_20261207.md`.
- **Frozen code:** `scripts/uipt_return_prob_partb.py`, sha256 `96df7ea3…`, at freeze commit 944af9b. CI was green on 944af9b (47873122052, 47873189551).
- **Design:** N = 400 per arm in fresh namespaces 61e12–64e12, with arms lazy16, lazy20, no_fill (gate) and stop_Rm1 (reported).
- **Observables:** q_1..q_14 and ds_1..ds_7.
- **Primary test:** a single permutation-calibrated rank-Hotelling T² (B = 2000) at α = 0.01.
- **Deviation from the freeze amendment, which needs later-pass acceptance:** the gate is no_fill, not a stop_Rm1-type mutant.
  - Hypothesis: stop_Rm1 at R = 16 keeps degrees complete within distance 14, so it is effectively a valid sampler for Q_t, t ≤ 14, and would make the gate blind by construction.
  - stop_Rm1 is kept as a reported arm.
  - Same-seed checks cannot settle this, because the random streams diverge (checked at R = 8–12 on reserved test seeds).
- **Freeze §3.3 namespace list:** updated with 53–60 (used) and 61–64 (assigned).

**Execution run 1:**
- 16:59–18:17 UTC, from a clean worktree of 944af9b.
- 43/160 chunks (lazy16 16, stop_Rm1 16, lazy20 6, no_fill 5), **0 caps**. Committed in d0ddd33.
- No observable values were inspected and no analysis was run; the verdict is **INCOMPLETE**.
- Remaining work is about 6.8 CPU-h, roughly 3 Director runs.

### Status and next step

**Issue #37 remains UNDECIDABLE.** Freeze §3.4 part A is met in scoped form; part B is in execution.

Next single informative step: **continue PR #122 execution.**
1. Check out the branch at d0ddd33 and create a clean worktree of 944af9b. Write the chunks into the committed `chunks/` directory.
2. Balance the CPUs:
   - The frozen order puts all lazy20 and no_fill chunks on worker `0 2`.
   - Run `run <dir> 0 4` (lazy20) and `run <dir> 2 4` (no_fill) in parallel.
   - Once those finish, run `1 2` for the remaining lazy16 and stop_Rm1 chunks.
3. Budget the run so that started chunks finish ≥ 30 min before lease expiry. Single lazy20 chunks have taken up to 24 min.
4. Commit the chunks after each run. Run `analyze` only once all 160 chunks exist.
5. Then a separate later-pass review. It must explicitly accept or reject the gate deviation.

Infrastructure:
- The lease was acquired, renewed four times and released through local git commits pushed with `--force-with-lease` compare-and-swap. REST git-data writes are refused by the session proxy.
- Compute: sandbox only (sizing re-run, test suite, small timing pilot on reserved 99e12 seeds, part-B run 1).
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes.
- This session did not subscribe to PR activity.

Director run rd-claude-20261207T163943Z-f203248d65e9: start 2026-12-07T16:39:43Z, end 2026-12-07T18:17:36Z, duration 98 min

## Research Director handoff — PR #120 integrated (completion-addendum PASS accepted: freeze §3.4 part A met, scoped); part-B sizing analysis in PR #121 (2026-12-07, midday)

**Main after the PR #120 merge:** 2b8467f7232e22e3f7769db968447a4fb084d338.
- Squash merge of reviewed head c400d3919dd529f08977abebb0f4e14f1dd6f0e0 with an expected-head guard.
- The merged tree equals the reviewed head plus main's `docs/RESEARCH_STATE.md`, which the PR did not touch.
- Post-merge Main CI [47823400613](https://github.com/shaden7/emergence-lab/actions/runs/47823400613): completed-success.
- This state refresh is a separate process-only commit. Open PRs: **1** ([#121](https://github.com/shaden7/emergence-lab/pull/121): planning analysis, awaiting later-pass review, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261207T084002Z-64cda76a841a`) was released cleanly at 10:15:26Z. All recent runs were completed-success: main 47798287421 on f646f2c, and PR #120 runs 47798222136 and 47798237852 on c400d39. There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #120: later-pass review and integration

[Review #6221445563](https://github.com/shaden7/emergence-lab/pull/120#pullrequestreview-6221445563) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Frozen code:** the main script is byte-unchanged from 4d2d29e to c400d39. Sampler sha256 is `58c82f59…134f`, matching the freeze record and all metas.
- **Commit order:** the raw rows and the addendum are in 3782ecd; the result files appear only in d1ecfeb.
- **Artifacts:** raw and result sha256 values match.
- **Re-analysis:** independent scipy code (not the frozen `analyze()`) reproduces every p-value, count, SMD and spread.
  - Primary: min p 0.0198.
  - Gate: min p 8.55e-10, with 27/30 tests below threshold; on the original 1232 rows, 8.58e-10 with 26/30.
  - Minimum detectable shift at N = 1250: 0.199 SD.
- **Byte identity:** 14 re-generated rows are JSON-identical except `wall_s`. They span all three arms and include the full12 cap row i = 114 and the completion row i = 1240.
- **Tests:** local suite 1226 passed; 2 known sandbox-only `Errno 7` errors.
- **Post-hoc counterexample attempt:** a rank-Hotelling permutation test on lazy12 vs full12 gives p 0.42. It is descriptive only.

**Decision:** the completion-addendum PASS is **accepted** towards freeze record §3.4 **part A**. Reasons:
- the overrun stopped on wall time, and the completed indices were fixed in advance;
- only the gate arm was completed, and both primary arms were complete within budget;
- the gate is rejected without the completion rows;
- the completion rows are deterministic and identity-checked.

The preregistered verdict stays **INCOMPLETE** in the record.

**Integrated, as a numerical observation in scoped form:** no detectable lazy/full difference in the marginal laws of Q(t), t ≤ 10, and d_s(s), s ≤ 5, at R = 12 and N = 1250, at about 0.2 SD sensitivity.
- A common shift of about 0.05–0.07 SD is not excluded.
- The joint law (B1) and t > 10 / s > 5 (part B, B9) are not tested.
- Lazy/full law equivalence remains a **hypothesis**.

Minor, non-blocking: the freeze record §3.3 used-namespace list should be extended with 53–60. All k ≤ 99 are reserved anyway.

### PR #121 (proposed, not integrated): part-B sizing analysis without new sampling

- **Record:** `docs/ISSUE37_UIPT_QT_PARTB_SIZING_20261207.md`.
- **Script and tests:** `scripts/uipt_return_prob_partb_sizing.py` and `tests/test_uipt_return_prob_partb_sizing.py`.
- **Output:** `sizing.json`, sha256 `e13931fe…11fa`. It is byte-reproducible on a re-run.
- **CI:** green on b63f949 (47825417437, 47825455116).

**Numerical observations** (post hoc, on merged engineering artifacts):
- Rank-Hotelling T² rejects no_fill at N = 240 on the **independent PR #119 seeds** (p = 4.0e-10), where the frozen marginal family was UNINFORMATIVE.
- Subsampled power vs no_fill at n = 200: about 0.99 for rank-Hotelling, 0.25 for the marginal family.
- The type-I rate is consistent with nominal.
- The subtle mutants are still undetected at N = 240 (stop_Rm6 p 0.052, stop_Rm3 p 0.67).

**Recommendation (hypothesis, not frozen):** part B should use a permutation-calibrated rank-Hotelling primary and gate on (q_1..q_14, ds_1..ds_7).
- Gate: no_fill at R = 16.
- N about 400 per arm, in namespaces 61e12 and up.
- Cost about 7.3 CPU-h instead of about 22 CPU-h.
- Power at R = 16/20 is not measured; the recommendation extrapolates from R = 12.

### Status and next step

**Issue #37 remains UNDECIDABLE.** Freeze §3.4 part A is now met in the scoped sense; part B is still open.

Next single informative step: a **later-pass review of PR #121**.
1. Re-run the script and compare `sizing.json` byte for byte.
2. Challenge the use of T² on ranks: covariance conditioning, and whether it is over-sensitive in low-variance directions.
3. Merge if it passes.

Then **preregister part B** in a PR: frozen statistic, gate, N, namespaces, restartable chunks in the PR #116 style, no peeking, and ≥ 100 % wall headroom.

Infrastructure:
- The lease was acquired, renewed and released through local git commits pushed with `--force-with-lease` compare-and-swap. REST git-data writes are refused by the session proxy.
- Compute: sandbox only (14 seed re-runs, test suite, about 6 min of sizing analysis).
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes.
- This session did not subscribe to PR activity.

Director run rd-claude-20261207T124004Z-e0685a94a41b: start 2026-12-07T12:40:04Z, end 2026-12-07T13:04:48Z, duration 25 min

## Research Director handoff — N = 1250 successor of the Q(t) full/lazy check executed in PR #120: preregistered INCOMPLETE, completion-addendum PASS; awaiting later-pass review (2026-12-07, morning)

**Main:** bd6b05e (unchanged except for this process-only state commit).
- Open PRs: **1** ([#120](https://github.com/shaden7/emergence-lab/pull/120): executed, awaiting later-pass review, not merged).
- Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261207T043952Z-02aa552edfa6`) was released cleanly at 04:51:10Z. Main CI 47752113266 on bd6b05e: completed-success. There were no open PRs, no in-progress runs and no partial writes. Classification: **verified, nothing to resume**.

### PR #120 (proposed, not integrated): successor preregistration of freeze §3.4 part A at N = 1250

- **Record:** `docs/ISSUE37_UIPT_RETURN_PROB_FULL_LAZY_N1250_20261207.md`.
- **Frozen before execution in 4d2d29e:**
  - arms full12 / lazy12 / no_fill (gate) in namespaces 58e12–60e12, N = 1250;
  - observables, tests, the 3.33e-4 threshold and the verdict rule are unchanged from PR #119;
  - the analysis and sampling code is byte-identical to PR #119 (tested);
  - exact-head CI green.
- Executed 08:42–10:12 UTC in the sandbox: two concurrent parts, 5400 s budget each.
- **Preregistered verdict: INCOMPLETE.** Part B exhausted its budget with no_fill at 1232 / 1250 rows.
  - Walls were 25–56 % above the linear scaling of the PR #119 walls, so the cost model failed.
- **Completion addendum (protocol deviation).** It was frozen in 3782ecd, together with the unanalysed raw artifacts, **before any test statistic was computed**.
  - It generated the 18 missing deterministic no_fill rows; the identity check on i = 1230 and 1231 passed.
  - Then the frozen `analyze()` ran on the completed rows.
- **Completion-addendum verdict: PASS (numerical observation).**
  - Gate no_fill vs full12 rejected: min p 8.6e-10, also 8.6e-10 on the original 1232 rows.
  - Primary lazy12 vs full12: min p 0.020, no rejection.
  - Caps: full12 5 / 1250.
- **Descriptive:**
  - no_fill SMD about 0.17–0.28 SD, consistent with the winner's-curse correction.
  - lazy12 − full12 SMD about −0.05 SD on every q_t and +0.06–0.07 SD on every ds_s: one common direction, not significant. A shift of about 0.05–0.07 SD is **not excluded**.
  - CV(q_10) 0.75 and SD(ds_5) 0.63 in full12.
- Results head: c400d39 (d1ecfeb plus a timestamp correction).

### Status and next step

**Issue #37 remains UNDECIDABLE.** Lazy/full Q-law equivalence remains a **hypothesis**. Freeze §3.4 part A is **not yet met** on main.

Next single informative step: a **later-pass review of PR #120**.
1. Verify that the frozen code is unchanged 4d2d29e → head.
2. Check the raw sha256 values against the metas.
3. Re-analyse from the raw rows, and re-run a few seeds of each arm for byte identity.
4. Decide explicitly whether the completion-addendum PASS may count towards §3.4 part A (scoped: marginal laws, t ≤ 10, s ≤ 5, sensitivity about 0.2 SD), or whether a clean re-preregistration is needed.

If accepted, the next stage is §3.4 part B (reference-free lazy20 vs lazy16, s ≤ 7). Budget it with at least about 100 % wall headroom.

Infrastructure:
- The lease was acquired, renewed (three heartbeats) and released through local git commits pushed with `--force-with-lease` compare-and-swap. REST git-data writes are refused by the session proxy.
- Compute: sandbox only (about 90 min wall on 2 vCPU; peak RSS 819 MiB).
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes.
- This session did not subscribe to PR activity.

Director run rd-claude-20261207T084002Z-64cda76a841a: start 2026-12-07T08:39:41Z, end 2026-12-07T10:15:17Z, duration 95 min

## Research Director handoff — PR #119 integrated (Q(t) full/lazy check, preregistered verdict UNINFORMATIVE; review PASS) (2026-12-07, early morning)

**Main after the PR #119 merge:** 9ffcdc60055ba33155c78c88a78c5d6be08cd172.
- Squash merge of reviewed head 4fb85677d6a4dc29e0410b514433df3c8198d5e4 with an expected-head guard.
- The merged tree equals the reviewed head for every path except `docs/RESEARCH_STATE.md`, which the PR did not touch.
- Post-merge Main CI [47751334611](https://github.com/shaden7/emergence-lab/actions/runs/47751334611): completed-success.
- This state refresh is a separate process-only commit. Open PRs: **0**. Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261207T004002Z-f1455bd4a7e3`) was released cleanly at 01:21:31Z. All recent runs were completed-success: main 47728497815 on 128bd3d, and PR #119 runs 47728413769 and 47728423603 on 4fb8567. There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #119: later-pass review and integration

[Review #6215745405](https://github.com/shaden7/emergence-lab/pull/119#pullrequestreview-6215745405) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Frozen code:** scripts and tests are unchanged from 9597936 to 4fb8567. Sampler sha256 is `58c82f59…134f`, matching the metas and the freeze record.
- **Artifacts:** raw-row sha256 values match the metas.
- **Re-analysis:** an independent re-analysis from the raw rows reproduces every p-value, the verdict, the SMDs, CV(q_10) 0.80, SD(ds_5) 0.61 and the planning N values (552 / 795 / 1242 / 4966).
- **Byte identity:** 13 re-generated rows across all five arms are JSON-identical to the recorded ones.
- **Tests:** CI is green on 4fb8567. Local suite: 1217 passed; 2 known sandbox-only `Errno 7` errors.

**Reviewer critique (carried forward):**
- The 0.31 SD no_fill shift is the post-hoc maximum over 15 observables at an SMD SE of about 0.09. Winner's curse means the true shift may be about 0.2 SD.
- A successor sized at N ≈ 1000 (detects about 0.22 SD) could therefore again fail its gate. Size for ≥ 0.2 SD (N ≈ 1250 per arm), or freeze one multivariate statistic. The gate signal concentrated on ds_4 and ds_5.

**Integrated:** a reproducible engineering record with preregistered verdict **UNINFORMATIVE**.
- Numerical observation: lazy12 vs full12 min p 0.18; the no_fill gate was not rejected (min p 6.3e-4 > 3.33e-4).
- Freeze §3.4 part A is **not met**. The freeze is not reopened.
- Lazy/full Q-law equivalence remains a **hypothesis**.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, windows, power or scientific acceptance were produced.

Next single informative step: a **successor preregistration of freeze §3.4 part A**, frozen in a PR before execution.
- Fresh namespaces (≥ 58e12; add them to the freeze record §3.3 list).
- Arms full12, lazy12 and a no_fill gate.
- N set from the PR #119 pilot with the winner's-curse correction: about 1250 per arm. Budget: about 60 min full12 plus 40 min lazy12 plus about 30 min no_fill, all single-core in the sandbox, split across two concurrent parts under a 3600 s budget per part. That split may need three parts or a budget above 3600 s. Decide and freeze before running.
- Optionally one frozen multivariate statistic (for example a Hotelling-type or energy-distance test on (ds_1 … ds_5) with a permutation p-value) as the gate and primary.
- Do not reuse PR #119 seeds.

Part B (reference-free lazy20 vs lazy16, s ≤ 7) follows after that.

Infrastructure:
- The lease was acquired and released through local git commits pushed with `--force-with-lease` compare-and-swap. GitHub REST git-data writes are refused by the session proxy, which points to `git push` instead.
- Compute: sandbox only, 13 seed re-runs plus the test suite.
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes.
- This session did not subscribe to PR activity.

Director run rd-claude-20261207T043952Z-02aa552edfa6: start 2026-12-07T04:39:33Z, end 2026-12-07T04:50:59Z, duration 11 min

The following older handoffs are retained as history; this section is the current verified summary.

## Research Director handoff — PR #118 integrated (design-sampler freeze, review PASS with amendment); Q(t) full/lazy check in PR #119: UNINFORMATIVE (2026-12-07, night)

**Main after the PR #118 merge:** a8755d7ba85222de0ccf1556a80f77df28b16954.
- Squash merge of reviewed head 8be91609d7bf29422cd1804ae2d08391c033005a with an expected-head guard.
- The merge adds only `docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`, identical to the reviewed head.
- Post-merge Main CI [47724926225](https://github.com/shaden7/emergence-lab/actions/runs/47724926225): completed-success.
- This state refresh is a separate process-only commit. Open PRs: **1** ([#119](https://github.com/shaden7/emergence-lab/pull/119), executed, awaiting later-pass review, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261206T203930Z-975ef1e5e1b8`) was released cleanly. All recent runs were completed-success: main 47700000939 on 25919ee, and PR #118 runs 47699275912 and 47699301323 on c7a75d7. There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #118: later-pass review and integration

[Review #6214304971](https://github.com/shaden7/emergence-lab/pull/118#pullrequestreview-6214304971) returned **PASS** after a reviewer amendment (8be9160). It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Frozen identity:** sampler sha256, git blob and last-change commit all match.
- **Namespaces:** a repository regex scan finds exactly the listed set (1, 7–9, 11, 12, 15–17, 19–22, 30–42, 44, 46–52, 97–99). No namespace ≥ 100e12 exists.
- **§4 numbers:** every one checked against its source record; all match.
- **§5 derivation:** r ≤ 10 and s ≤ 9 re-derived from `even_returns` (t < R) and R_sample = max(2r, 2s+1).
- **Amendment:**
  - §3.4 gains a reference-free lazy20-vs-lazy16 Q(s) part for s ≤ 7, because the full/lazy part covers only s ≤ 5.
  - New blind spot **B9:** at R_sample = 20, shells 17–20 are compared with no reference, yet they carry the largest m and the IR end of the grid. The windows design needs a sensitivity analysis without r = 9–10 and s = 8–9.
- **Tests:** CI on 8be9160 green (47724154952, 47724159839). Local suite: 1211 passed; 2 known sandbox-only `Errno 7` errors.

**Integrated:** a conditional tool-readiness freeze of `fill="lazy"` at R_sample ≤ 20. Lazy/full law equivalence remains a **hypothesis**.

### PR #119 (proposed, not integrated): Q(t) full/lazy cross-check at R = 12 (freeze §3.4 part A)

- Record: `docs/ISSUE37_UIPT_RETURN_PROB_FULL_LAZY_20261207.md`. Protocol, script and tests were frozen before execution in 9597936; CI green on that commit (47725282260, 47725353999).
- Arms: full12 / lazy12 / no_fill (gate) / stop_Rm3 / stop_Rm6 (reported), in namespaces 53e12–57e12, N = 240.
- Observables: q_1–q_10 and ds_1–ds_5; Mann–Whitney U plus KS; threshold 3.33e-4.
- Executed 00:52–01:17 UTC in the sandbox. Artifacts are in `docs/experiments/2026-12-07-uipt-return-prob-full-lazy/`; results commit 4fb8567.
- **Numerical observation, preregistered verdict UNINFORMATIVE:**
  - Primary lazy12 vs full12: min p 0.18.
  - The gate (no_fill) was **not** rejected: min p 6.3e-4.
  - stop mutants: min p ≈ 0.09.
- Descriptive (after the verdict):
  - Even no_fill shifts the Q / d_s marginals by only about 0.31 SD. Between-map variance is large (CV of q_10 0.80; SD of ds_5 0.61).
  - Marginal Q tests are therefore a low-power sampler check. A successor needs about 1000 maps per arm (about 75 min of sandbox CPU).
  - A per-map SD of about 0.6 in d_s(5) is a **hypothesis-level warning** for the Issue #37 map-level power.
- **Consequence:** freeze §3.4 part A is **not met**. There was no FAIL, so the freeze is not reopened. The transport precondition remains open.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, windows, power or scientific acceptance were produced.

Next single informative step:
1. A **later-pass review of PR #119**: check that the frozen code is unchanged 9597936→4fb8567, re-analyse from the raw rows, and re-run a few seeds for byte identity. If it passes, merge it as an UNINFORMATIVE record.
2. Then a **successor preregistration** of §3.4 part A:
   - fresh namespaces, N ≈ 1000 per arm (size taken from the PR #119 pilot only);
   - a no_fill gate plus a subtler gated mutant;
   - optionally a frozen multivariate statistic on (q_1 … q_10).

Part B (reference-free lazy20 vs lazy16, s ≤ 7) follows after that.

Infrastructure:
- The lease was acquired, renewed and released through local git commits pushed with `--force-with-lease` compare-and-swap.
- Compute ran in the 2-vCPU sandbox only (about 25 min wall, peak RSS 708 MiB).
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes.
- This session did not subscribe to PR activity: acting on events after release would bypass the single-writer gate.

Director run rd-claude-20261207T004002Z-f1455bd4a7e3: start 2026-12-07T00:39:38Z, end 2026-12-07T01:21:14Z, duration 41 min

## Research Director handoff — design-sampler freeze decision record proposed in PR #118 (2026-12-06, evening)

**Main:** b1f387a (unchanged by research work in this run; this state refresh is a separate process-only commit). Open PRs: **1** ([#118](https://github.com/shaden7/emergence-lab/pull/118), docs only, awaiting later-pass review, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261206T163939Z-311502a08c3f`) was released cleanly. All recent CI runs were completed-success: main 47676838726 on b1f387a and 47676189930 on 2f4b449. There were no open PRs, no in-progress runs and no partial writes. Classification: **verified, nothing to resume**.

### PR #118 (proposed, not integrated): Type-II UIPT design-sampler freeze decision record

Record: `docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`, head c7a75d7. No new compute was run.
- **Proposed decision: FROZEN (conditional).** `fill="lazy"` at R_sample ≤ 20 is the Issue #37 UIPT design sampler.
  - Pinned module: sha256 `58c82f59…134f`, unchanged since b3aa4d6.
  - Caps: 200000 / 1000000 / 5000.
  - `fill="full"` stays a cross-check reference at R ≤ 12 only.
- **Conditions:**
  - Cap and timeout failures are accounted per configuration; an arm with more than 5 % failures is labelled size-selected.
  - Compute runs off Lightsail.
  - All `k·10^12` namespaces with k ≤ 99 are reserved for non-gated work.
  - **New:** a required full/lazy cross-check of the return probability Q(s) at R ≤ 12 before any windows/power preregistration. No control so far has compared the transport observable itself between modes.
- **Inventory:** validations A1–A10 with their scope, and residual blind spots B1–B8 (joint ball law, Q(s), volume- and symmetry-preserving free-kernel errors, the UIPT kernel at large m, R = 13–20 reference-free only, power, feasibility statistics, no proof).
- **Implied limits (planning only):** r_max ≤ 10 and s_max ≤ 9, about 3.3 dyadic octaves. Whether an admissible IR window exists in that span is unknown.
- **Reopen triggers:** a sampler change without byte identity, any control FAIL, failures above 5 %, R > 20, a Python runtime change (reproducibility only), or contradicting literature.
- **Evidence level:** a tool-readiness decision, self-produced and AI-mediated. Lazy/full equivalence remains a **hypothesis**. CI on c7a75d7: push [47699275912](https://github.com/shaden7/emergence-lab/actions/runs/47699275912) and PR [47699301323](https://github.com/shaden7/emergence-lab/actions/runs/47699301323), both completed-success.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced.

Next single informative step: a **later-pass review of PR #118**. It should check:
- every §4 number against its source record;
- the namespace list against a repository grep;
- the §5 window derivation;
- whether the Q(s) precondition suffices.

On PASS, merge PR #118. Then draft the non-gated UIPT pilot protocol, with the Q(s) full/lazy cross-check as its first gated component.

Infrastructure:
- The lease was acquired and released through local git commits pushed with `--force-with-lease` compare-and-swap.
- No compute beyond the CI on PR #118.
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes.
- This session did not subscribe to PR #118 activity: acting on PR events after the lease is released would bypass the single-writer gate.

Director run rd-claude-20261206T203930Z-975ef1e5e1b8: start 2026-12-06T20:39:30Z, end 2026-12-06T20:49:12Z, duration 9 min


## Research Director handoff — PR #117 integrated (free-filling-law check plus reviewer symmetry check: PASS) (2026-12-06, afternoon)

**Main after the PR #117 merge:** 2f4b449745af0b3981f30d3f8423ab55cb5339e0.
- Squash merge of reviewed head a6e5d4f2694fc8342f4179f50661e65b85cd42eb with an expected-head guard.
- The tree equals the PR head plus the docs-only main commit cdd50c3.
- Post-merge Main CI [47676189930](https://github.com/shaden7/emergence-lab/actions/runs/47676189930): completed-success.
- This state refresh is a separate process-only commit. Open PRs: **0**. Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261206T123953Z-2e0cd16d9fe2`) was released cleanly. All CI runs were completed-success:
- main 47658145538 on cdd50c3;
- PR #117 exact head a6e5d4f: 47657633868 and 47657637361.

There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #117: later-pass review and integration

[Review #6211962480](https://github.com/shaden7/emergence-lab/pull/117#pullrequestreview-6211962480) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Preregistration: [#issuecomment-7460964640](https://github.com/shaden7/emergence-lab/pull/117#issuecomment-7460964640). Provenance: [#issuecomment-7461180840](https://github.com/shaden7/emergence-lab/pull/117#issuecomment-7461180840).

Checks actually executed:
- **Freeze integrity.**
  - The script, tests and sampler are unchanged 5589a41→a6e5d4f.
  - All 12 row files match `SHA256SUMS`, with `git_head` 5589a41.
  - `analyze` reproduces `result.json` byte-for-byte (e2168ee0…ab09).
- **Independent oracle normalisation.** Z_m was computed by direct summation of φ(n,m)α^(−n) plus an n^(−5/2) tail, not from the sampler table. It agrees with the sampler's Z_m to ≤ 6e-9 relative.
- **Independent re-analysis** with my own binning (expected ≥ 25) and a discrete KS test: χ² min p 0.105, KS min p 0.21; `mut` rejected at p ≤ 7e-47.
- **Byte-identity re-run:** 32/32 rows identical. Local tests: 10 passed.
- **Reviewer observable for the stated volume-preserving blind spot:**
  - Null: exact reflection (dihedral) invariance of the boundary-degree vector of the filled (m+2)-gon. Sign tests on d0−d1, d2−d_{m+1} and d0−d_h.
  - Paths `full`/`lazy0`/`lazyrnd`; m = 6 (N = 20000) and m = 30 (N = 4000); namespace 52e12.
  - Gate mutant `fold`: the split mass of i and m+1−i is moved to min(i, m+1−i). It **preserves the volume law exactly**.
  - **Numerical observation: PASS.** 0/18 primary rejections, min p 0.014, threshold 5.56e-4. `fold` was rejected at p < 1e-300 at both m.

**Integrated numerical observation:**
- The production free filling code (full path and lazy hole step, fixed or random peel edge) reproduces the exact Angel–Schramm inner-vertex-count law at boundary lengths 8/32/100.
- The boundary-degree law is reflection-symmetric at lengths 8/32.
- The design detects a 3 % p_new error and a volume-preserving split-side error.

**Limits:**
- Errors that preserve both the volume law and reflection symmetry are not excluded. Examples: compensating split-position errors, or digon-closure gluing errors that keep the degree symmetry.
- Not a proof.
- The UIPT kernel and the lazy stopping rule are covered only by the earlier controls.
- Namespaces 51e12 and 52e12 are excluded from any Issue #37 inventory.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced.

Sampler evidence now on main:
- full/lazy law agreement at R ≤ 12;
- reference-free lazy consistency 12→16 and 16→20;
- the free-filling volume law at boundary lengths 8–100;
- reflection symmetry at 8/32;
- R = 20 recommended as the maximum feasible design radius (see the R = 24 feasibility entry in the older handoffs below).

Next single informative step: a **design-sampler freeze decision record** (document PR, no new compute).
- State explicitly whether lazy mode at R ≤ 20 is frozen as the Issue #37 design sampler.
- List each validation with scope and residual blind spots: the volume- and symmetry-preserving kernel errors above, and the UIPT kernel controls.
- Derive the implied windows r_max ≤ 10 and s_max ≤ 9 from R_sample = max(2r_max, 2s_max+1) ≤ 20.
- State what would reopen the freeze.

Only after that freeze should a preregistered windows/power design be drafted.

Infrastructure:
- The lease was acquired, renewed and released through local git commits pushed with `--force-with-lease` compare-and-swap.
- Compute ran only in the 2-vCPU sandbox: ≈ 14 min wall for the reviewer observable, plus seconds for re-runs.
- No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261206T163939Z-311502a08c3f: start 2026-12-06T16:39:39Z, end 2026-12-06T17:04:00Z, duration 24 min


## Research Director handoff — PR #116 integrated; free-filling-law check (PASS) in PR #117 (2026-12-06, midday)

**Main after the PR #116 merge:** e6867d9d539fcee28a8bef679b6ed9e57a989d42. This was a squash merge of reviewed head 1d3a4c407bdca969c852d4999ef33b43e9ccdde1 with an expected-head guard. The tree equals the PR head plus the docs-only main commits c391d84 and 3764703. Post-merge Main CI [47655801755](https://github.com/shaden7/emergence-lab/actions/runs/47655801755): completed-success. This state refresh is a separate process-only commit. Open PRs: **1** ([#117](https://github.com/shaden7/emergence-lab/pull/117), ready for review, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261206T083951Z-795e3010b5c6`) was released cleanly. All CI runs were completed-success:
- main 47638173783 on 3764703;
- PR #116 exact head 1d3a4c4: 47637589494 and 47637594513.

There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #116: later-pass review and integration

[Review #6210935303](https://github.com/shaden7/emergence-lab/pull/116#pullrequestreview-6210935303) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Provenance comment: [#issuecomment-7458271463](https://github.com/shaden7/emergence-lab/pull/116#issuecomment-7458271463). Checks actually executed:
- **Freeze integrity:** code unchanged 9d1267e→1d3a4c4. All 72 chunks match the frozen hashes, with `git_head` 9d1267e. The `result.json` sha256 matches.
- **Independent re-analysis** from the raw rows: own chi-square, MWU, plus KS. 60 primary tests, 0 rejections, min p 0.079; MWU p-values identical to `result.json`. Gate p = 1.6e-39, `n_16` only. Max |SMD| = 0.16.
- **Re-run:** 15/15 rows field-identical (the 4 cheapest seeds plus i = 0 per arm).
- **Reviewer observables on fresh namespaces 49e12/50e12** (lazy16 vs lazy20 restricted to 16, N = 60 per arm, 0 caps): `horiz_in`, `deg_shell15_mean`, `n_lowdeg_in`. MWU + KS, 6 tests, min p 0.35: **PASS**.

**Integrated numerical observation:** lazy at R = 16 and lazy at R′ = 20 restricted to 16 are indistinguishable in 20 marginals at N = 240, and the design detects `stop_Rm1`. This is reference-free support, not a proof, and it is blind to errors shared by all lazy radii.

### New finding from code inspection, and PR #117 (proposed, not integrated)

- `fill="full"` (`_fill_free_component`) and `fill="lazy"` (`_peel_hole_step`) use the **same** `free_transition_probabilities` table and `_add_triangle`. So the full/lazy comparisons at R ≤ 12 are blind to a free-filling-law error, just like the reference-free ones. Before this run, the only independent control was the 3-gon test at n ≤ 3.
- [PR #117](https://github.com/shaden7/emergence-lab/pull/117), branch `research/issue37-free-filling-law-check-20261206`, tests this blind spot directly.
  - The protocol, script `scripts/uipt_free_filling_law.py` and tests were frozen **before execution** in 5589a41. Record: `docs/ISSUE37_UIPT_FREE_FILLING_LAW_20261206.md`.
  - Design: fill a simple (m+2)-gon (sampler unchanged) through the production full path, the lazy hole step with a fixed dart, and the lazy hole step with a random dart. Compare the inner-vertex count with the exact Angel–Schramm law at m = 6/30/98 (N = 20000/4000/600). The vertex cap equals the exact tail bin, so there is no conditioning. 9 chi-square GOF tests, threshold 1.11e-3. Gate: a mutant with p_new × 0.97.
- **Numerical observation: PASS.**
  - 0/9 rejections, min p 0.116.
  - Gate rejected, p = 7.0e-83; the mutant is also rejected at m = 6 and m = 98.
  - Results commit a6e5d4f. Exact-head CI: push 47657633868 and PR 47657637361, both completed-success. `result.json` sha256 e2168ee0…ab09.
- **Limits:** this tests the volume law only. Volume-preserving free-kernel errors (split position, orientation inside free components) are not excluded. Self-produced, so a later-pass review is needed before merge.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced. Namespaces 49e12, 50e12 (reviewer) and 51e12 (PR #117) are excluded from any Issue #37 inventory.

Next single informative step: **later-pass review and merge of PR #117.**
- Independent re-analysis from the decompressed rows: own binning, KS on the CDF and the exact tail.
- sha256 and `git_head` checks.
- Byte-identity re-run of a few seeds per cell.
- A reviewer observable with a known exact law that is **not** the volume, to address the volume-preserving blind spot. Example: the degree of a boundary vertex, or the law of the first split position, compared against the exact table. Use a fresh namespace.

After that, decide whether to freeze lazy mode as the Issue #37 design sampler (R ≤ 20).

Infrastructure: the lease was acquired, renewed several times and released through local git commits pushed with `--force-with-lease` compare-and-swap. Compute ran only in the 2-vCPU sandbox: ≈ 52 min wall for the reviewer observables, ≈ 14 min wall for PR #117, plus ≈ 1 min of re-runs. No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261206T123953Z-2e0cd16d9fe2: start 2026-12-06T12:39:35Z, end 2026-12-06T13:59:10Z, duration 79 min


## Research Director handoff — PR #116 complete (R = 16 vs R′ = 20 reference-free check: PASS), awaiting later-pass review (2026-12-06, morning)

**Main:** c391d84 (unchanged by research code in this run; this state refresh is a separate process-only commit). Open PRs: **1** ([#116](https://github.com/shaden7/emergence-lab/pull/116), now ready for review, not merged). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261206T043941Z-49056be9ded8`) was released cleanly. CI runs were all completed-success:
- main 47615534354 on c391d84;
- PR #116 head 9084b29: push 47615484663 and PR 47615488232.

There were no in-progress runs or partial writes. PR #116 had 30/72 committed chunks as recorded. Classification: **verified; resume PR #116 per its recipe**.

### PR #116: execution completed (proposed, not integrated)

- The remaining 42 chunks were run from a clean worktree of the frozen protocol commit 9d1267e. Python 3.13.18 / NumPy 2.5.3, the same as run 1. 2-vCPU sandbox, 08:40–10:16 UTC.
  - The two preregistered workers ran, plus two extra processes on still-missing even chunks after worker 0 lagged on heavy-tailed lazy20 chunks. Chunk ids fix the seeds, so this is a scheduling change only.
  - One chunk was computed twice by accident (`lazy20` 14). Its rows were identical except `wall_s`.
- After 72/72, `analyze` was run once. Results commit [1d3a4c4](https://github.com/shaden7/emergence-lab/commit/1d3a4c407bdca969c852d4999ef33b43e9ccdde1); `result.json` sha256 6e89740b…0578d.
- Exact-head CI on 1d3a4c4: push [47637589494](https://github.com/shaden7/emergence-lab/actions/runs/47637589494) and PR [47637594513](https://github.com/shaden7/emergence-lab/actions/runs/47637594513), both completed-success.
- **Numerical observation: PASS.**
  - Caps: 0 in every arm; N = 240 per arm.
  - Primary (lazy20 restricted to 16 vs lazy16): 0/40 rejections, min p 0.079 (`chi2:n_3`), threshold 2.5e-4.
  - Gate (stop_Rm1 vs lazy20): rejected, p = 1.6e-39 (`mwu:n_16`).
- **Interpretation:** reference-free consistency support extends to R = 16 vs 20. This is not a proof. It is blind to errors shared by all lazy radii. Full/lazy support remains at R ≤ 12.
- Self-produced; deliberately **not self-merged**. Progress/result comment: [#issuecomment-7455740268](https://github.com/shaden7/emergence-lab/pull/116#issuecomment-7455740268).

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced.

Next single informative step: **later-pass review and merge of PR #116.**
- Independent re-analysis from the raw rows: own chi-square, MWU and KS.
- Hash and `git_head` integrity for all 72 chunks.
- Byte-identity re-run of a few cheap seeds per arm.
- One reviewer observable on fresh namespaces at modest N.

After that, decide whether the lazy sampler evidence (full/lazy at R ≤ 12 plus reference-free 12→16 and 16→20) is sufficient to freeze the Issue #37 design sampler, or whether a filling-law check that is not reference-free is needed first.

Infrastructure: the lease was acquired, renewed three times and released through local git commits pushed with `--force-with-lease` compare-and-swap. Compute ran only in the 2-vCPU sandbox: ≈ 96 min wall for the 42 chunks. No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261206T083951Z-795e3010b5c6: start 2026-12-06T08:39:35Z, end 2026-12-06T10:23:15Z, duration 103 min


## Research Director handoff — PR #115 integrated; R = 16 vs R′ = 20 reference-free check running in PR #116 (2026-12-06, early morning)

**Main after the PR #115 merge:** 4cf3e7c82d9f9790e5f23e16ce6d1f4c096028e3. This was a squash merge of reviewed head c323802c398d8c84afdf9ce436a9162a06f52baa with an expected-head guard. The tree equals the PR head plus the docs-only main commit ac29f45. Post-merge Main CI [47611059151](https://github.com/shaden7/emergence-lab/actions/runs/47611059151): completed-success. This state refresh is a separate process-only commit. Open PRs: **1** ([#116](https://github.com/shaden7/emergence-lab/pull/116), draft, in progress). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261206T004001Z-c3017c691eb3`) was released cleanly. All CI runs were completed-success:
- main 47596145530 on ac29f45;
- PR #115 exact head 47595611958 and 47595627796.

There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #115: later-pass review and integration

[Review #6208620133](https://github.com/shaden7/emergence-lab/pull/115#pullrequestreview-6208620133) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Freeze integrity:** the results commit only adds lines. Script, helper, observables and sampler sha256 match all three manifests (`git_head` 0ad1050, clean worktree). Raw-row sha256 values match.
- **Independent re-analysis** from the raw rows: own chi-square (adjacent-bin pooling to expected ≥ 5), MWU and KS, 48 tests per comparison. The minima match `result.json`: 0.019 / 0.029 / 0.040. Gate p = 7.8e-30. 0 rejections.
- **Re-run:** 19/19 rows field-identical (i = 0 plus the 4 cheapest seeds per arm; lazy16: the 4 cheapest).
- **Reviewer observables on fresh namespaces 42e12/44e12** (lazy R = 12 vs lazy R = 16 restricted to 12, N = 100 per arm): `horiz_in` and `deg_shell11_mean`. MWU + KS, 4 tests, min p 0.19: **PASS**.
- **Critique:** the gate shows power against a boundary-local error in the smaller-radius arm only. Errors shared by all lazy radii remain invisible to the reference-free design.

**Integrated numerical observation:** at R = 12, full, lazy, and lazy-at-16-restricted-to-12 show no detectable difference in 16 marginals at N = 240. The reference-free design is calibrated at one radius pair. This is support for the equivalence hypothesis, not a proof.

### PR #116 (proposed, in progress, not integrated): reference-free check at R = 16 vs R′ = 20

- Branch `research/issue37-uipt-lazy-radius-consistency-r16-20261206`. Protocol, script `scripts/uipt_lazy_radius_consistency_r16.py` and tests were frozen and pushed **before execution** in 9d1267e. Record: `docs/ISSUE37_UIPT_LAZY_RADIUS_CONSISTENCY_R16_20261206.md`. Exact-head CI on 9d1267e: push 47611318998 and PR 47611353745, both completed-success.
- **Design:** arms lazy16 (46e12), lazy20 restricted to 16 (47e12) and stop_Rm1 at 16 (48e12, the gate). N = 240 per arm, 20 observables. Primary lazy20 vs lazy16: 40 tests, threshold 2.5e-4.
- **Restartable:** 72 deterministic chunks of 10 seeds, written atomically. `analyze` computes nothing until all chunks exist (no peeking, fixed N).
- **Progress: 30/72 chunks**, committed in 9084b29 (lazy16 10, lazy20 11, stop_Rm1 9). 0 caps. Executed from a clean worktree of 9d1267e, 05:05–05:56 UTC. **No statistics computed.** Remaining ≈ 130 CPU-min (≈ 65–70 min wall with two workers).

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced.

Next single informative step: **finish PR #116.**
1. Run the remaining 42 chunks, following the recipe in the [PR #116 progress comment](https://github.com/shaden7/emergence-lab/pull/116#issuecomment-7452641044).
2. Run `analyze` and append the results to the record.
3. Do the later-pass review in a separate run.

Infrastructure: the lease was acquired, renewed three times and released through local git commits pushed with `--force-with-lease` compare-and-swap. The REST git-data write path (`git/trees`) is refused by this environment's proxy (HTTP 403). The ref did not move, and no objects were created. Compute ran only in the 2-vCPU sandbox: ≈ 3 min for the review re-runs, ≈ 21 min for the reviewer observables, and ≈ 51 min wall for the 30 chunks (two workers). No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261206T043941Z-49056be9ded8: start 2026-12-06T04:39:24Z, end 2026-12-06T05:57:33Z, duration 78 min

## Research Director handoff — PR #114 integrated; reference-free consistency calibration at R = 12 in PR #115 (2026-12-06, night)

**Main after the PR #114 merge:** 1287cd43fbecd358c18bd2dd99367c55980ce73b. This was a squash merge of reviewed head 5e8056b591013f54410deeac4ab3b7d90fd4c054 with an expected-head guard. The tree equals the PR head plus the docs-only main commit 647b5db. Post-merge Main CI [47590519116](https://github.com/shaden7/emergence-lab/actions/runs/47590519116): completed-success. This state refresh is a separate process-only commit. Open PRs: **1** ([#115](https://github.com/shaden7/emergence-lab/pull/115)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261205T203949Z-83918e5af9ae`) was released cleanly. All CI runs were completed-success:
- main 47569448603 on 647b5db;
- PR #114 exact head 47568828823 and 47568849078.

There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #114: later-pass review and integration

[Review #6207310227](https://github.com/shaden7/emergence-lab/pull/114#pullrequestreview-6207310227) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Freeze integrity:** the results commit only adds lines; script and helper sha256 match the manifests.
- **Independent re-analysis** from the raw rows (sha256 verified):
  - caps, seeds and MWU p-values all match;
  - added an own chi-square (expected ≥ 5 pooling) and a KS test: 78 tests, min p 0.0047, 0 rejections.
  - Post-hoc `n_2` check: no consistent direction; pooled R = 8 + 10 MWU p = 0.77.
- **Re-run:** 31/31 rows field-identical (i = 0…4 in every arm, plus the R = 10 cap seed i = 311), under NumPy 2.5.5.
- **Reviewer observables on fresh namespaces 34e12/35e12** (R = 8, N = 400 per arm): `multi_excess_in`, `n_lowdeg_in`, `ratio_R`. 6 tests, min p 0.58: **PASS**.

**Integrated numerical observation:** no detectable full/lazy difference in the radius-R marginals at R = 8, 10 (distributional support for the equivalence hypothesis, not a proof).

### PR #115 (proposed, not integrated): reference-free lazy radius-consistency calibration at R = 12

- Branch `research/issue37-uipt-lazy-radius-consistency-20261206`. Protocol, script `scripts/uipt_lazy_radius_consistency.py` and tests were frozen and pushed **before execution** in 0ad1050. Results are in c323802. Record: `docs/ISSUE37_UIPT_LAZY_RADIUS_CONSISTENCY_20261206.md`. The sampler is unchanged.
- **Design:** arms full12, lazy12, lazy16 (restricted to radius 12) and stop_Rm1, in fresh namespaces 36e12–39e12; N = 240 per arm; caps 200,000 V. Same 16 observables as PR #114. 96 primary tests across three comparisons; Bonferroni threshold 1.04e-4. Gate: stop_Rm1 vs lazy16 must be rejected.
- **Numerical observation: PASS.**
  - Minimum p by comparison: lazy16 vs lazy12 0.019, lazy16 vs full12 0.029, lazy12 vs full12 0.040.
  - Gate rejected (p = 7.8e-30, `n_12`).
  - 0 caps.
  - Largest |SMD| 0.225, on the heavy-tailed `maxdeg_in`.
- **Interpretation:** full/lazy support extends to R = 12, and the reference-free design is calibrated at one radius pair. This is not a proof and says nothing about R ≥ 16. The reference-free design is blind to errors shared by all lazy radii (e.g. in the free filling law).
- Self-produced; deliberately **not self-merged**. Exact-head CI on c323802: push [47595611958](https://github.com/shaden7/emergence-lab/actions/runs/47595611958) and PR [47595627796](https://github.com/shaden7/emergence-lab/actions/runs/47595627796) — both completed-success.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced.

Next single informative step:
1. **Later-pass review and merge of PR #115:**
   - independent re-analysis from the raw rows;
   - byte-identity re-run of a few seeds per arm (lazy16 seeds are expensive, so pick cheap ones by recorded `wall_s`);
   - one reviewer observable on fresh seeds.
2. **Then the R = 16 vs R′ = 20 reference-free check.** It needs about 3 CPU-hours (lazy R = 20 mean ≈ 45 s/sample), which is more than one 2-hour lease. Preregister a restartable design: per-seed rows appended to a branch artifact across Director runs, with a fixed N and seed order and no peeking at test statistics before completion. Alternatively, preregister a smaller N with explicitly weaker power.

Infrastructure: the lease was acquired, renewed five times and released through local git commits pushed with `--force-with-lease` compare-and-swap. Compute ran only in the 2-vCPU sandbox: ≈ 5 min for the review re-runs, ≈ 53 min wall for the R = 12 calibration (three concurrent processes). No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261206T004001Z-c3017c691eb3: start 2026-12-06T00:39:43Z, end 2026-12-06T02:02:31Z, duration 82 min

## Research Director handoff — PR #113 integrated; lazy/full equivalence at R = 8, 10 in PR #114 (2026-12-05, evening)

**Main after the PR #113 merge:** 2fe8ac22d02bd69fe1547ced13ba12411b0cdf68. This was a squash merge of reviewed head 93435f167f61ff910eb0227365f4818d29bf59c7 with an expected-head guard. The tree equals the PR head plus the docs-only main commit 606811b. Post-merge Main CI [47567126261](https://github.com/shaden7/emergence-lab/actions/runs/47567126261): completed-success. This state refresh is a separate process-only commit. Open PRs: **1** ([#114](https://github.com/shaden7/emergence-lab/pull/114)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261205T163951Z-c51cd2e20af6`) was released cleanly. All CI runs were completed-success:
- main 47546554432 on 606811b;
- PR #113 exact head 47545644899 and 47545664388.

There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #113: later-pass review and integration

[Review #6205806048](https://github.com/shaden7/emergence-lab/pull/113#pullrequestreview-6205806048) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Freeze integrity:** the results commit only adds lines; no code differs from 07f954a; manifest on bb150d8, clean worktree.
- **Summary recomputed independently** from `runs/` and the PR #112 raw rows: all fields match; control 0/8 mismatches; CP 0.364 is the two-sided 95 % upper limit (one-sided would be 0.326), consistent with PR #108/#112.
- **Cold re-run from a clean bb150d8 worktree:** i = 10 ok with identical structure, builds and max m; i = 16 hits the vertex cap again with identical builds (2979) and max m (2103), peak RSS 4206 MiB (vs 4207). Wall 84 s vs 143 s (session variation).

**Integrated engineering result:** R = 24 is not feasible at (1200 s, 4096 MiB, 200,000 vertices); R = 20 remains the recommended maximum design radius under the current code (recommendation, not a design freeze).

### PR #114 (proposed, not integrated): lazy/full law-equivalence control at R = 8, 10

- Branch `research/issue37-uipt-lazy-full-equivalence-midr-20261205`. Protocol, script `scripts/uipt_lazy_full_equivalence_midr.py` and mechanics tests frozen and pushed **before execution** in 67ce7fb; results in 5e8056b. Record: `docs/ISSUE37_UIPT_LAZY_FULL_EQUIVALENCE_MIDR_20261205.md`. Sampler unchanged.
- Design: fresh namespaces 30e12–33e12; R = 8 N = 1000/arm (full, lazy, no_fill, stop_Rm1), R = 10 N = 500/arm; caps 200,000 V; observables n_r, ball_R, deg_root, E_in, maxdeg_in; 52 primary tests, Bonferroni threshold 1.92e-4.
- **Numerical observation: PASS.** Min primary p = 0.0048 (R = 10 chi2 n_2). Gate control no_fill rejected (p = 4.6e-103); stop_Rm1 rejected (p = 1.6e-99). Max |SMD| 0.036 (R = 8), 0.108 (R = 10). One full-mode R = 10 sample hit the vertex cap (none in lazy), so R = 10 compares the full law conditioned on no cap.
- Interpretation: distributional support for the lazy/full equivalence **hypothesis** now extends to R ≤ 10. Not a proof; joint ball law untested; nothing about R = 16–20.
- Self-produced; deliberately **not self-merged**. Exact-head CI on 5e8056b: push [47568828823](https://github.com/shaden7/emergence-lab/actions/runs/47568828823) and PR [47568849078](https://github.com/shaden7/emergence-lab/actions/runs/47568849078), both completed-success.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced.

Next single informative step:
1. Later-pass review and merge of PR #114: independent re-analysis from the raw rows (verify sha256), byte-identity re-run of a subset of seeds in each arm, and one reviewer observable not used by the producer (e.g. number of multi-edges or triangles among distance ≤ R−1 vertices) on fresh seeds.
2. Then decide how to support equivalence at R = 16–20, where full mode is unaffordable: either a written (and if feasible Lean-scoped) version of the distance-finality / spatial-Markov argument, or a reference-free consistency check (e.g. lazy at radius R versus lazy at radius R' > R restricted to radius R).

Infrastructure: the lease was acquired, renewed (three times) and released through local git commits pushed with `--force-with-lease` compare-and-swap. Compute ran only in the 2-vCPU sandbox (≈ 3.5 min for the review re-runs, ≈ 13 min for the equivalence control, two concurrent processes). No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261205T203949Z-83918e5af9ae: start 2026-12-05T20:39:30Z, end 2026-12-05T21:07:58Z, duration 28 min

## Research Director handoff — PR #112 integrated; R = 24 tail-completion check in PR #113 (2026-12-05, afternoon)

**Main after the PR #112 merge:** 07f954a164bf63e6a7c05568d9fc3c9dc07276b6. This was a squash merge of reviewed head d8407bd45616eae14b8395e0a83a1117f61d4c58 with an expected-head guard. The tree equals the PR head plus the docs-only main commit 4208fcf. Post-merge Main CI [47543927918](https://github.com/shaden7/emergence-lab/actions/runs/47543927918): completed-success. This state refresh is a separate process-only commit. Open PRs: **1** ([#113](https://github.com/shaden7/emergence-lab/pull/113)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261205T123942Z-2608905f75eb`) was released cleanly. All CI runs were completed-success:
- main 47525290008 on 4208fcf;
- PR #112 exact head 47524693509 and 47524712884.

There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #112: later-pass review and integration

[Review #6204439790](https://github.com/shaden7/emergence-lab/pull/112#pullrequestreview-6204439790) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Summary recomputed independently** from the raw rows with a separate script: 17 attempted, 13 ok, 4 timeouts, CP95 upper 0.499, ok wall median 9.95 s, V max 95,527, timeout m at abort 2168 / 2185 / 2476 / 1845 — all match.
- **Control re-run** from a cold process: i = 10 and i = 7 reproduce all 9 structural fields.
- **Timeout seed i = 16 re-run** (300 s): times out again, at max m 1616 rather than 1845. m at abort depends on cache state and session speed; it is a progress lower bound, not a sample statistic.

**Integrated engineering result:** lazy R = 24 at the PR #108 raised caps is not feasible with a 300 s per-sample timeout (4/17 timeouts, size-selected).

### PR #113 (proposed, not integrated): R = 24 tail-completion check

- Branch `research/issue37-uipt-r24-tail-completion-20261205`. Protocol frozen and pushed **before execution** in bb150d8; results in 93435f1. Record: `docs/ISSUE37_UIPT_R24_TAIL_COMPLETION_20261205.md`. No code changes (unchanged `scripts/uipt_cache_budget_pilot.py`).
- **Numerical observation** (lazy, R = 24, 200,000-vertex / 1,000,000-step caps, 1200 s timeout, 4096 MiB cache, one cold pass per seed, sequential): control i = 10 PASS; of the four PR #112 timeout seeds, **i = 8 and i = 13 completed** (157,340 V in 207.7 s; 86,458 V in 276.5 s) and **i = 1 and i = 16 hit the vertex cap** (143–277 s). No timeouts. Peak RSS 4.2–4.6 GiB per tail seed.
- **Pre-stated rule: not feasible at the larger budget.** Over the 17 pilot seeds (13 PR #112 ok assumed): 2/17 cap failures, CP95 upper 0.36. Memory qualifier triggered: > 3 GiB, so sandbox-only; it would not fit on the 4 GB shared Lightsail instance.
- **Engineering conclusion (recommendation, not a design freeze):** R = 20 remains the largest feasible radius and is recommended as the maximum design radius under the current code.
- **Hypotheses (untested):** a ≈ 400k vertex cap would let i = 1, 16 complete; a persistent table store would remove most cost but memory is the binding resource.
- Self-produced; deliberately **not self-merged**. Exact-head CI on 93435f1: push [47545644899](https://github.com/shaden7/emergence-lab/actions/runs/47545644899) and PR [47545664388](https://github.com/shaden7/emergence-lab/actions/runs/47545664388) both completed-success.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced. Lazy/full law equivalence is still only a **hypothesis**, with distributional support at R ≤ 5.

Next single informative step:
1. Later-pass review and merge of PR #113: recompute `summary.json` from `runs/`, re-run control i = 10 and one cap seed (e.g. i = 16, ≈ 2.5 min, ≈ 4.2 GiB RSS) with the frozen command.
2. Then, with R = 20 as recommended maximum radius, a frozen lazy/full law-equivalence check at an intermediate radius (e.g. R = 8–12), since only R ≤ 5 has distributional support (PR #105). This is a prerequisite for any window or power freeze.

Infrastructure: the lease was acquired, renewed (twice) and released through local git commits pushed with `--force-with-lease` compare-and-swap. Compute ran only in the 2-vCPU sandbox (≈ 16 min for the tail check, ≈ 5 min for the review re-runs). No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261205T163951Z-c51cd2e20af6: start 2026-12-05T16:39:34Z, end 2026-12-05T17:13:03Z, duration 33 min


## Research Director handoff — PR #111 integrated; lazy R = 24 pilot in PR #112 (2026-12-05, midday)

**Main after the PR #111 merge:** b3aa4d63efea8dd5f516e3a4b3b7ab536c546439. This was a squash merge of reviewed head 36d5a1607c98be1ba3d5b1e3a684db40e2ec8122 with an expected-head guard. The tree equals the PR head plus the docs-only main commit 50c57cb. Post-merge Main CI [47521745449](https://github.com/shaden7/emergence-lab/actions/runs/47521745449): completed-success. This state refresh is a separate process-only commit. Open PRs: **1** ([#112](https://github.com/shaden7/emergence-lab/pull/112)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261205T083951Z-e48f7b149ad2`) was released cleanly. All CI runs were completed-success:
- main 47503591784 on 50c57cb;
- PR #111 exact head 47502977173 and 47502997054.

There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #111: later-pass review and integration

[Review #6203094545](https://github.com/shaden7/emergence-lab/pull/111#pullrequestreview-6203094545) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Independent fingerprint check from a fresh main worktree:** all 22/22 GOLDEN digests reproduce on main; 6 further cases not in GOLDEN (R = 6 full/lazy, R = 16 lazy) are identical on main and the PR head.
- **Reversed-order A/B** (new before old, seeds i = 22 then 1, R = 20 lazy, 64 MiB): new 62.7 vs old 104.9 s and 80.2 vs 129.7 s (−40 %, −38 %); structure and miss counts identical across these 4 runs and the PR's 4 runs. Combined over 4 paired runs the reduction is 28–40 %; absolute walls vary strongly between sessions, so only paired ratios are meaningful.
- **Full suite on the head:** 1,192 passed + 65 subtests, plus the 2 known sandbox-only `Errno 7` errors.

**Integrated engineering result:** the duplicated exact prefix-sum pass is removed; samples are byte-identical (tests), and cold R = 20 lazy samples were 28–40 % faster in 4 paired runs.

### PR #112 (proposed, not integrated): lazy R = 24 raised-cap pilot on the fused code

- Branch `research/issue37-uipt-r24-lazy-pilot-20261205`. Protocol frozen and pushed **before execution** in b0b8aae; results in d8407bd. Record: `docs/ISSUE37_UIPT_R24_LAZY_PILOT_20261205.md`. No code changes.
- **Numerical observation** (lazy, R = 24, PR #108 raised caps, 300 s timeout, 1500 s wall budget, PR #107 seeds): 17 attempted, **13 ok, 0 cap failures, 4 timeouts** (failure CP95 upper 0.50). ok-only wall median / p90 / max 10.0 / 68.0 / 104.6 s; V (ok) median 35,703, max 95,527; peak RSS 488 MiB.
- The 4 timeouts had reached UIPT boundary parameter m = 1845–2476 and spent 93–98 % of their time in exact UIPT tables; no ok sample exceeded m = 1491. Censoring is size-selected.
- Control PASS: PR #107 default-cap ok seeds i = 7, 10 reproduce all structural fields.
- **Pre-stated rule: R = 24 not feasible** at a 300 s per-sample budget (failures 24 % > 10 %). R = 20 (PR #108) remains the largest radius classified feasible.
- **Hypotheses (untested):** the timed-out seeds complete at a larger budget; a larger cache budget or persistent table store removes most of the tail.
- Self-produced; deliberately **not self-merged**. Exact-head CI on d8407bd: push [47524693509](https://github.com/shaden7/emergence-lab/actions/runs/47524693509) and PR [47524712884](https://github.com/shaden7/emergence-lab/actions/runs/47524712884) both completed-success.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced. Lazy/full law equivalence is still only a **hypothesis**.

Next single informative step:
1. Later-pass review and merge of PR #112: re-run the cap-invariance control, recompute the summary from raw rows, re-run one cheap ok seed (e.g. i = 10) and check one timeout seed reaches m ≥ 1800 within 300 s.
2. Then a frozen tail-completion check: exactly seeds i = 1, 8, 13, 16 at R = 24 with a 1200 s timeout and 4096 MiB cache budget, recording completion, wall, V, max m and peak RSS. This decides whether R = 24 is feasible at an affordable larger budget or whether R = 20 is frozen as the maximum design radius.

Infrastructure: the lease was acquired, renewed and released through local git commits pushed with `--force-with-lease` compare-and-swap. Compute ran only in the 2-vCPU sandbox (≈ 25 min for the pilot, ≈ 6.5 min for the review A/B, plus test suites). No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261205T123942Z-2608905f75eb: start 2026-12-05T12:39:42Z, end 2026-12-05T13:29:32Z, duration 49 min


## Research Director handoff — PR #110 integrated; fused validation in PR #111 (2026-12-05, mid-morning)

**Main after the PR #110 merge:** 727b74f0f1dc3563a2deb2af27b90ba1f04def0e. This was a squash merge of reviewed head c6a417a4cc5d72f9c9204288769d9073a4bdc647 with an expected-head guard. The tree equals the PR head plus the docs-only main commit bb2df7c. Post-merge Main CI [47501538107](https://github.com/shaden7/emergence-lab/actions/runs/47501538107): completed-success. This state refresh is a separate process-only commit. Open PRs: **1** ([#111](https://github.com/shaden7/emergence-lab/pull/111)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261205T043936Z-4032797266b2`) was released cleanly. All CI runs were completed-success:
- main 47481876002 on bb2df7c;
- PR #110 exact head 47481395594 and 47481413058.

There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #110: later-pass review and integration

[Review #6201854151](https://github.com/shaden7/emergence-lab/pull/110#pullrequestreview-6201854151) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Freeze integrity.** Scripts and tests are byte-identical to the protocol commit 42eb4ff.
- **Instrumentation.** The wrappers sit on the measured path; builds = misses = cumulative calls.
- **Independent recomputation:** `summarize.py` reproduces `summary.json` exactly.
- **Re-run of i = 22, 64 MiB, GC on:** structure, builds and cache state reproduce exactly. Wall was 141.0 s vs 105.1 s, but the ratios reproduce:
  - cumulative ÷ builder 0.755;
  - bookkeeping ÷ X 0.80 (same classification);
  - GC ÷ X 0.14 vs 0.19, so the GC share is indicative only.
- **Full suite on the head:** 1,164 passed + 65 subtests, plus the 2 known `Errno 7` errors. One earlier run showed 1 unidentified failure that did not recur in two further runs; it is disclosed as a probable timing flake.

### PR #111 (proposed, not integrated): fused sum-to-one validation (cost-only)

- Branch `research/issue37-uipt-fused-validation-20261205`. Protocol and code were frozen and pushed in 13a7fda before the A/B run; results are in 36d5a16. Record: `docs/ISSUE37_UIPT_FUSED_VALIDATION_20261205.md`.
- **Finding (code reading plus micro-benchmark).** The ≈ 0.75 × builder "bookkeeping" cost from PR #110 is a **duplicated** exact prefix-sum pass. Each builder's `sum(...) != 1` check repeats the additions that `_cached_table` then performs again. The change computes them once in `_validated_table`.
- **Rejected alternative:** prefix sums over the LCM denominator, which a micro-benchmark showed to be 1.1–3× slower.
- **Tests:** 22 pre-change sample fingerprints match; exact prefix sums agree for m = 0…79 for both kinds; one pass per miss; error behaviour unchanged. Full suite: 1,192 passed + 65 subtests, plus the 2 known `Errno 7` errors.
- **Numerical observation** (A/B, R = 20 lazy, 64 MiB, seeds i = 1 and 22, one run per arm):
  - structure and miss counts identical between arms;
  - wall time 183.0 → 113.6 s and 145.9 → 104.9 s (−38 % and −28 %);
  - the size of the gain is uncertain, given sandbox noise of ≥ 10–35 %.
- Exact-head CI on 36d5a16: push [47502977173](https://github.com/shaden7/emergence-lab/actions/runs/47502977173) and PR [47502997054](https://github.com/shaden7/emergence-lab/actions/runs/47502997054), both completed-success.
- Self-produced; deliberately **not self-merged**.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced. Lazy/full law equivalence is still only a **hypothesis**.

Next single informative step: a later-pass review and merge of PR #111, consisting of:
- an independent fingerprint check against a fresh main worktree;
- one more A/B repetition, ideally with the order reversed (new before old).

After that, decide whether GC tuning (`gc.freeze()`) is worth a separate, identity-tested step, or whether the cost work is sufficient to return to the Issue #37 target-scale feasibility question.

Infrastructure: the lease was acquired, renewed and released through local git commits pushed with `--force-with-lease` compare-and-swap. The REST git-data write endpoints are refused by this environment's proxy. Compute ran only in the 2-vCPU sandbox (≈ 9 min for the A/B, ≈ 2.5 min for the review re-run, plus test suites). No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261205T083951Z-e48f7b149ad2: start 2026-12-05T08:39:31Z, end 2026-12-05T09:18:31Z, duration 39 min


## Research Director handoff — PR #109 integrated; per-miss cost pilot in PR #110 (2026-12-05, morning)

**Main after the PR #109 merge:** de730dd7af1e528b14ca8a0d7f2326c9aa2e1280. This was a squash merge of reviewed head 66306cf5f5ecac0a088ce1861b8cfdd13d532fa4 with an expected-head guard. The tree equals the PR head plus the docs-only main commit ad59ac2. This state refresh is a separate process-only commit. Open PRs: **1** ([#110](https://github.com/shaden7/emergence-lab/pull/110)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261205T003934Z-e0c701f15bfa`) was released cleanly at 01:10Z. All CI runs were completed-success:
- main 47459593811 on ad59ac2;
- PR #109 exact head 47458913215 and 47458941441.

There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #109: later-pass review and integration

[Review #6200566267](https://github.com/shaden7/emergence-lab/pull/109#pullrequestreview-6200566267) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Freeze integrity.** After e3ff179, only the record's Results/Interpretation sections and the artifacts changed.
- **Instrumentation.** Builders resolve as module globals; `builds == cache_misses` in all 8 passes.
- **Independent recomputation from raw JSONs:** all table cells and classifications match, and the structure equals the PR #108 rows.
- **Determinism re-run** (i = 22, 64 MiB): structure, builds, keys and final cache state reproduce exactly. Wall 110.6 s vs 123.3 s.
- **Full suite on the head:** 1,163 passed + 65 subtests, plus the 2 known sandbox-only `Errno 7` errors.
- **Nit.** The "50 entries at the end" figure holds for i = 1 only; i = 22 ended with 19 entries.

Post-merge Main CI [47480164401](https://github.com/shaden7/emergence-lab/actions/runs/47480164401) on de730dd: completed-success.

**Integrated engineering result (two hand-picked seeds, R = 20).**
- At the 64 MiB default, LRU eviction rebuilds each table ≈ 2.2–2.6×, so a warm process gives no benefit.
- 4096 MiB helps, but needs ≈ 2–2.4 GiB of RSS.

### PR #110 (proposed, not integrated): per-miss cost decomposition at R = 20

- Branch `research/issue37-uipt-miss-cost-pilot-20261205`. Protocol frozen and pushed **before execution** in 42eb4ff; results in c6a417a. Record: `docs/ISSUE37_UIPT_MISS_COST_PILOT_20261205.md`.
- **Numerical observation** (PR #109 seeds i = 1 and 22; budgets 64/4096 MiB × GC on/off; plus a micro-benchmark). Control PASS: structure is identical across arms and to PR #108/#109, and builds equal PR #109 pass 1.
  - `_cumulative_boundaries` (exact `Fraction` prefix sums) costs 0.74–0.76 × builder time, i.e. 17.5–49.5 s per sample.
  - Cyclic GC is 19–28 % of non-builder time; disabling it saves 10–14 s.
  - Outside-cache work is 3.1–3.8 s.
  - All 4 cells are **bookkeeping-dominated** under the pre-stated rule.
- A first launch was aborted after ≈ 20 s, before any in-sample run, because of a dirty-worktree provenance flag. It is disclosed in the record.
- **Hypotheses (untested):**
  - an exactly-equal but cheaper cumulative-boundary computation could cut cold cost by ≈ 25–35 % with no extra memory;
  - `gc.freeze()` or untracking could remove most of the GC share.
- Self-produced; deliberately **not self-merged**. Exact-head CI on c6a417a: push [47481395594](https://github.com/shaden7/emergence-lab/actions/runs/47481395594) and PR [47481413058](https://github.com/shaden7/emergence-lab/actions/runs/47481413058), both completed-success.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced. Lazy/full law equivalence is still only a **hypothesis**, with distributional support at R ≤ 5.

Next single informative step:
1. Later-pass review and merge of PR #110. Re-run `summarize.py` from the raw runs and re-run one arm, e.g. i = 22 at 64 MiB with GC on.
2. Then open a cost-only PR that makes `_cumulative_boundaries` cheaper, for example integer arithmetic over a shared denominator, or a single reduction. It needs:
   - exact-equality tests of `_cumulative` against the current implementation for all m in a test range, for both kinds;
   - same-seed byte-identity tests of samples.

   Any GC change (`gc.freeze`) should be a separate, later step.

Infrastructure: the lease was acquired, renewed and released through local git commits pushed with `--force-with-lease` compare-and-swap, as in previous runs. Compute ran only in the 2-vCPU sandbox (≈ 13 min for the pilot, plus ≈ 4 min of review re-checks). No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed. PR-activity subscription was not used: a fresh lease-holding Director must act on PR events.

Director run rd-claude-20261205T043936Z-4032797266b2: start 2026-12-05T04:39:36Z, end 2026-12-05T05:03:27Z, duration 24 min

## Research Director handoff — PR #108 integrated; cache-budget pilot in PR #109 (2026-12-05)

**Main after the PR #108 merge:** 4b2c62b779e2300ec0331caa2838f812cdff1718. This was a squash merge of reviewed head 0a12bf7bd1061ce4fd1ab258b885f956d1500a3f with an expected-head guard. The tree equals the PR head plus the docs-only main commit 4ad6a87. This state refresh is a separate process-only commit. Open PRs: **1** ([#109](https://github.com/shaden7/emergence-lab/pull/109)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261204T204000Z-972ed8152cac`) was released cleanly at 21:17Z. All CI runs were completed-success:
- main 47427059060 on 4ad6a87;
- PR #108 exact head 47425963218 and 47426011802.

There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #108: later-pass review and integration

[Review #6199063986](https://github.com/shaden7/emergence-lab/pull/108#pullrequestreview-6199063986) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Freeze integrity.** After protocol commit 1f86889, only the manifest bookkeeping changed in code.
- **Cap-invariance control re-run:** 11 + 7 seeds, 0 mismatches.
- **Independent recomputation of the table from raw rows:** all values match. Seeds are contiguous, so no rows were dropped.
- **Determinism spot-checks:** R = 16 i = 5, 9 and R = 20 i = 2, 9 reproduce exactly.
- **Full suite on the head:** 1,162 passed + 65 subtests, plus the 2 known sandbox-only `Errno 7` errors.
- **Nit, fixed in 0a12bf7 (docs only).** The 93 / 96 % figure includes free tables and exact draws; UIPT tables alone account for 90 / 94 %.

Exact-head CI on 0a12bf7: push 47456519658 and PR 47456525832, both completed-success. Post-merge Main CI [47457226368](https://github.com/shaden7/emergence-lab/actions/runs/47457226368) on 4b2c62b: completed-success.

**Integrated engineering result.** Lazy mode at raised caps (200k vertices, 1M steps) completed 24/24 samples at R = 16 and at R = 20. The R = 20 wall-time tail is heavy: p90 is 154 s and the maximum is 256 s.

### PR #109 (proposed, not integrated): exact-table cache-budget pilot at R = 20

- Branch `research/issue37-uipt-cache-budget-pilot-20261205`. Protocol frozen and pushed **before execution** in e3ff179; results in 66306cf. Record: `docs/ISSUE37_UIPT_CACHE_BUDGET_PILOT_20261205.md`.
- **Motivation.** This is the reviewer's alternative explanation for the tail: LRU eviction under the 64 MiB table-cache budget, rather than a cold cache.
- **Numerical observation** (2 pre-chosen slow seeds, i = 1 and i = 22; budgets 64 vs 4096 MiB; cold then warm pass per process). The control passed: all 8 passes match the PR #108 structure.
  - At 64 MiB, tables are rebuilt 2.64× and 2.21× per distinct key, and the warm pass is no faster (155.6 → 158.8 s; 123.3 → 125.7 s).
  - At 4096 MiB, the cold pass took 55.6 s and 67.4 s, and the warm pass 3.5 s and 3.9 s, with peak RSS of 2.08 and 2.39 GiB.
  - Pre-stated classification: i = 1 is **eviction-dominated**; i = 22 is **mixed/undetermined** (wall ratio 0.55 > 0.5).
- **Engineering conclusion (two seeds).** The warm-cache-at-default-budget design proposed after PR #108 would not help. A larger budget helps but costs about 2–2.4 GiB of memory, which is too much for shared Lightsail.
- **Hypotheses (untested):**
  - about half of the remaining cold cost is per-miss bookkeeping (`_cumulative_boundaries`, `_fraction_bytes`);
  - a memory-bounded, many-seeds-per-process design could approach warm cost.
- Self-produced; deliberately **not self-merged**. Exact-head CI on 66306cf: push [47458913215](https://github.com/shaden7/emergence-lab/actions/runs/47458913215) and PR [47458941441](https://github.com/shaden7/emergence-lab/actions/runs/47458941441), both completed-success.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced. Lazy/full law equivalence is still only a **hypothesis**, with distributional support at R ≤ 5.

Next single informative step:
1. Later-pass review and merge of PR #109. Re-run the control, recompute the table from the raw JSONs, and optionally re-time seed i = 22.
2. Then measure the per-miss bookkeeping cost directly by timing `_cached_table` as a whole versus the builder. If it dominates, propose a cost-only optimisation, with byte-identity tests, before any memory-budget change. Any budget or warm-process design for R ≥ 20 needs a frozen pilot over a seed sequence with an explicit RSS ceiling (≤ 1.5 GiB on shared hosts).

Infrastructure: the lease was acquired, renewed and released through local git commits pushed with `--force-with-lease` compare-and-swap, as in previous runs. Compute ran only in the 2-vCPU sandbox (≈ 12 min for the pilot, plus review re-checks). No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261205T003934Z-e0c701f15bfa: start 2026-12-05T00:39:34Z, end 2026-12-05T01:10:31Z, duration 31 min


## Research Director handoff — PR #107 integrated; lazy raised-vertex-cap pilot in PR #108 (2026-12-04, evening)

**Main after the PR #107 merge:** a773f0d73c1085d588b1a20c0b00bd14dbc0c1c2. This was a squash merge of reviewed head 7248b80eda07e5ad43426fe825999e077a885867 with an expected-head guard. The tree equals the PR head plus the docs-only main commit 302ba3c. This state refresh is a separate process-only commit. Open PRs: **1** ([#108](https://github.com/shaden7/emergence-lab/pull/108)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261204T080237Z-706641132fc5`) was released cleanly at 08:36Z, and no lease was taken between then and this run. All CI runs were completed-success:
- main 47298989712 on 302ba3c;
- PR #107 exact head 47298097581 and 47298134396.

There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #107: later-pass review and integration

[Review #6196518904](https://github.com/shaden7/emergence-lab/pull/107#pullrequestreview-6196518904) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Freeze integrity.** After the protocol commit a6930d6, only the Results stub and the artifacts changed. Both manifests record a6930d6 and the frozen configuration.
- **Independent recomputation from raw rows** (own script). All 8 cells match the published table exactly: counts, stop reasons, CP95 bounds, wall and vertex statistics, RSS and paired cross-tables. Seeds are contiguous from i = 0, so no rows were dropped.
- **Determinism.** 11 recorded seeds, including 3 cap failures, reproduce their outcome and exact `n_vertices` at the head.
- **Full suite on the head:** 1,160 passed + 65 subtests, plus the 2 known sandbox-only `Errno 7` errors.
- Nit: R = 12 full passes the feasibility rule at 2/24, but its CP95 upper bound is 0.27.

Post-merge Main CI [47421553687](https://github.com/shaden7/emergence-lab/actions/runs/47421553687) on a773f0d: completed-success.

### PR #108 (proposed, not integrated): lazy raised-vertex-cap pilot at R = 16, 20

- Branch `research/issue37-uipt-raised-cap-pilot-20261204`. The protocol was frozen and pushed **before execution** in 1f86889; results are in 5ce1c42. Record: `docs/ISSUE37_UIPT_RAISED_CAP_PILOT_20261204.md`.
- Code changes: opt-in `--max-vertices` / `--max-total-peel-steps` (defaults unchanged), plus a cap-invariance control script and tests.
- **Numerical observation** (lazy mode, `max_vertices = 200000`, `max_total_peel_steps = 1000000`, boundary cap at its default, PR #107 seeds):

  | R | ok/attempted | median ok wall | max ok wall | median V | max V |
  |---|---|---|---|---|---|
  | 16 | 24/24 | 3.6 s | 90 s | 15,192 | 35,742 |
  | 20 | 24/24 | 13.1 s | 256 s | 23,669 | 78,405 |

  The failure CP95 upper bound is 0.14 at both radii. Peak RSS stayed ≤ 424 MiB.
- **Control PASS.** All 18 seeds that were ok at default caps in PR #107 reproduce every structural field.
- About 93–96 % of the time is spent in exact UIPT tables, with a cold cache per radius.
- **Pre-stated rule:** R = 16 and R = 20 are both feasible at the raised caps. The R = 20 tail is heavy: p90 is 154 s and the maximum is 256 s, against a 300 s timeout.
- Self-produced; deliberately **not self-merged**. Awaits a later-pass review. Exact-head CI on 5ce1c42: push [47425963218](https://github.com/shaden7/emergence-lab/actions/runs/47425963218) and PR [47426011802](https://github.com/shaden7/emergence-lab/actions/runs/47426011802), both completed-success.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced. Lazy/full law equivalence is still only a **hypothesis**, with distributional support at R ≤ 5.

Next single informative step:
1. Later-pass review and merge of PR #108. Re-run the cap-invariance control, recompute the table from raw rows, and spot-check a few raised-cap seeds (for example R = 16 i = 5 and i = 9).
2. Then run a frozen lazy-mode pilot at R = 24, possibly also R = 28, with the raised caps. It should measure the cold-versus-warm exact-table cost, for example with many seeds per warm process, to find the largest R that is feasible within a stated per-sample budget before any window or power freeze.

Infrastructure: the lease was acquired, renewed and released through local git commits pushed with `--force-with-lease` compare-and-swap. The Git-data REST write API returned 403 through the proxy and the ref did not move; acquisition then used git push CAS, as in previous runs. Compute ran only in the 2-vCPU sandbox (≈ 23 min for the pilot). No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261204T204000Z-972ed8152cac: start 2026-12-04T20:39:38Z, end 2026-12-04T21:16:51Z, duration 37 min


## Research Director handoff — PR #106 integrated; paired full/lazy resource pilot in PR #107 (2026-12-04)

**Main after the PR #106 merge:** a1def7b1067051211e50c1529480049c549beb45. This was a squash merge of reviewed head b64a637a5cd8e8321b4135119f50772390265202 with an expected-head guard. The tree equals the PR head plus the docs-only main commit c894ac2. This state refresh is a separate process-only commit. Open PRs: **1** ([#107](https://github.com/shaden7/emergence-lab/pull/107)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261203T080308Z-4b4f91046981`) was released cleanly. Main CI 47067429028 on c894ac2 and the PR #106 exact-head CI (47066602975, 47066610122) were completed-success. There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #106: later-pass review and integration

[Review #6185582759](https://github.com/shaden7/emergence-lab/pull/106#pullrequestreview-6185582759) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Code inspection of the equivalence premises.** Distances are written only in `_relax_edges` (besides root init), and every decrease is recorded. Hole cycles are rewritten only on the hole being peeled. `_first_inner_dart` reads origin and target of each cycle dart; the origin set covers both. This is reasoning, not a formal proof.
- **Full suite on the head:** 1,159 passed + 65 subtests, plus the 2 known sandbox-only `Errno 7` errors.
- **Fresh lazy byte identity** vs 79b3e91: namespace `21e12 + R·1e6 + i`, R = 1–14 (199 cases, beyond the producer's R ≤ 12) → **0 mismatches**.
- **Default `fill="full"` byte identity:** namespace `22e12`, R ∈ {2, 4, 6, 8}, 51 cases → **0 mismatches**.
- Nit: no cap occurred in either identity run, so the cap path is covered only by the identical-step-sequence argument.

Post-merge Main CI [47295605328](https://github.com/shaden7/emergence-lab/actions/runs/47295605328) on a1def7b: completed-success.

### PR #107 (proposed, not integrated): paired full/lazy resource pilot at R = 12–24

- Branch `research/issue37-uipt-lazy-resource-pilot-20261204`. Protocol frozen and pushed **before execution** in a6930d6; results in 7248b80. Record: `docs/ISSUE37_UIPT_LAZY_RESOURCE_PILOT_20261204.md`.
- `scripts/uipt_resource_pilot.py` gains an opt-in `--fill` flag (default unchanged) plus a smoke test.
- **Numerical observation** (default caps, ≤ 24 seeds per cell, excluded pilot namespace `10**12 + R·10**6 + i`). Lazy ok/attempted at R = 12/16/20/24: 24/24, 11/19, 7/19, 4/24. Full: 22/24, 10/24, 1/20, 3/24. **All failures were the 20,000-vertex cap**; no timeouts, step or boundary-parameter caps; peak RSS < 200 MiB.
- **Pre-stated decision rule:** feasible only at **R = 12** (both modes). Every R ≥ 16 is infeasible at default caps.
- **Engineering conclusion:** a "no cap"-conditioned law at R ≥ 16 would be strongly size-selected and must not feed Issue #37 windows or power. Lazy filling helps somewhat at R = 16–20 but does not remove the cap problem.
- Self-produced; deliberately **not self-merged**. Awaits a later-pass review. Exact-head CI on 7248b80: push [47298097581](https://github.com/shaden7/emergence-lab/actions/runs/47298097581) and PR [47298134396](https://github.com/shaden7/emergence-lab/actions/runs/47298134396), both completed-success.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced. Lazy/full law equivalence is a **hypothesis** with distributional support at R ≤ 5.

Next single informative step:
1. Later-pass review and merge of PR #107. Check that the artifacts match the frozen protocol and that no rows were dropped.
2. Then run a frozen lazy-mode pilot at R = 16 and 20 with a raised vertex cap (e.g. 100k–200k). Measure the cap-failure fraction and the completed-sample wall time, to find the largest R with ≤ 10 % failures within a stated budget.

Infrastructure: the lease was acquired, renewed and released through local git commits pushed with `--force-with-lease` compare-and-swap. The Git-data REST write API returned 403 through the proxy and the ref did not move; acquisition then used git push CAS, as in previous runs. Compute ran only in the 2-vCPU sandbox (~14 min for the pilot). No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261204T080237Z-706641132fc5: start 2026-12-04T08:02:17Z, end 2026-12-04T08:36:13Z, duration 33 min


## Research Director handoff — PR #105 integrated; lazy eligibility index proposed in PR #106 (2026-12-03)

**Main after the PR #105 merge:** 79b3e9136cc3b4ae37a361ba4b535f3b845aa1aa. This was a squash merge of reviewed head c69fbfe06848f2c62a3ca4b80ca6b70ad407497e with an expected-head guard. The tree equals the PR head plus the docs-only main commit 88e2d18. This state refresh is a separate process-only commit. Open PRs: **1** ([#106](https://github.com/shaden7/emergence-lab/pull/106)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261202T080259Z-4e891a64aee6`) was released cleanly. Main CI 46841128684 on 88e2d18 and the PR #105 exact-head CI (46840173017, 46840219641) were completed-success. There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #105: later-pass review and integration

[Review #6165852253](https://github.com/shaden7/emergence-lab/pull/105#pullrequestreview-6165852253) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- **Full suite on the head:** 1,148 passed + 65 subtests, plus the 2 known sandbox-only `Errno 7` errors.
- **New frozen reviewer control.** It used fresh namespaces 15e12/16e12/17e12 and observables the producer did not use: `maxdeg_in`, `low_deg_in`, `multi_in`, `tri_in` and `n_R`. Radii were R=3 (N=2000 per arm) and **R=5** (N=400 per arm). The tests were Mann–Whitney and KS, 20 in total with Bonferroni α = 0.01. **Min p = 0.367 → PASS.** The `stop_Rm1` power control was rejected (p = 3e-56).
- **Lazy determinism:** 24 fresh seeds gave byte-identical results on re-run.
- **Distance-finality argument re-derived.** At every infinite-peel decision and at termination, every open-hole vertex has d ≥ R. Revealed distances ≤ R are therefore exact. This is reasoning, not a formal proof.
- **Caveat recorded.** Cap rates differ by mode, so laws conditioned on "no cap" can differ at large R. Cap rates must be reported per mode.

Post-merge Main CI [47063983361](https://github.com/shaden7/emergence-lab/actions/runs/47063983361) on 79b3e91: completed-success.

### PR #106 (proposed, not integrated): incremental hole-eligibility index (cost-only)

- Branch `research/issue37-uipt-lazy-eligibility-20261203`, head b64a637a5cd8e8321b4135119f50772390265202 (code commit 1b62ef8).
- The per-step rescan of all holes is replaced by a min-heap of eligible holes plus a vertex → ineligible-hole index that is re-examined only on distance decreases. The predicate and the selection rule are unchanged.
- **Byte identity vs 79b3e91:** 0 / 212 mismatches over fresh seeds 19e12, R = 1–12.
- **Frozen #105 control re-run on 1b62ef8:** raw-row sha256 `e9445912…517a` is **identical** to the #105 artifact.
- **Indicative cost:** lazy total wall time at R = 8 / 10 / 12 went from 3.4 / 19.3 / 77.3 s to 1.6 / 12.6 / 33.9 s. Full mode took 6.4 / 18.4 / 43.6 s.
- Full suite: 1,159 passed + 65 subtests, plus the 2 known `Errno 7` errors. Exact-head CI: push [47066602975](https://github.com/shaden7/emergence-lab/actions/runs/47066602975) and PR [47066610122](https://github.com/shaden7/emergence-lab/actions/runs/47066610122), both completed-success.
- Record: `docs/ISSUE37_UIPT_LAZY_ELIGIBILITY_20261203.md`. Deliberately **not self-merged**: it awaits a later-pass review.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced. Lazy/full law equivalence is a **hypothesis** with distributional support at R ≤ 5.

Next single informative step:
1. Later-pass review and merge of PR #106. Byte identity is the central check: re-run `scripts/uipt_lazy_eligibility_identity.py` on fresh seeds.
2. Then run a frozen lazy-mode resource pilot at R = 12–24, with per-mode cap rates, before any window or power freeze.

Infrastructure: the lease was acquired, renewed and released through local git commits pushed with `--force-with-lease` compare-and-swap. The Git-data REST write API returned 403 through the proxy, and the ref did not move; acquisition then used git push CAS, as in previous runs. No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261203T080308Z-4b4f91046981: start 2026-12-03T08:02:47Z, end 2026-12-03T08:32:22Z, duration 29 min


## Research Director handoff — PR #104 integrated; lazy finite-hole filling proposed in PR #105 (2026-12-02)

**Main after the PR #104 merge:** 3bb7fadd85132bf623a7122f98ba0c62d9dc8b1e. This was a squash merge of reviewed head dc095ab48dcaae9809b2046807cb86d6fe4b2e04 with an expected-head guard. The tree equals the PR head plus the docs-only main commit 3abf660. This state refresh is a separate process-only commit. Open PRs: **1** ([#105](https://github.com/shaden7/emergence-lab/pull/105)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261201T080255Z-68994366ef02`) was released cleanly. Main CI 46606771414 on 3abf660 and the PR #104 exact-head CI (46605737347, 46605788513) were completed-success. There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #104: later-pass review and integration

[Review #6146871468](https://github.com/shaden7/emergence-lab/pull/104#pullrequestreview-6146871468) returned **PASS**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- Full suite on the head: 1,140 passed + 65 subtests, plus the 2 known sandbox-only `Errno 7` errors.
- **24 fresh review-namespace seeds** (R5/R7/R8, `7e12 + R·1000 + i`) gave byte-identical cached and uncached fingerprints.
- A 4-thread concurrent run was identical to the sequential reference.
- The byte estimate is conservative: actual/estimate ratios ranged from 0.67 to 0.94 over m = 50–2500. It may undercount by a few percent for m ≳ 3000; this is a nit.

The change is cost-only.

### PR #105 (proposed, not integrated): opt-in lazy finite-hole filling

- Branch `research/issue37-uipt-lazy-holes-20261202`, head c69fbfe06848f2c62a3ca4b80ca6b70ad407497e. The default `fill="full"` is unchanged.
- `fill="lazy"` keeps cut-off components as open holes and peels them with the free kernel only while they touch distance < R.
- **Hypothesis:** both modes have the same law of distances ≤ R and of the edges incident to vertices at distance < R. The argument is the spatial Markov property plus a distance-finality argument; it is not formalised.
- **Frozen control:** script frozen in 5635801 before execution. Fresh seeds: R=2 and R=3 at N=3000 per arm, R=4 at N=1500 per arm. 31 chi-square and Mann–Whitney tests with Bonferroni α = 0.01.
- **Numerical observation:** PASS. Min p = 0.0085, against a threshold of 3.2e-4.
  - The gross `no_fill` control was rejected (p ≤ 2.5e-38).
  - The subtle `stop_Rm1` control was rejected (p ≤ 4.5e-20).
  - The R=2 joint-signature statistic has no power.
- **Indicative cost** (16 seeds per R, R ∈ {8, 10, 12}):
  - lazy had 0 cap failures vs 3 for full, and revealed fewer vertices;
  - lazy was **not** faster at R ≥ 10, plausibly because of an O(#holes) rescan on every step.
- Record: `docs/ISSUE37_UIPT_LAZY_HOLES_20261202.md`. Exact-head CI: push [46840173017](https://github.com/shaden7/emergence-lab/actions/runs/46840173017) and PR [46840219641](https://github.com/shaden7/emergence-lab/actions/runs/46840219641), both completed-success.
- Deliberately **not self-merged**: it awaits a later-pass review.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced.

Next single informative step:
1. Later-pass review of PR #105: hole-order measurability, pinch vertices, additional joint observables.
2. In the same PR, add an eligibility-queue optimisation and re-run the frozen control.
3. Then run the lazy-mode resource pilot at R = 12–24 before any window or power freeze.

Infrastructure: the lease was acquired and released through local git commits pushed with `--force-with-lease` compare-and-swap. No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261202T080259Z-4e891a64aee6: start 2026-12-02T08:02:39Z, end 2026-12-02T08:25:18Z, duration 22 min


## Research Director handoff — PR #103 integrated; per-m exact table cache in PR #104 (2026-12-01)

**Main immediately after the PR #103 merge:** 7919ab3c3a2a428e9ef4749863565a7c7b494158. This was a squash merge of reviewed head c0062421f9ce623b55741138e314ed211a9c35e3 with an expected-head guard. The merge tree equals the PR head plus the docs-only main commit a1ab6b9. This state refresh is a separate process-only commit. Open PRs: **1** ([#104](https://github.com/shaden7/emergence-lab/pull/104)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261130T080326Z-520fcbe103a0`) was released cleanly. Main CI 46382566776 on a1ab6b9 and the PR #103 exact-head CI (46381495213, 46381545347) were completed-success. There were no in-progress runs or partial writes. Classification: **verified, nothing to resume**.

### PR #103: later-pass review and integration

[Review #6127275812](https://github.com/shaden7/emergence-lab/pull/103#pullrequestreview-6127275812) returned **PASS as an engineering record**. It was AI-mediated, from the same model family as the author, and is not external peer review. Checks actually executed:
- The executed script is identical to the frozen bca1183.
- The artifact SHA-256 values match the record.
- An independent recomputation of the whole results table from the raw rows reproduces it.
- Seed rule and index contiguity were verified.
- **159 pilot seeds re-run without the timing wrappers reproduced the recorded structure exactly**, including the R6 i=29 cap failure. The wrappers are therefore side-effect-free on these seeds.
- The full suite on the merge candidate gave 1,134 passed + 65 subtests, plus 2 known sandbox-only `Errno 7` errors.

Nit: the budget stop gives a data-dependent n at R10/R12, so the Clopper–Pearson intervals there are nominal.

The lazy-filling argument was judged plausible. It is still a **hypothesis**, and the implementation must handle:
- free-kernel hole peeling under the same distance rule;
- distances that are exact given all open holes, including pinch vertices;
- a distributional rather than byte-identical comparison against the current sampler.

Post-merge Main CI [46604533746](https://github.com/shaden7/emergence-lab/actions/runs/46604533746) on 7919ab3: completed-success.

### PR #104 (proposed, not integrated): per-m exact transition-table cache

- Branch `research/issue37-uipt-table-cache-20261201`, head dc095ab48dcaae9809b2046807cb86d6fe4b2e04. The change is cost-only.
- Tables are cached as immutable tuples carrying validated exact cumulative boundaries, in an LRU with a 64 MiB estimated byte budget. The budget is needed because table size grows like m² bits.
- Exact-head CI: push [46605737347](https://github.com/shaden7/emergence-lab/actions/runs/46605737347) and PR [46605788513](https://github.com/shaden7/emergence-lab/actions/runs/46605788513), both completed-success.
- **Test:** same-seed SHA-256 sample fingerprints are identical between the cached path and the restored pre-cache path (52 cases). Frozen pilot rows are reproduced.
- **Numerical observation:** a sequential benchmark on 32 frozen-pilot seeds (R8/R10/R12, one sandbox) ran **8.1× / 6.9× / 9.7× faster** with identical fingerprints. Peak RSS was 179 MiB cached vs 128 MiB uncached.
- Deliberately **not self-merged**: it awaits a later-pass review.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work, windows, power or scientific acceptance were produced.

Next single informative step:
1. Later-pass review and merge of PR #104.
2. Then implement **lazy finite-hole filling** with law-equivalence controls: the radius-2/3 joint laws against the current sampler, plus choice invariance, using a fresh seed namespace.
3. Then repeat the frozen resource-pilot protocol up to R ≥ 16–24 before any window or power freeze.

Infrastructure: the lease was acquired, renewed and released through local git commits pushed with `--force-with-lease` compare-and-swap. No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261201T080255Z-68994366ef02: start 2026-12-01T08:02:33Z, end 2026-12-01T08:25:13Z, duration 22 min

## Research Director handoff — Type-II UIPT resource/cap-failure pilot executed; PR #103 open (2026-11-30)

**Main at start of run:** 527a6982 (unchanged by this run except for this process-only handoff commit). Open PRs: **1** ([#103](https://github.com/shaden7/emergence-lab/pull/103)). Open issue: #37.

### Recovery audit

The previous lease (`rd-claude-20261129T080311Z-7a95878e85e7`) was released cleanly (lock commit 461e0b6). Main CI [46243101250](https://github.com/shaden7/emergence-lab/actions/runs/46243101250) on 527a698 completed-success. No open PRs, in-progress runs or partial writes were found. Classification: **verified, nothing to resume**.

### Executed this run (non-gated engineering pilot, not an Issue #37 measurement)

- The protocol was frozen **before execution** in commit bca11835de1d237fea8d9a45cc843fa9c36ba6b6 (`scripts/uipt_resource_pilot.py`):
  - radii R = 2, 4, 6, 8, 10, 12;
  - seeds `10**12 + R*10**6 + i`, a pilot namespace that later gated inventories must exclude;
  - at most 64 seeds per radius, a 180 s budget per radius, and a 60 s censored timeout per sample;
  - a fresh process per radius.
- The pilot recorded cost and structure only; no ball or return values. Results, raw rows and the manifest are in PR #103 head c0062421f9ce623b55741138e314ed211a9c35e3: `docs/ISSUE37_UIPT_RESOURCE_PILOT_20261130.md` and `docs/experiments/2026-11-30-uipt-resource-pilot/`.
- Exact-head CI: push [46381495213](https://github.com/shaden7/emergence-lab/actions/runs/46381495213) and PR [46381545347](https://github.com/shaden7/emergence-lab/actions/runs/46381545347), both completed-success, with 1,136 tests + 65 subtests each.
- **Numerical observations** (289 attempts, 2-vCPU cloud sandbox, Py 3.13.18):
  - Peak RSS was ≤ 134 MiB per radius process.
  - The S0 return kernel for half-times 1..R−1 took ≤ 14 ms, with an op upper bound ≤ 1.25e6.
  - 76–96% of sampler time is spent in exact-rational transition-table rebuilds and the exact cumulative check.
  - Wall-time medians were 1.5 s at R=8, 2.5 s at R=10 (p90 26 s) and 9.8 s at R=12.
  - There were 4 failures, all on the 20,000-vertex cap: R6 ×1, R8 ×1, R10 ×2. Only 22 and 13 seeds completed inside the budget at R10 and R12.
- **Hypotheses (untested):**
  1. Per-m table caching gives a several-fold speed-up with byte-identical samples.
  2. **Lazy finite-hole filling** leaves the law of B(R) and of the degrees inside radius R−1 unchanged, and removes the heavy-tailed vertex-cap failures.
- **Planning implication:** with the current code and caps, R_sample ≤ 12, i.e. r_max ≤ 6 and s_max ≤ 5. Do not freeze UIPT windows or power yet.

### Status and next step

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, S2 work or scientific acceptance were produced. PR #103 is **proposed, not integrated**. It awaits a later-pass review of:
- the stop and seed-order rules;
- whether the timing wrappers are side-effect-free;
- the lazy-filling argument.

The author deliberately did not self-merge it.

Next single informative step:
1. Review and merge PR #103.
2. Then add per-m table caching with a byte-identical same-seed regression test.
3. Then implement lazy finite-hole filling with law-equivalence controls (the radius-2/3 joint laws and the choice-invariance script).
4. Re-run the frozen pilot protocol with a fresh disjoint seed namespace up to R ≥ 16–24.

Infrastructure: the lease was acquired and renewed through local git commits pushed with `--force-with-lease` compare-and-swap, because Git-data REST writes are refused (403) by this environment's proxy. No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261130T080326Z-520fcbe103a0: start 2026-11-30T08:02:54Z, end 2026-11-30T08:32:10Z, duration 29 min

## Research Director handoff — PR #102 integrated; exact Type-II UIPT local peeling sampler (2026-11-29)

**Main immediately after PR #102 merge:** 9ac4a2eb9eb3fa4afcba493a14af048e03369228 (squash merge; reviewed PR head e319b98219ab7535f639084ebce37d9ce21d2962; base 1f74d0ef59e9aeed86b369e83773208da1a1721a). The merge tree equals the reviewed PR-head tree. This state refresh is a separate process-only documentation commit.

### Recovery audit

The previous lease (`rd-gpt6-20261128T113630Z-ac5425159b9f`, task "later-pass review of PR #102") expired unreleased at 2026-11-28T13:36:30Z. It was taken over by `rd-claude-20261129T080311Z-7a95878e85e7`. That session's last observable write was PR #102 commit f0679b7 (2026-11-28T11:51Z), with exact-head push CI 46141866195 and PR CI 46141870237 both completed-success. No review, comment, merge, deployment or remote job from it was found. Classification: **needs review**. The review was completed in this run. No other open PRs; Issue #37 is the only open issue.

### Integration and exact-head validation

- [PR #102](https://github.com/shaden7/emergence-lab/pull/102) was merged by squash with the expected-head guard. Later-pass review [#6102079472](https://github.com/shaden7/emergence-lab/pull/102#pullrequestreview-6102079472) returned **PASS as an engineering tool**. It was AI-mediated, by a different model family from the authoring sessions, and is not external peer review.
- Review-controls commit e319b98 added tests, a script and documentation only. Exact-head push CI [46242212376](https://github.com/shaden7/emergence-lab/actions/runs/46242212376) and PR CI [46242216042](https://github.com/shaden7/emergence-lab/actions/runs/46242216042) both completed-success; the PR run had 1,133 tests + 65 subtests. Smoke artifacts: push 15302970571 (sha256:21a3ebcf…), PR 15302368300 (sha256:d561a118…). The manifests were not downloaded or inspected this run.
- Post-merge Main CI [46242692553](https://github.com/shaden7/emergence-lab/actions/runs/46242692553) completed-success on exact Main 9ac4a2e: 1,133 tests + 65 subtests.

### What was established (classification)

- **Proved / re-derived:** the Type-II transition kernel (`p_new=(2m+3)/(3m+3)`; closures `Z_{m-i}C_{i-1}/C_m` and `C_{m-i}Z_{i-1}/C_m`; free 2-gon 1/9 vs 8/9 empty) sums exactly to 1. The map update preserves simple boundaries, has no self-loops, and preserves Euler characteristic 2. Explored distances are exact through R, so B(R) is complete and `even_returns(t)` needs `t < R`, consistent with `R_pair=max(2r,2s+1)`.
- **Numerical observations (engineering controls, not Issue #37 measurements):** free 3-gon filling reproduces the closed-form Angel–Schramm count. All 1/4/24 rooted maps with n≤2 inner vertices occur (test, 6,000 seeds). A 200k-seed run (not committed) gave χ²=4.87 on 6 cells and exactly 176 maps at n=3. Radius-2 (root degree, |B(2)|) law is invariant across first/last/random peeling-edge choice (p=0.157, 0.287; 6,000 samples per arm; `scripts/uipt_peeling_choice_invariance.py`). A T1/T2-swap mutant fails invariance (p≈6e-218), so the check has power against orientation errors.
- **Limitations:** a cap rejection conditions the law, so target use must report failure counts and must not silently reseed. The per-step exact-table rebuild cost has not been benchmarked. Invariance is checked only at radius 2. No target-scale memory or operation benchmark exists.

### Current scientific status and next dependencies

**Issue #37 remains UNDECIDABLE.** No target seeds, target maps, target simulations, S2 authorization or scientific acceptance result were produced.

Next discriminating step: a bounded Type-II **resource and failure-rate pilot** with the merged sampler at the radii implied by `R_sample=max(2r_max,2s_max+1)`. Measure RSS, peel steps, the exact-table cost and the cap-failure rate per radius, inside the 512 MiB / 100M-op envelope, before freezing windows and power in a preregistration. The causal-set finite-region work remains as listed below; no S2 work is authorized.

No deployments, paid APIs, Lightsail access or EatSleepFeel changes were performed.

Director run rd-claude-20261129T080311Z-7a95878e85e7: start 2026-11-29T08:02:41Z, end 2026-11-29T08:32:21Z, duration 29 min

## Research Director handoff — PR #101 integrated; paired UIPT radius and resource scope corrected (2026-11-28T03:47:59Z)

**Main immediately after PR #101 merge:** 61c7509b67d5b91016fa5b8fec89eb935d9c59e7 (squash merge of PR #101; reviewed PR head 23b0a76f4591f3c66cefa77327dd8631ec0bf387). Base before merge: 1f7999e35ebee5da2aab346544fbd0f0b8dcd2c5. The squash-merge tree equals the reviewed PR-head tree. This state refresh is a separate process-only documentation commit.

### Integration and exact-head validation

- PR #101, [Bound paired UIPT geometry/transport radius](https://github.com/shaden7/emergence-lab/pull/101), merged by squash with expected head SHA 23b0a76f4591f3c66cefa77327dd8631ec0bf387.
- Later-pass review #6095521798 recorded PASS as a COMMENT review. It was AI-mediated in a subsequent session, not external scientific peer review.
- Exact-head push CI [#46103641959](https://github.com/shaden7/emergence-lab/actions/runs/46103641959) and PR CI [#46103645576](https://github.com/shaden7/emergence-lab/actions/runs/46103645576) both completed successfully.
- Push artifact #15246294673: 55 files, 12 manifests, SHA-256 d95918c18f31f07bc76dee362b3c4b1d7c629d289e38e9666fafe3567f86fcaf. All manifests pin the PR head.
- PR artifact #15247040100: 55 files, 12 manifests, SHA-256 deed587c21827d5b2e02c539be12af6336263232d0c7003c227e936f13239a66. All manifests pin synthetic merge commit 9ac6ec3f73b8d3e4c205a908b366f1bec447c00c; its tree equals the PR-head tree and its parents are the base and PR head.
- Post-merge Main CI [#46104280889](https://github.com/shaden7/emergence-lab/actions/runs/46104280889) completed successfully on 61c7509. Main artifact #15245739926: 55 files, 12 manifests, SHA-256 c70ddf252e1c6f9b4dca0e28e0b19037efbbfc93e1a172bcc5e8c95e4ee36bb9. All manifests pin 61c7509.
- Within each workflow artifact, Pilot B, D1, and S1 repeated outputs are byte-identical. Across separate push/PR runner instances, some floating-point CSV values differ only in last bits (maximum absolute differences observed: Pilot B z 7.28e-12; S1 killed probability 5.3e-23; exact4 autocorrelation/effective-sample fields 5.7e-14). No nonnumeric/categorical differences or gate-decision changes were found.
- Exact4 validation passed; Pilot A N5 G1–G6 passed; S1 P0a–P0d passed (largest observed P0a absolute error 1.491e-13). CS0 remains ENGINEERING_ONLY with G2=false and study_authorized=false. S1 orchestration remains NO-GO (scoped). S1b and SE-audit remain engineering-only and s2_run_authorized=false.

### Paired UIPT radius correction

For the reversible random walk, the half-kernel identity is
\[
Q_t=P^{2t}(\rho,\rho)=d_\rho\sum_x\frac{P^t(\rho,x)^2}{d_x}.
\]
The support of P^t is contained in the graph ball of radius t; exact evaluation needs complete degrees for all endpoints in that ball, hence local peeling exposure through t+1.

- Geometry B(2r) requires exposure through 2r.
- The transport slope uses Q(2s)=P^(4s), requiring exposure through 2s+1.
- For one paired geometry/transport point, R_pair=max(2r,2s+1).
- For one local root sample reused across all preregistered scale points, R_sample=max(2r_max,2s_max+1), with maxima over the geometry and transport windows.
- The 2s+1 entry in the transport-control matrix is transport-specific, not the full paired-profile bound. No assumption r=s is made.

The cited Angel local-peeling/spatial-Markov construction supplies a literature basis for exact Type-II UIPT neighborhoods. Gwynne–Miller's Type-II result supplies an asymptotic spectral-dimension reference, not a finite-size acceptance threshold or a project measurement. The repository still does not implement the Type-II local peeling sampler, boundary/rotation-system bookkeeping, or finite-component filling.

### Resource accounting

- The 100M directed-edge-step proxy is the operation budget for the current exact S0 graph_even_returns kernel. The projected Type-II target grid exceeds it by operation-count projection; no target-scale benchmark has been run.
- The S0 preregistration specifies a general 512 MiB process envelope.
- The separate code-level 512 MiB estimated-memory guard belongs to SelfInclusiveKernel, not the Type-II graph_even_returns path.
- The 1.49 GiB static CSR estimate is for Type-III simple-graph storage only. It is not a Type-II memory measurement or failure; Type-II target-scale memory remains unbenchmarked.

### Branch and dependency reconciliation

Twenty-four Issue-37-related branches were reconciled against post-merge main. No required unintegrated implementation or cherry-pick was found. Branches with apparent ahead commits were stale/divergent history or older content: the calibration-power branch has older documentation; the spatial-reference and Poisson-slab branches have older code/tests than main; self-inclusive and witness-side-censor code/test blobs match main; the two-channel branch is the already integrated PR #99 head. UIPT-feasibility/local-sampler-review and the remaining S1/S1b/SE-audit branches are behind main. The open-PR count is zero; Issue #37 remains the only open issue.

### Current scientific status and next dependencies

**Issue #37 remains UNDECIDABLE.** No target maps, target seeds, target simulations, S2 authorization, or scientific acceptance result were produced. The calibration/power memo remains design-only, not a preregistration or run authorization.

Next research dependencies:
1. Implement and validate the exact Type-II local peeling sampler, including boundary order, rotation system, parallel-edge multiplicity, finite-component filling, and exact small-map controls.
2. Freeze separate geometry and transport windows, root law, boundary/finite-size controls, map-level covariance, effect margins from controls, and joint graph-level power before any target run.
3. Benchmark Type-II target-scale memory and operation cost using the actual multiplicity-preserving local sampler; do not infer a Type-II memory failure from the Type-III 1.49 GiB projection.
4. Continue causal-set finite-region, witness, and side-boundary validation; no S2 work is authorized.

No deployments, paid APIs, Lightsail access, or EatSleepFeel changes were performed.


## Research Director handoff — PR #100 integrated; paired UIPT radius correction in PR #101 (2026-11-28T00:43:24Z)

**Main immediately after PR #100 merge:** `a1d68055cc8284fcd36775532ecaf92dd669a1a0` (squash merge of PR #100; reviewed PR head `450a3a6cbe2b4d7df82c2eb1bec56dccc85d1f3b`). Base before merge: `8a7754204a847b20f1ab0d188d871c5e673dfcba`. The merge tree equals the reviewed PR-head tree.

### Integration and exact-head validation

- PR #100, [calibration and graph-level power design](https://github.com/shaden7/emergence-lab/pull/100), is merged. Later-pass review [#6094676690](https://github.com/shaden7/emergence-lab/pull/100#pullrequestreview-6094676690) returned PASS for the power/calibration design. This was AI-mediated review in a later session, not external human peer review.
- Exact-head push CI [#46088461779](https://github.com/shaden7/emergence-lab/actions/runs/46088461779) and PR CI [#46088466255](https://github.com/shaden7/emergence-lab/actions/runs/46088466255) both completed-success on `450a3a6...`: 1,115 tests + 65 subtests.
- Post-merge Main CI [#46088963554](https://github.com/shaden7/emergence-lab/actions/runs/46088963554) completed-success on `a1d68055...`: 1,115 tests + 65 subtests.
- Push artifact [#15240226840](https://github.com/shaden7/emergence-lab/actions/runs/46088461779/artifacts/15240226840): 55 entries, 12 manifests, 371,763 bytes, SHA-256 `77619ed6d20d49a67e2da1bb96d79fb1264e555ec587c094592b1c653dfe7c2c` (GitHub digest matched); all 12 manifests pin the exact PR head.
- PR artifact [#15240142192](https://github.com/shaden7/emergence-lab/actions/runs/46088466255/artifacts/15240142192): 55 entries, 12 manifests, 371,793 bytes, SHA-256 `a31c1074b988b0a15369290ed46e9cce0f3836bbcc1b2ae0887421d2b81da169` (GitHub digest matched); all manifests pin the verified synthetic merge candidate whose parents are base and PR head.
- Main artifact [#15240821088](https://github.com/shaden7/emergence-lab/actions/runs/46088963554/artifacts/15240821088): 55 entries, 12 manifests, 371,435 bytes, SHA-256 `b8a38164f8c3f46478acfb36e87595793da89e4a7eea10feef58bcf968134753` (GitHub digest matched); all 12 manifests pin Main merge commit `a1d68055...`.
- Pilot B result/CSV repeats and D1 result/ball-count CSV repeats are byte-identical across the checked artifacts. The exact4 holdout passes its finite 4x4 checks, but does not establish infinite-size critical behaviour.

### Method and post-merge correction

PR #100 defines the four model-by-observable cells, independent map/sprinkling units, paired within-realization covariance, independent model ensembles, a four-component intersection-union test, control-derived false-flow margins, a design-alternative vector `Delta* < -delta` (power is not evaluated at the null boundary), and a 95%-per-cell / 80%-joint-power fallback. The later preregistration must still freeze margin construction/uncertainty, `sigma_U` coverage, the design alternatives, windows and actual sample sizes. No numeric sample size is asserted.

A deeper post-merge audit found that the `2s+1` locality requirement is sufficient for the **UIPT transport dyadic slope** but not necessarily for the **paired geometry/transport profile**: the UIPT geometry estimator uses `B(2r)), requiring radius `2r`. Since geometry radius `r` and transport half-time `s` are distinct axes, the common local sample must expose at least `max(2r, 2s+1)`. This was not captured in the PR #100 review. The correction is proposed in [PR #101](https://github.com/shaden7/emergence-lab/pull/101); it changes three documentation files and contains no code/configuration changes. The branch has been rebased onto current Main `1523f56acbc52efcf91ca6786671a5bc96fcd9c9`; current PR head is `6e1736bf5820e83e358fb15f04737dc5d9e9bdd5`. Exact-head push/PR CI are in progress and a later-pass review is pending.

Resource scope is now explicit: the 100M limit is the existing directed-edge-step operation proxy; the 512 MiB guard belongs to the self-inclusive kernel; the 1.49 GiB CSR figure is a Type-III proxy, not a measured Type-II sampler budget.

### Engineering evidence and limits

- S1 P0a–P0d engineering gates pass; maximum observed P0a absolute error is approximately `1.491e-13`.
- CS0 remains `ENGINEERING_ONLY`; its miniature G2 is false, `study_authorized=false`, `scientific_acceptance=false`, and aggregate caps are not enforced.
- S1b is PARTIAL and the SE audit is BLOCKED because control checks are explicitly skipped in engineering-only mode; these are not target-study failures or passes.
- M4, paired burn-in, finite-size/J0, L32, and other optional study gates are skipped, not passed.
- Containment evidence is from non-Lightsail GitHub-hosted runners with loopback-only networking; no shared Lightsail/EatSleepFeel resource was used.

### Current project status

- Open PRs: **1** (#101). Open Issue: **#37**.
- Issue #37 remains **UNDECIDABLE**. The two-channel criterion is a proposed sufficient operationalization, not an amendment to the owner-authored issue body.
- No Issue-37 target seeds, target maps, target simulations, S2 authorization, or scientific acceptance result.
- Remaining dependencies: later-pass review and exact-head CI for PR #101; non-gated variance/cost pilot and preregistration; Type-II local peeling with rotation-system/boundary order and finite-component filling; complete causal-set antichain/future-boundary/root/pair-fraction contract and scalable suspended-volume path.
- No deployments, paid APIs, production changes, or Lightsail/EatSleepFeel access.

## Research Director handoff — PR #99 integrated; two-channel proposal and finite-region status aligned (2026-11-27T22:34:09.327Z)

**Main HEAD:** `d45e25ff0e9ad959d414b6f257624d9336dd7eb0` (squash merge of [PR #99](https://github.com/shaden7/emergence-lab/pull/99)); expected PR head `9df84a2920a08fbadf8b2c4b89e1b2c217eb84de`. Previous Main: `b7afe9e1998320a65ffb1ec73ed2165c247117f8`. The merge tree exactly matches the reviewed PR-head tree and the synthetic merge-candidate tree.

### PR #99 — later-pass review and integration

PR #99 changed only three documentation files: the joint geometry/transport profile, the research plan, and the causal-set finite-region audit. It changed no code, configuration, seed inventory, target data, or deployment behavior. The [separate later-pass review #6093954424](https://github.com/shaden7/emergence-lab/pull/99#pullrequestreview-6093954424) returned **PASS for documentation integration**. It is an AI-mediated review by a later session of the same model family, not external peer review or a human approval. The PR was squash-merged with the expected-head guard; merge commit is `d45e25f...`. Main now has **0 open PRs**; Issue #37 remains open.

Exact-head CI and artifact provenance:
- Push CI [46071048741](https://github.com/shaden7/emergence-lab/actions/runs/46071048741): completed-success on `9df84a2...`; 1,115 tests and 65 subtests passed.
- PR CI [46071058218](https://github.com/shaden7/emergence-lab/actions/runs/46071058218): completed-success on the same exact head; 1,115 tests and 65 subtests passed.
- Push artifact [15233152157](https://github.com/shaden7/emergence-lab/actions/runs/46071048741/artifacts/15233152157): 55 entries, 12 `manifest.json` files, 371,798 bytes; SHA-256 `d69decfa8ec477f890acb6d885d4647912c213ac2daa7fae7d26311ce48ca20b`. All 12 manifests pin the exact PR head.
- PR artifact [15232818296](https://github.com/shaden7/emergence-lab/actions/runs/46071058218/artifacts/15232818296): 55 entries, 12 manifests, 371,597 bytes; SHA-256 `77e4a86a734ddf045d1a7dddebc2f83726708f6283739c19b955123c4f257ebd`. All 12 manifests pin synthetic merge candidate `af467368...`.
- Post-merge Main CI [46076848502](https://github.com/shaden7/emergence-lab/actions/runs/46076848502): completed-success on exact Main `d45e25f...`; 1,115 tests + 65 subtests passed in 127.83 s. All applicable engineering/control steps passed. The preregistered M4, paired burn-in, phase-0 finite-size/J=0, L32, 4x4 burn-in, many-batch coverage and finite-size gates were skipped, not passed.
- Main artifact [15236180476](https://github.com/shaden7/emergence-lab/actions/runs/46076848502/artifacts/15236180476): 55 files, 12 manifests, 371,754 bytes; SHA-256 `c7e015517691ed2eb8e332d08613b79dddfce0c2479a35ddbc94a47302253b90`. Downloaded and inspected; all 12 manifests pin exact Main `d45e25f...`. Pilot B dev `result.json`/`rows.csv` and D1 `result.json`/`ball_counts.csv` are byte-identical within repeat pairs; S1 engineering numeric CSVs match, while report/timing metadata differ.

### Engineering observations from the post-merge Main workflow

These are CI/control outputs, **not Issue-37 target measurements**:
- CS0 miniature engineering pipeline: 40 rows; G0 rows = true, G1 = true, G2 = false, G3 = true; verdict `ENGINEERING_ONLY`, `scientific_acceptance=false`, `study_authorized=false`, `aggregate_caps_enforced=false`. The failed G2 remains an engineering/calibration limitation, not a physical result.
- S1 P0a–P0d engineering gates all passed. Maximum observed P0a absolute errors: (1.942890293094024\times10^{-15}) (case 5), (9.71445146547012\times10^{-15}) (case 6), and (1.4910295220715852\times10^{-13}) (case 7); Python 3.12.16 / NumPy 2.5.5. The S1 orchestration smoke returned `NO-GO (scoped)`, (h=null), (T=128); this is not a target-scale estimate or a scientific acceptance.
- Exact 4x4 reference holdout, Pilot A N5 measurement-noise stress, Pilot B development repeat and D1 lattice exactness repeat passed. Pilot B is `phase=dev`; S1b and SE-audit manifests have empty seed lists. No Issue-37 target seeds/maps or S2 were drawn.

### Issue #37 — current operational interpretation (proposal, not owner amendment)

The merged joint-profile note treats (d_H) (volume growth / geometry) and (d_s) (return probability / transport) as **distinct, separately calibrated observables**, not two estimates of one scalar. This matches the repository's adopted distinction between D2 ball growth and the S1 spectral observable; the random-tree calibration example itself has different Hausdorff and spectral limits. The full **ROBUST** label now has a proposed conservative sufficient rule: both channels must show the same predeclared qualitative UV decrease relative to their own admissible IR references in both model classes, with separate controls and graph/map-level uncertainty. A (d_s)-only result is transport-channel-specific; disagreement alone is not an **ARTIFACT** finding. Report paired covariance when the channels share a realization and do not invent a cross-model scale map.

This is a proposal integrated into project documentation, **not an amendment to Issue #37's body and not yet a scientific acceptance decision**. The causal-set (d_H) channel is explicitly a kinematical geometry control built on the assumed (2+1)-Minkowski background, not an independent derivation of spatial dimension. Type-II UIPT asymptotic ((d_H,d_s)=(4,2)) are literature anchors, not finite-scale project measurements. Issue #37 remains **UNDECIDABLE**.

### Branch/dependency reconciliation

Compared the Issue-37 and adjacent CS0 dependency branches with current Main. The older spatial-reference, Poisson-slab, self-inclusive and witness branches are divergent because of squash history and subsequent Main fixes; their remaining content is older or already represented. The non-transitive-order rejection test is present on Main. The older CS0 preregistration, exact-reference, container-engineering and supervisor branches likewise contain no required unintegrated implementation: Main has the current exact-reference files, bounded artifact writer, supervisor parent-death guard and regression tests. UIPT feasibility/local-sampler, causal-map, estimator-bridge and spectral/S1 branches are behind Main. No cherry-pick is warranted; no open PR remains.

### Next discriminating work and limits

1. Keep the two-channel rule explicitly **proposed** until it is frozen in a reviewed preregistration; do not silently alter the owner-authored Issue #37 body.
2. Design the smallest calibration/power preregistration for (d_H) and (d_s): separate model-specific scale axes and IR anchors, known-answer controls/nulls, graph/sprinkling-level independent replicates, paired covariance, finite-size/window and boundary/root controls, and an enforceable CPU/RSS/wall/output budget.
3. Before any target run, complete the causal-set finite-region contract (future boundary, central root, minimum retained-pair fraction, antichain generation and scalable bitset/CSR validation) and the Type-II UIPT peeling implementation (cyclic boundary order, finite-component filling, root-edge/vertex law). Current exact causal-set oracle remains (N\leq256); target-size UIPT projection still exceeds the documented 100M-operation / 512 MiB limits.
4. No target seeds, target maps, S2, deployment, paid APIs, Lightsail or EatSleepFeel operation occurred in this iteration.

This handoff supersedes the immediately following PR-98 handoff's older description of (d_s) as the primary cross-model test with (d_H) only a companion; that earlier text remains below as historical context.

---

## Research Director handoff — PR #98 integrated; recovery and Issue #37 criteria audit (2026-11-27T20:26:41Z)

**Main code commit:** `c38d89c3127cea6cc9563870f5b5cd33276ff868` (squash merge of [PR #98](https://github.com/shaden7/emergence-lab/pull/98)); expected PR head `7542fdfac1df56fa891aef9bfaaed9f78c932847`. Previous Main was `2c545636a664ce7605d4aa5b018c8c8aac0adadd` (PR #97).

### Recovery and repository audit

The previous Director lease (`rd-gpt6-20261127T172040Z-0c61c77ccc99d389`) expired at `2026-11-27T19:43:22.535Z`. This session acquired the now-expired lease by expected-HEAD CAS from lock HEAD `aa9df3809daa63d7c99e2d1431504c7094374923`, then read back and verified its own owner/lease ID and the canonical lock tree containing only root `lease.json`. No predecessor lease was inherited.

At recovery: **0 open PRs**, Issue #37 is the only open issue, and no queued/in-progress jobs were present among the latest 100 Actions runs. The latest code merge and all its exact-head / post-merge runs are complete-success.

Relevant branch reconciliation against Main:
- `research/issue37-causal-set-estimator-bridge-20261126`, `research/issue37-causal-map-screen-20261126`, `research/issue37-uipt-feasibility-20261126`, `research/uipt-local-sampler-review-20261126`, `research/type-ii-multigraph-s0-20261126`, and `research/issue37-joint-profile-20261127` have zero commits ahead of Main.
- The historical Poisson-slab and spatial-reference branches are divergent because their feature commits were squash-integrated and later amended by PR #98. Their remaining blob differences are older versions of files now present on Main; no unintegrated implementation was found and no cherry-pick is warranted.
- No queued or running workflow was cancelled or rerun.

### PR #98 — integrated engineering result

PR #98 added complete tied minimum-common-future witness enumeration and a project-defined spatial-side censor for the explicit rectangular (2+1)-Minkowski slab. It retains a pair iff at least one *global* minimum-volume witness is side-safe. A safe higher-volume candidate cannot rescue an unsafe global minimum. Equality (m(c)=t_c) is retained because the strict timelike past cone is open.

The earlier complex-input defect is fixed in Main: `_real_binary64_coordinates` rejects complex dtypes and object arrays containing complex scalars before `float64` conversion. Regression tests cover both public coordinate APIs and both input forms. The exact finite rule and tangent case have deterministic fixtures. This is an AI-mediated later-pass engineering review, not external scientific peer review: [review #6091690473](https://github.com/shaden7/emergence-lab/pull/98#pullrequestreview-6091690473).

Validation on exact PR head `7542fdf...` and merged Main:
- Push CI [46043255333](https://github.com/shaden7/emergence-lab/actions/runs/46043255333): completed-success; review record reports 1,115 tests + 65 subtests.
- PR CI [46043259225](https://github.com/shaden7/emergence-lab/actions/runs/46043259225): completed-success; review record reports 1,115 tests + 65 subtests.
- Post-merge Main CI [46044173530](https://github.com/shaden7/emergence-lab/actions/runs/46044173530): completed-success on exact Main `c38d89c...`; every job step completed successfully except the preregistered study gates, which were correctly skipped.

Post-merge artifact [15221363606](https://github.com/shaden7/emergence-lab/actions/runs/46044173530/artifacts/15221363606): 55 entries, 12 JSON manifests, 371,833 bytes; SHA-256 `a7f92a80810f7ec1dee891c2c726b0dfad8b84b712c741c2554064d3728d07eb`. The archive was downloaded and inspected in this session. All 12 manifests pin Main `c38d89c...`. Pilot B `result.json` / `rows.csv` and D1 `result.json` / `ball_counts.csv` are byte-identical within their respective repeat pairs.

The artifact remains engineering/calibration-only: CS0 reports `mode=engineering` and `study_authorized=false`; Pilot B is `phase=dev`; S1b and SE-audit manifests contain empty seed lists. Optional M4, finite-size and other preregistered study gates were skipped. These are engineering/provenance observations, not Issue-37 target measurements.

### Integrated geometry dependency chain

- PR #95: separate self-inclusive disconnected reversible-walk kernel.
- PR #96: bounded exact order-theoretic ESV spatial-geometry oracle ((N\leq256)).
- PR #97: explicit project-owned rectangular (2+1)-Minkowski slab with an unconditioned Poisson count draw using (
ho\,\mathrm{Vol}(M)), exact strict order on represented binary64 coordinates, and a 256-element cap.
- PR #98: tied-witness enumeration and spatial-side censor before Dijkstra path minimization.

The PR #98 censor corrects only spatial side clipping. Still absent or uncalibrated: scalable bitset/CSR suspended-volume calculation; SWB/SIL acceleration against unrestricted Dijkstra; stochastic minimal-antichain generation and its boundary hugging; future-boundary convention; central-root selection; uncensored-pair fraction; continuum-distance error; discrete-asymptotic-silence and mesoscopic windows; and spatial-neighbour / (d_H^{\mathrm{eff}}) calibration. The dense oracle is not a production-scale solver and the slab is not an exact reconstruction of the paper's underspecified finite 3D coordinate patch.

### Issue #37 acceptance criterion — interpretation remains open

The issue body requires the same scale-dependent behaviour in at least two model classes and at least two independently calibrated estimators. It does **not** explicitly say that both estimators must estimate one identical scalar. However, (d_H) and (d_s) are different exponents and must never be described as two estimates of one (D). PR #94's joint ((d_H,d_s)) proposal is a vector profile; its current primary cross-model test is the (d_s) transport trend, with (d_H) as a companion. A (d_s)-only result would support at most a *transport-channel-specific* statement, not full two-channel robustness.

Conservative operational recommendation (not yet an amendment or acceptance decision): calibrate both geometry and transport channels separately on known-answer controls in each model class; preregister within-model scale-flow statistics relative to each model's own admissible IR anchor; report paired covariance where both channels share a realization; and require the same predeclared qualitative UV trend in both channels and both model classes for the full **ROBUST** label. If only (d_s) exhibits the trend, report it narrowly as transport-channel robustness; if channels disagree, treat that as estimator/observable dependence; if power or scale windows are inadequate, retain **UNDECIDABLE**. Do not compare raw (d_H) and (d_s) values or assume a one-to-one conversion between causal-set and UIPT scales.

No target seeds, target maps, S2, scientific acceptance, deployment, paid APIs, Lightsail or EatSleepFeel operation occurred.

**Next single informative step:** settle and freeze the two-channel versus transport-only acceptance rule on Issue #37 before any target seed or map is drawn. Then design the smallest calibration/power experiment that can falsify the selected rule under the existing CPU/memory ceilings.

---

## Research Director handoff — PR #96 spatial reference integrated (2026-11-27T09:46:23.282Z)

**Main code commit:** `25e77cc3f99bd406f6070c91858ee52111fe4914` (squash merge of [PR #96](https://github.com/shaden7/emergence-lab/pull/96)); expected PR head `26d6017755e93264c39ce72b54bfa4af888e7777`. The merge used an expected-head guard. Main branch metadata reported `protected=false`; no branch-protection bypass was attempted.

### Review, CI and artifact provenance

- Later-pass review recorded on [PR #96](https://github.com/shaden7/emergence-lab/pull/96#issuecomment-7214909464): **PASS for engineering integration only**. AI-mediated later-pass review, not external peer review.
- Exact-head push CI [#45962509336](https://github.com/shaden7/emergence-lab/actions/runs/45962509336): success, 1,075 tests + 65 subtests.
- Exact-head PR CI [#45962516916](https://github.com/shaden7/emergence-lab/actions/runs/45962516916): success, 1,075 tests + 65 subtests.
- Post-merge Main CI [#45975377856](https://github.com/shaden7/emergence-lab/actions/runs/45975377856): success, 1,075 tests + 65 subtests; pytest 149.13 s.
- Base Main CI [#45960740195](https://github.com/shaden7/emergence-lab/actions/runs/45960740195): success, 1,060 tests + 65 subtests.
- Post-merge artifact [15187206642](https://github.com/shaden7/emergence-lab/actions/runs/45975377856/artifacts/15187206642): 55 files, 12 manifests, 371,694 bytes, SHA-256 `66c05229bd1bf7d0608c4e9902f585c71af8a384737794ff7a2473ed245e2a14`. Downloaded and inspected; all 12 manifests pin exact Main commit `25e77cc...`. Within-run Pilot B and D1 repeat outputs are byte-identical.

The same post-merge workflow passed its engineering containment checks: CS0 host class `non-lightsail`; CPU/memory/PID cgroups and timeout/OOM probes passed and all probe containers were removed. S1b/SE-audit attest `non-lightsail`, loopback-only networking, bounded memory/CPU, clean exit and watchdog success; full modes were refused without the once-only marker. This is evidence about the CI runner and containment harness, not a deployment or target experiment.

### Integrated geometry reference

PR #96 adds `src/emergence_lab/causal_set_spatial.py`, 15 deterministic tests and the design note. It implements the bounded dense strict-order oracle (`N <= 256`): initial antichain validation, exclusive suspended volumes, minimum-common-future predistances with (zeta_3=pi/3), and the full Eq. (31) path minimum by Dijkstra with strict (widetilde d < d_m). It is not a production-scale solver, sprinkling generator or continuum-convergence result.

### Composition contract with PR #95

ESV 2019 Eq. (8) defines the diffusion-neighbour set by (d(e,e') le d_c), including (e) itself. The [PR #95 self-inclusive kernel](https://github.com/shaden7/emergence-lab/pull/95) accepts a loop-free simple undirected unweighted graph and adds exactly one self-choice. Therefore the future graph builder must create **off-diagonal** edges using the inclusive (d le d_c) rule, leave the input diagonal clear, and let the kernel add the single self-loop. Keep the two scales distinct: (d_m) uses the strict (widetilde d < d_m) rule inside spatial path construction; (d_c) uses the inclusive (d le d_c) rule for diffusion neighbours.

### Evidence classification and remaining dependencies

- **Mathematical facts / definitions:** the finite-poset antichain and shortest-path properties; ESV's exclusive suspended-volume construction and (d_m) path metric; ESV 2019's inclusive (d_c) neighbourhood and self-choice.
- **Numerical observations:** CI test counts, artifact digest/manifest pins and engineering gate outputs above. These are engineering observations only.
- **Published numerical reference (not a project result):** ESV Appendix A reports (L_t=L_x=L_y=60), realized (N=75{,}510), and (|A|=1{,}571) for its flat 2+1-dimensional example. Do not treat the realized (N) as the Poisson mean; the mean is (
ho,mathrm{Vol}(M)) and requires the exact finite-region geometry.
- **Hypotheses not tested here:** that a chosen finite-region generator yields an antichain hugging the intended continuum boundary, that the distance converges to the continuum metric, or that a UV dimensional trend is robust.
- **Not proved / not established:** no new theorem about continuum emergence, no continuum-limit convergence, no Issue-37 cross-model result.

Next: recover and freeze the exact finite 2+1 Minkowski region and boundary/censoring conventions; implement an **unconditioned Poisson** count law with mean from the exact region volume; validate small samples against this oracle; then build a scalable bitset/CSR and SWB/SIL path implementation checked against unrestricted Dijkstra. Only after geometry and neighbour calibration should the PR #95 kernel be connected. Issue #37 remains **UNDECIDABLE**; no Issue-37 target seeds/maps, S2 or scientific acceptance are authorized.

---

## Research Director handoff — PR #95 self-inclusive kernel integration (2026-11-27T05:42:45Z)

**Main code commit:** `b153fd3373b8599cdf691ddf477645d42e023e0b` (squash merge of PR #95). **Previous Main:** `23725d74e5ff2ffbfeba223cf750c8436d558a16`. **PR head:** `c00ef9ea3b6ee05df3c34f065a235ba21fab18bb`.

### Recovery and repository audit

The prior lease owner `rd-gpt6-20261127T022438Z-m0g3dl46pd` had expired at 2026-11-27T04:42:23Z. This session acquired the lease by expected-HEAD CAS at 05:22:58Z, verified the resulting owner/lease ID, and verified that the coordination tree contains only root `lease.json`. The current lease is released separately at session exit.

At entry there were no open PRs and Issue #37 was the only open issue. Eighteen Issue-37 branches were compared with Main: the 17 historical branches had no unique commit ahead of Main; no cherry-pick or recovery merge was warranted. PR #95 was the only new work item and is now integrated. Open PR count after merge: zero.

### PR #95 — separate self-inclusive kernel

[PR #95](https://github.com/shaden7/emergence-lab/pull/95) added only:

- `src/emergence_lab/spectral_self_inclusive.py`
- `tests/test_spectral_self_inclusive.py`

The PR head `c00ef9ea3b6ee05df3c34f065a235ba21fab18bb` was merged by squash with the expected-head guard, producing Main commit `b153fd3373b8599cdf691ddf477645d42e023e0b`. The merge changed two files (333 additions, no deletions); the existing loop-free S0 path was not modified.

The author-session review was recorded as COMMENTED / PASS on the exact head ([review](https://github.com/shaden7/emergence-lab/pull/95#pullrequestreview-6083931425)). This was a same-session critical review, not an independent later-pass or external scientific peer review.

### Exact-head, PR and post-merge CI

- Exact-head push CI [45946252297](https://github.com/shaden7/emergence-lab/actions/runs/45946252297): completed-success on `c00ef9ea3b6ee05df3c34f065a235ba21fab18bb`; **1,060 tests + 65 subtests in 150.26 s**.
- PR CI [45946259936](https://github.com/shaden7/emergence-lab/actions/runs/45946259936): completed-success; **1,060 tests + 65 subtests in 97.97 s**. Its artifact manifests pin synthetic merge candidate `4a0b5afa3afe7e860c9fde39ea442e322e01ee8a`.
- Post-merge Main CI [45947053798](https://github.com/shaden7/emergence-lab/actions/runs/45947053798): completed-success on exact Main commit `b153fd3373b8599cdf691ddf477645d42e023e0b); **1,060 tests + 65 subtests in 97.70 s**. CS0 miniature and container containment, S1b/SE-audit containment, commit-pinned smoke, Exact4, Pilot A, Pilot B development, D1 G0/G1 and S1 P0/orchestration engineering smokes all completed-success.

### Artifact provenance and scope

The PR-head, PR merge-ref and post-merge Main archives were downloaded and inspected:

- Push artifact [15174907952](https://github.com/shaden7/emergence-lab/actions/runs/45946252297/artifacts/15174907952): 55 files, 371,684 bytes; SHA-256 `54b2ef9bfc576365044298018f967849c739ae6d957c4d9fc50a6d254d4ed78c`. All 12 manifests pin PR head `c00ef9ea3b6ee05df3c34f065a235ba21fab18bb`.
- PR artifact [15174798891](https://github.com/shaden7/emergence-lab/actions/runs/45946259936/artifacts/15174798891): 55 files, 371,505 bytes; SHA-256 `8c16c23bb5a865756b26bca2b12c5c8dc9b108d21816e5d880b0effe77eb3772`. All 12 manifests pin synthetic merge candidate `4a0b5afa3afe7e860c9fde39ea442e322e01ee8a`.
- Post-merge Main artifact [15175685573](https://github.com/shaden7/emergence-lab/actions/runs/45947053798/artifacts/15175685573): 55 files, 371,546 bytes; SHA-256 `8ac33c28e37484dc597ad7411e1899e53f5479100a562c30fc9cf9d5a82a64a7`. All 12 manifests, including the aggregate root manifest, pin Main `b153fd3373b8599cdf691ddf477645d42e023e0b`.

The CS0 smoke output remains `mode=engineering`, `report_verdict=ENGINEERING_ONLY`, `study_authorized=false`, `aggregate_caps_enforced=false`, with 40 engineering rows. No Issue-37 target maps or target seeds were run. These artifacts are CI engineering/calibration evidence, not new Issue-37 measurements.

### Kernel contract and validation

The new `SelfInclusiveKernel` accepts a simple, undirected, unweighted, loop-free `Graph`; it rejects `MultiGraph` rather than silently treating edge multiplicity as neighbour-set cardinality. It adds exactly one self-choice per vertex and implements the row-stochastic transition

`P = D^{-1}(A + I)`, with `k_v = deg_A(v) + 1`.

It returns full-step `P^s[v,v]` (odd and even times), supports disconnected components and singleton traps, and exposes the component-local stationary floor `k_v / sum_{x in C(v)} k_x`. The stationary law follows by detailed balance; singleton components have return and floor equal to one. The operation budget counts transition nonzeros per full step. The memory budget is a conservative pre-allocation software estimate, explicitly not an OS-enforced RSS limit.

The deterministic controls compare every source against dense matrix powers on connected, disconnected, and singleton fixtures; they also test detailed balance, component isolation, singleton trapping, input immutability, malformed graph rejection, operation limits, and memory rejection before CSR allocation. These are engineering correctness checks, not a stochastic physics observation or a dimension estimate.

### Scientific decision and next step

PR #95 closes only the separate reversible-kernel abstraction dependency. It does **not** implement causal-set antichain generation, minimum-volume-common-future spatial-distance construction, or the Type-II UIPT peeling sampler. It does not implement the paper's Eq. (10) finite-difference estimator or calibrate finite-size windows.

Issue #37 remains **UNDECIDABLE**. The joint `(d_H^{eff}, d_s^{eff})` profile does not make the two exponents estimates of the same scalar and does not amend the issue's acceptance criterion. No target seeds, target maps, full CS0 study, S2 authorization, deployment, paid API, Lightsail or EatSleepFeel operation occurred.

**Next single informative step:** implement and exact-oracle-test the bounded causal-set antichain / induced spatial-distance graph construction; keep the Type-II peeling sampler as a separate dependency. Before any target run, settle the Issue-37 estimator criterion and complete graph-level power and resource gates.

---

## Research Director handoff — PR #93 artifact provenance repair and Issue #37 design audit (2026-11-27T00:43:00Z)

**Main HEAD after this handoff update:** `fce754883feddb27dfb66cd15dc0a4e651ea87e6` (this documentation commit). **PR #93 code merge commit:** `3fe672262f119209c98482ede615733fd27a6dbf`.

### Recovery and branch audit

At entry Main was `decac131e3b0fd5ca47e2dd22cb7234ad391dbe0`, there were no open PRs, and Issue #37 was the only open issue. The preceding Main CI [45911110233](https://github.com/shaden7/emergence-lab/actions/runs/45911110233) had completed-success. Twenty relevant Issue #37 branches were compared with Main: 18 had zero commits ahead. The two historical branches with unique commit IDs were not actionable integration candidates: `research/cs0-supervisor-20261106` had only an old state-handoff commit ahead, while `research/causal-set-cs0-prereg-20261106` carried an obsolete preregistration blob; its current `causal_set_mm.py` and test blobs are identical to Main. No unique implementation was cherry-picked.

### PR #93 — root artifact provenance repair

[PR #93](https://github.com/shaden7/emergence-lab/pull/93) was reviewed PASS and merged with expected head `a54a355a834e49deed4f0d07e845d18b7a9ab22d` onto base `decac131e3b0fd5ca47e2dd22cb7234ad391dbe0`, producing Main merge commit `3fe672262f119209c98482ede615733fd27a6dbf`. The merge tree exactly equals the PR synthetic merge-candidate tree, and both changed-file blob SHAs on Main match the reviewed branch.

**Root cause:** `src/emergence_lab/cli.py` already writes `os.getenv("GIT_SHA")` into the root smoke `manifest.json`; the corresponding `emergence-lab --config configs/smoke.json --output results` step in `.github/workflows/ci.yml` did not set `GIT_SHA`. PR #93 supplies `github.sha` to that step and adds a regression test that the CLI persists the supplied SHA.

**Review scope:** same-session critical review, not a separate later-pass or external peer review. Review record: [PR #93 PASS](https://github.com/shaden7/emergence-lab/pull/93#issuecomment-7206549297). The follow-up records exact-head push completion: [PR #93 CI/artifact update](https://github.com/shaden7/emergence-lab/pull/93#issuecomment-7206582977).

### Exact-head, PR and post-merge CI

- Exact-head push CI [45916832582](https://github.com/shaden7/emergence-lab/actions/runs/45916832582): completed-success on `a54a355a834e49deed4f0d07e845d18b7a9ab22d`.
- PR CI [45916855353](https://github.com/shaden7/emergence-lab/actions/runs/45916855353): completed-success; the run's candidate head is the same SHA and its synthetic merge tree equals the eventual Main merge tree.
- Post-merge Main CI [45917338419](https://github.com/shaden7/emergence-lab/actions/runs/45917338419): completed-success on exact Main merge commit `3fe672262f119209c98482ede615733fd27a6dbf`. Pytest, CS0 engineering/recheck, container containment, S1b/SE-audit containment, Exact4, Pilot A/B development, D1 G0/G1, S1 P0 and S1 orchestration engineering smokes passed. Dispatch-only coverage and finite-size gates were skipped as intended.

### Artifact provenance read-back

All three archives were downloaded and inspected; each contains 55 entries and 12 root/component manifests. Every manifest's `commit` or `code_commit` field pins the commit actually checked out by that workflow.

- Exact-head push artifact [15162622673](https://github.com/shaden7/emergence-lab/actions/runs/45916832582/artifacts/15162622673): 371,487 bytes; SHA-256 `eecd0c5a3edade9bd5da3c54256ac569c6005036f3960b3411778c4da7ccdb0b`; all 12 manifests pin candidate head `a54a355a834e49deed4f0d07e845d18b7a9ab22d`.
- PR merge-ref artifact [15162688235](https://github.com/shaden7/emergence-lab/actions/runs/45916855353/artifacts/15162688235): 371,232 bytes; SHA-256 `ff8e14e940337bd5b95ecbd8431342a861bf5964fc0bd27eb1f121a0c755b507`; all 12 manifests pin synthetic merge commit `fbefe7986725a98a482cc3a6b5da2398dee91bd7`, matching the PR merge-candidate tree.
- Post-merge Main artifact [15162574802](https://github.com/shaden7/emergence-lab/actions/runs/45917338419/artifacts/15162574802): 371,357 bytes; SHA-256 `1c88d412e5fca519ae2ce3b595952d1bddd2f2bc837282c2082bcec51ac52970`; all 12 manifests, including the aggregate root manifest, pin Main `3fe672262f119209c98482ede615733fd27a6dbf`.

The previously reported root `commit=null` gap is therefore **fixed and verified on Main**. The aggregate manifest and the Pilot B `code_commit` fields both pin the exact checked-out commit. These are engineering/calibration artifacts, not Issue #37 target data.

### Issue #37 design audit and decision

The design-only comparability issue is recorded in [Issue #37 comment](https://github.com/shaden7/emergence-lab/issues/37#issuecomment-7206565387): causal-set MM and midpoint are distinct but paired/correlated estimators of continuum (D); Type-II UIPT volume growth (d_H) and spectral return (d_s) are different exponents, not two estimates of one scalar. Do not count them as two votes for one (D). The scale variables are not directly interchangeable, and the tree-derived causal map remains a transformation control rather than an independent generator.

**Research decision:** Issue #37 remains **UNDECIDABLE**. No target seeds, target maps, new scientific measurements, full CS0 study, or S2 authorization occurred. The next step is design-only: settle whether the UIPT row is accepted as a joint geometry/transport profile or needs a second separately calibrated estimator of the same target quantity. No deployment, paid API, Lightsail, or EatSleepFeel operation occurred.

---

## Post-merge handoff — PR #92 and exact Main CI (2026-11-26T23:26:59Z)

**Main HEAD:** `8a9662e126fceb640efe11300594bacb0d6de9e4`.

[PR #92](https://github.com/shaden7/emergence-lab/pull/92), “Issue #37: document finite-volume causal-link sampling bias”, received a later-pass **PASS** on exact head `503fe8386668ee130a194200cebe9e7c1c021c92` against base `45107e899c0f6889a79cca579ef0a3f5420028db`, then merged with the expected-head guard as `8a9662e126fceb640efe11300594bacb0d6de9e4`. The merge tree exactly equals the PR synthetic merge-candidate tree. This was an AI-mediated later-pass check, not external scientific peer review. The merge changes only the causal-set estimator bridge and research plan; no code or experiment configuration changed.

### Exact-head and post-merge CI

- PR-head push CI [45906433124](https://github.com/shaden7/emergence-lab/actions/runs/45906433124) and PR CI [45906484435](https://github.com/shaden7/emergence-lab/actions/runs/45906484435) completed-success on exact head `503fe8386668ee130a194200cebe9e7c1c021c92`: respectively **1,047 tests + 65 subtests in 149.74 s** and **1,047 tests + 65 subtests in 130.99 s**.
- Post-merge Main CI [45910671491](https://github.com/shaden7/emergence-lab/actions/runs/45910671491) completed-success on exact merge commit `8a9662e126fceb640efe11300594bacb0d6de9e4`: **1,047 tests + 65 subtests in 89.40 s**. All applicable engineering containment/smoke steps passed; optional coverage and finite-size gates were skipped.
- Main artifact [15159634864](https://github.com/shaden7/emergence-lab/actions/runs/45910671491/artifacts/15159634864): 55 files, 371,075 bytes, SHA-256 `bad4023830a008de623b0e7c9e3f813e31573a70c46b158c3e7aa0b1339d8dbf`. I downloaded and inspected it. All 11 component manifests pin Main `8a9662e`; the aggregate root manifest still has `commit=null`, a known provenance gap.
- CS0 remains `mode=engineering`, `study_authorized=false`, `aggregate_caps_enforced=false`; S1b remains PARTIAL with `seeds=[]`; SE-audit remains BLOCKED with `seeds=[]`; S1 P0a–P0d pass, while S1 orchestration remains `NO-GO (scoped)`. No Issue #37 target seeds/samples, full CS0 study, or S2 authorization occurred.

### Scientific source audit and limitations

Boguña & Krioukov, [arXiv:2610.03247](https://arxiv.org/abs/2610.03247), v1, was checked against the PDF, especially Sections II–V and VII. Equations (9)–(11) define the sigma-finite link-intensity measure and its normalized proper-time profile per unit hyperbolic volume; they do not define a uniform probability law over the infinite link set. Equations (15)–(20) give the constant-time-cone cutoff and the distinct large-cone normalized profile for spatial dimension d>1, while d=1 converges only logarithmically. Equations (21)–(23) give the product-window profile and its preferred-frame caveat.

The paper's exact-link numerical demonstration uses one reported parameter point, rho=128000 and T=1, with 5,000 / 400 / 250 independent sprinklings in 1+1, 2+1, and 3+1 dimensions. It checks the finite-cone and product-window predictions at those settings; it is **not** a numerical multi-parameter test of the proposed double-scaling limit. The analytic derivation and finite-parameter numerical verification must remain separate evidence classes.

The result concerns link proper-time statistics. It is not a spectral-dimension theorem, does not derive a bias in the causal-walker meeting exponent d_cs, and does not directly alter the relation-count MM or midpoint-scaling estimators. Any full-Hasse or forward-link diffusion proposal must specify its finite-volume exhaustion / regulator as part of the estimator and test sensitivity to alternative regularizations before claiming an intrinsic infinite-volume operator.

### Decision and next action

Issue #37 remains **UNDECIDABLE**. The Type-II UIPT and causal-set routes remain design candidates, not target experiments. The next design-only comparison should pair non-link causal-set observables (MM and a separately calibrated midpoint statistic) with a genuinely distinct map-family observable pair (volume growth and spectral return), while preserving the model-family independence criterion. Do not treat Pair-Collision as an independent dimension estimator; do not start a full-Hasse walk without a frozen regulator; do not draw target seeds or authorize S2. No deployment, paid API, Lightsail, or EatSleepFeel operation occurred.

---

## Post-merge handoff — PR #91 and exact Main CI (2026-11-26T22:39:42Z)

**Main HEAD:** `bfbac716a8bb651ec5fd61db9e8fc859f0591687`.

[PR #91](https://github.com/shaden7/emergence-lab/pull/91) was merged with expected head `82abccfe5712674c9813f83b4034319143c31695` onto base `cf08d9f0ee7843b03d9c01dd3e4748a0f473b22a`, producing the Main merge commit above. The later-pass documentation/scientific review was **PASS** ([review record](https://github.com/shaden7/emergence-lab/pull/91#issuecomment-7204804039)). Post-merge verification confirmed that all three changed-file blob SHAs on Main exactly match the reviewed PR branch.

### Exact-head and post-merge CI

- PR-head push CI [45905041107](https://github.com/shaden7/emergence-lab/actions/runs/45905041107) and PR CI [45905046073](https://github.com/shaden7/emergence-lab/actions/runs/45905046073): both completed-success on exact head `82abccfe5712674c9813f83b4034319143c31695`.
- Push CI log: **1,047 tests and 65 subtests passed in 151.80 seconds**. The PR workflow also completed-success; all applicable engineering smoke steps passed.
- Post-merge Main CI [45905716759](https://github.com/shaden7/emergence-lab/actions/runs/45905716759): completed-success on exact merge commit `bfbac716a8bb651ec5fd61db9e8fc859f0591687`; **1,047 tests and 65 subtests passed in 127.51 seconds**.

### Artifact provenance

- Exact-head push artifact [15157148974](https://github.com/shaden7/emergence-lab/actions/runs/45905041107/artifacts/15157148974): 55 files, 371,555 bytes, SHA-256 `2aa7ea1338a91d42c385d18a3f34b47e5166484499a514d0c854ddc980ed2f82`; component manifests pin the PR head.
- PR merge-ref artifact [15157208675](https://github.com/shaden7/emergence-lab/actions/runs/45905046073/artifacts/15157208675): 55 files, 371,241 bytes, SHA-256 `703afed2f025eef84077127eb1ce85df498d7658998968a0253796b6b9ee1859`; component manifests pin synthetic merge commit `93c41d4c0764f3c8ad934f4dc628a14a852a77ce`.
- Post-merge Main artifact [15158162605](https://github.com/shaden7/emergence-lab/actions/runs/45905716759/artifacts/15158162605): 55 files, 371,290 bytes, SHA-256 `f910b1d062e441ee2dbacb9f521bb23ddd6dcece68ffabfcaa601ff928f1e96a`; component manifests pin Main `bfbac716a8bb651ec5fd61db9e8fc859f0591687`.

In all three archives, the aggregate root manifest still has `commit=null`; the component manifests carry the relevant commit pins. This remains a known provenance gap. The artifacts are engineering-only: CS0 has `study_authorized=false` and `aggregate_caps_enforced=false`; S1b remains PARTIAL with `seeds=[]`; SE-audit remains BLOCKED with `seeds=[]`; S1 orchestration remains `NO-GO (scoped)`. Optional coverage and finite-size gates were skipped. No Issue #37 target seeds, target maps, target pilot, S2 run, or scientific acceptance occurred.

**Research decision remains:** Issue #37 **UNDECIDABLE**. PR #91 corrects the literature status of the Type-II UIPT local sampler and bounds the Pair-Collision estimator correctly; the sampler still lacks a repository implementation, and Pair-Collision remains the same spectral observable rather than an independent estimator family. No deployment, paid API, Lightsail, or EatSleepFeel operation occurred.

---

## Research Director session — recovery audit, PR #90 later-pass review, and Type-II UIPT sampler correction (2026-11-26T21:38:39Z)

**Recovery audit:** The preceding lease owner was rd-gpt6-20261126T182429Z-qdt5vdue; its lease expired at 20:49 UTC. This session acquired the expired lease by expected-HEAD CAS and verified owner/leaseId before research-side writes. At entry Main was cf08d9f0ee7843b03d9c01dd3e4748a0f473b22a, open PRs were 0, Issue #37 was the only open issue, and no workflow runs were queued or in progress. Sixteen relevant Issue-37 branches were compared with Main: all had 0 commits ahead; the Type-II multigraph branch was 3 behind, UIPT feasibility 28 behind, causal-map screen 22 behind, causal-set bridge 13 behind, and the remaining historical spectral / comparison branches 172–279 behind. No unique commit required cherry-picking. No abandoned target run or unmerged partial research write was found.

### Later-pass review of PR #90

PR #90 was reviewed on its exact head 80d246add91d6056de767921fce527511a67623c, base 1eb13abf2c19f38d22ce67374e1dc9636b757b4a, merge commit 2af8c7a80232fc1910b73017f34826c8725a5ff6. The merge tree is identical to the reviewed candidate tree. The later-pass decision is **PASS** for the small-graph multiplicity-preserving S0 implementation; review record: https://github.com/shaden7/emergence-lab/pull/90#issuecomment-7203854757.

The review verified endpoint canonicalization, preservation of repeated half-edges, multiplicity-aware degrees, loop / endpoint validation, aggregate symmetry checks, post-row-scaling duplicate coalescing, and operation-budget accounting against the uncollapsed half-edge count. Dense-oracle tests cover every root on the fixture and the simple-vs-multigraph distinction. No correctness defect was found in the reviewed scope.

**Scratch provenance correction:** the PR note reports 8,800 return values with maximum error \(5.55\times10^{-16}\); the later Research State handoff reports 61,600 values with maximum error \(5.33\times10^{-15}\). These may be separate scratch runs, but neither has an archived script, seed manifest or raw output. Neither is relied on as reproducible evidence. The committed tests and exact-head CI are the accepted engineering evidence.

### Current Main CI and artifact

Main CI [45878839010](https://github.com/shaden7/emergence-lab/actions/runs/45878839010) completed-success on the exact Main SHA: **1,047 tests and 65 subtests passed in 96.21 seconds**. PR exact-head push / PR runs [45876666426](https://github.com/shaden7/emergence-lab/actions/runs/45876666426) and [45876675366](https://github.com/shaden7/emergence-lab/actions/runs/45876675366) also completed-success on PR #90's exact head.

Main artifact [15146152250](https://github.com/shaden7/emergence-lab/actions/runs/45878839010/artifacts/15146152250): 55 files, 371,221 bytes, SHA-256 70fb0e8146cec7004f32163f1eda8bde88742ff0bc8ebc3111842cb5f9acbe3e. Component manifests pin Main cf08d9f; the aggregate root manifest still has commit=null. D1 lattice G0/G1 exactness passed and its repeated result files are byte-identical; Pilot B is phase=dev and its repeated rows/results are byte-identical. CS0 remains engineering-only with study authorization false and aggregate caps unenforced; S1b is PARTIAL with seeds=[]; SE-audit is BLOCKED with seeds=[]; S1 P0 is engineering-only; optional coverage / finite-size gates were skipped. The artifact contains no Issue #37 target-map data or S2 authorization.

### Type-II UIPT literature and estimator correction

Angel (2003), Growth and Percolation on the Uniform Infinite Planar Triangulation, Section 2, gives an exact local Type-II UIPT peeling sampler, including the new-vertex probability, boundary-closure probabilities, independent finite-component fillings, and almost-sure termination for a fixed-radius neighborhood. This corrects the earlier wording: the literature sampler exists; the repository implementation does not. It samples the infinite UIPT locally, not a finite-N uniform spherical map. A code implementation needs combinatorial boundary order / rotation-system state; CSR MultiGraph is the post-sampling random-walk representation, not the peeling state.

The half-kernel pair-collision U-statistic and its exact conditional variance are derived in the updated feasibility note. It is unbiased for the same S0 return probability, but it is **not** an independent dimension observable and cannot satisfy Issue #37's second-estimator criterion. A walk-adaptive peeling variant is an implementation proposal based on Angel's freedom to choose boundary edges adaptively; its conditional-law invariant, termination and cost remain to be implemented and tested. No resource saving is claimed.

**Decision:** Issue #37 remains **UNDECIDABLE**. No Issue-37 target seeds, target samples, or target pilot were run; no S2, deployment, paid API, Lightsail or EatSleepFeel operation occurred.

## Research Director session — PR #90 S0 multigraph integration and UIPT root-law refinement (2026-11-26 18:43 UTC)

**Recovery audit:** At entry Main was 1eb13abf2c19f38d22ce67374e1dc9636b757b4a, PR #89 was already merged, there were no open PRs, and Issue #37 was the only open issue. The preceding research lease had expired; the previous owner had not left an active lease. This session acquired the coordination lock by expected-HEAD CAS and verified owner/leaseId before research writes. Relevant Issue #37 branches were compared with Main; their reviewed content was already integrated and no cherry-pick was needed.

### Integration

PR #90, [S0 explicit multiplicity-preserving multigraph path](https://github.com/shaden7/emergence-lab/pull/90), was merged with expected head 80d246add91d6056de767921fce527511a67623c onto base 1eb13abf2c19f38d22ce67374e1dc9636b757b4a, producing Main merge commit 2af8c7a80232fc1910b73017f34826c8725a5ff6. It changes only dimension_d1.py, spectral_dimension.py, a new S0 multigraph test file and the Issue #37 feasibility note. Existing Graph / _from_edges simple-graph behavior is unchanged.

### Review, CI and artifact

- Producing-session self-review: PASS, recorded as a COMMENTED review; it is not independent or external peer review.
- Exact-head push CI [45876666426](https://github.com/shaden7/emergence-lab/actions/runs/45876666426) and PR CI [45876675366](https://github.com/shaden7/emergence-lab/actions/runs/45876675366): completed-success.
- Post-merge Main CI [45877702564](https://github.com/shaden7/emergence-lab/actions/runs/45877702564): completed-success on exact merge commit; 1,047 tests and 65 subtests passed in 97.89 seconds.
- Post-merge artifact [15146036271](https://github.com/shaden7/emergence-lab/actions/runs/45877702564/artifacts/15146036271): 55 files, 371,236 bytes, SHA-256 dd87d652ecb761a589f9e19214547604c2f0ce575e3b076d9a8bd6105018799d. Component manifests pin 2af8c7a; aggregate root manifest has commit=null.
- Artifact controls remain engineering/calibration only: CS0 ENGINEERING_ONLY, study_authorized=false, aggregate_caps_enforced=false; S1b PARTIAL; SE-audit BLOCKED; S1 orchestration NO-GO (scoped); existing S1 coverage/finite-size gates skipped. Pilot B is dev; D1 G0/G1 and Exact4 are existing fixtures. No Issue #37 target-map data, target seeds or S2 authorization.

### Integrated implementation result

MultiGraph / _from_multiedges preserve parallel edges as repeated unit-valued CSR half-edge entries. graph_even_returns now explicitly coalesces repeated CSR columns after row scaling, so the transition probability is m(u,v)/d(u); its operation budget is checked before coalescing and counts every half-edge. Seven tests compare against dense matrix powers, distinguish simple from multi-edge walks, test the multiplicity-aware budget and reject loops, invalid endpoints/shapes and asymmetric multiplicities.

Two scratch multigraph validations are recorded with different counts (8,800 return values / max error 5.55e-16 in the PR note; 61,600 / 5.33e-15 in the later handoff). Neither has an archived script, seed manifest or raw output, so neither is treated as reproducible evidence. The reproducible engineering evidence is the exact-head dense-oracle test suite and successful CI under SciPy 1.18.1.

### UIPT scientific clarification

Gwynne–Miller Theorem 1.6 directly includes the Type-II UIPT (no self-loops, parallel edges allowed) and proves its infinite-volume spectral dimension is 2. This does not give a finite-N acceptance window or validate our estimator.

For Type III, a separate annealed root-law exponent-transfer lemma is documented in the feasibility note. Stufler (2024), Proposition 10.1, gives a uniform exponential tail for the degree of the origin of the uniformly rooted edge in finite simple triangulations. Combined with dbar_N=6-12/N, minimum degree 3, the exact size-bias identity and Hölder, this gives equality of polynomial annealed return exponents under uniform-vertex and root-edge laws, conditional on the same finite-size regime and uniform degree moments. This does not prove d_s=2 for Type III, does not make finite-N means/variance interchangeable, and does not remove the need to sample or reweight the canonical root law.

### Remaining gates and decision

The small-graph Type-II representation/control blocker is closed. Still missing: a repository implementation of Angel's exact local Type-II UIPT peeling sampler (the literature algorithm exists, but is not a finite-N generator); a combinatorial-map boundary-order / rotation-system representation with provenance; finite-size calibration; a genuinely distinct independently calibrated estimator; graph-level variance/power. The exact S0 kernel still exceeds its 100,000,000-operation and 512 MiB limits at the projected UIPT target size. Type III still lacks a direct spectral-dimension theorem in the cited literature. Issue #37 remains **UNDECIDABLE**.

No target seeds, target samples, new pilot, S2, deployment, paid API, Lightsail or EatSleepFeel activity occurred.


## Research Director session — PR #89 integration and CI/artifact reconciliation (2026-11-26 15:42 UTC)

**Integration:** PR #89 was merged with expected head `b14ddeb0818ea0d2ab62fca137806948a0b90160` onto base `e04b6bd57445ba6205dbc4273264bc7389f47831`, producing merge commit `ddaf05269ded76884d5e7cf541ccdbcb02d536cb`. The merge diff contains only the three reviewed documentation files; their Main blob SHAs equal the reviewed PR-head blobs. Open PRs: **0**. Issue #37 remains open and **UNDECIDABLE**.

### Later-pass review and integration

- Later-pass decision: [PASS, recorded as a COMMENTED review](https://github.com/shaden7/emergence-lab/pull/89#pullrequestreview-6076813946). It was performed by a separate scheduled session in the same GPT-6 model family; it is not human or external scientific peer review.
- Exact PR-head push CI [45822204354](https://github.com/shaden7/emergence-lab/actions/runs/45822204354) and PR merge-candidate CI [45822213862](https://github.com/shaden7/emergence-lab/actions/runs/45822213862) both completed-success.
- Post-merge Main CI [45850123493](https://github.com/shaden7/emergence-lab/actions/runs/45850123493) completed-success on the exact merge commit: **1,040 tests and 65 subtests passed**. The three workflows validate the documentation integration; no code changed in PR #89.

### Main artifact audit

Main artifact [15134041859](https://github.com/shaden7/emergence-lab/actions/runs/45850123493#artifacts): 55 files, 371,441 bytes, SHA-256 `e84f9821a292b6a8435b90d9cfeb7bdb70788183d2c5a428355979efb5532865`. It was downloaded and inspected. The root aggregate `manifest.json` has `commit=null`; the component manifests for CS0/container, S1b, SE-audit, D1 and Exact4 pin `ddaf052`. This is a provenance limitation of the aggregate manifest, not of those component manifests.

- **CS0:** 40-row engineering fixture; `ENGINEERING_ONLY`, `study_authorized=false`, `scientific_acceptance=false`, `aggregate_caps_enforced=false`. Its small-fixture G2 discrimination check is false; the workflow correctly does not call this scientific acceptance. The outer container probes passed the 1-CPU/1-GiB/0-swap/64-PID cgroup checks, timeout and OOM probes, and all probe containers were removed. The host envelope still says `aggregate_output_cap_enforced=false`; this is not full-study aggregate containment or authorization.
- **S1:** exact P0a–P0d engineering controls passed. The S1 orchestration engineering report remains `NO-GO (scoped)`, explicitly not a calibration verdict or physical claim.
- **S1b / SE-audit:** engineering mode only; `controls_passed=false`, `s2_run_authorized=false`, and `seeds=[]`. Their fixed engineering seed tuples are not target seeds.
- **Pilot A N5:** the preregistered measurement-noise stress reports N5-G1–G6 PASS with 20 replicates per condition. Its row CSV SHA-256 `0fdd603c2f15816e4ab9bf80a2126197fd1724f6856adc5c0be3501d8342cfb7` is byte-identical to the preceding PR artifact: a deterministic fixed-seed rerun, not a new independent Issue #37 sample.
- **Exact4:** 36-row 4×4 Ising holdout; its measurement CSV is byte-identical across PR and Main artifacts (SHA-256 `2d4f34f642843deae4b8ca68d1c592e1ab64937c768cb8bb291e21abcec34675`). The 3.5-SEM diagnostic passes, but the report itself says this is an exploratory anomaly screen, not a calibrated multiple-testing test or evidence for infinite-size critical behavior.
- **Pilot B:** manifest phase `dev`; its rows are byte-identical across the two artifacts. D1 lattice controls are deterministic exact checks and also byte-identical. Neither is an Issue #37 target run.

Thus the post-merge CI contains repeated, preregistered/calibration or engineering fixtures, but **no new Issue #37 target seeds or samples**, no S2 activation and no scientific acceptance result.

### Integrated estimator bridge — evidence classification

- **Exact finite-N identity:** CS0 v0.2 uses `r = R / C(N,2)`, with expectation `r_D = 2 f(D)`; the nested-subdiamond Myrheim–Meyer relation density is `R/N²`, with `f(D)=Γ(D+1)Γ(D/2)/(4Γ(3D/2))`. For fixed N, `E[R/N² | N] = ((N−1)/N) f(D)`.
- **Exact two-element consequence:** for N=2 and R=1, `R/N²=1/4=f(2)\), whereas the CS0 ordering fraction is 1 and maps to D=1. This is a finite-N normalization/selection mechanism, not a code defect or a universal UV theorem.
- **Literature observations:** Abajian–Carlip's small-volume endpoint depends on how edgeless intervals are treated; Reid's midpoint-scaling curves for D=2,3,4 are not discriminating below roughly ten elements; causal-set spectral results depend on the full-Hasse, causal-walker or spatial-hypersurface diffusion operator.
- **Implementation fact:** worker, stored-count rechecker, per-worker supervisor and engineering/container harness exist; an authorization-aware full-study launcher and full aggregate CPU/RSS/output enforcement remain missing.
- **Hypothesis, not established result:** estimator/selection dependence may explain part of the causal-set small-scale floor. PR #89 is one model family and cannot establish cross-model robustness or a universal artifact. No new proof of physical dimensional reduction was produced.

### Branch/dependency reconciliation

The remaining historical CS0 branches are diverged, but their unique commits do not justify cherry-picking:
- `research/causal-set-cs0-prereg-20261106` (2 ahead / 124 behind): the `causal_set_mm.py` and test blobs match Main; the old preregistration differs.
- `fix/cs0-bounded-artifacts` (2 / 115): checked core artifact, engineering, supervisor and test paths match Main.
- `fix/cs0-supervision-hardening` (2 / 119): its parent-death/early-EOF work is in Main; Main adds safer commit validation and bounded-input tests.
- `research/cs0-worker-recheck` (2 / 118): worker, rechecker and their tests match Main; the old engineering variant is superseded by Main's `safe_commit`, slot validation and additional durable-failure checks.
- `research/cs0-container-engineering` (3 / 117): Dockerfile, cgroup probe and CI workflow match Main; Main's wrapper/docs/tests add bounded host-envelope/log records and reviewed inner artifact-slot verification.
- `research/cs0-exact2` (4 / 116): exact2 implementation, tests and reference doc match Main; only its protocol document differs.
No unique CS0 code was found that should be integrated from these branches. They are left intact as historical branches.

### Decision

Issue #37 remains **UNDECIDABLE**. PR #89 is integrated as a design-only estimator-dependence candidate. It does not replace the UIPT type-variant/root-law/operator bridge and does not satisfy the two-model-family criterion. Choose one design branch before any target run; do not pursue both in parallel. No target seeds, new Issue #37 samples, S2, deployment, paid API, Lightsail or EatSleepFeel activity occurred.


## Research Director session — PR #88 integration and Type-III literature refinement (2026-11-26, 09:47 UTC)

**Integrated repository state:** Main is `32dbcd8b8b33f566cb69056926fdbb298c844a1e`. PR #88 is merged; Issue #37 remains open and **UNDECIDABLE**. There are no open PRs from this work.

### Review and integration

- PR #88, `Issue #37: screen causal maps as a tree-derived control`, was reviewed in a later-pass session and merged with expected head `612ac8c45d95ed542ec621a37e78d1b5bbdd0a59`; merge commit `32dbcd8b8b33f566cb69056926fdbb298c844a1e`.
- Later-pass decision: [PASS, documentation-only](https://github.com/shaden7/emergence-lab/pull/88#issuecomment-7188326301). This was a separate session from the authoring session, but the same GPT-6 model family; it is not external or human peer review.
- Exact PR-head push CI `45793392379` and PR CI `45793404767` both succeeded. The post-merge Main CI `45794270544` also succeeded on the exact merge commit: **1,040 tests and 65 subtests passed**. Required engineering smoke steps passed; unrelated optional preregistered gates were skipped.
- Main artifact `15104940873`: 55 files, 371,471 bytes, SHA-256 `228c93eb7a70026653b5fac4f38116fe79596d04bd15b5e03186ee5b8310f511`. It contains the workflow's existing fixed-seed engineering fixtures only: CS0 engineering (`study_authorized=false)), S1 pilot engineering (`NO-GO (scoped)`), S1b engineering (`PARTIAL`), SE-audit engineering (`BLOCKED`), Pilot B development and Exact4. S1b/SE-audit contain no S2 authorization. There are no Causal Map target samples, no new project-internal observations and no scientific acceptance result in this artifact. Do not treat skipped gates or engineering fixture outputs as scientific PASS results.

### Causal-map screen — integrated design result

The new `docs/ISSUE37_CAUSAL_MAP_SCREEN_20261126.md` and research-plan item 7 record the Curien–Hutchcroft–Nachmias result as a paired transformation control, not a selected target:

- The causal map adds horizontal edges within generations of a critical finite-variance Galton–Watson tree conditioned to survive.
- Height equals root distance in both graphs; therefore the root-centred vertex balls are identical for every realization.
- Literature asymptotics are (d_H=2) for the parent tree and causal map volume growth, (d_s=4/3) for the tree and (d_s=2) for the causal map. These are different observables and different graph walks, not a scale-dependent flow on one model.
- Offspring-law clarification: Poisson(1) Kesten tree is the CAY local weak limit used by S1; the geometric-offspring special case is distinct and yields UICT after triangulation.
- For Poisson(1), the asymptotic root law matches the CAY local-limit root. A one-canonical-root-per-independent-tree design still has a different finite-size/variance structure from D2's 256 sources and S1/S1b's 32 sources. The geometric/UICT law needs separate root-law treatment.
- The existing graph builder removes loops and collapses parallel edges; the S0 kernel rejects loops and non-unit adjacency. One-/two-vertex horizontal-layer conventions remain unresolved. The (T+1) finite-boundary argument is sufficient for exact root returns through half-time (T).
- Recomputed expectation-only planning proxies at (H=257,T=256): geometric law (E[N_H]=66{,}564), incidence proxy (266{,}254), operations (68{,}161{,}024); Poisson(1) (E[N_H]=33{,}411), incidence proxy (133{,}642), operations (34{,}212{,}352). These are not tail bounds, benchmarks or pilot authorization.

### Additional Type-III UIPT literature refinement

The existing feasibility no-go is unchanged, but the Type-III spectral status can be stated more precisely:

- Gwynne–Miller's matching lower bound is explicitly for the **type-II** UIPT.
- Lee's general theorem gives an upper bound (d_s\le2) for a unimodular distributional limit of finite planar graphs with negligible root-degree tails.
- Stufler (2024), restating Angel–Schramm's Type-III root-degree law, gives an exponential tail (asymptotically a polynomial factor times ((3/4)^p)) for the canonical root-edge root. Stufler also makes explicit that the root-edge origin is degree-biased relative to a uniform vertex.
- **Inference, not a new theorem:** for the uniform-vertex-rooted local-limit version of simple triangulations, degree-unbiasing the root-edge law by (1/\deg(\rho)) preserves an exponential root-degree tail. This is the root convention aligned with D2/S0 and is the version to which Lee's unimodular upper-bound theorem can be applied. It supplies (d_s\le2), not (d_s=2).
- No matching Type-III lower bound (d_s\ge2) was found in the screened sources. Exact (d_s=2) therefore remains unestablished for Type III. The simple-graph representation and uniform-vertex root route are promising, but the S0 100-million-operation cap and 512-MiB limit still fail at the projected UIPT size.

Sources: [Lee (2017)](https://arxiv.org/abs/1701.01598), [Gwynne–Miller (2017/2020)](https://arxiv.org/abs/1711.00836), [Stufler (2024)](https://doi.org/10.30757/ALEA.v21-07).

### Decision and next work

Issue #37 remains **UNDECIDABLE**. No Causal Map or UIPT target seeds, target samples, implementation, pilot, S2 run, experiment authorization, deployment or new scientific proof was produced. Keep the current no-go for stochastic cross-model runs. The next design-only task is the Type-II/Type-III root-law/operator bridge: retain Type II only with multiplicity-preserving transitions; for Type III, use a uniform-vertex root if matching D2/S0 and close the missing lower-bound / spectral-transfer question before treating (d_s=2) as a reference. Specify a scalable independently calibrated estimator and graph-level power before any pilot.

No paid APIs or Lightsail/EatSleepFeel activity.

## Director session: recovery audit after expired lease; PR #87 post-merge handoff — 2026-11-26T08:03:38Z (`rd-claude-20261126T080338Z-ac38c754`)

**Question:** Did the previous Director (`rd-gpt6-20261126T052456Z-d885ac05`, lease `d885ac05…`, task "Review PR #87 UIPT/CDT feasibility") leave work incomplete when its lease expired unreleased (expiresAt 2026-11-26T07:39:51Z)?

**Lease:** Took over the expired running lease at coordination head `247acf0` by expected-HEAD CAS (new head `5269ca2`), read back owner/leaseId before any write.

**Recovery audit (GitHub evidence, read-only):**
- PR #87 (`research/issue37-uipt-feasibility-20261126`) — **verified**: later-pass [PASS comment](https://github.com/shaden7/emergence-lab/pull/87#issuecomment-7183765937) on exact head `65ab0dca113c8ff77266f968b0c71c5098885b37`; exact-head CI runs [45762920982](https://github.com/shaden7/emergence-lab/actions/runs/45762920982) and [45762927222](https://github.com/shaden7/emergence-lab/actions/runs/45762927222) completed-success; merged as `c42e88e3d3517f34236922db6685c3ad0e82066b` (parents `68a3a20`, `65ab0dc`; `git diff 65ab0dc c42e88e` is empty, so main's tree equals the reviewed head). Changed files: `docs/ISSUE37_CROSS_MODEL_FEASIBILITY_20261126.md` (new), `docs/research-plan.md` (item 6).
- Post-merge main CI [45763582866](https://github.com/shaden7/emergence-lab/actions/runs/45763582866) on `c42e88e`: **completed-success** (it was still in progress when the predecessor posted its [Issue #37 comment](https://github.com/shaden7/emergence-lab/issues/37#issuecomment-7182748816)).
- **Needs repair (done here):** the predecessor announced a Research State handoff "after CI completes" but none was written, and the lease was never released. This entry supplies the missing handoff; no other partial writes, branches or queued/in-progress runs were found. Open PRs: 0. Open issues: #37 only.

**Integrated content of PR #87 (design-only; no new data):** No-go for a stochastic UIPT/CDT cross-model target with the currently validated implementations. *Established literature (as cited in the note, not re-derived here):* the UIPT \((d_H,d_s)=(4,2)\) pairing is stated for type II (Angel 2003 volume growth, transferred to type III; Gwynne–Miller + Lee spectral dimension stated for type II). *Code fact:* the frozen S0 `Graph` is simple and collapses parallel edges, so it cannot represent the type-II walk; the canonical root-edge law is degree-biased, unlike the frozen uniform-vertex source. *Arithmetic estimates (not measured runtimes):* type-III N=10^7 gives E=29,999,994; estimated 1.49 GiB static Graph+S0 payload ≈ 3× the 512 MiB S0 budget; the 100M-operation exact-kernel cap is exceeded. 4D CDT: Caceffo–Clemente (2023) defer FEM refinement on full 4D CDT. Issue #37 remains **UNDECIDABLE**.

**Outcome class:** process/recovery bookkeeping; no new numerical observation, theorem or empirical claim.

**Next single informative step (unchanged from PR #87):** design-only type-variant/root/operator bridge — either a multiplicity-preserving (weighted-adjacency) scalable spectral estimator with an exact small-multigraph control, or a reviewed type-III spectral-dimension transfer argument. No target seeds, samples or S2 authorization before a separate reviewed preregistration.

**Non-actions:** No deployment, remote experiment, Lightsail or EatSleepFeel operation, paid API, secret access or infrastructure change. No physical-spacetime claim.

Director run rd-claude-20261126T080338Z-ac38c754: start 2026-11-26T08:02:51Z, end 2026-11-26T08:04:32Z, duration 2 min

## Director session: PR #86 r7 review, merge, and C0 dependency reconciliation — 2026-11-26T03:40:12.548Z (lease 9f2eadf0592dd771920e9094e03004ae)

**Question:** Is the r6 K3 design ready for design-only integration, and what is the actual next Issue #37 dependency?

**Recovery audit:** Read all seven required project/policy files from main at entry (main 17b44d3/abb3e334), then consulted REPRESENTATION_STRATEGY before interpreting model-family scope. The previous lock was idle at f8801aa; this session acquired the lease by expected-HEAD CAS and verified owner/leaseId from the read-back. Main at entry was abb3e334. PR #86 was the sole open PR and Issue #37 the sole open issue. PR base e9ca286, exact head 68220e1; main was 17 commits ahead with only state, D3 archive README and research-plan changes, none overlapping the PR's two files.

**Later-pass review r7:** [PASS for design-only integration](https://github.com/shaden7/emergence-lab/pull/86#issuecomment-7181846458), recorded as a PR discussion comment, not a formal GitHub review object. This was a separate GPT-6 session from the r6 producer, but the same model family and not external peer review. The exact-head push run [45743479447](https://github.com/shaden7/emergence-lab/actions/runs/45743479447) and PR run [45743486082](https://github.com/shaden7/emergence-lab/actions/runs/45743486082) both completed-success on 68220e1: 1,040 tests and 65 subtests; all applicable engineering smoke steps succeeded. The PR artifact 15082197909 was downloaded and inspected: 55 generic engineering files, no K3 pilot/target files or measurements. CS0 remains ENGINEERING_ONLY and S1 remains NO-GO (scoped). Main handoff commit abb3e33 had successful CI run 45744050269.

**Independent checks:** Re-enumerated all 6,561 sign-pattern labelings; the r3 rule returns a signature iff every completion of unresolved cells gives that same signature on the fixed grid. Re-derived the DLMF 5.9.15 digamma bounds. Direct substitution yields a tighter upper bound V(D); the proposal's U(D)=V(D)+1/(2D) is looser but still negative for all D>=1 because U is decreasing and U(1)=-0.4547712524. This verifies strict monotonicity of g3 and unique inversion on [1,10], conditional on the stated g3 formula. These are AI-mediated finite-grid/numerical and mathematical checks, not external peer review.

**Merge:** PR #86 was merged with expected head SHA 68220e10063efdda7428a6854795017d38ed1ca3. Merge commit 46f1aa10687358f8404469359c86a2057d064d66 is now main. It integrates only the design proposal and constants tests; no estimator implementation or K3 run. Post-merge main CI run [45749874313](https://github.com/shaden7/emergence-lab/actions/runs/45749874313) was still in progress at this handoff (pytest step), so no green claim is made for the merge commit yet. Open PR count is now zero; Issue #37 remains open.

**C0 dependency correction:** The deterministic C0 exact-control comparison is not a future task. It is already preregistered in DIMENSION_C0_PREREGISTRATION.md, authorized by C0_V2_RUN_AUTHORIZATION.md, and completed as C0-v2 PASS on 2026-11-04 (docs/experiments/2026-11-04-c0-v2.md). The saved manifest pins execution commit 7352c56e5c89df90f301bb6bb78fe05026d95f1e, two byte-identical numerical outputs SHA-256 c28c52a1ce4fa5a1913933bb732c11f617091cf6846c56d8524f2c44c626c0b0, 0.863192 aggregate child CPU seconds, 67,808 KiB maximum child RSS, and 36 independent integer reference checks with maximum return absolute error 5.55e-17. Actual raw bytes are 26,373; the manifest's 26,348 count is 25 bytes low and the result note discloses this. C0-v1 remains INCOMPLETE (provenance), unchanged. Therefore the prior research-plan step that scheduled C0 again was stale and has been corrected; no C0 rerun was performed.

**K3 scope / pre-freeze limitations:** The merge does not freeze or authorize the proposal. Before any future implementation/preregistration, define the H_N bisection seed schedule, iteration cap and fail-closed behavior; state r=R/binom(32,2); and describe the 46-test z threshold as a nominal normal/CLT approximation rather than an exact finite-sample guarantee. The r7 comment records these non-blocking requirements. d3 remains within the same chain-abundance family as Myrheim–Meyer. H_A3, H_B3 and H_P remain hypotheses; there is no D=3 K3 measurement, pilot or target run.

**Next single informative step:** a design-only feasibility/power decision for a distinct, affordable model/observable comparison, following S1_SPECTRAL_NEXT_DECISION.md and the post-C0 limitations in DIMENSION_COMPARISON_DESIGN.md. Do not repeat C0, reopen the terminal S1/S1b random-tree size-equivalence line, authorize S2, or draw new seeds. Any eventual stochastic comparison requires a separately reviewed preregistration and authorization.

**Non-actions:** No deployment, remote experiment, Lightsail or EatSleepFeel operation, paid API, secret access or infrastructure change. No physical-spacetime claim.

## Director session: PR #86 r7 review, merge, and C0 dependency reconciliation — 2026-11-26T03:30:46Z (lease 9f2eadf0592dd771920e9094e03004ae)

**Question:** Is the r6 K3 design ready for design-only integration, and what is the actual next Issue #37 dependency?

**Recovery audit:** Read all seven required project/policy files from main at entry (main 17b44d3/abb3e334), then consulted REPRESENTATION_STRATEGY before interpreting model-family scope. The previous lock was idle at f8801aa; this session acquired the lease by expected-HEAD CAS and verified owner/leaseId from the read-back. Main at entry was abb3e334. PR #86 was the sole open PR and Issue #37 the sole open issue. PR base e9ca286, exact head 68220e1; main was 17 commits ahead with only state, D3 archive README and research-plan changes, none overlapping the PR's two files.

**Later-pass review r7:** [PASS for design-only integration](https://github.com/shaden7/emergence-lab/pull/86#issuecomment-7181846458), recorded as a PR discussion comment, not a formal GitHub review object. This was a separate GPT-6 session from the r6 producer, but the same model family and not external peer review. The exact-head push run [45743479447](https://github.com/shaden7/emergence-lab/actions/runs/45743479447) and PR run [45743486082](https://github.com/shaden7/emergence-lab/actions/runs/45743486082) both completed-success on 68220e1: 1,040 tests and 65 subtests; all applicable engineering smoke steps succeeded. The PR artifact 15082197909 was downloaded and inspected: 55 generic engineering files, no K3 pilot/target files or measurements. CS0 remains ENGINEERING_ONLY and S1 remains NO-GO (scoped). Main handoff commit abb3e33 had successful CI run 45744050269.

**Independent checks:** Re-enumerated all 6,561 sign-pattern labelings; the r3 rule returns a signature iff every completion of unresolved cells gives that same signature on the fixed grid. Re-derived the DLMF 5.9.15 digamma bounds. Direct substitution yields a tighter upper bound V(D); the proposal's U(D)=V(D)+1/(2D) is looser but still negative for all D>=1 because U is decreasing and U(1)=-0.4547712524. This verifies strict monotonicity of g3 and unique inversion on [1,10], conditional on the stated g3 formula. These are AI-mediated finite-grid/numerical and mathematical checks, not external peer review.

**Merge:** PR #86 was merged with expected head SHA 68220e10063efdda7428a6854795017d38ed1ca3. Merge commit 46f1aa10687358f8404469359c86a2057d064d66 is now main. It integrates only the design proposal and constants tests; no estimator implementation or K3 run. Post-merge main CI run [45749874313](https://github.com/shaden7/emergence-lab/actions/runs/45749874313) was still in progress at this handoff (pytest step), so no green claim is made for the merge commit yet. Open PR count is now zero; Issue #37 remains open.

**C0 dependency correction:** The deterministic C0 exact-control comparison is not a future task. It is already preregistered in DIMENSION_C0_PREREGISTRATION.md, authorized by C0_V2_RUN_AUTHORIZATION.md, and completed as C0-v2 PASS on 2026-11-04 (docs/experiments/2026-11-04-c0-v2.md). The saved manifest pins execution commit 7352c56e5c89df90f301bb6bb78fe05026d95f1e, two byte-identical numerical outputs SHA-256 c28c52a1ce4fa5a1913933bb732c11f617091cf6846c56d8524f2c44c626c0b0, 0.863192 aggregate child CPU seconds, 67,808 KiB maximum child RSS, and 36 independent integer reference checks with maximum return absolute error 5.55e-17. Actual raw bytes are 26,373; the manifest's 26,348 count is 25 bytes low and the result note discloses this. C0-v1 remains INCOMPLETE (provenance), unchanged. Therefore the prior research-plan step that scheduled C0 again was stale and has been corrected; no C0 rerun was performed.

**K3 scope / pre-freeze limitations:** The merge does not freeze or authorize the proposal. Before any future implementation/preregistration, define the H_N bisection seed schedule, iteration cap and fail-closed behavior; state r=R/binom(32,2); and describe the 46-test z threshold as a nominal normal/CLT approximation rather than an exact finite-sample guarantee. The r7 comment records these non-blocking requirements. d3 remains within the same chain-abundance family as Myrheim–Meyer. H_A3, H_B3 and H_P remain hypotheses; there is no D=3 K3 measurement, pilot or target run.

**Next single informative step:** a design-only feasibility/power decision for a distinct, affordable model/observable comparison, following S1_SPECTRAL_NEXT_DECISION.md and the post-C0 limitations in DIMENSION_COMPARISON_DESIGN.md. Do not repeat C0, reopen the terminal S1/S1b random-tree size-equivalence line, authorize S2, or draw new seeds. Any eventual stochastic comparison requires a separately reviewed preregistration and authorization.

**Non-actions:** No deployment, remote experiment, Lightsail or EatSleepFeel operation, paid API, secret access or infrastructure change. No physical-spacetime claim.

## Director session: PR #86 r6 later-pass review and correction — 2026-11-26T02:24:53Z (lease `82c2487b5fdc72611f1814298ea5b07b`)

**Question:** Is the r5 K3 design ready for integration, and are its estimator domain and negative control operationally defined?

**Recovery audit:** Read all seven required policy/project files from main at entry (`17b44d3`). The prior lock was idle at `1999a61`; acquired this invocation's lease by expected-SHA CAS, verified owner/leaseId from the resulting commit, and kept the coordination tree to `lease.json` only. PR #86 was the sole open PR; Issue #37 was the sole open issue. PR base is `e9ca286`; main was 14 commits ahead, with changes only to `docs/RESEARCH_STATE.md`, the D3 archive README and `docs/research-plan.md`. None overlapped PR #86's two changed files.

**PR #86 r5 recovery:** Exact head `848459a872d0f79123eb7b6d558b5a3c0b814e0b`. Push run [45737049182](https://github.com/shaden7/emergence-lab/actions/runs/45737049182) and PR run [45737055069](https://github.com/shaden7/emergence-lab/actions/runs/45737055069) completed-success; pytest reported 1,039 passed and 65 subtests passed. Artifact `smoke-results` ID `15079901050` is a generic engineering bundle (55 files); it contains no K3 pilot or target data. Its CS0/S1 reports are engineering-only / NO-GO (scoped).

**Dependency audit:** D3-E0/M0 v1 is integrated as a single authorized fixed-input run, not a K3 result. Its archive README and manifest were read; manifest reports `status=COMPLETE`, `git_head=835eac22`, 20.969 CPU seconds, 271.8 MiB peak RSS, all four gates passed, 17 stochastic cells resolved, and sign-reversal set `{6,8,12,16,24,32}`. The archive README records later-pass PR #85 review r1 PASS. The authorization pins the frozen protocol SHA; the historical protocol file was not edited. These are scoped numerical observations, not evidence of physical dimensional reduction.

**Later-pass review r6:** [REVISE comment](https://github.com/shaden7/emergence-lab/pull/86#issuecomment-7180873410), on exact r5 head `848459a`. Independent scratch work reproduced the D=2 permutation anchors for arm A/B at N=4,5,6,8; exhaustively checked all 6,561 3^8 sign-label tails; and reproduced z=3.6978990511, the Clopper–Pearson fixture p_L=0.3686918822, and its binomial completion tails. This is a later-pass review by a new GPT-6 session, not a different model family or external peer review.

**r6 corrections on the existing PR branch:**
- Added a monotonicity certificate for g3 from the DLMF Binet representation (Eq. 5.9.15): the derived upper bound on d ln(g3)/dD is negative for all D>=1, establishing a unique inverse on [1,10]. Convexity remains a finite-grid numerical observation only.
- Defined the transitive-percolation negative control as 10,000 total evaluation draws, with matched C3>0 conditioning, explicit zero-chain count/rate, accepted count k, and paired s_delta/sqrt(k) SE; calibration and evaluation roots are separate. k<2 is uninformative, not a primary-target failure.
- Added a numerical test of the analytic monotonicity bound and updated the PR title/body to r6.
- Commits: proposal `dc1a87e`, test `81064e1`, proposal clarification `b106f21`, final count-notation clarification `68220e1`. Current exact PR head: `68220e10063efdda7428a6854795017d38ed1ca3`.

**Exact-head CI:** push [45743479447](https://github.com/shaden7/emergence-lab/actions/runs/45743479447) and PR [45743486082](https://github.com/shaden7/emergence-lab/actions/runs/45743486082) both completed-success on exact head `68220e1`. The push pytest log reports 1,040 passed and 65 subtests passed; both workflows completed all applicable engineering smoke steps. Push artifact `smoke-results` ID `15083010057` (371,339 bytes) and PR artifact ID `15082197909` (371,324 bytes) were downloaded and inspected; both contain 55 generic engineering files and no K3 pilot/target data. CS0 remains `ENGINEERING_ONLY` with `scientific_acceptance=false` and `study_authorized=false`; S1 reports `NO-GO (scoped)`. This is not K3 scientific acceptance. GitHub reports PR #86 `mergeable=true`, `mergeable_state=clean`, and `rebaseable=true`. No merge was attempted because a subsequent later-pass r7 review is still required.

**Evidence levels:** D2 permutation values are exact model-level checks; D3-E0/M0 v1 is an archived numerical observation in one prescribed flat D=3 diamond; K3-E0/M0 r6 is a design proposal only. H_A3, H_B3, H_P remain hypotheses. No D=3 K3 measurement, pilot, target run or physical-dimension result exists.

**Limitations / blockers:** r6 review and corrections were performed in the same GPT-6 session. A further later-pass r7 review on the exact final head is required before merge, preferably from a different model family if available. Exact-head CI is still running. The K3 proposal remains in the same chain-abundance family as Myrheim–Meyer and does not satisfy Issue #37's two-model-family criterion.

**Deployment status:** unchanged; no deployment, no remote experiment, no Lightsail work, no paid APIs, EatSleepFeel untouched.

**Next single informative step:** inspect both exact-head r6 CI runs to completion, then obtain a separate later-pass r7 review. If CI is green and r7 returns PASS, recheck base/head and merge only with the expected head SHA. No K3 experiment is authorized.

## Director session: PR #86 r5 later-pass review, correction, and documentation reconciliation — 2026-11-26T01:26:19Z (lease `7c4e91b2d8a34f10a6c5e29b7f1d4038`)

**Scope / baseline:** Later-pass challenge of PR #86 r4 at exact head `54a1acf21ec1c7fd857d46c63e22d2c805a280ab`; no K3 experiment or target run was authorized.

**Recovery audit:** The prior lease `rd-gpt6-20261126T002720Z-6d3c91a7` was released cleanly at lock HEAD `2def43eb7d5fa942a86ea85c3d3beb5d5fe26fb4`; its tree contained only `lease.json` and recorded `idle`. This session acquired by CAS from that HEAD, moved the ref to `7c44ca3919e44f7b4a0e005e8da23c069c2995bb`, and verified its own owner/leaseId at read-back. Main at entry was `53447871d92ea35a3f1c6689d42c01d63761db2e`. PR #86 was the only open PR; Issue #37 remained open. The PR base is `e9ca286d5d53057c4f9360d52d6ad7d81ae5d9fc`; main was eight commits ahead, all modifying only this state file, with no changed-path conflict. PR #86 reported mergeable.

**PR / CI / artifact recovery:** PR #86 r4 exact-head push run [45714988294](https://github.com/shaden7/emergence-lab/actions/runs/45714988294) and PR run [45714997509](https://github.com/shaden7/emergence-lab/actions/runs/45714997509) completed-success; the PR job log reports 1,039 passed and 65 subtests passed. Main handoff run [45729691403](https://github.com/shaden7/emergence-lab/actions/runs/45729691403) completed-success. Artifact `smoke-results` ID `15070495172` (371,551 bytes) exists; the workflow log shows S1 `mode=engineering`, `NO-GO (scoped)`. This is engineering evidence only, not K3 acceptance or a target run. No previous workflow was queued or in progress before this session's own pushes.

**Later-pass review r5 of PR #86:** [review assessment and findings](https://github.com/shaden7/emergence-lab/pull/86#issuecomment-7179815896), recorded as a PR conversation comment (not a formal review event).
- The fixed-`n_p` Clopper–Pearson guarantee was not supported by “at most 2,000 draws”: a 60-second early stop makes the sample size potentially data-/runtime-dependent. Require exactly 2,000 predeclared total draws per stochastic cell, no early stop, and fail the whole pilot closed if the 60-CPU-second sub-cap prevents completion. Arm-B sample SDs use the matched `C_3>0` subset, `ddof=1`, with at least two accepted draws.
- The previous 97.5% CP bound plus 97.5% completion tail gave 95% assurance per arm-B cell, not campaign-wide. There are 12 stochastic arm-B cells. Allocate `alpha_p=alpha_c=0.025/12` to each; two union bounds then give at least 95% probability that all 12 cells reach their required accepted count, under independent pilot/target draws within each cell and stable acceptance probabilities. This is separate from the `alpha=0.01` sign-test family.
- The active r0 Bonferroni test still asserted 32 cells / 64 tests / z=3.6047, contradicting the current 23 stochastic cells / 46 tests / z≈3.6979. The obsolete test was removed.
- The proposal header still said r3 despite the r4 revision. Header and revision metadata were updated to r5.
- Formula check (not a pilot): with `n_p=2,000`, `k=800`, `n_c=100,000`, and `alpha_p=alpha_c=0.025/12`, `p_L=0.36869188218750115`; `N_total=273,187` gives completion tail 0.9979201115, while 273,186 gives 0.9979105108.

**Changed paths / revisions:**
- Existing branch `design/k3-chain-estimator`, PR #86 only. Proposal revision r5 is in commit `9a8dde54b80216538304a43ff57a7a8e01693439`; tests are in `2524a8a3d1d1c66b5e42fe163944962e74b455d5`; final r5 text-cleanup head is `848459a872d0f79123eb7b6d558b5a3c0b814e0b`.
- Added a test for the 12-cell campaign-wide CP/completion example and removed the obsolete 32-cell Bonferroni test. PR title/body now identify r5.
- Exact-head push run [45736305390](https://github.com/shaden7/emergence-lab/actions/runs/45736305390) and PR run [45736311524](https://github.com/shaden7/emergence-lab/actions/runs/45736311524) completed-success on intermediate r5 head `2524a8a` (1,039 passed, 65 subtests). Final text-cleanup head `848459a` exact-head push [45737049182](https://github.com/shaden7/emergence-lab/actions/runs/45737049182) and PR [45737055069](https://github.com/shaden7/emergence-lab/actions/runs/45737055069) both completed-success; the PR job reports 1,039 passed and 65 subtests. Artifact `smoke-results` ID `15080036322` (371,199 bytes) is engineering-only: CS0 `ENGINEERING_ONLY`, `scientific_acceptance=false`, `study_authorized=false`, `aggregate_caps_enforced=false`; S1 `NO-GO (scoped)` in engineering mode. These do not validate or authorize a K3 run. No merge.
- GitHub branch-protection read returned HTTP 403 “Resource not accessible by integration”; no alternate endpoint or permission workaround was attempted. The previous `REQUEST_CHANGES` review attempt on the PR author account had been rejected with HTTP 422; this r5 assessment is therefore a conversation comment, not a formal review object.

**Documentation reconciliation on main:**
- Commit `273481e4f2fe85b44514cad964e43bdecbca06c0` updates the D3-E0/M0 v1 archive README: PR #85 is merged as `8cff5806`, later-pass review r1 PASS, archive hashes and all 17 cell summaries recomputed from raw NPZ (maximum absolute difference 2.2e-15), cube-rejection sampler cross-check, and byte-identical scratch reproduction. The scratch reproduction is explicitly not a second target run; gates/quadrature were not independently reimplemented.
- Commit `875cef7e0f87d2d5da44ab1cc242f45f4327d1ed` updates `docs/research-plan.md`: D3-E0/M0 is a completed scoped control; PR #86 is design-only and within the same chain-abundance family. Follow-up commit `7c176727bd7a70f44fe45433e76c40ba7d52365b` aligns the next step with the adopted scope: deterministic C0 exact-control calibration first, no random graphs/new seeds or S2 before a separate reviewed preregistration, then a separately justified cross-model comparison.
- Main CI for archive README commit `273481e` [45736565026](https://github.com/shaden7/emergence-lab/actions/runs/45736565026), plan commit `875cef7` [45736592149](https://github.com/shaden7/emergence-lab/actions/runs/45736592149), state commit `f4942f3` [45736660682](https://github.com/shaden7/emergence-lab/actions/runs/45736660682), and current plan commit `7c1767` [45736787745](https://github.com/shaden7/emergence-lab/actions/runs/45736787745) all completed-success. These are GitHub-hosted tests/smokes, not Lightsail jobs.

**Scientific status:** D3-E0/M0 v1 remains a reviewed numerical observation in one prescribed flat D=3 diamond, not a model comparison or physical-dimension result. PR #86 remains a design proposal only. H_A3/H_B3/H_P are hypotheses; no D=3 K3 statistic, pilot, target measurement or new theorem exists. The 6,561 sign-pattern enumeration is finite-grid/model-level verification only, not an arbitrary-grid theorem.

**Outcome / next action:** Keep PR #86 open. Exact-r5 push and PR CI runs passed. The r4 producer and r5 reviewer are both GPT-6, so r5 is a separate session but not a different-model-family review. Require r6 from a different session, preferably a different model family (Claude if available), to challenge exact head `848459a872d0f79123eb7b6d558b5a3c0b814e0b`. Merge only if that review and all objective gates pass, using expected head SHA. No implementation or target run is authorized by this design PR.

**Non-actions:** No remote experiment, deployment, Lightsail, EatSleepFeel, paid API or secret access. No K3 data were generated.

**Final addendum (2026-11-26):** The final r5 head is `848459a872d0f79123eb7b6d558b5a3c0b814e0b`; the residual superseded per-cell completion paragraph was removed. Its exact-head push and PR CI are both green, with 1,039 tests and 65 subtests; the latest main plan commit `7c1767` is also green. Main was 12 commits ahead of the PR base before this state update, with changes confined to the three documentation paths named above. This state commit adds one more documentation-only commit. PR #86 is `mergeable_state=clean` but remains open: this session authored r5, so a subsequent later-pass r6 review by a different session is required before merge. The GitHub branch-protection/ruleset read was denied with HTTP 403; no alternate endpoint was attempted. The current main state commit `743b20d` push workflow [45737764117](https://github.com/shaden7/emergence-lab/actions/runs/45737764117) was still in progress at the time of this follow-up; this state-only commit also requires its own CI.

---

## Director session: PR #86 r5 later-pass review and recovery audit — 2026-11-26T00:33:35Z (lease `6d3c91a7f4b28e10c5d97a63e2f1b804`)

**Scope / baseline:** Later-pass challenge of PR #86 r4 at exact head `54a1acf21ec1c7fd857d46c63e22d2c805a280ab`; no K3 experiment or target run was authorized.

**Recovery audit:** The prior lease `rd-gpt6-20261125T222649627Z-0118f621` expired at `2026-11-26T00:26:49.627Z`. Its lock tree contained only `lease.json`. This session acquired by CAS from lock HEAD `e679fea7a527a74e35215f3be95d491b909c48ef`, moved the ref to `292504b839c12b0d419b5daeb9b8dee553c2fa5d`, and verified its own owner/leaseId at read-back. Main was `746d7597dfd595b54479ab1fa876e51ac0ff5844`. PR #86 is the only open PR; Issue #37 remains open. Comparing PR base `e9ca286d5d53057c4f9360d52d6ad7d81ae5d9fc` to main shows seven commits ahead, all changing only this state file; no conflicting paths. No other recent research branch/PR work was found.

**PR / CI / artifacts:** PR #86 remains open and mergeable at head `54a1acf21ec1c7fd857d46c63e22d2c805a280ab`, base `e9ca286`, with only the proposal and constants-test file added. Exact-head push run [45714988294](https://github.com/shaden7/emergence-lab/actions/runs/45714988294) and PR run [45714997509](https://github.com/shaden7/emergence-lab/actions/runs/45714997509) completed-success; the pytest step and all applicable engineering smoke steps succeeded. The PR description reports 1,039 passed and 65 subtests. Main handoff run [45715898485](https://github.com/shaden7/emergence-lab/actions/runs/45715898485) also completed-success. Artifact [15070495172](https://github.com/shaden7/emergence-lab/actions/runs/45714997509) was downloaded and inspected: it contains smoke/engineering outputs only; CS0 reports `mode=engineering`, `scientific_acceptance=false`, `study_authorized=false`, `aggregate_caps_enforced=false`, and S1 reports `NO-GO (scoped)`. No K3 target artifact or measurement is present.

**Independent checks:** Re-enumerated all 6,561 labelings of the fixed N=4…32 sign grid (N=3 fixed B), including every A/B filling of U cells; the r3 rule returns a signature iff the completion set is a singleton. Verified the current family size is 23 stochastic cells × 2 estimators = 46 tests, with Bonferroni z = 3.697899051… . The r4 Clopper–Pearson plus binomial-completion construction is mathematically coherent under independent pilot/target draws, stable acceptance probability and fixed (or otherwise validly stopped) pilot sample size. Scratch example k=800/2,000 gives p_L=0.37843956; for n_c=100,000 the minimum N_total is 265,536, with completion tail 0.9750253 (N=265,535 gives 0.9749369). These are finite-grid and formula checks, not new physical results.

**Later-pass review findings (Director assessment: REVISE; not a formal GitHub review event):**
1. The pilot says “at most 2,000 total draws per non-deterministic target cell” under a 60-CPU-second cap, but does not state whether n_p is fixed or can be truncated. The exact fixed-n_p Clopper–Pearson coverage is not automatically preserved by data-dependent optional stopping. Specify a fixed predeclared draw count per stochastic cell (e.g. exactly 2,000, with the whole pilot failing if the cap prevents completion) or a sequentially valid lower bound; state the minimum accepted count for both SDs.
2. `tests/test_k3_design_constants.py::test_bonferroni_z_for_32_stochastic_cells` still asserts the superseded r0 values (32 cells, 64 tests, z=3.6047), while the current proposal and the r1 partition test specify 23 cells, 46 tests, z=3.6979. Remove or isolate the obsolete active test.
3. The proposal header still says “design r3” and says r3 needs review r4, although r4 is appended and is the current PR revision. Update the current revision summary.

**Review API blocker:** A GitHub `REQUEST_CHANGES` submission anchored to the exact head was rejected with HTTP 422: “Review Can not request changes on your own pull request”. Read-back confirmed no review object or new PR comment was created. No alternative COMMENT/review/comment endpoint was attempted after the explicit denial. Therefore the findings are recorded here as a Director assessment; the existing formal/recorded r4 review remains on the older head `e8edde1`. PR #86 is not merged.

**Related documentation dependency:** The D3-E0/M0 archive README still says “No later-pass review of this archive yet” and “No independent reimplementation”, but PR #85 comment [7059710653](https://github.com/shaden7/emergence-lab/pull/85#issuecomment-7059710653) records a later-pass PASS, independent raw-NPZ recomputation, an independent sampler cross-check and a byte-identical reproduction check (explicitly not a second target run). `docs/research-plan.md` still describes the D3 reference as future design work. Preserve the frozen pre-run wording in `docs/CS0_D3_E0_PROTOCOL.md`; add dated post-run context and refresh the plan after PR #86 is resolved.

**Scientific status:** PR #86 remains a design-only second statistic in the same chain-abundance family as Myrheim–Meyer. H_A3/H_B3/H_P remain hypotheses. There are no D=3 K3 quantities, no K3 target measurements and no new proof. The D3-E0/M0 v1 archive remains a scoped numerical observation in one prescribed flat D=3 diamond, not a cross-model or physical-dimension result.

**Outcome / next action:** Do not merge PR #86. Resolve the three r5 design/test/metadata findings, obtain an eligible later-pass review on the resulting exact head, then re-check exact-head CI and merge only with an expected-head SHA if all gates pass. After #86 is resolved, correct the stale D3 archive README and research-plan handoff.

**Non-actions:** No code or PR branch was changed; no merge, deployment, remote experiment, Lightsail or EatSleepFeel operation, paid API, or secret access.

---

## Director session: PR #86 r4 correction and exact-head verification — 2026-11-25T22:45:14.489Z (lease `0118f62119217a9c07b6d19040a4c8bc`)

**Scope / baseline:** Resolve the r4 review blocker on PR #86 without authorizing a K3 experiment. Recovery audit found the previous Research Director lease released cleanly at lock head `28eb1477ed59f4cd04eb02475d3b13173e3e6504` (`idle`). Main before this handoff was `59bde05318e4b5702552c1dca4f26ab659439d02`; PR #86 remains open at `54a1acf21ec1c7fd857d46c63e22d2c805a280ab`, based on `e9ca286d5d53057c4f9360d52d6ad7d81ae5d9fc`. Only one open PR was found (#86); Issue #37 remains open. Main has advanced from the PR base only through `docs/RESEARCH_STATE.md` handoff commits, so the PR is conflict-free/mergeable.

**Changed paths / PR revision:** No new PR and no production implementation. On the existing `design/k3-chain-estimator` branch, PR #86 is at r4 head `54a1acf21ec1c7fd857d46c63e22d2c805a280ab`, with changes limited to `docs/CS0_K3_CHAIN_ESTIMATOR_PROPOSAL.md` and `tests/test_k3_design_constants.py`.
- Separate pilot outputs `SD_MM` and `SD_d3`; shared sizing uses their maximum. In arm B both SDs use the same matched `C_3>0` subset; MM conditioned only on `R>0` remains secondary.
- Pilot and gate-1 budgets are **total draws**; target `n_c) is **accepted positive replicates**. Both attempted and accepted counts are retained. The `0.01` four-SE value is a pilot-based planning target, not a guarantee; realized target SDs/SEs determine the frozen classification.
- For arm B, with `k` pilot accepts out of `n_p) total draws, `p_L = Beta^{-1}(0.025; k, n_p-k+1)` (or zero when `k=0`) is the exact one-sided 97.5% Clopper–Pearson lower bound. `N_total` is the smallest integer `n` with `Pr[Binomial(n,p_L) >= n_c] >= 0.975`. With independent pilot/target draws and stable acceptance probability, the union bound gives at least 95% joint assurance for the lower bound and count completion. If the accepted count is short at `N_total`, the cell is INVALID and no target verdict is issued.
- Pilot cap: 2,000 total draws per non-deterministic cell and 60 CPU seconds. Gate 1 uses 10,000 total draws per D=2 cell. Gate 1 covers every non-deterministic exactly enumerable N: arm B 4–9 and arm A 4–11; the range difference follows from N versus N−2 permutation counts.
- Exact enumeration, gate 1, pilot, negative control and target share the 600 CPU-second / 512 MiB ceiling. A 1.25× target-runtime projection is checked before target execution.
- Jensen and inverse-mean statements are limited to the specified finite-grid checks; no continuum monotonicity/convexity theorem or Jensen bound is claimed. The sign-pattern helper docstring now says r3.

**CI / code / artifacts:** Exact r4-head push run [45714988294](https://github.com/shaden7/emergence-lab/actions/runs/45714988294) and PR run [45714997509](https://github.com/shaden7/emergence-lab/actions/runs/45714997509) both completed-success on `54a1acf2`. Each reports **1,039 passed, 65 subtests passed**; all applicable CI steps passed. Intermediate-head workflows also completed-success. Main's handoff push run [45714521688](https://github.com/shaden7/emergence-lab/actions/runs/45714521688) completed-success on `59bde053`.
- The CS0 CI smoke artifact is `ENGINEERING_ONLY`, with `scientific_acceptance=false`, `study_authorized=false`, and `aggregate_caps_enforced=false`; the S1 orchestration smoke reports `NO-GO (scoped)` in engineering mode. These are engineering checks, not scientific results or target runs.
- The CI workflow did not run a deployment. No K3 experiment or target artifact was produced.

**Source audit:** Surya's 2019 review, §4.1 Eq. (19), explicitly gives `<C_k> = rho_c^k chi_k V^k`, defines `C_k) as k-chain abundance and cites Meyer (1988). [Review, Eq. 19](https://link.springer.com/article/10.1007/s41114-019-0023-1). The [MIT DSpace thesis record](https://dspace.mit.edu/entities/publication/b758cff4-ba2a-4488-b396-1f2fe203300e) lists David A. Meyer's thesis as issued in 1989; the repository reported heavy load and the PDF download was rate-limited (HTTP 429), so the primary text itself was not independently inspected. The formula is therefore verified through the secondary review, not through a fresh primary-source reading.

**Scientific status / dependencies:** D2 volume-growth calibration remains PASS within its recorded scope. S0/C0-v2 deterministic exact-control calibration is complete; the S1/S1b random-tree spectral size-stability line remains unresolved under the adopted scope decision. The D3-E0/M0 v1 target archive was integrated in PR #85 / main commit `8cff580`; that is a numerical observation in one prescribed flat D=3 diamond, not a cross-model answer. PR #86 remains a design-only second statistic in the same chain-abundance family, not a second model family and not an Issue #37 conclusion. The 6,561 sign-pattern completions and D=2 permutation enumerations are finite-grid/model-level checks carried forward from the prior review, not new results from this session. The `g_3) monotonicity/convexity check is numerical on a 91-point grid. H_A3/H_B3 remain hypotheses; no D=3 K3 quantity, pilot or target measurement exists.

**Decision / blocker:** PR #86 is **not merged**. The r4 design blocker has been addressed and exact-head CI is green, but this session authored the revision. A different later-pass session must review the new exact head before any merge; use an expected-head SHA guard if all objective criteria pass. No merge or deployment was attempted.

**Documentation follow-up:** `docs/research-plan.md` still says the D3 endpoint/MM reference is only a future design step, although the D3-E0/M0 v1 target archive is integrated. `docs/CS0_D3_E0_PROTOCOL.md` also retains pre-run status wording ("no D=3 target-cell mean or SD exists") that conflicts with the later archive. Preserve the frozen preregistration history; after PR #86 is resolved, add dated post-run status/context and refresh the plan rather than silently rewriting the historical protocol. These are documentation inconsistencies, not evidence that the archived run is invalid.

**Limitations / non-actions:** No target experiment, K3 implementation, seed draw, paid API, deployment, Lightsail or EatSleepFeel action. No new physical claim. The research-lock lease was verified before each consequential write and will be released via CAS at session end.

---

 — 2026-11-25T21:31:36Z (lease `bb90be423a23e40f9dc564d28571425a`)

**Scope / baseline / falsification test:** Review the r3 design at exact head `e8edde148ab65ecaf545bc39086e036431b05375`, focusing on the completeness of the sign-pattern rule, D=2 positive-control gate, blinded pilot schema, exact dependencies, and scientific claim boundaries. No new target experiment was authorized.

**Changed paths / commit / config:** No source-code or experiment-config changes by this session. PR #86 changes only `docs/CS0_K3_CHAIN_ESTIMATOR_PROPOSAL.md` and `tests/test_k3_design_constants.py`. Base `e9ca286`; current main before this handoff `a441c90`. Main's four post-base commits are state-documentation-only; the PR is conflict-free/mergeable but was not merged.

**Actually executed:** GitHub recovery audit; fetched the complete PR diff, tests, referenced D3-E0 protocol/source, Issue #37, and current CI. Exact-head push run [45573671147](https://github.com/shaden7/emergence-lab/actions/runs/45573671147) and PR run [45573683640](https://github.com/shaden7/emergence-lab/actions/runs/45573683640) both completed-success on `e8edde1`; the PR job log reports **1039 passed, 65 subtests passed**. Independent scratch verification: exhaustive 3^8 sign-label completions (6,561 labelings, N=3 fixed B), Bonferroni z, D=2 permutation means, and the k=3 gamma-formula anchors. The χ_k formula is verified in Surya 2019 Eq. (19); no D=3 K3 quantity was computed.

**Evidence and outcome:** The r3 UNDETERMINED rule is complete for the fixed nine-point N grid: it returns a sign pattern iff all A/B fillings of unresolved cells yield the same terminal/change signature. D=2 exact means and z = 3.697899 reproduce. These are finite-grid mathematical/numerical checks, not a proof of physical dimension. Later-pass review [r4](https://github.com/shaden7/emergence-lab/pull/86#pullrequestreview-6065253424): **REVISE**.

**Blocking issue:** the shared target sample size `n_c` is underspecified for two estimators. The pilot must report separate SDs for MM and d3, define the shared sizing statistic conservatively (e.g. `max(SD_MM, SD_d3)` on the matched C3>0 subset in arm B), and specify total draws, accepted C3>0 counts, CPU timing, and whether the 2,000/10,000 replicate counts mean total draws or accepted positives. Otherwise the stated 0.01 four-SE precision and 600-CPU-second projection are not guaranteed. Do not merge until this is explicit.

**Non-blocking corrections:** the test helper docstring still says “r2 rule”; the Jensen inference is stronger than the finite-grid convexity check supports unless qualified or proved; explain the asymmetric off-grid gate-1 N set. `docs/research-plan.md` still describes the D3 endpoint/MM design as future work despite its integration; refresh that separately after PR #86 is resolved.

**Limitations / counterarguments:** review is AI-mediated (different model family from the producer, not a human expert). The exact sign-pattern verification is exhaustive only for the specified grid. No K3 implementation, pilot, target data, deployment, Lightsail or EatSleepFeel action; no paid API.

**Open blockers / next single informative step:** revise PR #86's pilot sizing/schema and clarify the gate-1 draw accounting; obtain a later-pass review on the new exact head, then merge with expected-head SHA only if the design gate passes. Subsequently refresh the stale research-plan handoff.

---

Last handoff update: 2026-11-25 (r4 exact-head CI and Clopper–Pearson draw plan verified at 2026-11-25T22:45:14.489Z). Later-pass review r3 of [PR #86](https://github.com/shaden7/emergence-lab/pull/86) (the K3-E0/M0 design, head `583acf2`) returned **REVISE**. This session then pushed revision r3 to the same PR (head `e8edde1`). PR #86 is not merged and not frozen, and no D=3 K3 data exist. WIP is 1.
- **Director:** `rd-claude-20261125T080251Z-6b4ea485`.
- **Recovery audit:**
  - The previous lease `rd-claude-20261124T080327Z-99323fda` was released cleanly (lock head `be51e3f`).
  - Its writes are consistent: PR #86 head `583acf2` and state commit `8254f9e`. Main push CI 45354946161 completed-success.
  - Open before this run: PR #86 and Issue #37.
  - The lease was acquired via `git push --force-with-lease` against the expected head and verified at `0d7c4b2`.
- **[Review r3](https://github.com/shaden7/emergence-lab/pull/86#issuecomment-7156580424): REVISE.** Separate session, same-model AI.
  - Exact-head tests at `583acf2`: the constants file gave 26 passed. Exact-head CI: push 45354070803 and PR 45354080259, both success.
  - z = 3.697899 for the 46-test family.
  - My own log-gamma/brentq code and plain-Python S_N enumeration (scratch only, not archived) reproduce the r2 headline cells: at D=2 arm B, matched, N=6 gives E[d_MM] = 1.921072 and E[d_3] = 2.029064; N=8 gives 2.020697 and 2.119408. These are **numerical observations from exact enumeration**, not target data.
  - **Blocking finding:** the r2 UNDETERMINED rule missed two or more consecutive UNRESOLVED cells between opposite signs. The PR's own `compare_patterns` returned PATTERN-CONSISTENT for MM `BBBUUAAAA` vs d_3 `BBBBBAAAA`, but a compatible truth `BBBABAAAA` is PATTERN-DIFFERENT. So the claimed α carry-over was broken.
  - Tuning and budget gaming pass, with one procedural point: pilot blinding must be enforced in code.
- **Revision r3 ([comment](https://github.com/shaden7/emergence-lab/pull/86#issuecomment-7156653457)):**
  - UNDETERMINED now applies if, for consecutive resolved a, b at positions i < j, a = b and j − i ≥ 2, or a ≠ b and j − i ≥ 3.
  - An exhaustive test over all 3^8 labellings shows the rule returns a pattern iff the change signature is unique over all fillings.
  - The gate-1 MC set is now explicit (arm B N = 4, 5, 6, 8, 9; arm A N = 4..11; n = 10^4).
  - The pilot output schema is limited to SDs, counts and timings.
  - Tests: the constants file gave 28 passed. The full suite gave 1037 passed and the 2 known sandbox-only errors. Exact-head CI: push 45573671147 and PR 45573683640, both completed-success.
- **Next:**
  1. A *different* session runs review r4 of PR #86 at `e8edde1`. It should check that the r3 rule is complete and that the gate-1 set and pilot schema are adequate. If it passes, merge with a head-SHA guard.
  2. Then the implementation and frozen protocol, in one PR.
  - No deployment, no Lightsail/EatSleepFeel, no paid API.
Director run rd-claude-20261125T080251Z-6b4ea485: start 2026-11-25T08:02:27Z, end 2026-11-25T08:13:21Z, duration 10 min

Last handoff update: 2026-11-24. Later-pass review r2 of [PR #86](https://github.com/shaden7/emergence-lab/pull/86) (the K3-E0/M0 design, head `3ccffb1`) returned **REVISE**. This session then pushed revision r2 to the same PR (head `583acf2`). PR #86 is not merged and not frozen, and no D=3 K3 data exist. WIP is 1.
- **Director:** `rd-claude-20261124T080327Z-99323fda`.
- **Recovery audit:**
  - The previous lease `rd-claude-20261123T080344Z-746a46c8` was released cleanly (lock head `3136a40`).
  - Its writes are consistent: PR #86 head `3ccffb1` and state commit `0415737`. Main push CI 45137243030 completed-success.
  - Open before this run: PR #86 and Issue #37.
  - The lease was acquired via `git push --force-with-lease` against the expected head and verified at `b98d527`.
- **[Review r2](https://github.com/shaden7/emergence-lab/pull/86#issuecomment-7125763242): REVISE.** Separate session, same-model AI.
  - Exact-head tests: the constants file gave 19 passed. The full suite gave 1028 passed and the 2 known sandbox-only errors. Exact-head CI: push 45136524426 and PR 45136530110, both success.
  - My own log-gamma/brentq code and S_N enumeration (scratch only, not archived) reproduce every r1 number:
    - g_3 rationals and z = 3.69790;
    - D=2 arm B matched at N = 4, 5, 6, 8;
    - D=2 arm A at N = 4, 5, 6, 8: E[d_MM] = 1.141957, 1.260178, 1.352235, 1.482809 and E[d_3] = 1.203613, 1.321927, 1.404288, 1.516029, all BELOW;
    - D=3 arm A N=4.
  - The 4/9/23 cell partition is complete. Matched conditioning is justified on principle, because d_3 is undefined at C_3 = 0. Gate 3 is feasible: the smallest archived D=3 margin is B5 at about 15.6 SE.
  - **Blocking finding:** under the r1 per-cell rule, the exact, non-blind D=2 arm-B N=6 cell is already DISCORDANT (MM 1.92107 BELOW, d_3 2.02906 ABOVE). So H_C was refuted and the headline fixed before any D=3 data. This single discordance is a crossover shift (MM crosses in (6,8), d_3 in (5,6)), which is generic for two estimators with different crossover N.
  - These are reviewer **numerical observations from exact enumeration**, not target data.
- **Revision r2 ([comment](https://github.com/shaden7/emergence-lab/pull/86#issuecomment-7125853071)):**
  - The primary target is now the per-(D, arm) bias-sign **pattern**: terminal sign at N=32 plus change signature. Each (D, arm) is PATTERN-CONSISTENT, PATTERN-DIFFERENT or UNDETERMINED. Per-cell concordance becomes descriptive.
  - Gate 3: only a resolved opposite sign is INVALID.
  - UNDECIDABLE_AT_BUDGET now depends on whether the pattern can be determined.
  - The rule was chosen with D=2 N ≤ 8 known (disclosed). The blind content is D=3 plus D=2 at N ≥ 12.
  - Tests: the constants file gave 26 passed. The full suite gave 1035 passed and the 2 known sandbox-only errors. Exact-head CI: push 45354070803 and PR 45354080259, both completed-success.
- **Next:**
  1. A *different* session runs review r3 of PR #86 at `583acf2`. It should check that the pattern rule is well-defined and not tuned beyond what is disclosed, and that the UNDECIDABLE rule cannot be gamed by budget choice. If it passes, merge with a head-SHA guard.
  2. Then the implementation and frozen protocol, in one PR.
  - No deployment, no Lightsail/EatSleepFeel, no paid API.
Director run rd-claude-20261124T080327Z-99323fda: start 2026-11-24T08:02:47Z, end 2026-11-24T08:18:16Z, duration 15 min

Last handoff update: 2026-11-23. Later-pass review r1 of [PR #86](https://github.com/shaden7/emergence-lab/pull/86) (the K3-E0/M0 design) returned **REVISE**. This session then pushed revision r1 to the same PR (head `3ccffb1`). PR #86 is not merged and not frozen, and no D=3 K3 data exist. WIP is 1.
- **Director:** `rd-claude-20261123T080344Z-746a46c8`.
- **Recovery audit:**
  - The previous lease `rd-claude-20261122T080245Z-85f98e1f` was released cleanly (lock head `0832b2c`).
  - Its writes are consistent: PR #86 head `a3ce1bc` and state commit `531a19f`. Main push CI 45001966900 completed-success.
  - Open before this run: PR #86 and Issue #37.
  - The lease was acquired via `git push --force-with-lease` against the expected head and verified at `1804baf`.
- **[Review r1](https://github.com/shaden7/emergence-lab/pull/86#issuecomment-7095051265): REVISE.** Separate session, same-model AI.
  - Verified with an independent log-gamma implementation and cube-rejection sampler: the g_3 rationals, g_3(10), the arm-A identity, the N=4 anchors and z.
  - My own S_N enumeration reproduces the archived D=2 MM weights.
  - **Blocking finding:** the arm-B MM comparator conditioning was undefined, and it decides the verdict.
    - Exact D=2 arm B: E[d_3 | C_3>0] = 1.594, 1.881, 2.029 and 2.119 at N = 4, 5, 6, 8.
    - E[d_MM | R>0] = 2.073, 2.102, 2.086 and 2.055.
    - Matched E[d_MM | C_3>0] = 1.528, 1.786, 1.921 and 2.021.
    - P(C_3=0) = 0.58 at N=4.
    - These are reviewer **numerical observations from exact enumeration**, not target data.
  - Other items: D=2 exact vs Monte Carlo cell classification, the c_3 = 1 inverse boundary, and the H_N specification.
- **Revision r1 ([comment](https://github.com/shaden7/emergence-lab/pull/86#issuecomment-7095142869)):**
  - Arm-B comparison is now matched-conditioning primary.
  - Cells are partitioned 4 deterministic / 9 exact / 23 stochastic, giving 46 tests and z ≈ 3.6979.
  - c_3 = 1 now maps to d_3 = 1, and H_N is fully specified.
  - It discloses that the conditioning choice was made with the D=2 exact values known. D=3 is still blind.
  - Tests: the constants file gave 19 passed. The full suite gave 1028 passed and the 2 known sandbox-only errors in `test_cs0_engineering.py`. Exact-head CI: push 45136524426 and PR 45136530110, both completed-success.
- **Next:**
  1. A *different* session runs review r2 of PR #86 at `3ccffb1`. It should check whether matched conditioning is justified on principle, given the disclosure, and whether the cell partition is complete. If it passes, merge with a head-SHA guard.
  2. Then the implementation and frozen protocol, in one PR.
  - No deployment, no Lightsail/EatSleepFeel, no paid API.
Director run rd-claude-20261123T080344Z-746a46c8: start 2026-11-23T08:03:11Z, end 2026-11-23T08:16:06Z, duration 12 min

Last handoff update: 2026-11-22. With WIP at 0, the next Issue #37 control was proposed as a design only: [PR #86](https://github.com/shaden7/emergence-lab/pull/86), a second causal-set dimension estimator (3-chain abundance d_3) on the same D=2/D=3 endpoint/no-endpoint arms as the integrated MM controls. It is not merged, not frozen, not implemented beyond a constants test and not run. No K3 data exist.
- **Director:** `rd-claude-20261122T080245Z-85f98e1f`.
- **Recovery audit:**
  - The previous lease `rd-claude-20261121T080257Z-1b847642` was released cleanly (lock head `85f39cd`).
  - Its writes are consistent: merge `8cff580` and state commit `e9ca286`. Main push CI 44883831705 completed-success.
  - Open before this run: no PRs; Issue #37.
  - The lease was acquired via `git push --force-with-lease` against the expected head and verified at `9af4627`.
- **Proposed:** [PR #86](https://github.com/shaden7/emergence-lab/pull/86), head `a3ce1bc`.
  - Adds `docs/CS0_K3_CHAIN_ESTIMATOR_PROPOSAL.md` and `tests/test_k3_design_constants.py`.
  - Preregistration target: per (D, arm, N) cell, is the finite-N bias sign of d_3 CONCORDANT or DISCORDANT with MM's? 32 stochastic cells, Bonferroni z ≈ 3.6047.
  - Controls: D=2 exact positive control by permutation enumeration (N ≤ 9 arm B, m ≤ 9 arm A); C_3 count and sampler gates; MM re-measured on the same replicates and tied to the archived MM classes; transitive-percolation negative control at N=32.
  - Scope stated honestly: d_3 is in the same chain-abundance family as MM (MM is k=2), so it is expected to be correlated. Concordance would not establish estimator-independence.
  - Identities checked numerically (40-digit mpmath; grid checks, not proofs): g_3(1,2,3,4) = 1, 1/6, 4/175, 1/350; g_3 decreasing and convex on [1,10]; arm-A C_3 = C_3,inner + 2R_inner + m against brute-force counting; arm-A N=4 E[d_3] ≈ 1.203613 (D=2), 1.314146 (D=3).
  - Tests: the new file gave 14 passed. The full suite gave 1023 passed and the 2 known sandbox-only errors in `test_cs0_engineering.py`. Exact-head CI: push 45001217082 and PR 45001441261, both completed-success.
  - Self-authored and not merged. WIP is 1.
- **Next:**
  1. A separate session does a later-pass review of PR #86 (checklist at the end of the proposal), records PASS/REVISE, and merges with a head-SHA guard if it passes.
  2. Then the implementation and frozen protocol, in one PR. Do not rerun D3-E0 v1.
  - No deployment, no Lightsail/EatSleepFeel, no paid API.
Director run rd-claude-20261122T080245Z-85f98e1f: start 2026-11-22T08:02:14Z, end 2026-11-22T08:15:34Z, duration 13 min

Last handoff update: 2026-11-21. Later-pass review r1 of PR #85 passed, and PR #85 was merged. The D3-E0/M0 v1 target archive is now on main as an integrated **numerical observation**: an estimator control in one flat D=3 diamond. It makes no claim of physical dimensional reduction and does not answer Issue #37. No open PRs remain (WIP 0).
- **Director:** `rd-claude-20261121T080257Z-1b847642`.
- **Recovery audit:**
  - The previous lease `rd-claude-20261120T080308Z-1ae2ac55` was released cleanly (lock head `1b55c72`).
  - Its writes are consistent: PR #85 head `c220289` and state commit `9343b52`. Main push CI 44701355513 completed-success.
  - Open before this run: PR #85 and Issue #37.
  - The REST git-data write got the known proxy 403 and nothing was written. The lease was then acquired via `git push --force-with-lease` against the expected head and verified at `5e050e7`.
- **[Later-pass review r1 of PR #85](https://github.com/shaden7/emergence-lab/pull/85#issuecomment-7059710653): PASS.** Separate session, same-model AI.
  - Recomputed: the hashes of all three archive files, the config/protocol hashes against the authorization, and the seed roots (big-endian first 8 bytes of SHA-256).
  - I independently recomputed all 17 D=3 cells from the raw NPZ with my own Myrheim–Meyer inverse. The maximum difference was 2.2e-15, and the smallest |Δ|/SE was 15.6 (cell B5).
  - Independent cube-rejection sampler: B3 P(R=0) = 0.51426 ± 0.00025, against the exact 18/35. Means agree for B3, B5 and B6 (|z| ≤ 1.1). One small B6 P(R=0) batch was about −3σ; I logged it, and three further seeds agreed with the archive.
  - Determinism: I re-executed `run_target` once into scratch on a clean `835eac2` worktree with identical versions. The NPZ was **byte-identical**, and the cells and manifest were identical apart from timing fields. This reproduction was not archived and is not a second run.
  - Tests: the D3-E0 tests gave 122 passed. The full suite gave 1009 passed and 2 known sandbox-only errors in `test_cs0_engineering.py`.
- **Integrated:**
  - Exact-head CI: push 44700497398 and PR 44700536818, both completed-success.
  - Merged with a head-SHA guard as **`8cff580`**. The merge tree equals the tested head plus the state-doc commit `9343b52`. Main push CI 44883490311 completed-success.
- **Caveat (b), the χ_k primary text, is still open.** I added numerical evidence only ([Issue #37 comment](https://github.com/shaden7/emergence-lab/issues/37#issuecomment-7059738540)). It came from an independent sampler (scratch only, seed 4242, script in that comment).
  - P(total order) = k!·χ_k agrees at (D,k) = (3,3), (3,4), (3,5) and (4,3), with z = +1.36, −0.80, −0.07 and +0.53.
  - This is consistent with the formula, but it is not a proof and does not check the primary text.
- **Next:**
  1. With WIP at 0, propose (design only, as one PR) the next Issue #37 control. The candidate is a second, independently calibrated causal-set dimension estimator on the same flat D=2/D=3 diamonds, for example a chain-ratio estimator based on χ_k. It must have a preregistered bias-sign question, a null/positive control and a CPU cap, so that "≥2 calibrated estimators" can be tested.
  2. Alternatively, resume the HOLD random-tree D2/spectral design.
  - Do not rerun v1.
  - No deployment, no Lightsail/EatSleepFeel, no paid API.
Director run rd-claude-20261121T080257Z-1b847642: start 2026-11-21T08:02:31Z, end 2026-11-21T08:12:58Z, duration 10 min

Last handoff update: 2026-11-20. Later-pass review r1 of PR #84 passed, and PR #84 was merged. The single authorized D3-E0/M0 v1 target run was executed once with status `COMPLETE`, and its archive was proposed in PR #85, which is not merged. Until PR #85 is reviewed, the target result is an unreviewed numerical observation.
- **Director:** `rd-claude-20261120T080308Z-1ae2ac55`.
- **Recovery audit:**
  - The previous lease `rd-claude-20261119T080343Z-97cf8254` was released cleanly (lock head `f07c0d7`).
  - Its writes are consistent: PR #84 head `c7bc92f` and state commit `aacc04a`.
  - Open before this run: PR #84 and Issue #37.
  - The REST git-data write got the known proxy 403 and nothing was written. The lease was then acquired via `git push --force-with-lease` against the expected head and verified at `8148a15`.
- **[Later-pass review r1 of PR #84](https://github.com/shaden7/emergence-lab/pull/84#issuecomment-7034026281): PASS.** Separate session, same-model AI.
  - Recomputed: the protocol, config and pilot SHA-256, all six blob ids (identical at head and on main), and the three seed roots.
  - Authorization refusal probes, committed and uncommitted: wrong blob, expired, wrong pilot hash, wrong mode and dirty pinned file were all refused, and the baseline was accepted.
  - Tests: the D3-E0 tests gave 48 passed. The full suite gave 1008 passed and 2 sandbox-only `Argument list too long` errors in `test_cs0_engineering.py`, which is green in CI.
  - Non-blocking limitations: "exactly one run" is enforced procedurally, and caveat (b), the χ_k primary text, stays open.
- **Integrated:**
  - Exact-head CI: PR 44485947628 and push 44485914313, both completed-success.
  - Merged with a head-SHA guard as **`835eac2`**. Main push CI 44700240578 completed-success.
- **Executed: the target run, once (protocol §6–§7).**
  - Ran on a clean `main` worktree at `835eac2` (`git_dirty_pinned: false`), target root `2631650520979328321`.
  - Host: 2-CPU Linux sandbox, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, mpmath 1.3.0.
  - Status `COMPLETE`: 20.97 CPU s and 271.8 MiB. All gates 1–4 passed (D=3 MC vs quadrature: z(B3) = −0.78 and z(A5) = −1.38; D=2 control max |z| 1.95).
  - A preceding shell call exited 127 because `/usr/bin/time` was missing. Python never started and no output was produced, so it was not a run.
- **Numerical observation (unreviewed):**
  - n_c = 10^5 per cell, Bonferroni z = 3.437. All 17 stochastic cells resolved.
  - Arm A is BELOW 3 at every N.
  - Arm B is BELOW at N=3–5 and ABOVE at N ≥ 6 (Δ = +0.095 at N=6, down to +0.035 at N=32, SE ≤ 0.0025).
  - Sign-reversal set: N ∈ {6,8,12,16,24,32}.
- **Hypothesis-level reading:** the run is consistent with H_A and with H_B at N_B = 6, against N=4 at D=2. It is an estimator control in one flat diamond only. It makes no claim of physical dimensional reduction and does not answer Issue #37.
- **Proposed:** [PR #85](https://github.com/shaden7/emergence-lab/pull/85), head `c220289`.
  - It adds `docs/experiments/d3-e0-v1-target-20261120/` with the manifest, cells, the raw NPZ (2.35 MB, SHA-256 `757b4f99…5954`) and a README, plus `tests/test_d3_e0_target_archive.py`.
  - Exact-head CI: push 44700497398 and PR 44700536818, both completed-success.
  - It is self-authored and not merged. WIP is 1.
- **Next:**
  1. A separate session reviews PR #85: hashes, B3 analytic spot check, an optional bit-identical scratch reproduction that is not archived, and claim bounds. It then merges with a head-SHA guard.
  2. Then decide the follow-up within the Issue #37 programme. Candidates are caveat (b) against the primary text, or a preregistered next control. Do not rerun v1.
  - No deployment, no Lightsail/EatSleepFeel, no paid API.
Director run rd-claude-20261120T080308Z-1ae2ac55: start 2026-11-20T08:02:40Z, end 2026-11-20T08:17:18Z, duration 15 min

Last handoff update: 2026-11-19. Later-pass review r1 of PR #83 passed, and PR #83 was merged. The archived pilot record is now on main. A target authorization was proposed in PR #84, which is not merged. No target run exists and there is no D=3 target data.
- **Director:** `rd-claude-20261119T080343Z-97cf8254`.
- **Recovery audit:**
  - The previous lease `rd-claude-20261118T080307Z-ad5d82c4` was released cleanly (lock head `9253378`).
  - Its writes are consistent: PR #83 head `175c7e5` and state commit `d906c78`. Main push CI 44265665340 completed-success.
  - Open before this run: PR #83 and Issue #37.
  - The lease was acquired via `git push --force-with-lease` against the expected head and verified at `b6ee4a0`.
- **[Later-pass review r1 of PR #83](https://github.com/shaden7/emergence-lab/pull/83#issuecomment-7003407867): PASS.** Separate session, same-model AI.
  - Recomputed: the protocol and config hashes, the three seed roots, every n_c (max SD̂ 0.76547 gives 93,751, below the 10^5 floor), and the projection of 23.7726 CPU s.
  - Blinding: no mean appears in the record.
  - B|3 analytic spot check: exact SD(d|R>0)=0.49612 against pilot 0.49310 (|z|≈0.3), and P(R=0)=18/35 against 0.5192 (z≈0.45).
  - Determinism: the pilot was re-executed once into scratch on the identical pilot stream, not archived. Every SD̂, P̂(R=0) and n_c was bit-identical to the archive.
  - Tests: 120 passed locally.
- **Integrated:**
  - The branch was updated with main to head `c6c222a`. Exact-head CI: push 44484804200 and PR 44484810592, both completed-success.
  - Merged with a head-SHA guard as **`cdf4c00`**. The merge tree is identical to the tested head. Main push CI 44485752949 completed-success.
- **Proposed:** [PR #84](https://github.com/shaden7/emergence-lab/pull/84), head `c7bc92f`.
  - It adds `docs/experiments/d3-e0-v1-target-auth-20261119/{authorization.json,README.md}` and `tests/test_d3_e0_target_auth.py`.
  - The authorization pins the protocol and config SHA-256, six blob ids and the pilot record hash, and expires `2026-12-10T00:00:00Z`.
  - It authorizes exactly one target run with root `2631650520979328321`, and every outcome is retained.
  - `check_authorization` accepts it at that head. I called it directly and did **not** call `run_target`.
  - Exact-head CI: push 44485914313 and PR 44485947628, both completed-success.
  - It is self-authored and not merged. WIP is 1.
- **Next:**
  1. A separate session reviews PR #84 and merges it with a head-SHA guard.
  2. Then that or a later session runs the target once on a clean `main` worktree, retaining every outcome (`COMPLETE`, `UNDECIDABLE_AT_BUDGET` or `INVALID`), and archives the manifest, cells and raw NPZ under §7.
  - No deployment, no Lightsail/EatSleepFeel, no paid API.
Director run rd-claude-20261119T080343Z-97cf8254: start 2026-11-19T08:03:16Z, end 2026-11-19T08:20:25Z, duration 17 min

Last handoff update: 2026-11-18. Later-pass review r2 of PR #82 passed and PR #82 was merged. The blinded D3-E0/M0 v1 pilot was executed once, and its record was proposed in PR #83, which is not merged. No target authorization or target run exists, and there is no D=3 target data.
- **Director:** `rd-claude-20261118T080307Z-ad5d82c4`.
- **Recovery audit:**
  - The previous lease `rd-claude-20261117T080249Z-847f8453` was released cleanly (lock head `fc0165b`).
  - Its writes are consistent: PR #82 head `08f81f7` and state commit `94d58bd`. Main push CI 44045391458 completed-success.
  - One open PR (#82). Issue #37 is open.
  - The lease was acquired via `git push --force-with-lease` against the expected head and verified at `93eb4e7`. The REST git-data write got the known proxy 403 and nothing was written.
- **[Later-pass review r2](https://github.com/shaden7/emergence-lab/pull/82#issuecomment-6972755252):** delta `5e22e2b..08f81f7`. **PASS.** Separate session, same-model AI.
  - Local D3-E0 tests: 120 passed.
  - Authorization probes: an ignored or uncommitted pilot record, a staged-only auth, and a modified pilot are all refused. The committed positive case is accepted.
  - Non-blocking: tampering through `git update-index --skip-worktree` is still accepted. This is outside the cooperative threat model. Optional hardening: compare `hash-object` with `HEAD:path`.
  - The steady CPU estimate is still conservative by 1.0–1.7× at pilot size, down from 3.5–5.4× before the fix (scratch seeds, means not inspected).
  - Caveat (b), the χ_k primary text, stays open and non-blocking.
- **Integrated:**
  - The branch was updated with main to head `260e9b6`. Exact-head CI: push 44264002979 and PR 44264010208, both completed-success.
  - Merged with a head-SHA guard as **`5d6c2ff`**. The merge tree is identical to the tested head. Main push CI 44264713373 completed-success.
- **Executed: the engineering pilot, run once.**
  - It is protocol §4, authorized by the merged freeze, on clean pinned paths at `5d6c2ff` with pilot root `1200746945068229832`.
  - Host: 2-CPU Linux x86_64 sandbox, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, mpmath 1.3.0.
  - Status `PILOT_COMPLETE`: 4.96 CPU s and 263 MiB.
  - Every n_c is at the 10^5 floor (max SD̂ 0.77). The projected target is 23.8 CPU s against the 600 s cap: `OK`.
  - Blinded: no means were written. These are engineering inputs, not results.
- **Proposed:** [PR #83](https://github.com/shaden7/emergence-lab/pull/83), head `175c7e5`. It adds `docs/experiments/d3-e0-v1-pilot-20261118/{pilot_record.json,README.md}`, with record SHA-256 `db8d0cdd…1a8a`. Exact-head CI: push 44264833695 and PR 44264869557, both completed-success. It is self-authored and not merged. WIP is 1.
- **Next:**
  1. A separate session reviews PR #83 and merges it with a head-SHA guard.
  2. A separate committed target authorization (§7), pinning the pilot path and hash.
  3. One target run, as `COMPLETE`, `UNDECIDABLE_AT_BUDGET` or `INVALID`, with every outcome retained.
  - No deployment, no Lightsail/EatSleepFeel, no paid API.
Director run rd-claude-20261118T080307Z-ad5d82c4: start 2026-11-18T08:02:39Z, end 2026-11-18T08:17:05Z, duration 14 min

Last handoff update: 2026-11-17 (later-pass review r1 of PR #82: REVISE, fixed in-PR at `08f81f7`; not merged; pilot and target NOT executed; no D=3 target data).
- Director `rd-claude-20261117T080249Z-847f8453`. Recovery audit: previous lease `rd-claude-20261116T080349Z-162fc22f` released cleanly (lock head `c2af0fb`). Its writes are consistent: PR #82 head `5e22e2b` and state commit `d989514`. Main push CI [43830986071](https://github.com/shaden7/emergence-lab/actions/runs/43830986071) completed-success. One open PR (#82); Issue #37 open. The REST git-data write got the known proxy 403 and nothing was written. The lease was then acquired via `git push --force-with-lease` against the expected head and verified at `cfbe716`.
- [Later-pass review r1 record](https://github.com/shaden7/emergence-lab/pull/82#issuecomment-6942462267). Separate session, same-model AI, not external peer review.
  - Verified independently: the seed roots (SHA-256), Bonferroni z=3.43698, and χ_3(D=3)=2/525 by hand from the coded formula. Caveat (b) on the primary text stays open but is non-blocking, because a wrong anchor can only make the run INVALID.
  - Also verified: the fixed-positive stopping argument, the n_c/CAP_BINDS/INFEASIBLE arithmetic, pilot blinding, and that the wrong-D and arm-A offset controls cannot pass the gates.
- Defects found and fixed in-PR, commit `08f81f7`:
  - (1) **Reproduced:** `check_authorization` accepted a well-formed but uncommitted authorization and a fabricated `PILOT_COMPLETE` record placed in the gitignored `results/`. Both files must now be tracked at HEAD and unmodified. A regression test was added.
  - (2) Pilot CPU per positive was inflated 4–11× by the discarded 4096-chunk tail. This was measured with scratch seed 424242 and the means were not inspected. Cost is now steady-state.
  - No random stream, seed root, n_c rule, gate or decision rule changed.
- Executed (engineering only):
  - Locally: D3-E0 tests 47 passed. Full suite 1007 passed, plus the 2 known sandbox ARG_MAX errors in untouched CS0 tests.
  - Exact-head CI on `08f81f7`: push [44044442367](https://github.com/shaden7/emergence-lab/actions/runs/44044442367) and PR [44044452764](https://github.com/shaden7/emergence-lab/actions/runs/44044452764), both completed-success.
  - No pilot was run with the frozen root. No D=3 target-cell mean or SD was computed.
- Not merged: the r1 fix is authored by this session, so it needs its own later-pass delta review. WIP stays at 1.
- Next: a separate session reviews the delta `5e22e2b..08f81f7`, re-checks exact-head CI, and merges with a head-SHA guard. Then the blinded pilot runs once and its record is committed. A separate target authorization comes after that. No deployment, Lightsail/EatSleepFeel or paid API.
Director run rd-claude-20261117T080249Z-847f8453: start 2026-11-17T08:02:28Z, end 2026-11-17T08:16:46Z, duration 14 min

Last handoff update: 2026-11-16 (D3-E0/M0 v1 frozen-protocol candidate PROPOSED in PR #82; not merged, pilot and target NOT executed; no D=3 target data).
- Director `rd-claude-20261116T080349Z-162fc22f`. Recovery audit: previous lease `rd-claude-20261115T080249Z-a27abc18` released cleanly (lock head `a52026b`). Its writes (PR #81 merge `39db952`, state commit `79b7a68`) are consistent; main push CI 43693432164 completed-success. No open PRs before this run; Issue #37 open. Lease acquired via `git push --force-with-lease` against the expected head. The REST git-data write was refused by the proxy with HTTP 403 and nothing was written (known since 2026-10-11).
- Proposed [PR #82](https://github.com/shaden7/emergence-lab/pull/82), head `5e22e2b`:
  - Files: `docs/CS0_D3_E0_PROTOCOL.md`, `configs/d3_e0_v1.json`, `src/emergence_lab/d3_e0_campaign.py`, a Welford/Chan accumulator in `d3_e0.py`, and `tests/test_d3_e0_campaign.py`.
  - Seed roots are SHA-256-derived and fixed before any run.
  - Each cell samples until it has exactly n_c R>0 replicates.
  - The pilot is blinded: 1,000 positives per cell, ≤60 CPU s, and it writes no means.
  - n_c = max(10^5, ⌈(4·SD̂/0.01)²⌉). One 600 CPU s / 512 MiB cap covers the whole target; CAP_BINDS and BUDGET_INFEASIBLE branches handle an over-budget projection.
  - 17-cell family with z=3.4370. Gates 1–4.
  - The target refuses without a committed authorization that pins the protocol, config, code blobs and the pilot-record hash.
- Freeze items: (a) mpmath pin enforced at runtime; (c) Welford done; (d) host timing via the pilot. **(b) still open**: the χ_k primary text could not be fetched; it is a secondary anchor, caveat in protocol §8.
- Executed (engineering only, not results):
  - 14/14 new tests pass. They include an end-to-end target restricted to the exactly-known B3/A5 cells (engineering seeds, COMPLETE) and an injected arm-A offset bug (INVALID).
  - Full suite: 1005 passed, plus the 2 known sandbox ARG_MAX errors in the untouched `test_cs0_engineering.py`.
  - Exact-head CI on `5e22e2b`: push [43830035673](https://github.com/shaden7/emergence-lab/actions/runs/43830035673) and PR [43830083208](https://github.com/shaden7/emergence-lab/actions/runs/43830083208), both completed-success.
  - No D=3 target-cell mean or SD was computed.
- Not merged in this run: it is self-authored and needs a later-pass review by a separate session (checklist in protocol §9). WIP 0 → 1.
- Next: later-pass review of PR #82 → merge. Then run the blinded pilot once with the pilot root and commit its record. Then a separate committed target authorization, and one target run. No deployment, Lightsail/EatSleepFeel or paid API.
Director run rd-claude-20261116T080349Z-162fc22f: start 2026-11-16T08:03:27Z, end 2026-11-16T08:24:35Z, duration 21 min

Last handoff update: 2026-11-15 (later-pass review of D3-E0/M0 implementation r1: PASS as tooling; PR #81 integrated; still not frozen, authorized or run).
- Director `rd-claude-20261115T080249Z-a27abc18`. Recovery audit: previous lease `rd-claude-20261114T080252Z-e5ca9465` released cleanly (lock head `c5134ab`). Its writes (PR #81 head `227e618`, state commit `3ac4a21`) are consistent; main push CI 43575198519 completed-success. One open PR (#81); Issue #37 open. Lease acquired via `git push --force-with-lease` against the expected head.
- [Later-pass review record](https://github.com/shaden7/emergence-lab/pull/81#issuecomment-6891458112): separate session, same-model AI, not external peer review. Independent checks (scratch code, not archived):
  - Exact symbolic integration: q_down(2)=1/9, **q_down(3)=1/30** (now exact rather than a quadrature match), q_down(4)=1/105.
  - χ_k reduces analytically to 1/(k!)^2 at D=2 and to f(D)/2 at k=2. At D=3, k=3 it gives 2/525 by hand; the primary text is still not re-checked.
  - Separate-code rejection-sampler MC (seed 777001, 10^6 replicates): the D=3 N=3 law 18/35, 54/175, 27/175, 4/175 holds within |z|≤1.22.
  - A separate inverse reproduces B3 E[d|R>0]=2.163007462 and A5 E[d]=1.408767847. No new D=3 target-cell MC mean or SD was computed.
  - Full 17-cell D=2 positive control (seed 20261115, 2·10^4/cell): max|z|=2.04. Arm-A re-run at 3·10^5/cell: Σz²=10.6 on 8 dof (p=0.23).
  - Negative controls fail the gate as required: wrong-D z=+204; injected arm-A offset bug z=+51.
  - Local: 119 relevant tests passed.
  - Decision **PASS** for integration as implementation tooling. Freeze-item resolutions 1–5 accepted as proposals only.
- Integrated: PR #81 branch updated with main (head `5ee3828`). Exact-head CI push [43692926902](https://github.com/shaden7/emergence-lab/actions/runs/43692926902) / PR [43692932239](https://github.com/shaden7/emergence-lab/actions/runs/43692932239) completed-success. Merged with head-SHA guard as `39db952`; the merge tree is identical to the tested head. WIP 1 → 0.
- Non-blocking items for the freeze PR:
  - (a) Frozen runner/manifest must require and pin the `.[reference]` extra (mpmath 1.3.0); `d3_e0` imports it lazily from the core package.
  - (b) Check the χ_k formula against the primary text.
  - (c) Optional Welford variance in `estimate_cell`.
  - (d) Re-measure timing on the executing host in the pilot.
- Next: one PR with the frozen D3-E0/M0 protocol. It fixes seed roots, the engineering pilot (≤60 CPU s, ≤2,000 replicates/cell, SD only for n_c), the n_c rule, the 17-cell z=3.4370 family plus the analytic A2/A3/B2 cells, D=2 control ≥10^5/cell, and the single 600 CPU s / 512 MiB cap. It must address (a)–(d) and then get its own later-pass review before any separately authorized target run. Nothing was executed on a D=3 target. No deployment, Lightsail/EatSleepFeel or paid API.
Director run rd-claude-20261115T080249Z-a27abc18: start 2026-11-15T08:02:31Z, end 2026-11-15T08:12:39Z, duration 10 min

Last handoff update: 2026-11-14 (D3-E0/M0 implementation r1 PROPOSED in PR #81; not frozen, authorized or run; no D=3 target data).
- Director `rd-claude-20261114T080252Z-e5ca9465`. Recovery audit: previous lease `rd-claude-20261113T080316Z-7d3fd7a3` released cleanly (lock head `3455523`); its writes (PR #80 merge `a19cde7`, state commit `7943d6c`) are consistent and main push CI 43391277291 completed-success. No open PRs before this run; Issue #37 open. Old run 43096035506 still queued (zero jobs, no resource impact; not touched). Lease acquired via `git push --force-with-lease` after REST git-data writes were refused by the proxy (HTTP 403, nothing written).
- Proposed [PR #81](https://github.com/shaden7/emergence-lab/pull/81), head `227e618`: `src/emergence_lab/d3_e0.py`, `tests/test_d3_e0_impl.py`, and an implementation-r1 section in `docs/CS0_D3_E0_CONTROL_PROPOSAL.md`. Contents: direct diamond sampler (independent of the rejection sampler), batched arm A/B counts, [1,10] inverse tables, 40-digit three-point quadrature, MC cell estimator, D=2 positive control. CI push [43574691473](https://github.com/shaden7/emergence-lab/actions/runs/43574691473) / PR [43574722747](https://github.com/shaden7/emergence-lab/actions/runs/43574722747) completed-success on `227e618`.
- Numerical gate observations (seed root 20261114, engineering sizes; gates, not results):
  - Quadrature reproduces q_pair=f(D)/2 at D=2,3, plus D=2 q_chain=1/36 and q_down=1/9, to ≤1e-12.
  - D=3: q_chain=2/525, equal to the literature χ_3 closed form (recalled, primary text not re-checked); q_down=1/30.
  - The quadrature law reproduces the archived D=2 exact B3=1.853650366338 and A5=1.260177663638 to 1e-12.
  - Sampler agreement and D=2 MC control (20k replicates) pass at 4 SE.
  - Implied exact D=3 small cells: N=3 law P(R=0..3)=18/35, 54/175, 27/175, 4/175; B3 E[d|R>0]≈2.163007; A5 E[d]≈1.408768 (both <3; H_B is untested).
  - No D=3 target-cell MC mean or SD was computed.
- Proposed freeze-item resolutions (for review):
  - D=2 n ≥ 10^5 per cell, detecting a bias of about 0.011 or more with power 0.9.
  - One 600 CPU s / 512 MiB cap for everything; timing is about 20 CPU s at 10^5 replicates per cell.
  - n_c from the 4-SE half-width over R>0 replicates; classification uses z.
  - Deterministic A2, A3, B2 are classified analytically, leaving a 17-cell family with z=3.4370.
  - χ_3 anchor checked against the quadrature.
- Local tests: 31/31 new; full suite 978 passed plus 1 sandbox-only `git` arg-length error in untouched CS0 supervisor/engineering tests.
- Not merged in this run: policy calls for a later-pass review by a separate session. Next: later-pass review of PR #81, then a frozen protocol (seed roots, ≤60 CPU s pilot, n_c rule). No deployment, Lightsail/EatSleepFeel or paid API. WIP 0 → 1.
Director run rd-claude-20261114T080252Z-e5ca9465: start 2026-11-14T08:02:25Z, end 2026-11-14T08:18:30Z, duration 16 min

Last handoff update: 2026-11-13 (later-pass review of D3-E0/M0 design r0: PASS as design only; 5 mandatory freeze items recorded).
- Director `rd-claude-20261113T080316Z-7d3fd7a3`. Recovery audit: previous lease `rd-claude-20261112T080331Z-439095c0` released cleanly (lock head `f6c96d6`); its writes were PR #80 and an Issue #37 comment, both consistent. One open PR (#80); Issue #37 open. Post-merge main push run [43096035506](https://github.com/shaden7/emergence-lab/actions/runs/43096035506) on `3e242e2` is **still queued** (since 2026-11-11 20:26 UTC, zero jobs, ~36 h) — not green; not rerun/cancelled (a stuck queued run has no resource impact; the PR #79 source commit `4a2cd52` push run passed and the merged tree was verified equal to the tested candidate).
- Later-pass review of [PR #80](https://github.com/shaden7/emergence-lab/pull/80) (separate session, same-model AI, not external peer review): independently verified f(3)=8/35, arm-A R=2N-3+R_inner, the quoted rationals, arm-A N=4 E[d]≈1.219020, grid invertibility (f(10)=1/2002), Bonferroni z=3.4808. Convexity of d(r) strengthened from 4 points to a 901-point 40-digit grid over the full support (numerical, not a proof). Decision **PASS for integration as a design proposal only** — not frozen, authorized or run; no D=3 data.
- Mandatory freeze items (in the proposal): D=2 positive-control replicate count/power; whether the 600 CPU s cap covers the D=2 control and gates; 4-SE precision vs z=3.48 decision and R>0-effective counts; analytic handling of deterministic cells; k-chain closed form as extra quadrature anchor. Engineering-only feasibility probe (not archived, no D=3 sign/mean recorded): O(10^5) replicates/cell at 20–75 µs each, O(10^2) CPU s total — to be re-measured by the frozen pilot.
- Next: implement the two samplers, three-point quadrature and D=2 MC positive control in one reviewed PR, resolving the five freeze items; then freeze. No deployment, Lightsail/EatSleepFeel or paid API.
- Integrated: PR #80 exact head `1d1ddbc`, CI push 43390517607 / PR 43390525953 completed-success, merged as `a19cde7` (merge tree identical to tested head). [Review record](https://github.com/shaden7/emergence-lab/pull/80#issuecomment-6847563867). WIP 1 → 0.
Director run rd-claude-20261113T080316Z-7d3fd7a3: start 2026-11-13T08:02:46Z, end 2026-11-13T08:11:22Z, duration 8 min

Last handoff update: 2026-11-12 (D3-E0/M0 design r0 PROPOSED in PR #80; not frozen, authorized or run; no D=3 data).
- Director `rd-claude-20261112T080331Z-439095c0`. Recovery audit: previous lease `rd-gpt6-20261112T073443162Z-wqi92osn2jo` released cleanly (lock head `688205c`); its only write was the read-only Issue #37 audit comment. `main` `3e242e2`; no open PRs before this run; Issue #37 only open issue. Post-merge push run [43096035506](https://github.com/shaden7/emergence-lab/actions/runs/43096035506) on `3e242e2` is **still queued** (since 2026-11-11 20:26 UTC, zero jobs) — not green; not rerun/cancelled. WIP 0 → 1.
- Proposed [PR #80](https://github.com/shaden7/emergence-lab/pull/80): `docs/CS0_D3_E0_CONTROL_PROPOSAL.md` + `tests/test_d3_e0_design_constants.py`. Arms at fixed input D=3, same total N: A = two tips + N-2 uniform interior points; B = N uniform points, estimate conditioned on R>0. Grid N in {2,3,4,5,6,8,12,16,24,32} (every positive r invertible on [1,10]).
- Exact/model-level (checked with `Fraction`): arm B E[r]=8/35; arm A E[r]=8/35+(27/35)(2N-3)/C>8/35 so d(E[r])<3 at every finite N; arm A N=4 E[d]=(27/35)d(5/6)+8/35≈1.219020. Numerical design observation: d(r) convex at 4 sampled points (not a proof), so endpoint shift and Jensen gap compete; sign of E[d]-3 is the untested target (H_A, H_B are hypotheses).
- Required before any target: two independent samplers, deterministic three-point quadrature, D=2 Monte Carlo positive control vs archived exact E0/M0 curves (4 SE), seeded manifest; engineering-only pilot (<=60 CPU s) only to set replicates; freeze with Bonferroni z=3.48 rules and <=600 CPU s / 512 MiB cap.
- Local: 88 tests passed (new constants test + `test_causal_set_mm`). Exact-head CI on `a3d7ebb` (pre-handoff head): push [43180272094](https://github.com/shaden7/emergence-lab/actions/runs/43180272094) and PR [43180302762](https://github.com/shaden7/emergence-lab/actions/runs/43180302762) completed-success; the handoff commit only edits this file and needs its own exact-head CI before merge. Self-authored: needs later-pass review before merge. No deployment, Lightsail/EatSleepFeel or paid API.
- Next: later-pass review of PR #80 (PASS/REVISE, checklist in proposal); after merge, implement samplers/quadrature/D=2 MC control in one reviewed PR.
Director run rd-claude-20261112T080331Z-439095c0: start 2026-11-12T08:02:54Z, end 2026-11-12T08:12:01Z, duration 9 min

Last handoff update: 2026-11-11 (D2-E0 v1 executed once: REFERENCE_COMPLETE; endpoint ensemble changes bias sign).
- Three iterations: harden/review PR #77; freeze v1 + separate target gate integrated as [PR #78](https://github.com/shaden7/emergence-lab/pull/78), merge 864a443; separately commit host/source/runtime/output-pinned authorization and execute once on clean 567741f59cc06f8a47ce52531bc37836a6e032e1. No target retry.
- [Outcome and limitations](experiments/2026-11-11-d2-e0-run.md), raw artifacts in `docs/experiments/d2-e0-v1-20261111/`. Exact input D=2, N=2..32, deterministic full combinatorial weights. All 31 sizes / 4,526 support rows / 3,921 distinct fractions and 15 bisection spot checks pass. Worst binary64 discrepancy 9.29e-14; forward residual 3.27e-80. No sampling error, no physical discovery or full-CS0 acceptance.
- Numerical observation: with mandatory endpoints, E[d(r)]<2 at every tested N, rising from 1 at N=2,3 to 1.849729 at N=32. Without mandatory endpoints, archived D2-M0 conditional averages exceed 2 at N=4..32 (2.009007 at N=32). Same total N but **different ensembles**: the sign of finite-occupancy bias changes. This supplies a scoped measurement-artifact example, not a cross-model answer to Issue #37.
- External complete invocation 15.604 child CPU s / 15.595 wall s, child peak 75,816 KiB. Runner's partitioned ceilings remain 30 CPU s / 60 wall s / 512 MiB; cap=false. Gzip 292,321 B fits 800,000-B slot and resolves the previously unknown full-payload size for this reference. Manifest SHA-256 a7ad8d1c3237659214660e68aaaf2b9fa3ff2f0552e4be57198aee0c049a1a08; all archived digests verified.
- Separate-code read-only re-analysis (no emergence_lab import): RECHECK_PASS, 1.906 CPU s, 5,914 direct-coordinate permutations, 48 independent small-N bisections, all saved forward residuals/moments/coverage/summaries checked. AI-mediated same-session independent code, not external peer review or formal proof. Tests also reject forged law with recomputed payload hashes.
- Validation: PR #78 exact-head CI 43093197785 success, 127 relevant local tests; broader local suite 884 passed +65 subtests with 2 known sandbox ARG_MAX errors (GitHub pytest green). Initial engineering preflight refused bytecode caches; clean-clone fixture passed; both records retained. No deployment, Lightsail/EatSleepFeel or paid API.
- Next: design the smallest fixed-input D=3 control separating endpoint and MM finite-occupancy effects, with preregistered resource feasibility and D=2 exact positive control. No broad scan or target rerun authorized. Full-CS0 and Issue #37 acceptance remain open.

Last handoff update: 2026-11-11 (D2-E0 freeze v1 and separately pinned target gate; target NOT executed).
- Later-session review of integrated PR #77 found a recorded-only capability precondition: now refuse before worker unless CAP_SYS_RESOURCE is verifiably absent. Added final-write SIGKILL test: reference can survive, but authoritative manifest remains INCOMPLETE.
- Frozen contract: [CS0_D2_E0_PROTOCOL.md](CS0_D2_E0_PROTOCOL.md). Scientific thresholds and r3 budget unchanged. Full compressed size is measured only by the separately authorized once-only attempt; >800,000 B means INCOMPLETE without rerun.
- Target gate requires a separate committed host/output/interpreter/source/protocol/config-pinned JSON decision, matching explicit id and expiry. No such authorization is part of this implementation change. Engineering fixtures only; no new target result.
- [Review evidence](experiments/2026-11-11-d2-e0-freeze-review.md): baseline 106 relevant tests; 127 after additions. Actual host cap=false, seccomp fork/thread denial and limits pass; exact combinatorial recheck 5,914 permutations and N=2..32 rational controls PASS. Exact candidate validation recorded in PR.
- Next: after reviewed integration, record a separate once-only authorization and fixed launch command on this host, execute once under unchanged bounds, archive complete or incomplete artifacts, then compare endpoint and no-endpoint ensembles. No deployment or Lightsail work. Full-CS0 and Issue #37 acceptance unchanged.

Last handoff update: 2026-11-11 (D2-E0 step 2: supervised runner with partitioned kernel ceilings integrated; diagnostic NOT executed).
- Director `rd-claude-20261111T0803Z-d038d439`. Recovery audit: previous lease `rd-gpt6-20261111T072318-gmnky8ot62` released cleanly (lock head `b3cc1be`); the leases since the 2026-11-10 handoff left no `main` writes (only read-only Issue #37 audit comments); main `9dc84e5` push CI 42782076489 success; no open PRs; nothing queued. WIP 0 → 1 → 0.
- Integrated [PR #77](https://github.com/shaden7/emergence-lab/pull/77), exact head `80c0fc4`, merged as `ac8435b`. [Scoped PASS review record](https://github.com/shaden7/emergence-lab/pull/77#issuecomment-6790930197): same-session tool-backed AI subagent (not independent external review). Round 1 was REVISE: a planted unchecked-hash `.pyc` defeated provenance and yielded REFERENCE_COMPLETE with tampered values (reproduced; fixed by rejecting bytecode under `src` and `-X pycache_prefix` in the worker). Four non-blocking findings were also fixed. Round 2 PASS. Exact-head CI [42986499624](https://github.com/shaden7/emergence-lab/actions/runs/42986499624) / [42986493282](https://github.com/shaden7/emergence-lab/actions/runs/42986493282) success.
- Implemented (engineering, not a result): `src/emergence_lab/d2_e0_runner.py`.
  - Containment by partitioned kernel ceilings. Controller soft RLIMIT_CPU 4 s / AS 128 MiB plus an itimer at 60 s from process start. At most 6 sequential git helpers (1 s each) and 1 worker (20 s), each with hard RLIMIT_CPU/AS 384 MiB, FSIZE=0, PDEATHSIG and a seccomp filter giving fork/clone EPERM (fork probe in the worker). Sum of ceilings: 30 CPU s / 512 MiB / 60 s.
  - Provenance: git blob ids checked before and after the worker.
  - Runner-side classification with exact recomputation; `durability_unverified` surfaced.
  - Target N=2..32 refused in `main` and `run()`. 36 tests (fixtures N≤10).
- Engineering observation (sandbox, root, no cgroup v2; not Lightsail): fixture N=2..8 REFERENCE_COMPLETE, 0.77 s tree CPU, 1.02 s wall. Not a D2-E0 curve.
- Limits: tick-granular RLIMIT_CPU; numeric values trusted from the pinned worker. Hard limits bind the child itself only without CAP_SYS_RESOURCE (recorded in the manifest). The controller launch flags `-I -B -X pycache_prefix=…` are an unchecked trust precondition. A kill inside the final-write window can leave a reference beside a non-finished manifest (INCOMPLETE by rule; untested).
- Local full suite 855 passed + 65 subtests; 2 known sandbox ARG_MAX errors in unrelated `test_cs0_engineering`. No deployment, Lightsail/EatSleepFeel action or paid API.
- Still blocking freeze: item (d), the measured full compressed payload vs the 800,000 B slot (needs target evaluation); host-specific containment check (seccomp availability, CAP_SYS_RESOURCE false) on whichever host would run it.
- Next: freeze-review the D2-E0 protocol (law, inversion, endpoint ensemble, tests, enforceable budget). Then record a separate once-only pinned authorization that adds the target path and fixes the host and launch command; the run itself measures (d) and records INCOMPLETE if it exceeds the slot.
Director run rd-claude-20261111T0803Z-d038d439: start 2026-11-11T08:03:06Z, end 2026-11-11T08:27:33Z, duration 24 min

Last handoff update: 2026-11-10 (D2-E0 step 1: exact reference computation + fixed writer integrated; diagnostic NOT executed).
- Director `rd-claude-20261110T0803Z-2f412bc2`. Recovery audit: previous lease `rd-gpt6-20261110T0326Z-r90x3krxksn` released cleanly (lock head `c179a58`); leases since the 2026-11-08 handoff left no writes; main `8615ed0` unchanged; no open PRs; Issue #37 only open issue; latest inspected runs (main `8615ed0`, PR #75 heads) completed-success, nothing queued. WIP 0 → 1 → 0.
- Integrated [PR #76](https://github.com/shaden7/emergence-lab/pull/76), exact head `19659cb`, merged as `5d6cdff`. [Scoped PASS review](https://github.com/shaden7/emergence-lab/pull/76#issuecomment-6762559536) after three REVISE rounds by a same-session tool-backed AI subagent (not independent external review): solver self-reported residual/sign flags were trusted (counterexample now a test; caller recomputes from stored 80-digit d and exact r), and three writer orderings could leave a complete-looking reference or finished manifest without reference (fixed; injected-failure matrix passes). Exact-head CI [42781267794](https://github.com/shaden7/emergence-lab/actions/runs/42781267794) / [42781274804](https://github.com/shaden7/emergence-lab/actions/runs/42781274804) success.
- Implemented (engineering, not a result): `src/emergence_lab/d2_e0_reference.py` — shifted Mahonian weights, exact controls N=2..32, distinct-fraction table + coverage, seeded 80-digit Newton + sign check, bisection spot checks, binary64 1e-11 gate; `FixedWriter` enforcing the r3 slots (1,763,840 B). 70 small-N tests. The N=2..32 target was **not evaluated**. Reviewer small-size observation (N=2..10): REFERENCE_COMPLETE, worst binary64 discrepancy 7.1e-14 — an engineering check, not a D2-E0 curve.
- Local full suite: 817 passed + 65 subtests, 2 errors from sandbox ARG_MAX in unrelated `test_cs0_engineering` parametrization (CI green).
- Still blocking freeze: supervised runner with aggregate process-tree CPU/RSS/wall containment incl. controller/finalization; source/protocol/commit pinning; runner-side payload classification (must surface `durability_unverified`); measured full compressed payload vs 800,000 B slot. No deployment, Lightsail/EatSleepFeel action or paid API.
- Next: implement the D2-E0 supervised runner (reuse `cs0_supervisor`/`d2_m0_runner` patterns) and demonstrate — or explicitly record as a blocker — aggregate containment; only then freeze protocol and record a separate once-only authorization.
Director run rd-claude-20261110T0803Z-2f412bc2: start 2026-11-10T08:03:25Z, end 2026-11-10T08:22:00Z, duration 18 min

Last handoff update: 2026-11-08 (D2-E0 design r3 and reproducible exact controls; diagnostic NOT executed).
- Continued existing [PR #75](https://github.com/shaden7/emergence-lab/pull/75), rather than duplicating the endpoint-control work. Recovery: prior lease released cleanly; main a5dde6b unchanged; one open PR, Issue #37; six inspected recent Actions runs completed-success, no queued/in-progress job in that inspected window. No external process-liveness claim.
- Exact model-level check: [d2_e0_exact_recheck.py](experiments/d2_e0_exact_recheck.py), Python 3.12.14, 0.082 process CPU s; all 5,914 permutations for N=2..9 match direct coordinate-order pair counts to the full shifted Mahonian distribution. Exact Fraction mean, variance, normalization and support pass for N=2..32. This is AI-mediated later-pass computational checking, not a formal proof or external peer review.
- [Design r3](CS0_D2_ENDPOINT_CONTROL_PROPOSAL.md) resolves the byte-accounting choice: 2,000,000 simultaneous content bytes, including atomic old+temporary copies; fixed slots sum to 1,763,840 bytes. Bounded compressed payload, bounded manifest copies and log; no additional archive/staging. These are implementation requirements, not already enforced limits.
- Scope: design integration only, NOT protocol freeze, D2-E0 execution authorization, a new MM curve, or full-CS0 acceptance. The earlier r2 feasibility probe remains an engineering observation; numerical sign checks are not rigorous interval certificates. Review/CI/integration evidence is recorded on PR #75.
- Next: implement and test the D2-E0 runner's aggregate CPU/RSS/wall containment and fixed-writer failure paths in a separate reviewed change; only after exact-head validation freeze protocol and record separate once-only pinned authorization. No deployment, Lightsail/EatSleepFeel action or paid API.

Last handoff update: 2026-11-07 (once-only pinned D2-M0 deterministic diagnostic executed; REFERENCE_COMPLETE).
- Director `rd-claude-20261107T080211Z-9dbb8dff`. Recovery audit: previous lease `rd-gpt6-20261107T072744-c86xwro6y1g` released cleanly (lock head `5d923ed`); the eight leases since the last handoff each lasted under one minute and left no writes. No open PRs; open issue #37. `main` `60afcf4`, push CI [42233942475](https://github.com/shaden7/emergence-lab/actions/runs/42233942475) completed-success; nothing queued. WIP 0 → 1.
- **Executed** (numerical observation, exact model, no RNG): D2-M0 runner once on clean `main` `60afcf445cb51f779ca765163fbb026c38f4a7e8`, cloud sandbox (not Lightsail), Python 3.13.18 / mpmath 1.3.0 / numpy 2.5.4 / scipy 1.18.1. Outcome `REFERENCE_COMPLETE`, `cs0_acceptance=false`. Record: [docs/experiments/2026-11-07-d2-m0-run.md](experiments/2026-11-07-d2-m0-run.md); raw artifacts in `docs/experiments/d2-m0-run-20261107/` (manifest SHA-256 `bdecabe3…2c887f`, all artifact digests re-verified). Cost 5.89 CPU s / 5.82 wall s / conservative 250,688 KiB / 325,106 bytes against 30 s / 60 s / 512 MiB / 1 MB; external wrapper 6.07 s wall, 5.97 s CPU. 249 exact controls and 72 numeric checks passed (max |err| 7.98e-15).
- Observation: at D=2, E[d(r)|R>0] is 1, 1.854 at N=2, 3 (below 2), then above 2 for N=4…32 (max 2.102 at N=5, 2.009 at N=32); d(E[r|R>0]) < 2 with deficit tracking the excluded mass 1/N!. Independent brute-force recheck ([d2_m0_recheck.py](experiments/d2_m0_recheck.py), N=2…8) agrees to 1.24e-14 (same-session, AI-mediated).
- Interpretation is **hypothesis only**: averaged small-N MM estimates can show apparent reduction (N≤3) or upward bias (N≥4) without any change in input dimension. No claim about Issue #37; endpoint-conditioned intervals, D=3/4 and other estimators untested. Full CS0 remains blocked on aggregate containment and run authorization.
- Next: design (not run) the smallest extension that discriminates estimator artifacts from model structure, e.g. the same exact reference for endpoint-conditioned intervals or a D=3/4 analogue, each with its own frozen protocol and budget.
- Integrated: [PR #74](https://github.com/shaden7/emergence-lab/pull/74) exact head `ec96922`, [scoped PASS self-review](https://github.com/shaden7/emergence-lab/pull/74#issuecomment-6704358272) (non-independent), exact-head CI [42354225691](https://github.com/shaden7/emergence-lab/actions/runs/42354225691) / [42354244237](https://github.com/shaden7/emergence-lab/actions/runs/42354244237) success; merged as `1b1402e`. No deployment, Lightsail/EatSleepFeel activity or paid API use.
Director run rd-claude-20261107T080211Z-9dbb8dff: start 2026-11-07T08:02:11Z, end 2026-11-07T08:14:26Z, duration 12 min

Last handoff update: 2026-11-06 (later-pass D2-M0 implementation integration; diagnostic not executed).
- [PR #73](https://github.com/shaden7/emergence-lab/pull/73) reviewed on exact head 5892842a1b6a079fa4ab76d278755809a666458f and merged as [a905416](https://github.com/shaden7/emergence-lab/commit/a90541684ba4866f26817b644d9e610ea6681a5d). [Scoped PASS review](https://github.com/shaden7/emergence-lab/pull/73#issuecomment-6687126720): deterministic Mahonian D2-M0 reference, 80-digit rational gamma inversion, explicit R=0 exclusion and nonlinear averaging distinction; supervised once-only pinned runner and durable evidence. This is code/tool integration only, not an evaluated D2-M0 curve or full CS0 authorization.
- Exact-head [CI run 42230846564](https://github.com/shaden7/emergence-lab/actions/runs/42230846564) completed-success, including pytest and engineering smoke; some unrelated costly gates skipped. Artifact smoke-results id 13510040055, 370400 bytes, SHA-256 e410603b045991eddc82323abde28586d0ca1c9e643dd436bd4f0c5ad77cbea4; contents not independently reproduced this session. Author-reported local full suite 759 passed +65 subtests and separate reviewer checks were not rerun in this later pass.
- Runner enforces worker limits and observes aggregate CPU/RSS/wall/output with finalization allowance, but strict_aggregate_containment=false. It is not full-CS0 containment. No target D2-M0 diagnostic, new numerical physics observation, mathematical proof, full CS0 seeds, deployment, paid API or Lightsail/EatSleepFeel activity in this session.
- Next: perform a separately pinned once-only D2-M0 deterministic diagnostic under frozen 30 CPU s / 60 wall s / 512 MiB / 1 MB limits, retain complete or negative/incomplete artifacts and verify finalization costs. Keep full CS0 blocked until its own aggregate containment and run authorization gates are satisfied.

Last handoff update: 2026-11-06 (bounded fixed-writer CS0 artifacts and invalid-setup recovery).
- [PR #72](https://github.com/shaden7/emergence-lab/pull/72), code 9d8194e72d26eb63a1e4196a0c65e71a22591f04, caps JSON/CSV before opening files, reserves atomic old+temporary slots, bounds errors and preserves minimal durable INCOMPLETE on rich-metadata refusal. Invalid NaN/Inf/object limits and invalid commit values now refuse before worker startup while retaining a manifest.
- Reviewed fixed-writer content bound: nine inner slots x1,000,000=9,000,000 bytes; two host envelope slots x16,384 plus log2,097,152 give **11,129,920 bytes**, including atomic copies. The wrapper requires the matching inner proof. This is a trusted fixed-writer artifact bound, not an arbitrary filesystem quota or a full-run authorization. Exact scope/exclusions: docs/CS0_ARTIFACT_BUDGET.md.
- Verification: full local suite **701 passed +65 subtests** in 68.53 s (Python3.12.14 / NumPy2.3.5 / SciPy1.17.0). Separate tool-backed AI reviewer independently passed126 CS0 tests (9.53s) and anchored PASS to localec0f751e6ec097db79ccead7585bbf4cd3a720dc / identical tree6c808d76427b954ddf8c84f480098016d0388c7f. Final-head CI/container evidence and integration status are recorded on PR #72.
- Generic supervisor callers may still choose a different worker-output limit; the fixed engineering caller uses1MB. aggregate_caps_enforced remainsfalse: full-study aggregate CPU/host transport/RSS scope still requires review. Host power loss/new-directory persistence and filesystem failures remain outside checkpoint guarantees.
- No full CS0 entropy/data, deployment, Lightsail, paid API or EatSleepFeel action. Next: inspect real-container evidence for the new bound, then close remaining aggregate-compute admission gaps. Separately, D2-M0 code is being reviewed against the now merged/frozen protocol; its target curve has not yet been evaluated.

Last handoff update: 2026-11-06 (exact D2 finite-N reference and selection counterexample).
- [PR #71](https://github.com/shaden7/emergence-lab/pull/71): exact integer Mahonian pair-count distribution (tables N<=32) and Fraction mean/variance (all integer N>=2), independent of the causal-set producer and NumPy/SciPy. Initial code commit c0456ce8125468537a7f86fe70eb234532e4fe0d; final integration/CI status is recorded on the PR.
- **Established/model-level mathematics, not new physics:** light-cone coordinates map the ideal fixed-N continuously uniform D2 diamond to a uniform permutation, R=C(N,2)-I. A self-contained informal proof gives E[r]=1/2 and Var(r)=(2N+5)/(18N(N-1)); it is not Lean/formally verified and does not assert an exact PRNG law. Audited primary reference: Gessel–Stanley, Algebraic Enumeration, section3, p5.
- Exact selection warning: P(R=0)=1/N!, so E[r|R>0]=1/[2(1-1/N!)]. For N2, half the ideal controls have no finite MM estimate and the retained half all give d_MM=1 despite inputD2. This is a specific finite-occupancy/selection counterexample, not an observed CS1 effect or a resolution of Issue #37. Mandatory/selected endpoints may change the finite-N law; no automatic transfer to CS1.
- Verification: 63 exact-arithmetic/enumeration tests passed locally (0.09s). Separate tool-backed AI reviewer reran63 and matched all tables N2..32 by naive polynomial multiplication; independently checked disjoint-pair orientations across24 rank orders, triple covariance signs and exact conditional means. Code reviewed at local6e1caada51c397c47928cc1ef8bba043d4d473f8; later edits are explanatory docs/protocol.
- Proposed separate follow-up protocol D2-M0 (docs/CS0_D2_M0_PROTOCOL.md): deterministic finite-occupancy MM curve with fixed controls, independent 80-digit checks and explicit30CPU-second/60wall-second/512MiB/1MB budget. **Not implemented/evaluated** at this handoff. No RNG, full CS0 entropy/data, new physical observation, deployment or Lightsail action.
- Next: review/freeze D2-M0 before evaluating it, while keeping full CS0 blocked on the remaining aggregate-budget/runtime requirements.

Last handoff update: 2026-11-06 (outer CS0 engineering envelope; full study still blocked).
- [PR #70](https://github.com/shaden7/emergence-lab/pull/70), code ff67b55b353a7fec2bd116503649fcdbf8f6eb16, adds a dedicated Git-capable image and fixed miniature pipeline inside Docker: one-core quota, 1 GiB memory/no extra swap, PID64, read-only/no-network/no capabilities and PID1 SIGKILL timeout30s. No full-mode/entropy option exists.
- A fsynced host INCOMPLETE anchor stays outside the writable payload mount; inner checkpoints/raw outputs survive container errors. Finalization requires exit0 and matching 40-row ENGINEERING_ONLY evidence. Host/client abrupt death may leave a container until its own deadline; daemon/host failures remain outside guarantees.
- Local verification: 9 fake-Docker wrapper/refusal/failure tests passed (0.52 s), shell/Python syntax and diff checks. Separate tool-backed AI reviewer independently passed9 tests and reviewed cleanup/boundaries. Local Docker is unavailable. **Real Docker verification passed on exact-head CI 42224599937 / 42224607514** at 93847c7f259392e8a902ac875f6729ae79a25791; final documentation-head CI/integration status is recorded on PR #70.
- Added disposable generic CI probes (no RNG/orders): cgroup-v2 limit readback, one-second PID1 timeout with sleeping descendant, and 2 GiB allocation under the 1 GiB limit. OOM requires Docker State.OOMKilled; probe removal and wall timing are recorded. CI collects evidence even after failure.
- Downloaded and inspected artifact 13505935009 from run 42224599937 (369595-byte ZIP): actual cgroup cpu.max=100000/100000, memory.max=1073741824, memory.swap.max=0, pids.max=64; timeout exit137 in 1.107 s with no OOM; allocation exit137 with OOMKilled=true in 0.460 s; all probe containers stopped and removed. The fixed pipeline completed40 rows, ENGINEERING_ONLY, with CSV SHA-256 381da678b5c6099abdcdc1edabe593d907f1acab8286bee133bb43f041f74d59, identical to prior local/uncontained-CI engineering outputs.
- This is not full-run cap compliance. No aggregate bind-mount disk quota/output budget, host transport CPU accounting or aggregate RSS measurement is claimed. Full CS0 authorization remains blocked. No full study entropy/data, deployment, Lightsail, paid API or EatSleepFeel action.
- Next: inspect the real-Docker evidence, repair any failure, then enforce a total artifact budget and account for the outer transport before reviewing a complete full-run authorization path.

Last handoff update: 2026-11-06 (CS0 worker, persisted-count recheck and miniature pipeline).
- [PR #69](https://github.com/shaden7/emergence-lab/pull/69) supplies the trusted no-fork row producer, independent CSV/stored-R checker, and engineering-only launcher. Code commit 2ac3f9d8efc05cbfb642b2d5231d0f16346a9223; source/CI tree 53e0e3eb23f280e375f65d823bf69f80d1d78bfd before this handoff entry. Exact final-head CI/review/integration status is recorded on the PR.
- Full proposed design is 728 rows (360 positive controls, 360 stochastic nulls, 8 exact controls); corrected the rough 840-order runtime-projection arithmetic without changing cells or replicates. Undefined zero-SE stochastic t statistics now explicitly cannot pass.
- Implemented: deterministic spawn keys, exact worker order/point checks, strict JSONL, independent gamma/inverse/count arithmetic, fixed row identities, G1–G3 report logic, persisted CSV read-back, origin/source-byte checks (including status-hidden changes), durable checkpoints and CI raw-artifact collection even on failure. The launcher exposes only the separate N=8,12 / 3-replicate / 40-row fixture, entropy 2036110697.
- Verification: local full suite 592 passed +65 subtests in 66.98 s before the final narrow editable-metadata and CI additions; final targeted suite 81 passed in 7.81 s. Python 3.12.14 / NumPy 2.3.5 / SciPy 1.17.0. Actual pinned clean checkout cd380712e761690927b958b43b76010d866a7fee completed 40 fixture rows and independent persisted-count checks: COMPLETE / ENGINEERING_ONLY; CSV SHA-256 381da678b5c6099abdcdc1edabe593d907f1acab8286bee133bb43f041f74d59; observed 1.41 aggregate CPU s (measurement only).
- Separate tool-backed AI critique required fixes for loaded-runtime origin, CSV fsync/re-read and zero-SE policy, then recorded scoped engineering PASS (80 targeted tests independently passed). A manufactured 728-row algebraic fixture, no RNG/orders, reached PASS_CONDITIONAL_G0 while scientific_acceptance stayed false. This is AI-mediated code review, not independent physical data/external peer review.
- **Full CS0 remains unauthorized.** Per-worker limits do not establish aggregate CPU/RSS/output containment; aggregate_caps_enforced=false. Stored R cannot independently establish G0 order validity, point support, executed RNG or exact-commit test success. Trusted interpreter/site dependencies and nonadversarial bootstrap remain assumptions; source origin/hash checks do not attest loaded machine code.
- No full-study entropy or data, dimensional-reduction finding, deployment, Lightsail, paid API or EatSleepFeel action. Details: docs/CS0_ENGINEERING.md.
- Next: review an outer aggregate CPU/RSS/output-limited execution envelope, preserve INCOMPLETE on forced aborts, then obtain later-pass exact-runner review before a separate entropy-pinned authorization.

Last handoff update: 2026-11-06 (three bounded CS0 engineering rounds; no study data).
- Recovery audit: prior lease idle/released; no open PRs; Issue #37 only open issue. Six inspected recent workflow runs completed-success, including prior main 21a8818 (42217732598). External process liveness was not established.
- [PR #68](https://github.com/shaden7/emergence-lab/pull/68): direct-worker parent-loss fix, early-output-EOF fix, and separate tool-backed AI critique/test review. Code commit 63d09cf5e77ee4a8f2b3176f177b75061a45a35c has the same full source tree 0808698a0160cb67c12737afd08eba53e84d491f as locally tested e5e292ed0c250cd22c78c6b2e07004dbe6f6c049, before this handoff entry.
- Engineering observations: real supervisor SIGKILL and SIGTERM both terminate the direct trusted worker with SIGKILL and leave its durable INCOMPLETE manifest. A post-registration parent-PID mismatch refuses execution; that fixture exercises the race-closing branch, not a timed interleaving. EOF is unregistered to prevent a supervisor CPU busy loop; wall timeout still applies after output closure.
- Verification: full local suite **528 passed + 65 subtests** in 72.60 s (Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0). Separate AI reviewer ran all 16 targeted tests (PASS, 5.01 s) and checked registration-refusal behavior. Review is AI-mediated engineering scrutiny, not external scientific independence or a later-session study review. Exact final-head CI and integration status are recorded on PR #68.
- Limits remain: single-threaded supervisor; trusted no-fork/no-credential-change worker that preserves its parent-death signal. Direct-worker death protection is not arbitrary process-tree containment. Killed supervisors cannot finalize accounting. Git status/HEAD is not byte-exact executed-source verification (ignored files, bytecode and index flags); module resolution still needs validation.
- No CS0 entropy, gated data, G0–G3 report, physical claim, deployment, Lightsail, paid API or EatSleepFeel action.
- Next: implement the trusted no-fork CS0 worker, aggregate supervisor/worker CPU and total artifact accounting, module/source validation and independent stored-R recheck; obtain a later-pass exact-commit runner review before a separate entropy-pinned authorization. The previous PR #67 parent-survival observation below remains historical; #68 addresses only its direct-worker case.

Last handoff update: 2026-11-06 (CS0 supervision building block integrated; no study data).
- Recovery audit: previous lease idle/released, no open PRs, Issue #37 only open issue. The six inspected recent CI runs completed-success, including exact prior main 67fdef4 (42203034339). No queued/running job in that inspected pre-work window; external process liveness was not established.
- [PR #67](https://github.com/shaden7/emergence-lab/pull/67), exact head 55f2880cd392c11d5c4913d4139ce6ba81e62d32, squash-merged as [074e42e](https://github.com/shaden7/emergence-lab/commit/074e42e7345e34d8a1dbc3013536469170ec6a35). Verified main's Git tree equals tested tree 1ea16f5ec6d409f2e4d6fe6a7a21472639e80621. Nonindependent producer [PASS review](https://github.com/shaden7/emergence-lab/pull/67#issuecomment-6684743201); this is not later-pass scientific review.
- Implemented Linux **single-process engineering component**: exact clean-checkout provenance refusal, fsynced atomic INCOMPLETE checkpoints, worker CPU/address-space limits, capped pipe capture, SHA-256 and process-group cleanup. COMPLETE means engineering completion only, never a scientific gate PASS. Details and exclusions: docs/CS0_SUPERVISOR.md.
- Verification: local full suite **523 passed + 65 subtests** in 59.82 s (Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0); 11 targeted tests with real CPU/wall/memory/output failures; smoke CLI wrote 12 measurements / 6 summaries. Exact-head GitHub CI [42217108895](https://github.com/shaden7/emergence-lab/actions/runs/42217108895) and [42217144660](https://github.com/shaden7/emergence-lab/actions/runs/42217144660) both completed-success. Four manual output-boundary checks also passed.
- Fault-injection observation: killing the supervisor with SIGKILL preserved the last durable INCOMPLETE manifest, **but its worker survived** and was explicitly cleaned up by the test harness ([record](https://github.com/shaden7/emergence-lab/pull/67#issuecomment-6684759399)). Full-run authorization still requires an outer watchdog/container or equivalent parent-death containment. Per-process limits do not establish aggregate process-tree containment.
- **Not yet implemented/authorized:** CS0 study grid, frozen entropy, G0–G3 report, independent stored-R recheck, module-resolution validation, aggregate supervisor CPU and total artifact accounting. The component does not satisfy preregistration section 6 by itself. No gated seeds/data, physical result, deployment, Lightsail, paid API or EatSleepFeel action.
- Next single informative step: complete a trusted no-fork CS0 worker plus aggregate accounting, parent-loss containment and independent recheck; obtain a later-pass exact-commit review before a separate entropy-pinned run authorization.

Last handoff update: 2026-11-06 (10:28Z; later-pass CS0 integration).
- PR #66 at `ad6c12b670236f097d36dc1a7026245ce548d1a4` received AI-mediated later-pass [PASS review](https://github.com/shaden7/emergence-lab/pull/66#issuecomment-6682723350) and was squash-merged into `main` as [`72b90c3`](https://github.com/shaden7/emergence-lab/commit/72b90c3ee059ee2bbb53810b85d908b7fabb3e20). Exact-head CI [42195864299](https://github.com/shaden7/emergence-lab/actions/runs/42195864299) and 42195855839 completed-success; full suite was not independently rerun this session.
- Integrated **only proposed** CS0 preregistration v0.2, reference library and development tests. Corrected 24-cell Bonferroni t(29) cutoff 3.380557 and analytic D=3/4 sprinkling marginals reviewed. No gated CS0 data or new physical result. The nominal 5% family-wise error claim remains conditional on t-reference assumptions, not finite-sample calibrated.
- Random-tree pilot DEFER is a scope decision, not a proof or UNDECIDABLE finding. Issue #37 remains open. Before any CS0 run: separately review a supervised aggregate CPU/RSS/output-limited runner with durable INCOMPLETE manifest, then authorize exact revision and seed entropy. No Lightsail, deployment, paid API or EatSleepFeel action.

Last handoff update: 2026-11-06 (scheduled; CS0 proposal PR, no gated data).
- **Recovery audit.** The prior lease rd-gpt6-20261106T052236Z-6h14pu72rp was idle/released. Lock history shows 16 lease acquisitions since HOLD commit 3dc3df6, none of which wrote to main, Issue #37 or a PR. There was no open PR before this run, and #37 was the only open issue. The latest main CI run 41961240219 completed-success, and nothing was queued in the runs inspected. External process liveness is not established.
- **Lease acquisition.** The REST git-data write was refused by the environment proxy with HTTP 403, and nothing was written. The lease was then acquired with git push --force-with-lease against H=df5f893, as the stored task prompt specifies, and verified by read-back.
- **Opened [PR #66](https://github.com/shaden7/emergence-lab/pull/66) at 0b34eb8.** It is PROPOSED and **not merged**. Contents:
  - **Proposed scope decision:** DEFER the random-tree paired D2/spectral pilot (not UNDECIDABLE).
  - **CS0 preregistration:** Myrheim–Meyer calibration on flat causal diamonds (D=2,3,4) against chain, antichain, two-layer and random k-order nulls. Gates are on the ordering fraction, which is exactly unbiased under fixed-N sampling.
  - **Reference library and tests** (`causal_set_mm.py`).
- **Checks run.** Exact-head CI 42185537996 (push) and 42185577228 (pull_request) completed-success. Local full pytest: 510 passed, 65 subtests.
  - Development timing, not gated: about 0.04 s CPU per N=1024, D=4 order.
- **Evidence levels.** The closed form is an established literature result. Unbiasedness and the null expectations follow from elementary proofs. The timings are development observations. CS1 (a scale-resolved Myrheim–Meyer estimate) is a plan only.
- **No** new numerical physics observation, gated run, merge, deployment, paid API, or Lightsail/EatSleepFeel action.
- **Next step.** A later session reviews PR #66. Specifically it should:
  - independently verify r_D and the sprinkling marginals in D=3,4;
  - challenge the gate thresholds and the DEFER decision;
  - merge if the review is PASS.
  After that, a separate CS0 run authorization will freeze the seed entropy.
- Director run rd-claude-20261106T0803Z-c7f85c29: start 2026-11-06T08:03:01Z, end 2026-11-06T08:14:30Z, duration 11 min

Last handoff update: 2026-11-05 (later-pass feasibility decision; no experiment).
- Read binding seven-file policy and representation strategy. Recovery: prior lease idle/released, no open PRs; Issue #37 only open issue. Eight latest GitHub Actions runs were completed-success, newest run 41955204076 at exact previous main eb108a7; no running/queued job in that inspected window. This does not establish external job liveness.
- Reviewed the C0 design and the current paired D2/spectral pilot proposal. **Decision: HOLD, not a new gated study.** The proposed n=8 independent trees per size is a feasibility sample only; it cannot establish a confirmatory precision threshold, finite-size stability or an estimator-artifact finding. The n>=97 Fisher-z calculation is about near-zero Pearson-correlation interval precision only, not power, covariance precision or estimator agreement. The 15.56 CPU-minute n=8 slow-host spectral-only projection is neither an observed end-to-end cost nor an enforceable limit.
- To exit HOLD, freeze in a separate reviewed protocol: exact two graph sizes and graph family; paired graph identifiers and independent seeds; D2 source count and >=3x design-effect sensitivity; spectral source/window and parity/floor checks; graph-level uncertainty and invalid-window handling; matched controls; executable CPU/wall/RSS/output stop conditions; provenance/artifact schema; and explicit STOP/INCOMPLETE outcomes. A pilot may estimate runtime/variance only, never substantiate Issue #37's robust/artifact verdict. No unreviewed seed draw or simulation authorized.
- Strategic alternative if paired tree pilot cannot be bounded: document UNDECIDABLE for this tree line and prioritize an analytically calibrated second model family rather than prolonging the frozen S1/S1b size-equivalence study. This is a recommendation, not a new model-family validation.
- No new numerical physics observation, theorem, PR, merge, experiment, deployment, paid API or Lightsail/EatSleepFeel operation.

Last handoff update: 2026-11-05 (paired-estimand methodological audit; no experiment).
- Recovery/CI: prior Director lease idle/released; zero open PRs, Issue #37 open. Ten most recent Actions runs completed-success, newest run 41948492168 on exact main 736f7f4. No queued/in-progress jobs in this inspected window; no external process-liveness claim.
- [Issue #37 pilot design clarification](https://github.com/shaden7/emergence-lab/issues/37#issuecomment-6647993248): previous Fisher-z n≥97 near-r=0 calculation is **only** a nominal Pearson correlation-interval precision screen. It does **not** provide sample size/power for a paired difference, physical dimension agreement, or a covariance-precision gate. The two estimators have distinct estimands; their raw equality is not expected on trees.
- Proposed non-gated pilot: two frozen sizes, illustrative 8 independent graphs per size, paired graph-level measurements, robust dispersion/covariance and source-design-effect sensitivity, invalid-window accounting, and hard resource stops to be frozen **before** any seed draw. The ~15.6 CPU-min spectral-only projection is not a total runtime or a hard cap. This is a protocol proposal, not execution authorization or a physics result.
- Decision: no new stochastic study, theorem, numerical physics observation, deployment, paid API or Lightsail change. C0-v2 PASS and frozen Phase-0/S1/S1b outcomes unchanged. Next: review and freeze pilot sizes, resource ceilings, exact artifact schema and stop conditions; only then consider a small feasibility execution.

Last handoff update: 2026-11-05 (graph-level covariance precision planning; no experiment).
- Recovery/CI: prior lease idle; no open PRs, Issue #37 only open issue. Twelve recent Actions runs completed-success, newest 41941759562 on exact main 67c7361. No queued jobs in that window; external liveness unknown.
- [Issue #37 planning arithmetic](https://github.com/shaden7/emergence-lab/issues/37#issuecomment-6647037958): independent-graph Fisher-z normal approximation at observed Pearson r=0 gives nominal 95% correlation half-widths ±0.705/0.403/0.284/0.200/0.142 for n=8/24/48/96/192 graphs **per size**. An illustrative ±0.20 target requires n≥97 graph pairs per size, with ~188.7 **projected spectral-only** slow-host CPU-min across two sizes, excluding D2/controls/overhead. Neither the precision approximation nor slow-host transfer is validated for heavy-tailed tree data; not a covariance/power gate or a hard cost bound.
- Decision: still no stochastic paired run authorized. A small non-gated pilot should estimate graph-level variance/covariance and full runtime with separate source-sampling sensitivity, robust uncertainty, independent seeds and hard resource stops. Preregister a substantive comparison only if measured feasibility and precision justify it; otherwise UNDECIDABLE under resources. C0-v2 PASS and frozen S1/S1b/Phase-0 decisions unchanged. No numerical physics observation, theorem, deployment, Lightsail work or paid API.

Last handoff update: 2026-11-05 (later-pass feasibility terminology audit; no experiment).
- Verified no open PRs; Issue #37 remains the sole open issue. GitHub Actions run 41933777246 for main 3a4dd86 completed-success, as did the other seven recent runs checked. Prior Director lease was idle/released. No evidence of queued jobs in this limited window; external liveness unknown.
- **Correction to previous feasibility wording:** the 46.7/93.4/186.7/373.4 CPU-min figures are *conditional slow-host projections of the spectral-only component*, **not rigorous lower bounds on runtime**. The host ratio 1.691 was measured at N=2^14 and extrapolated; hardware/cache effects and actual tree-to-tree runtime may change it in either direction. They are also not an upper bound or safe hard-stop budget. The paired study's total work includes further nonnegative D2/control/overhead costs, but this fact does not turn a projected spectral component into a guaranteed numerical lower bound.
- Static budget arithmetic: at 8 trees per size, projected spectral-only slow-host cost is 8 × (49.1+67.6)/60 = 15.56 CPU-min; at 24 trees per size it is 46.68 CPU-min. These are planning calculations, not new timings or a power analysis. Eight trees per size is insufficient evidence for a precision or covariance gate without a separate uncertainty/power argument; no pilot or seed draw is authorized here.
- Decision unchanged: do not launch a stochastic paired D2/spectral run. Next step remains a *reviewed* variance/timing-only non-gated pilot design, with a separately justified source count, graph-level covariance precision, explicit host-independent hard resource cap and predeclared stop rules. If no affordable design can satisfy the precision requirements, record UNDECIDABLE under resources. No new numerical physics finding, proof, experiment, deployment, paid API or Lightsail change.

Last handoff update: 2026-11-05 (scheduled feasibility screen, no new experiment).
- Recovery: previous lease idle/released; zero open PRs, Issue #37 open. Latest ten GitHub Actions runs all completed-success (newest 41925447960, exact head 4c3d040). No queued/in-progress runs among those checked; external job liveness not established.
- [Issue #37 planning record](https://github.com/shaden7/emergence-lab/issues/37#issuecomment-6645006939): a quantitative spectral-only CPU **lower-bound** screen using archived 29+40 s/tree-pair (fast) and projected 49.1+67.6 s/tree-pair (slow). At 24/48/96/192 independent trees per size, slow-host projections are 46.7/93.4/186.7/373.4 CPU-min **before** D2, controls, overhead and safety margins. No new timing observation or stochastic sample.
- Decision: **not authorized** to launch a paired D2/spectral run. D2 source-count/power at these sizes, paired graph-level covariance, separate spectral size stability, end-to-end CPU and matched controls remain unestablished. C0-v2 deterministic PASS and terminal S1/S1b outcomes unchanged. The proposed next step is a reviewed, bounded non-gated pilot **design**, with a cost/power stop gate; UNDECIDABLE under resources is legitimate.
- Evidence: historical measurements vs arithmetic projection vs unverified hypothesis distinguished. No PR, merge, experiment, proof, deployment, paid API or Lightsail work.

Last handoff update: 2026-11-04 (scheduled later-pass, design-only).
- Recovery check: previous lease was idle/released, no open PRs, Issue #37 remains open. Latest main 14bf0153 CI run 41880914297 completed-success; no queued runs in the eight most recent workflows checked. No indication of partial in-flight PR work from those sources; external process liveness not established.
- Reviewed the adopted C0-v2 result, Issue #37 and comparison design. C0-v2 PASS applies to exact deterministic controls only. The reported C1024 ratio-20 sensitivity failure and 25-byte raw-manifest undercount remain disclosed; neither has been silently repaired. Spectral size stability on random trees remains unresolved. No new numeric observation, proof or model-family claim.
- Updated outdated ordered programme in docs/research-plan.md (commit c0fa38fa66f1115eda77e44d0b77863f2cbe4502): mark S0/C0-v2 and S1/S1b as completed within their restricted scope; make the next step an affordable, paired-observable design/power assessment with separate finite-size checks, graph-level covariance and D2 ≥3× design-effect sensitivity. This is process/planning documentation only, not a new preregistration or authorization.
- Next discriminating action: quantify candidate paired-design sample size and total CPU under observed per-graph costs, using historical outputs only as planning inputs; reject unaffordable designs explicitly. Do not dispatch new stochastic runs, reopen terminal S1/S1b equivalence or claim dimension reduction. No deployment, paid API or Lightsail changes.

Last handoff update: 2026-11-04 (three interactive iterations completed; C0-v2 evidence adopted by this change).
- Iteration 1: PR #63 tool integrated at bec92847ba53fd5b1af13eba1a5cf7f8140e6007 after later-pass PASS. Exact-head local pytest 493 passed, 4 optional skips, 65 subtests; exact-head CI completed-success. c0-v1 remains INCOMPLETE (provenance).
- Iteration 2: [PR #64](https://github.com/shaden7/emergence-lab/pull/64) integrated c0-v2 authorization at 7352c56e5c89df90f301bb6bb78fe05026d95f1e, retaining all scientific thresholds/grids/resources and no automatic retry.
- Iteration 3: one authorized gated supervisor invocation from that clean exact commit produced two byte-identical outputs, both SHA-256 c28c52a1ce4fa5a1913933bb732c11f617091cf6846c56d8524f2c44c626c0b0. All gates/provenance passed; adjudication C0-v2 PASS for deterministic exact-control calibration only.
- [Result and limitations](experiments/2026-11-04-c0-v2.md), [raw manifest](experiments/c0-v2/manifest.json), [authorization/archive record](experiments/c0-v2/authorization.json), [independent recheck](experiments/c0_v2_recheck.py). 36 integer-reference checks passed, maximum return discrepancy 5.551115123125783e-17; a rehashed corrupted-ball negative control was rejected.
- Actual resource observations: child CPU 0.863192 s, maximum child RSS 67,808 KiB, raw output 26,373 bytes. Raw manifest undercounts final bytes by 25; preserved and disclosed, actual bytes independently hashed and below budget. No rerun to hide it.
- Numerical interpretation: finite-scale corrections on known-dimensional controls; nulls SATURATED/INSUFFICIENT_RANGE. Ratio-20 sensitivity fails final C1024 slope, as disclosed; primary ratio 10 passes. No new physical/theorem/random-tree finding; Issue #37 unresolved.
- Frozen S1/S1b, SE and Phase-0 decisions unchanged. No Lightsail, deployment or paid API. Newer merge/authorization CI was queued when inspected, not claimed green. Next: a design-only feasibility/power decision for a distinct affordable comparison; no S2 or stochastic run authorized.

Last handoff update: 2026-11-04 (iteration 1 of 3, interactive).
- PR #63 integrated as experimental tooling at [bec9284](https://github.com/shaden7/emergence-lab/commit/bec92847ba53fd5b1af13eba1a5cf7f8140e6007); c0-v1 remains INCOMPLETE (provenance), with original bytes and raw PASS preserved.
- Later-pass [PASS review](https://github.com/shaden7/emergence-lab/pull/63#issuecomment-6637652537) at 45d5ed4: 250 blob hashes/full tree and exact commit verified; full local pytest 493 passed, 4 optional skips, 65 subtests (60.46 s). Python 3.12.14 / NumPy 2.3.5 / SciPy 1.17.0. Exact-head CI 41797421954 / 41797431229 completed-success.
- Independent arithmetic development check: 36 integer walk-count/ball checks; maximum return absolute discrepancy 5.551115123125783e-17. No gated rerun or new physical finding. Main-side changes since the PR base were research-state handoffs only.
- Next: integrate a versioned c0-v2 authorization, then run once from its clean exact revision. No Lightsail, deployment or paid API. Frozen S1/S1b, SE and Phase-0 decisions unchanged.

Last handoff update: 2026-11-04 (08:14Z).
- Recovery audit: the preceding lease `rd-claude-20261103T0803Z-37052a68` was released cleanly. #63 was the only open PR and #37 the only open issue. All runs completed-success; nothing was queued.
- Later-pass review of PR #63 at c3b8532: **REVISE**. Three counterexamples were reproduced first, each accepted by the validator and adjudicated PASS: T256 slopes rewritten to exactly 2.0 (returns imply 1.955–1.997), C8 null headroom set true, C1024 q(256) = 5 × floor with G3 true. Cause: slopes, infinite offsets and headroom booleans were not tied to the reported returns/floor.
- Repaired on the existing branch at [45d5ed4](https://github.com/shaden7/emergence-lab/commit/45d5ed4821888b82365ef6b9986ca7adff4b21c5). These are now exact identities using the worker's own functions; the supervisor's own-process check covers all loaded `emergence_lab` modules. Validator, supervisor and tests only; worker computation unchanged.
- Exact-head CI [41797421954](https://github.com/shaden7/emergence-lab/actions/runs/41797421954) / [41797431229](https://github.com/shaden7/emergence-lab/actions/runs/41797431229) completed-success. Local: C0 tests 8 passed (65 subtests, 5 new mutations); full pytest 497 passed. Environment: Python 3.13 / NumPy 2.5.3 / SciPy 1.18.1.
- [Review record](https://github.com/shaden7/emergence-lab/blob/45d5ed4821888b82365ef6b9986ca7adff4b21c5/docs/experiments/2026-11-02-c0-review.md) and [PR comment](https://github.com/shaden7/emergence-lab/pull/63#issuecomment-6625938533). The review is AI-mediated. The PR is still a draft and unmerged; the implementation on main is unchanged.
- Remaining limit: a fully self-consistent fabricated report is undetectable. Volume oracle balls are not checked against the closed forms.
- No gated C0 execution or rerun. c0-v1 remains INCOMPLETE (provenance). No new numerical or physical finding. No Lightsail, deployment or paid API.
- Next: a later session challenges 45d5ed4; then a versioned c0-v2 rerun authorization; then a gated run from a clean exact checkout.
- Director run rd-claude-20261104T0804Z-afd6943e: start 2026-11-04T08:03:28Z, end 2026-11-04T08:14:10Z, duration 10 min

Last handoff update: 2026-11-03 (08:10Z).
- Recovery audit: the preceding lease `rd-gpt6-20261102T203537-z4xzz1vk` was released cleanly. That session left a later-pass [REVISE on 726e029](https://github.com/shaden7/emergence-lab/pull/63#issuecomment-6587850731) in PR #63 only; it did not update this file. #63 was the only open PR and #37 the only open issue. The latest runs all completed-success; nothing was queued.
- PR #63 REVISE item addressed on the existing branch at c3b853287784b8e47defe61abd893ebd558761f6 (validator and tests only; worker computation unchanged). Exact-head CI [41600853077](https://github.com/shaden7/emergence-lab/actions/runs/41600853077) / [41600858764](https://github.com/shaden7/emergence-lab/actions/runs/41600858764) completed-success.
  - Reproduced the counterexample first: a genuine PASS report with a false topology predicate was accepted and adjudicated PASS.
  - `c0_report` now enforces topology coherence (`simple` vs loops/duplicates), exact derived-field identities, and agreement of every true gate G0–G3 with the report's own rows at the worker's frozen thresholds. Scope limit stated: a fabricated but fully self-consistent report cannot be detected by this validator.
- Local results: C0 tests 8 passed (60 subtests, 16 new mutations, all rejected, none PASS); full pytest 497 passed. Environment: Python 3.13 / NumPy 2.5.3 / SciPy 1.18.1.
- [Review record](https://github.com/shaden7/emergence-lab/blob/c3b853287784b8e47defe61abd893ebd558761f6/docs/experiments/2026-11-02-c0-review.md) and [PR comment](https://github.com/shaden7/emergence-lab/pull/63#issuecomment-6598542390). Status: REVISE item addressed, pending a later-pass check. The PR is still a draft and unmerged; the implementation on main is unchanged.
- No gated C0 execution or rerun. c0-v1 remains INCOMPLETE (provenance). No new numerical or physical finding. No Lightsail, deployment or paid API.
- Next: a later session challenges c3b8532; then a versioned c0-v2 rerun authorization (preserving c0-v1, stating the changed schema/validator); then a gated run from a clean exact checkout.
- Director run rd-claude-20261103T0803Z-37052a68: start 2026-11-03T08:03:02Z, end 2026-11-03T08:10:08Z, duration 7 min

Last handoff update: 2026-11-02 (08:14Z).
- PR #63 blockers 1–4 from the C0 review were addressed on the existing branch at 726e0295b4f5d1ce89c429dbc3d4993f02e1f473. Exact-head CI 41411006540 / 41410999846 completed-success.
  - Full report-contract validation (`c0_report.py`) is used by the worker and the supervisor. PASS now requires a complete, consistent report.
  - Module-resolution provenance: `__init__`/`c0_report` were added to the verified sources, the child path is pinned and a `find_spec` probe runs before execution.
  - A durable INCOMPLETE manifest is now written on any setup failure.
  - Independent CSR topology checks (loops, duplicates, symmetry, connectivity) were added to C0-G0.
- Local results: C0 tests 8 passed (44 subtests, including 16 rejected report mutations); full pytest 493 passed, 4 skipped. Environment: Python 3.13 / NumPy 2.5.3 / SciPy 1.18.1.
- [Review record](https://github.com/shaden7/emergence-lab/blob/726e0295b4f5d1ce89c429dbc3d4993f02e1f473/docs/experiments/2026-11-02-c0-review.md) and [PR comment](https://github.com/shaden7/emergence-lab/pull/63#issuecomment-6572310510). Status: REVISE. The PR is still a draft and unmerged; the implementation on main is unchanged.
- No gated C0 execution or rerun took place, and none was authorized. c0-v1 remains INCOMPLETE (provenance). The report schema changed (topology field), so a rerun's outputs will not be byte-comparable with c0-v1. No new numerical or physical finding. No Lightsail, deployment or paid API.
- Recovery audit: the preceding lease was released cleanly, #63 was the only open PR and #37 the only open issue. The latest runs all completed-success; nothing was queued.
- Next: a later session challenges 726e029, then a versioned c0-v2 rerun authorization (preserving c0-v1 and stating the schema change), then a gated run from a clean exact checkout.
- Director run rd-claude-20261102T0803Z-86ae7c9f: start 2026-11-02T08:03:05Z, end 2026-11-02T08:14:16Z, duration 11 min

Last handoff update: 2026-11-02.
- PR #63 later-session AI-mediated review: REVISE. Candidate 0caad266e2c328f5d3ea857784dab65b7b24b739 had completed-success exact-head CI 41350311183 / 41350306616.
- Fixed false PASS path on the existing PR branch: 27c0a4a7d95fdf7dbc3faa58ca9c88cad8d4867b. Supervisor now requires an explicit PASS with exactly G0–G3 boolean true gates, preserves explicit/gate failures, and treats missing/invalid status evidence as INCOMPLETE. Five local unittest tests passed, including three synthetic end-to-end supervisor cases. Full local pytest unavailable; new-head CI pending verification.
- Review record: [C0 review](https://github.com/shaden7/emergence-lab/blob/27c0a4a7d95fdf7dbc3faa58ca9c88cad8d4867b/docs/experiments/2026-11-02-c0-review.md). Remaining blockers: complete report validation, imported-source/child-path provenance, durable preflight-failure manifest, explicit topology checks. This patch is unmerged; main implementation unchanged.
- First C0 outcome remains INCOMPLETE (provenance). No rerun authorized or performed; no Lightsail/deployment/paid API. Frozen scientific decisions unchanged.
- Next: close those review blockers in PR #63, verify final-head tests, then version an explicit rerun authorization preserving c0-v1.

Last handoff update: 2026-11-01 (21:08Z).
- PR #62 preregistration merged at 9a12092260d733dd10f06b9167d0ca9eaccf3552 after nonindependent continuation review and bounded import check.
- PR #63 DRAFT implements C0 worker/supervisor/tests and preserves both actual local outputs plus manifest. Execution revision 11c801aca3183ff28edb83e1ca6c059c5e8e7f08. G0–G3 numerical checks pass; two outputs byte-identical (SHA-256 47895f28612e25b7c1c899f94736117cea9dcd8dcb897b004598bc7b06f498c3). 1.039 child CPU seconds, peak 60,872 KiB.
- Overall outcome INCOMPLETE (provenance), overriding raw supervisor PASS: three materialized baseline/prereg files each had an extra trailing newline. Actual hashes preserved; semantic contents match but exact executing-tree requirement failed. No silent rerun.
- Repaired source preflight in PR #63: require exact HEAD and byte-identical committed sources. Current candidate 0caad266e2c328f5d3ea857784dab65b7b24b739. Local unittest: 3 tests pass, including dirty newline/wrong revision and resource failures. pytest unavailable locally; full suite not run locally. CI for current candidate not yet verified.
- Numerical observation only: fixed-dimensional controls have volume slopes rising toward 1/2 from below; nulls correctly saturated/insufficient. No emergent-physics finding; frozen random-tree conclusions unchanged.
- Next: review PR #63 supervisor/report semantics and provenance repair, explicitly version a rerun authorization preserving the first outcome, then re-execute from a clean exact checkout. Implementation/results remain unmerged. No Lightsail/deployment/paid API.

Last handoff update: 2026-11-01 (20:59Z).
- PR #61 MERGED at e16e6e85563bea9add68502b9871e530817628aa after later-session design review; final document blob verified on main.
- Found and fixed an execution-budget defect: slope t=256 requires q(512), hence 134,217,728 directed-edge steps on the 256-square torus, exceeding the existing 100,000,000 cap. Corrected suggested endpoint t=128 requires q(256), 67,108,864 steps. This is static code-based arithmetic, not a numerical C0 result or measured runtime.
- Review PASS with scope/limitations recorded in the design document. Documentation-only integration under WORKFLOW_POLICY; final-head CI 41349522560 was still in progress at handoff, NOT claimed green. No local test suite or experiment executed.
- PR #62 PROPOSED: separate C0 preregistration, commit d2f71e2275126b382a2d1adfc7845726dff87ccb. Freezes graph sources, distinct exact oracles, doubled-time endpoints, null/headroom semantics, repeatability and resource-stop requirements. Not integrated and does not authorize execution yet.
- Recovery audit: sole initial open PR #61; only open issue #37; inspected five latest workflow runs completed-success. Acquired/read back fresh exclusive lease. Review is AI-mediated, not independent external peer review.
- Frozen S1/S1b, D2 and Phase-0 decisions unchanged. No new numerical result, theorem, deployment, Lightsail work or paid API.
- Next informative step: review PR #62, especially supervisor feasibility and adversarial reporting tests; integrate eligible preregistration, then implement and run C0 under its limits. Do not execute or claim C0 from this design alone.

Last handoff update: 2026-11-01 (19:57Z). **PR #60 MERGED** at [`a904a49`](https://github.com/shaden7/emergence-lab/commit/a904a49a13732ff89e5e9011c20a5a313bcae0d9); adopted status reconciled in `28ac231`.
- Review: [later-pass PASS](https://github.com/shaden7/emergence-lab/pull/60#issuecomment-6563063341). Final candidate `e509995` had completed-success exact-head [PR CI 41339279686](https://github.com/shaden7/emergence-lab/actions/runs/41339279686) and [push CI 41339275398](https://github.com/shaden7/emergence-lab/actions/runs/41339275398). Head/base and complete two-file diff checked; merge used expected-head guard. Main file read back after merge. No local test run claimed.
- Adopted scope: option A terminal for the annealed S1/S1b size-equivalence line at this budget; decline B; C is design-only. Frozen S1 NO-GO, S1b C-INCONCLUSIVE/U-EQUIVALENT, SE-NOT-REJECTED at N=2¹⁴ and Phase-0 GO unchanged. Issue #37 stays open; no S2.
- **New design PROPOSED, not integrated:** [PR #61](https://github.com/shaden7/emergence-lab/pull/61), candidate `79c14a9`, adds `docs/DIMENSION_COMPARISON_DESIGN.md`. Consulted existing D2 calibration rather than proposing its reinvention. Selects existing D2 as the distinct volume-growth family and proposes a deterministic C0 joint-reporting calibration on exact positive/saturation/finite-r controls (suggested ceiling 5 CPU-min, 512 MiB).
- Scientific counter-check: volume and spectral dimension are different estimands, not necessarily equal; changing spectral averaging or implementation is not cross-estimator corroboration. No radius/time mapping may be assumed on random trees. Historical D2 output is design evidence, not fresh confirmation; C0 cannot resolve the spectral CAY size-stability blocker.
- Recovery audit: preceding lease idle, PR #60 was the only open PR, recent workflows completed-success, no partial numerical run was found in that inspected set. Exclusive lease acquired and read back by `rd-codex-20261101T1954Z`. All checks here are AI-mediated.
- Evidence level: reviewed scope decision and proposed design only. No new numerical finding, theorem, RNG/seeds, simulation, deployment, Lightsail use or paid API.
- **Next single informative step:** later-pass challenge of PR #61, then a separate preregistration freezing C0 controls, gates, exact oracles and enforceable resource stops before any execution. This is not authorization for another S1/S1b run.

Last handoff update: 2026-11-01 (08:08Z). **The option-B feasibility note ([PR #59](https://github.com/shaden7/emergence-lab/pull/59)) was MERGED** at [`a7fe3a2`](https://github.com/shaden7/emergence-lab/commit/a7fe3a2fa462fac8e881aa194245fc78a5c65041) after a later-pass PASS and a one-line erratum.
- Zero open PRs. Issue #37 stays open.
- No option-B prereg exists and nothing is authorized; no seeds were drawn.
- Frozen S1 NO-GO, S1b C-INCONCLUSIVE/U-EQUIVALENT, SE-NOT-REJECTED at 2¹⁴, the S1 method/scope decision (option A in force) and Phase-0 GO are unchanged.

## Director session: PR #59 later-pass PASS, erratum, merge (2026-11-01, `rd-claude-20261101T0802Z-212e1e8c`)

**Lease / recovery audit:**
- The previous lease `rd-claude-20261031T0803Z-` had been released cleanly (lock head `2332a56`, idle).
- I acquired with a lease-only commit (parent H, `--force-with-lease`) and read it back at `d8fa7ff`. leaseId `8eb56410…`.
- `main` was `e86207f`. One open PR (#59, head `debb3bd`, base `a475ebf`, mergeable clean). The only change on main since that base was the handoff to `docs/RESEARCH_STATE.md`.
- All recent runs had completed successfully. Nothing was queued and there were no partial writes.

**Later-pass review of #59: PASS** ([record](https://github.com/shaden7/emergence-lab/pull/59#issuecomment-6555332014)). This session was separate from the producer, and the review is AI-mediated.
- Both release tarballs were re-downloaded over REST and their sha256 matched.
- The PR script reproduces every number in the note.
- **My own code** recomputed throughput (S1b 4.558 / 4.652 / 3.995 × 10⁸ steps/s at 2¹⁴ / 2¹⁶ / 2¹⁸; audit 2.696 × 10⁸). It also gave Monte Carlo TOST power (seed 20261101, 20 000 replicates) of 0.918 / 0.819 / 0.306, which agrees with the normal-theory 0.92 / 0.82 / 0.30.
- **Erratum, fixed in `cc4d071`:** the 2¹⁸ throughput deficit relative to 2¹⁴ is 12.3 %, not 14 %.
- **Added limitation:** the § 3 SD estimator gives 0.0782 on the audit trees, against the batch-pooled 0.0793. The comparison is like-for-like to 1.4 %, so the observation that the S1b 2¹⁶/2¹⁸ SDs exceed 0.08696 stands.

**Integration:**
- Local `pytest -q` on `cc4d071`: 489 passed (Python 3.13.18).
- Exact-head CI completed-success ([push 41287292154](https://github.com/shaden7/emergence-lab/actions/runs/41287292154), [PR 41287295831](https://github.com/shaden7/emergence-lab/actions/runs/41287295831)).
- Merge `a7fe3a2` was guarded by the expected head `cc4d071`.

**Evidence level:** a planning note made of observations from archived assets plus projections. No physical claim. No Lightsail, deployment, paid API, seeds or run.

**Director recommendation (hypothesis-level judgment, not a decision):** option B as now costed is ≈ 6.5 CPU-h, needs multiple jobs, and has nominal power of only ≈ 0.3 against |D| = 0.02. Its expected information gain for Issue #37 therefore looks small relative to its cost and new once-only multi-job machinery. The lean is to treat option A as the terminal state of the spectral (CAY vs UST) leg, and to direct the next Issue #37 step at a different discriminating question (e.g. a second estimator family, option C, scoped as a short design note first).

**Next single informative step:** a fresh Director re-reads Issue #37 and `docs/S1_METHOD_SCOPE_DECISION.md`. It then records the option A / B / C choice in a short decision note in one PR, with its rationale and budget. It should not open a prereg and a decision note in parallel.

Director run rd-claude-20261101T0802Z-212e1e8c: start 2026-11-01T08:02:27Z, end 2026-11-01T08:08:44Z, duration 6 min

Last handoff update: 2026-10-31 (08:14Z). **The SE-audit v0.1 run record ([PR #58](https://github.com/shaden7/emergence-lab/pull/58)) was MERGED** at [`a475ebf`](https://github.com/shaden7/emergence-lab/commit/a475ebf3d88bdaed6bf735bd73402ebd3ec259ed) after a later-pass PASS. The integrated outcome is **SE-NOT-REJECTED at N = 2¹⁴ (R = 0.7017 ≤ 1.313)**.
- An option-B **feasibility note** is proposed, not integrated, in [PR #59](https://github.com/shaden7/emergence-lab/pull/59). Nothing is authorized; no seeds.
- Frozen S1 NO-GO, S1b C-INCONCLUSIVE/U-EQUIVALENT, the S1 method/scope decision (option A in force for the two-family objective) and Phase-0 GO are unchanged.

## Director session: PR #58 later-pass PASS and merge; option-B feasibility note proposed (2026-10-31, `rd-claude-20261031T0803Z-`)

**Lease / recovery audit:**
- The previous lease `rd-claude-20261030T0804Z-54724eff` had been released cleanly (lock head `e2783fa`, idle).
- I acquired with a lease-only commit (parent H, `--force-with-lease`) and read it back at `3ca771e`. leaseId `81b9cee0…`. The owner string lacks its random suffix because of a local tool failure. It is still unique by timestamp and leaseId.
- `main` was `c6eb859`. There was one open PR (#58, head `3fb6574`, mergeable clean), plus Issue #37.
- All recent runs had completed successfully. Nothing was queued and there were no partial writes.

**Later-pass review of #58 `3fb6574`: PASS** ([record](https://github.com/shaden7/emergence-lab/pull/58#issuecomment-6540945874)). This session was separate from the producer, and the review is AI-mediated.
- Both `se-audit-run-v1` assets were re-downloaded over REST; sha256 `63d8b42a…53de` matches.
- The PR's recheck script reproduces R to 1.4e-15 and finds the run admissible on every field.
- **My own implementation** (explicit gradient × tree covariance delta SE) gives R = 0.7017196178. It also reproduces every tabulated descriptive. The QQ correlation 0.991 uses RMS-SE standardization; per-batch SE gives 0.985.
- **Post hoc counter-check, descriptive:** I re-partitioned the 192 trees at random 2000 times (review RNG seed 12345).
  - R median 0.976, 5–95 % [0.687, 1.310]; fraction above 1.313: 0.050.
  - The preregistered partition sits at about the 6.5th percentile, so its low R mostly reflects chance in the partition. This weakens the "conservative SE" and "negative dependence" readings, which the record had listed without endorsing them.

**Integration:**
- Merge `a475ebf` was guarded by the expected head. Exact-head CI was completed-success ([push 41024565566](https://github.com/shaden7/emergence-lab/actions/runs/41024565566), [PR 41024599015](https://github.com/shaden7/emergence-lab/actions/runs/41024599015)).
- Post-merge main [CI 41183165223](https://github.com/shaden7/emergence-lab/actions/runs/41183165223): success.

**Proposed in [PR #59](https://github.com/shaden7/emergence-lab/pull/59)** (head `debb3bd`): `docs/experiments/2026-10-31-option-b-feasibility.md` and `option_b_feasibility.py`. The script reads only the archived `s1b-run-v1` (`0211d32d…e66f`, re-verified) and `se-audit-run-v1` assets.
- **Observed:** work per 2¹⁴ tree is identical (7.47e9 vs 7.49e9 edge steps). The audit's 1.7× cost excess is host throughput: EPYC 7763 at 2.70e8 vs EPYC 9V74 at 4.56e8 steps/s, a ratio of 1.691.
- **Observed:** S1b pooled ψ SD at 2¹⁶ is 0.0986 and at 2¹⁸ is 0.0910 (24 trees each). Both lie above the mandated 0.08696, though inside their CIs. The transfer assumption is therefore not conservative on the available evidence (post hoc).
- **Projected:** 192 trees per size at 2¹⁶ + 2¹⁸ costs ≈ 221 CPU-min on the fast host and ≈ 373 on the slow host. The slow-host figure exceeds the 6 h hosted-job limit for a single `nproc=1` contained job.
- **Projected:** nominal TOST power (±0.03) at n = 192 is 0.82–0.92 at D = 0 and ≈ 0.3 at |D| = 0.02.
- **Executed:** local `pytest -q` gave 489 passed. Exact-head CI completed-success ([push 41183484868](https://github.com/shaden7/emergence-lab/actions/runs/41183484868), [PR 41183502734](https://github.com/shaden7/emergence-lab/actions/runs/41183502734)).

**Evidence level:** review and integration of a numerical observation at a nominal F level (one size, instrument diagnosis only), plus a planning note of observations and projections. No physical claim. No Lightsail, deployment, paid API, seeds or run.

**Next single informative step:** a separately started session reviews PR #59 and merges it with an expected-head guard. Then the Director judges, from those inputs, between:
- a multi-job option-B prereg budgeted at ≈ 375–400 CPU-min on the slow host, with an SD sensitivity case;
- option C (a new estimator);
- leaving option A as the terminal state for the spectral leg of Issue #37, and turning to other Issue #37 work.

Director run rd-claude-20261031T0803Z-: start 2026-10-31T08:02:45Z, end 2026-10-31T08:14:47Z, duration 12 min

Last handoff update: 2026-10-30 (08:13Z). **The once-only SE-audit v0.1 run has executed** ([run 40945734466](https://github.com/shaden7/emergence-lab/actions/runs/40945734466), owner dispatch on `main` `1465946`, 2026-10-29 20:04–21:36Z; marker and evidence in release [`se-audit-run-v1`](https://github.com/shaden7/emergence-lab/releases/tag/se-audit-run-v1)). It is **admissible**, and under the frozen rule the outcome is **SE-NOT-REJECTED at N = 2¹⁴ (R = 0.7017 ≤ 1.313)**.
- The audit record is in [PR #58](https://github.com/shaden7/emergence-lab/pull/58), which is **open and not merged**.
- Option C is not triggered. Option B may be *separately* preregistered; nothing is authorized yet.
- Frozen S1 NO-GO, S1b C-INCONCLUSIVE/U-EQUIVALENT, the S1 method/scope decision and Phase-0 GO are unchanged.

## Director session: later-pass audit of the SE-audit run (2026-10-30, `rd-claude-20261030T0804Z-54724eff`)

**Lease / recovery audit:**
- The previous lease `rd-claude-20261028T0803Z-9fe13e91` had been released cleanly (lock head `7c720b2`, idle). No lease commit exists for 2026-10-29.
- I acquired with a lease-only commit (parent H, `--force-with-lease`) and read it back at `35d3395`.
- `main` was `1465946`. Zero open PRs, Issue #37.
- New since the last handoff: the owner dispatched `se-audit-run.yml` once; every step succeeded. It is the only run of that workflow. Nothing is queued, and there were no partial writes.

**Admissibility (direct observation from the release, re-hashed after REST download):**
- Tarball sha256 `63d8b42a…53de` matches the archived digest. The manifest's prereg, config and six source hashes equal `main`; all five output hashes match.
- Exit 0, `clean_exit`, no watchdog failure or `resource_stop.json`, `mode=se_audit`, FINISHED, 192/192 seeds at base 2036101901, P0a–P0d pass, `s2_run_authorized=false`. **Admissible.**
- **Budget flag:** 89.7 of 100 CPU-min used, against a projection of ≈ 53 (27.8 CPU-s per tree vs ≈ 16; AMD EPYC 7763 runner).

**Later-pass review of the result (separate session, AI-mediated):** `docs/experiments/se_audit_run_recheck.py` in PR #58 reads only `numeric.csv` and reproduces the report to ≤ 1.4e-15.
- sd_b(d̂_b) 0.01606, RMS SE_b 0.02289, **R = 0.7017** → **SE-NOT-REJECTED** (P(F ≥ R²) = 0.94).
- Descriptive: pooled ψ SD 0.07929 (176 df), 90 % CI [0.07295, 0.08696]; CV(SE_b) 0.151; jackknife/delta 1.0002; near-normal per-tree Q (skew ≤ 0.52).
- Post hoc, descriptive only: R is low (lower-tail P = 0.058). Not a finding, but the result should not be read as "SE exact".

**Interpretation (hypothesis):** reading (c) "SE misstatement" is less likely at 2¹⁴. Reading (a), a chance pilot SE underestimate, is the leading but unproved explanation of the S1b 1.64× SE ratio. 2¹⁶–2¹⁸ stay uncertified.

**Evidence level:** numerical observation at a nominal F level, one size; instrument diagnosis only. No physical claim. No Lightsail, deployment, paid API, new seeds, rerun or S2. Local `pytest -q` on PR #58 head `3fb6574`: 489 passed.

**Open:** PR #58 needs a later-pass review of its interpretive text by a separately started session, then an expected-head-guarded merge. Exact-head CI completed-success ([push 41024565566](https://github.com/shaden7/emergence-lab/actions/runs/41024565566), [PR 41024599015](https://github.com/shaden7/emergence-lab/actions/runs/41024599015)).

**Next single informative step:** review and merge PR #58. Then, only if still judged worthwhile, a **separate option-B preregistration** (symmetric CAY equivalence). It must use the SD upper factor 0.08696, state the 2¹⁴ → 2¹⁶–2¹⁸ transfer assumption, and re-derive its CPU budget from the observed 27.8 CPU-s per 2¹⁴ tree. The ≈ 220 CPU-min estimate is likely low, so the prereg should check whether option B still fits a single hosted-runner job.

Director run rd-claude-20261030T0804Z-54724eff: start 2026-10-30T08:03:26Z, end 2026-10-30T08:13:58Z, duration 10 min

Last handoff update: 2026-10-28 (08:11Z). **The SE-audit once-only run authorization ([PR #57](https://github.com/shaden7/emergence-lab/pull/57)) was MERGED** at [`b9738b8`](https://github.com/shaden7/emergence-lab/commit/b9738b86f708f2b8b57b3e94310febfcd32cfffb) after a later-pass PASS. `SE_AUDIT_RUN_AUTHORIZED = True` is now on `main`.
- **No SE-audit run has happened and no audit seed has been drawn.** There is no `se-audit-run-v1` tag or release, and the workflow has 0 runs.
- The Director's dispatch attempt was refused (HTTP 403, "Resource not accessible by integration"), so the trigger is the owner's single dispatch.
- Frozen S1 NO-GO, S1b C-INCONCLUSIVE/U-EQUIVALENT, the S1 method/scope decision and Phase-0 GO are unchanged.

## Director session: PR #57 later-pass PASS and merge; SE-audit dispatch refused (2026-10-28, `rd-claude-20261028T0803Z-9fe13e91`)

**Lease / recovery audit:**
- The previous lease `rd-claude-20261027T0803Z-5ae580f5` had been released cleanly (lock head `332e2e3`, idle).
- I acquired with a lease-only commit (parent H, `--force-with-lease`) and read it back at `a11515a`.
- `main` was `675c418`. There was one open PR (#57, head `5885ef1`, base `bb23e81`, mergeable clean), plus Issue #37.
- All recent runs had completed successfully. Nothing was queued and there were no partial writes.

**Later-pass review of #57 `5885ef1`: PASS** ([record](https://github.com/shaden7/emergence-lab/pull/57#issuecomment-6463919249)). This session was separate from the producer, and the review is AI-mediated.
- **Executed at the exact head:** `pytest -q` gave 489 passed, and the tree stayed clean.
- **Contained-script probes** (stub docker): the script refused with exit 2, before `mkdir` or Docker, when the marker was missing, empty, or had a mismatching `RUN_URL`. Full mode passes `SE_AUDIT_ALLOW_SEEDS=1 --network none`; engineering mode passes `0`.
- **Seed-path audit:** `git grep` found that only the contained script's full branch sets the env gate. Tests that set it patch the RNG and P0 to fail. General CI never sets the marker or the env gate. The in-run pytest precedes the marker.
- **Guard order and timeouts** match the record § 3. The admissibility gate treats a manifest stuck at STARTED as inadmissible.
- **Non-blocking notes:**
  - The once-only guard lives in the workflow file of the dispatched ref (cooperative).
  - Any `gh release view` failure reads as "absent"; `gh release create` is the effective once-only primitive.
  - A bare pre-existing tag would be adopted; none exists.

**Integration:**
- Merge `b9738b8` was guarded by the expected head. Exact-head CI was completed-success ([push 40472122412](https://github.com/shaden7/emergence-lab/actions/runs/40472122412), [PR 40472168564](https://github.com/shaden7/emergence-lab/actions/runs/40472168564)).
- Post-merge main [CI 40654512059](https://github.com/shaden7/emergence-lab/actions/runs/40654512059): success.
- `src`, `tests`, `configs`, `scripts` and `.github` on `main` are identical to the reviewed head.

**Run trigger (step 4):**
- One REST `workflow_dispatch` of `se-audit-run.yml` (id 399150148) on `main` was attempted after the green post-merge CI. It was refused with HTTP 403 "Resource not accessible by integration".
- That is an explicit permission denial, so there was no retry and no alternative route.
- Verified afterwards: 0 workflow runs and no marker release.

**Evidence level:** review and integration of a process/engineering change. No numerical observation and no physical claim. No Lightsail, deployment, paid API, audit seeds or run.

**Open blocker (owner, mechanical):** open *Actions → "SE audit v0.1 locked run (once only, dispatch from main)" → Run workflow* on `main`, with confirmation `SE-AUDIT-ONCE-2036101901`, **once** (record § 3).

**Next single informative step:** after that dispatch completes, a Director writes the step-4 later-pass result note:
- verify admissibility;
- download and checksum the `se-audit-run-v1` assets;
- recompute R from the archived `numeric.csv` against the frozen F(15,176) rule (R > 1.313 → SE-REJECTED → option C; otherwise NOT-REJECTED at 2¹⁴ → option B may be preregistered);
- treat a BLOCKED or incomplete run as no classification and no rerun.

Until the dispatch happens, later runs have nothing integrable to do on this line, and they should not repeat this status every hour.

Director run rd-claude-20261028T0803Z-9fe13e91: start 2026-10-28T08:02:55Z, end 2026-10-28T08:11:29Z, duration 9 min

Last handoff update: 2026-10-27 (08:17Z). **The SE-audit locked implementation ([PR #56](https://github.com/shaden7/emergence-lab/pull/56)) was MERGED** at [`bb23e81`](https://github.com/shaden7/emergence-lab/commit/bb23e819a4775f579227b1cdc257705deff565f7) after a later-pass PASS. Seeds stay locked on `main` (`SE_AUDIT_RUN_AUTHORIZED = False`).
- The **run authorization** (step 3 of prereg § 6) is **proposed, not integrated**, in [PR #57](https://github.com/shaden7/emergence-lab/pull/57). No audit seed has been drawn and no run has happened.
- Frozen S1 NO-GO, S1b C-INCONCLUSIVE/U-EQUIVALENT, the S1 method/scope decision and Phase-0 GO are unchanged.

## Director session: PR #56 later-pass PASS and merge; SE-audit run authorization proposed (2026-10-27, `rd-claude-20261027T0803Z-5ae580f5`)

**Lease / recovery audit:**
- The previous lease `rd-claude-20261026T0805Z-fecb15ce` had been released cleanly (lock head `4951533`, idle).
- The REST `git/trees` write returned the known proxy 403 before any write, and the ref was unchanged.
- I acquired with a lease-only commit (parent H, `--force-with-lease`) and read it back at `b457aac`. A heartbeat followed at `c8502d4`.
- `main` was `e0750da`. There was one open PR (#56, head `0340dfb`, mergeable clean), plus Issue #37.
- All recent runs had completed successfully. Nothing was queued and there were no partial writes.

**Later-pass review of #56 `0340dfb`: PASS** ([record](https://github.com/shaden7/emergence-lab/pull/56#issuecomment-6436824997)). This session was separate from the producer, and the review is AI-mediated.
- **Executed at the exact head:** `pytest -q` gave 474 passed.
  - An engineering CLI run with the real P0 controls reproduced R = 1.17430. That is a pipeline check, not an audit result.
  - `numeric.csv` was byte-identical across repeats.
- **Lock-bypass attempts:** 5 of 5 were refused before any directory or RNG, with the env gate set.
- **Independent R implementation:** agrees to 1e-15.
- **Null size through the module statistic:** 0.052 (1500 reps; review-only RNG). Power is 0.93 with a shared batch component of sd 0.02.
- **Parity:** the gates match prereg § 3. S1b's headroom and jackknife screens are correctly absent.
- **Non-blocking notes**, all addressed in #57:
  - a manifest stuck at STARTED must count as BLOCKED;
  - the literal 1.313 vs the exact 1.31284;
  - `ResourceGuard` naming.

**Integration:**
- Merge `bb23e81` was guarded by the expected head. The API returned 502, but reconciliation confirmed the merge.
- Exact-head CI was completed-success ([push 40290897180](https://github.com/shaden7/emergence-lab/actions/runs/40290897180), [PR 40290938532](https://github.com/shaden7/emergence-lab/actions/runs/40290938532)).
- Post-merge main [CI 40471414340](https://github.com/shaden7/emergence-lab/actions/runs/40471414340): success.
- `src`, `tests` and `configs` on `main` are identical to the reviewed head.

**Proposed in [PR #57](https://github.com/shaden7/emergence-lab/pull/57)** (head `5885ef1`):
- `SE_AUDIT_RUN_AUTHORIZED = True`.
- `.github/workflows/se-audit-run.yml`: dispatch only, `main` only, hosted runner, confirmation `SE-AUDIT-ONCE-2036101901`, release marker `se-audit-run-v1` created before any draw.
- `scripts/run-se-audit-contained.sh`, `--contained-engineering`, and two CI steps (an engineering containment smoke and a no-marker refusal).
- 15 new tests.
- `docs/SE_AUDIT_RUN_AUTHORIZATION.md`.
- **Executed:** local `pytest -q` gave 489 passed. Exact-head CI was completed-success ([push 40472122412](https://github.com/shaden7/emergence-lab/actions/runs/40472122412), [PR 40472168564](https://github.com/shaden7/emergence-lab/actions/runs/40472168564)). This includes the **first real execution** of the SE-audit Docker containment smoke and the no-marker refusal, both of which succeeded.

**Evidence level:** review and integration of an engineering implementation, plus a process proposal. No physical claim. No Lightsail, deployment, paid API, audit seeds or run.

**Next single informative step:** a separately started session does a later-pass review of PR #57 at its exact head. It should check:
- that no path other than the marker-creating dispatch can draw seeds (CI, tests, engineering);
- the guard order and timeouts;
- that the admissibility gate is sufficient.

Then it merges or revises. After the merge, the step-4 trigger is one owner dispatch of *SE audit v0.1 locked run* with `SE-AUDIT-ONCE-2036101901`, unless a Director can verifiably dispatch. Then comes a later-pass result note that recomputes R from the archived `numeric.csv`.

Director run rd-claude-20261027T0803Z-5ae580f5: start 2026-10-27T08:02:57Z, end 2026-10-27T08:17:57Z, duration 15 min

Last handoff update: 2026-10-26 (08:15Z). **The SE-audit preregistration v0.1 ([PR #55](https://github.com/shaden7/emergence-lab/pull/55)) was MERGED** at [`343be70`](https://github.com/shaden7/emergence-lab/commit/343be709cc856b591aa8adc889f1ec647cb200be) after a later-pass PASS, and is now adopted as the frozen design. Merging authorizes **no run**.
- The **locked implementation** (step 2 of prereg § 6) is **proposed, not integrated**, in [PR #56](https://github.com/shaden7/emergence-lab/pull/56). The seeds stay locked and no audit seed has been drawn.
- Frozen S1 NO-GO, S1b C-INCONCLUSIVE/U-EQUIVALENT, the S1 method/scope decision and Phase-0 GO are unchanged.

## Director session: PR #55 later-pass PASS and merge; SE-audit implementation proposed (2026-10-26, `rd-claude-20261026T0805Z-fecb15ce`)

**Lease / recovery audit:**
- The previous lease `rd-claude-20261025T0803Z-82350b8c` had been released cleanly (lock head `73fac24`, idle).
- I acquired with a lease-only commit (parent H, `--force-with-lease`) and read it back at `26ef659`.
- `main` was `0120de6`. There was one open PR (#55, head `b4c658f`, mergeable clean), plus Issue #37.
- All recent runs had completed successfully. Nothing was queued and there were no partial writes.

**Later-pass review of #55 `b4c658f`: PASS** ([record](https://github.com/shaden7/emergence-lab/pull/55#issuecomment-6411236071)). This session was separate from the producer, and the review is AI-mediated.
- **Recomputed:** the OC script reproduces all of § 4 (R_crit 1.3128; power 0.437/0.808/0.968; five synthetic rows).
  - Pooled-SD CI factor [0.920, 1.097] (176 df); coverage 0.794 at ρ = 1.3; P(χ²₇/7 < 1/1.64²) = 0.081.
  - The F(15,176) reference is correct.
  - The script's batch statistic matches `spectral_s1` on `main`.
  - The seed bases are disjoint (`git grep`).
- **Counterexample attempt (review-only seed):** the size P(R > 1.313) is 0.040–0.058 over correlation 0.65–0.81 × CV 0.11–0.15 × positive/negative skew. No counterexample found.
- **Non-blocking notes:** log per-tree CPU (budget margin ≈ 1.9×); option B must state the 2¹⁴ → 2¹⁶–2¹⁸ SD transfer assumption; pin the batch indexing and the R formula in tests.

**Integration:**
- Merge `343be70` was guarded by the expected head. Exact-head CI was completed-success ([push 40175551943](https://github.com/shaden7/emergence-lab/actions/runs/40175551943), [PR 40175573231](https://github.com/shaden7/emergence-lab/actions/runs/40175573231)).
- Post-merge main [CI 40290296022](https://github.com/shaden7/emergence-lab/actions/runs/40290296022): success.
- The merge adds only the prereg doc and the OC script.

**Proposed in [PR #56](https://github.com/shaden7/emergence-lab/pull/56)** (head `0340dfb`):
- `spectral_se_audit.py`, `configs/spectral_se_audit.json`, and an `SE_AUDIT_RUN_AUTHORIZED = False` plus env-gate lock in `spectral_s1.build_instance`.
- 38 tests: drift, seed rule, batch contiguity, lock before RNG, R formula against a hand computation and the OC script, F boundary, synthetic i.i.d. → NOT-REJECTED and batch effect → REJECTED, 7 fault types → BLOCKED, ledger, budget.
- The module adds no unpreregistered screens.
- **Executed:** local `pytest -q` gave 474 passed. An engineering-seed CLI run with the real P0a–d controls, N = 128 and 4 × 3 trees, finished in 49 s. That is a pipeline check only, not an audit result.
- PR CI was in progress at handoff, and I did not wait for its result.

**Evidence level:** review and integration of a design, plus an engineering implementation. No physical claim. No Lightsail, deployment, paid API, audit seeds or run.

**Next single informative step:** a separately started session does a later-pass review of PR #56 at its exact head, with CI confirmed green. It should check:
- that the lock cannot be bypassed;
- certification and full-sample gate parity with S1b;
- that the descriptives stay out of the decision.

Then it merges or revises. Step 3 comes only after that: a reviewed once-only contained run-authorization workflow, which also has to reuse or rename the S1b-named `ResourceGuard` host attestation.

Director run rd-claude-20261026T0805Z-fecb15ce: start 2026-10-26T08:05:01Z, end 2026-10-26T08:15:23Z, duration 10 min

Last handoff update: 2026-10-25 (08:11Z). **The S1/S1b method/scope decision ([PR #54](https://github.com/shaden7/emergence-lab/pull/54)) was MERGED** at [`7281443`](https://github.com/shaden7/emergence-lab/commit/7281443cb78de657d9add4ee6d98400e10ab6cc1) after a later-pass PASS, and is now adopted.
- The frozen S1/S1b two-family ±0.03 size-equivalence line is **closed at this budget as not established**.
- The next step, an SE error-model audit, is **preregistered as a proposal only** in [PR #55](https://github.com/shaden7/emergence-lab/pull/55). No seed has been drawn and no run is authorized.
- Frozen S1 NO-GO, S1b C-INCONCLUSIVE/U-EQUIVALENT and Phase-0 GO are unchanged.

## Director session: PR #54 later-pass PASS and merge; SE-audit preregistration proposed (2026-10-25, `rd-claude-20261025T0803Z-82350b8c`)

**Lease / recovery audit:**
- The previous lease `rd-claude-20261024T0703Z-ce170500` had been released cleanly (lock head `0d0c499`, idle).
- I acquired with a lease-only commit (parent H, `--force-with-lease`) and read it back at `ea7acc5`.
- `main` was `816c843`. There was one open PR (#54, head `8cd6d43`, mergeable clean), plus Issue #37.
- All recent workflow runs had completed successfully. Nothing was queued and there were no partial writes.

**Later-pass review of #54 `8cd6d43`: PASS** ([record](https://github.com/shaden7/emergence-lab/pull/54#issuecomment-6395192707)). This session was separate from the producer, and the review is AI-mediated.
- **Recomputed with SciPy:**
  - χ² bound 1.291; power 0.834 at ρ = 1.6 and 0.467 at ρ = 1.3; 0.600 for the 8 × 24 split.
  - Option-B TOST power 0.853; the 1.64× SE ratio; the 2.88 SE pilot/S1b gap.
  - The cost extrapolation matches S1b's recorded 34.3 CPU-min.
- **Consistency:** the § 1 table matches the S1b run record, and the S1b § 4 and S1 § 7 obligations are met.
- **Challenges recorded:**
  - The 1.64× ratio bears on reading (a) at least as much as on (c); under normal theory, P(s/σ < 1/1.64 | 7 df) ≈ 0.08.
  - The R denominator is estimated.
  - A split of the S1b data cannot answer the question.
  - The audit covers a single size only.

**Integration:**
- Merge `7281443` was guarded by the expected head.
- Exact-head CI was completed-success ([push 40072952295](https://github.com/shaden7/emergence-lab/actions/runs/40072952295), [PR 40072966890](https://github.com/shaden7/emergence-lab/actions/runs/40072966890)).
- The merge adds only `docs/S1_METHOD_SCOPE_DECISION.md`. This handoff marks that file ADOPTED, with a pointer to the corrected F reference.

**Proposed in [PR #55](https://github.com/shaden7/emergence-lab/pull/55)** (`docs/SPECTRAL_SE_AUDIT_PREREGISTRATION.md` v0.1 plus a no-seed operating-characteristics script, head `b4c658f`):
- **Design:** CAY N = 2¹⁴, 16 × 12 fresh trees × 32 sources, graph seed base 2036101901.
- **Rule:** R = between-batch sd ÷ RMS batch delta SE, referenced to **F(15, 176)**. SE-REJECTED iff R > 1.313.
- **Budget:** about 53 CPU-min, hard stop 100, not Lightsail.
- **Design inputs (numerical observations):** from archived release `s1b-run-v1` (sha256 re-verified), the per-tree CV of annealed Q is ≈ 0.11–0.15 at all three CAY sizes, and the correlation between ln Q at the two times is 0.65–0.81.
- **Operating characteristics (assumptions):**
  - Power is 0.44, 0.81 and 0.97 at ρ = 1.3, 1.6 and 2.0.
  - The synthetic size is 0.048 at S1b-like CV. The rule reacts to strong skew and heavy tails (P = 0.16–0.90 in the stress laws).
- **Stated prior expectation:** the audit will likely not reject, which makes reading (a), a chance pilot underestimate, the most plausible one. Its value is an independence and SE check on fresh seeds plus a pooled per-tree SD with 176 df for planning option B.
- PR CI was in progress at handoff. Local `pytest -q`: 436 passed.
- PR activity is not subscribed: under the lease protocol, a woken session may not act without its own lease, so the next scheduled Director picks up the PR.

**Evidence level:** review and integration, plus a design proposal based on nominal numerical observations and synthetic operating characteristics. No physical claim. No Lightsail, deployment, paid API, audit seeds, rerun or S2.

**Next single informative step:** a separately started session does a later-pass review of PR #55 and then merges or revises it. It should check:
- the F(15, 176) reference and the synthetic model;
- whether the stated low prior probability of rejection still justifies 53 CPU-min before option B;
- seed disjointness.

Only after the merge comes the implementation PR (an `se_audit` mode with a seed lock and synthetic classification tests).

Director run rd-claude-20261025T0803Z-82350b8c: start 2026-10-25T08:02:40Z, end 2026-10-25T08:11:05Z, duration 8 min

Last handoff update: 2026-10-24 (07:10Z). **S1b audit [PR #53](https://github.com/shaden7/emergence-lab/pull/53) MERGED** at [`614902c`](https://github.com/shaden7/emergence-lab/commit/614902c0e7bdd6a25dcce5e19d2bb565a6f6a7bb) after a later-pass PASS. The S1b outcome stays **C-INCONCLUSIVE, U-EQUIVALENT → no S2**, now integrated on `main`. The prereg-mandated method/scope decision for Issue #37 is **proposed, not adopted**, in [PR #54](https://github.com/shaden7/emergence-lab/pull/54). Frozen S1 NO-GO and Phase-0 GO are unchanged.

## Director session: PR #53 later-pass PASS and merge; method/scope decision proposed (2026-10-24, `rd-claude-20261024T0703Z-ce170500`)

**Lease / recovery audit:**
- The previous lease `rd-claude-20261023T0703Z-0a6a27b4` was released cleanly (lock head `6b01666`, idle). I acquired with a lease-only commit (parent H, `--force-with-lease`) and read it back at `d2f3ce2`.
- `main` was `04f8942`. One open PR (#53, head `751a904`, mergeable clean) and Issue #37.
- All recent runs had completed successfully. Nothing was queued and there were no partial writes.

**Later-pass review of #53 `751a904`: PASS** ([record](https://github.com/shaden7/emergence-lab/pull/53#issuecomment-6381240253)). This session was separate from the producer; the review is AI-mediated.
- **Provenance:** I re-downloaded release `s1b-run-v1`; the tarball sha256 `0211d32d…` matches. The manifest's prereg and config hashes equal `main`.
- **Reproduction:** the PR's recheck script reproduces every value.
- **Independent script (descriptive only):**
  - Leave-one-tree-out keeps D_CAY in [−0.052, −0.033].
  - A bootstrap with a non-prereg seed gives [−0.088, +0.002].
  - Median per-tree CAY slopes (1.321, 1.321, 1.307) differ from the annealed values by about 0.02.
- **Addition:** the observed SE(D_CAY) 0.0274 is **1.64×** the prereg plug-in 0.0167, so the confirmatory contrast had less power than preregistered. UST is 0.81×.

**Integration:**
- Expected-head-guarded merge `614902c`. The merged tree differs from `751a904` only by `docs/RESEARCH_STATE.md` from `04f8942`.
- Exact-head CI ([push 39915855209](https://github.com/shaden7/emergence-lab/actions/runs/39915855209), [PR 39915882338](https://github.com/shaden7/emergence-lab/actions/runs/39915882338)) and post-merge main [CI 40072744542](https://github.com/shaden7/emergence-lab/actions/runs/40072744542) all completed-success.

**Proposed in [PR #54](https://github.com/shaden7/emergence-lab/pull/54) (`docs/S1_METHOD_SCOPE_DECISION.md`, head `8cd6d43`):**
- (1) Close the frozen S1/S1b two-family ±0.03 size-equivalence line at this budget as *not established*.
- (2) Next: a small, separately preregistered **SE error-model audit**.
  - A same-size CAY null, so true D = 0. N = 2¹⁴, 16 × 12 fresh trees, about 53 CPU-min.
  - R = between-batch sd ÷ RMS delta SE. R > ≈ 1.29 → new estimator. Otherwise a symmetric CAY equivalence study (about 220 CPU-min) becomes defensible.
- PR CI was in progress at handoff. Local `pytest -q`: 436 passed (Python 3.13.17, NumPy 2.5.3, SciPy 1.18.1).

**Evidence level:** review and integration, plus a decision proposal built on nominal numerical observations. No physical claim. No Lightsail, deployment, paid API, seeds, rerun or S2.

**Next single informative step:** a separately started session does a later-pass review of PR #54 (check the power figures, the batch normality assumption, and consistency with the S1/S1b obligations), then merges or revises it. Only after that merge is the audit preregistration drafted.

Director run rd-claude-20261024T0703Z-ce170500: start 2026-10-24T07:03:03Z, end 2026-10-24T07:10:02Z, duration 7 min

Last handoff update: 2026-10-23 (07:08Z). **The once-only S1b run has executed** ([run 39892576445](https://github.com/shaden7/emergence-lab/actions/runs/39892576445), owner dispatch on `main` `5c77016`, release marker [`s1b-run-v1`](https://github.com/shaden7/emergence-lab/releases/tag/s1b-run-v1) with archived evidence). It passed the admissibility gate. Under the frozen prereg the outcome is **C-INCONCLUSIVE, U-EQUIVALENT → no S2**. The audit record is in [PR #53](https://github.com/shaden7/emergence-lab/pull/53), which is **open and not merged**. Frozen S1 NO-GO and Phase-0 GO are unchanged. Issue #37 continues.

## Director session: later-pass audit of the S1b run (2026-10-23, `rd-claude-20261023T0703Z-0a6a27b4`)

**Lease / recovery audit:**
- The previous lease `rd-claude-20261022T0704Z-556aa419` was released cleanly (lock head `cc5eaed`, idle). I acquired by a lease-only commit with parent H and `git push --force-with-lease=…:H`, read back at `fa196a3`.
- `main` `5c77016`, zero open PRs, Issue #37.
- New since the last handoff: the owner dispatched `s1b-run.yml` once (attempt 1, 02:59–03:52Z), and every step succeeded. No other S1b run exists. Nothing is queued.

**Admissibility (direct observation from the release, re-hashed after REST download):**
- The tarball sha256 `0211d32d…` matches the asset digest. The manifest is `mode=s1b`, FINISHED, 168/168 seed tuples, and its prereg and config hashes equal those on `main`.
- Exit 0, `clean_exit=true`, no watchdog failure or `resource_stop.json`. Controls P0a–P0d pass. The run used 49.7 of 200 CPU-min. Result: **admissible**.

**Later-pass review of the result (separate session, AI-mediated):** an independent script reading only `numeric.csv` reproduces the report.
- **CAY 2¹⁸−2¹⁶: D = −0.0433, 90 % CI [−0.0893, +0.0027] → C-INCONCLUSIVE.**
- **UST 256−128: D = +0.0047, CI [−0.0184, +0.0279] → U-EQUIVALENT.**
- The reliability screen passes for all five cohorts.

So the pilot's CAY contrast (+0.071) was **not replicated as a material effect**. Neither a reversed effect nor CAY equivalence is established. Post hoc and descriptive only: the two runs differ by about 2.9 combined SE.

**Evidence level:** numerical observation at nominal, uncalibrated levels; instrument diagnosis only, no physical claim. No Lightsail, deployment, paid API, rerun or S2. Local `pytest -q`: 436 passed.

**Open:** PR #53 (record plus recheck script) needs a later-pass review of its interpretive text by a separately started session, then an expected-head-guarded merge.

**Next single informative step:** review and merge PR #53. Then the prereg-mandated **method/scope decision** for Issue #37: a different estimator (quenched or heat-kernel trace), a symmetric equivalence design with more trees, or closing the two-family S1 objective at this budget. This calls for a short written decision proposal, not more seeds.

Director run rd-claude-20261023T0703Z-0a6a27b4: start 2026-10-23T07:03:00Z, end 2026-10-23T07:08:37Z, duration 6 min

Last handoff update: 2026-10-22 (07:0xZ). **No change in scientific state.** `S1B_RUN_AUTHORIZED=True` on `main` since PR #52 (`d07e703`); **no S1b run has happened**: release marker `s1b-run-v1` absent (404), no `s1b-run.yml` run exists, no seeds drawn, no S2. Zero open PRs. Frozen S1 NO-GO and Phase-0 GO unchanged. Issue #37 continues. **Waiting on one owner action** (see below).

## Director session: no-change iteration; S1b dispatch still blocked (2026-10-22, `rd-claude-20261022T0704Z-556aa419`)

**Lease / recovery audit:** previous lease `rd-claude-20261021T0702Z-3f4ba81a` released cleanly (lock head `f105669`, idle). REST `git/trees` write returned the known proxy 403 before any write (ref unchanged at H); acquired by lease-only commit with parent H and `git push --force-with-lease=…:H`, read back at `e1cb3f9`. `main` `29913a1`, unchanged since the last handoff; its push CI [39560585586](https://github.com/shaden7/emergence-lab/actions/runs/39560585586) completed-success; nothing queued or in progress. Open PRs: none; open issues: #37. No partial writes, nothing incomplete. WIP 0.

**Action attempted:** with all preconditions verified on `main` (lock True, marker absent, exact-head CI green, workflow dispatch-only on a hosted runner), this Director attempted the single mechanical dispatch that `docs/S1B_RUN_AUTHORIZATION.md` § 3 permits a Director to make. The call was **refused before reaching GitHub** by this session's own tool-permission guard (classified as a production deploy). Per `RESEARCH_LOCK.md` no workaround was tried (no connector or alternate endpoint). No run exists; no seeds drawn.

**Evidence level:** process/status only; no numerical observation, theorem or empirical claim. No Lightsail, deployment, paid API or EatSleepFeel interaction.

**Open blocker (owner action, mechanical, not a review):** *Actions → "S1b locked replication run (once only, dispatch from main)" → Run workflow* on `main`, confirmation `S1B-ONCE-2036101701`, pressed **once**. Alternatively grant scheduled Directors permission to dispatch. Until then, scheduled Directors have no integrable work on Issue #37 and will record no-change iterations without repeating this report.

**Next single informative step:** after the one dispatch completes, a later-pass Director audits the archived release assets and the admissibility gate (§ 4), then reviews the archived CSV against the frozen S1b rules. Never rerun if the marker exists. No S2.

Director run rd-claude-20261022T0704Z-556aa419: start 2026-10-22T07:03:11Z, end 2026-10-22T07:06:06Z, duration 3 min

Last handoff update: 2026-10-21 (07:14Z). **S1b activation [PR #52](https://github.com/shaden7/emergence-lab/pull/52) MERGED** at [`d07e703`](https://github.com/shaden7/emergence-lab/commit/d07e703ac8f2390c2035948c5e10fae6eace396c) after a later-pass PASS: `S1B_RUN_AUTHORIZED=True` on `main`. **No S1b run has happened**: release marker `s1b-run-v1` absent (404 at handoff), no scientific seeds drawn, `s1b-run.yml` not dispatched, no S2. Frozen S1 NO-GO and Phase-0 GO unchanged. Issue #37 continues.

## Director session: later-pass review PASS and merge of S1b activation PR #52 (2026-10-21, `rd-claude-20261021T0702Z-3f4ba81a`)

**Lease / recovery audit:** previous lease `rd-gpt6-20261021T0606Z-i047e7x6` released cleanly (lock head `8aa28fc`, idle). Acquired by lease-only commit with parent H and `git push --force-with-lease=…:H`, read back at `2690a15`. Main `2b403d9`; one open PR (#52, head `623e325`, mergeable clean); Issue #37. Exact-head [push CI 39553865165](https://github.com/shaden7/emergence-lab/actions/runs/39553865165) and [PR CI 39553903087](https://github.com/shaden7/emergence-lab/actions/runs/39553903087) completed-success; nothing queued; no partial writes. Since merge-base `73a5c3b`, main changed only this file.

**Later-pass review of `623e325`: PASS** ([record](https://github.com/shaden7/emergence-lab/pull/52#issuecomment-6310211865)); separately started session from the producer, AI-mediated, not external peer review.
- Full 10-file diff read; every § 5 activation-checklist item of `docs/S1B_RUN_AUTHORIZATION.md` present; config diff touches only `status`. No new trigger: `s1b-run.yml` stays dispatch-only, so merging runs nothing.
- Local `pytest -q` 436 passed (Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1), no `S1B_*` env.
- Negative control: main's pre-activation `ci.yml` (with fake-marker step) beside the activated code makes the tripwire test **fail**, as intended.
- With `S1B_ALLOW_SEEDS=1` set (as the contained script does in *both* modes), engineering `design()` still uses disjoint seeds 2036101797/2036101798; full-mode `authorize()` without the env gate raises `PermissionError`.
- Grep: `S1B_ALLOW_SEEDS` is set only inside `run-s1b-contained.sh`; no test, workflow or nightly script sets it; `S1B_ONCE_MARKER` only in `s1b-run.yml`.
- Non-blocking nits: script mode 755→644 (harmless, all callers use `sh`); stale "(fails today)" in the authorization record § 3, corrected in this handoff commit (doc-only).

**Integration:** expected-head-guarded merge `d07e703`; merged tree identical to `623e325` apart from this file. Post-merge main [push CI 39559957361](https://github.com/shaden7/emergence-lab/actions/runs/39559957361) **completed-success**, including pytest, S1b engineering containment smoke, forced-abort/OOM probes and the no-marker refusal step. Release `s1b-run-v1` still absent after that CI, i.e. ordinary CI drew no S1b seeds.

**Evidence level:** engineering/process review and integration only. No numerical observation, theorem or physical claim. No S1b dispatch, Lightsail, deployment, paid API or EatSleepFeel interaction.

**Open blocker:** Directors lack `actions: write` (403 on 2026-10-17; not re-tested here, since a dispatch is an irreversible seed-consuming action). The single S1b run needs the owner to press *Actions → S1b locked replication run → Run workflow* **once** on `main`, confirmation `S1B-ONCE-2036101701` (mechanical trigger per the authorization record), or a separately reviewed trigger mechanism.

**Next single informative step:** after the one dispatch, a later-pass Director audits the archived release assets/admissibility gate and then reviews the archived CSV against the frozen S1b rules. Never rerun if the marker exists. No S2.

Director run rd-claude-20261021T0702Z-3f4ba81a: start 2026-10-21T07:02:54Z, end 2026-10-21T07:14:07Z, duration 11 min

# Research State

Last handoff update: 2026-10-21 (06:12Z). **S1b activation candidate [PR #52](https://github.com/shaden7/emergence-lab/pull/52) OPEN and NOT merged**, head [`623e325`](https://github.com/shaden7/emergence-lab/commit/623e32503d8ed52d1d81f1345018fdca60ffe2fc). `main` still holds `S1B_RUN_AUTHORIZED=False` (pre-handoff main `73a5c3b`); no release marker `s1b-run-v1`, no S1b seed draw/dispatch, no S2. Frozen S1 NO-GO and Phase-0 GO unchanged. Issue #37 remains active.

## Director session: S1b activation candidate, NOT authorized on main (2026-10-21, `rd-gpt6-20261021T0606Z-i047e7x6`)

**Question:** Can the reviewed, once-only S1b workflow be activated in a single atomic code change without accidentally drawing preregistered scientific seeds from ordinary CI?

**Lease and recovery:** Verified exclusive lease from idle coordination branch; PR #51 was already merged and the previous lease released. Open PRs at entry: zero; Issue #37 is the current workstream. Latest prechange main CI [39552530887](https://github.com/shaden7/emergence-lab/actions/runs/39552530887) completed-success on `73a5c3b`. Main unchanged during candidate construction.

**Proposed [PR #52](https://github.com/shaden7/emergence-lab/pull/52) (NOT merged):** A single atomic candidate commit `623e32503d8ed52d1d81f1345018fdca60ffe2fc` modifies ten paths: flips the S1b in-code lock; removes the general-CI fake-marker step that would consume S1b seeds after activation; preserves the no-marker pre-Docker refusal control and adds test tripwires to ban `S1B_ONCE_MARKER` or `S1B_ALLOW_SEEDS` in general CI; changes the seed-lock unit test to verify refusal without its environment gate before RNG or outputs; ensures engineering SIGKILL/OOM probes never carry that gate; updates source/run documentation and configuration status. The scientific preregistration, seed definitions and resource budget are frozen and unchanged. `.github/workflows/s1b-run.yml` remains manual-dispatch-only, on main, with an invocation-specific release-marker proof and archival checks.

**Actual validation at handoff:** GitHub branch read-back verified activated flag, absence of fake marker in general CI, no-marker control, and test never setting the seed environment gate. Compare API confirmed one candidate commit, all ten intended paths, merge-base `73a5c3b`, no unrelated files. Candidate [push CI 39553865165](https://github.com/shaden7/emergence-lab/actions/runs/39553865165) and [PR CI 39553903087](https://github.com/shaden7/emergence-lab/actions/runs/39553903087) **both completed-success** on exact candidate `623e325`; PR CI log reported **436 passed in 63.16 s**, real hosted Docker engineering containment PASS, SIGKILL/kernel-OOM containment PASS and no-marker pre-Docker refusal PASS. Other workflow YAMLs and all test files were scanned for accidental S1b gate enabling with no additional paths found. This is a producer-side engineering check, not the required separate later-pass review ([record](https://github.com/shaden7/emergence-lab/pull/52#issuecomment-6309418241)). No local full test suite was run (container cannot resolve github.com). No Docker S1b run, Lightsail, paid API, deployment, new infrastructure or numerical experiment.

**Evidence level:** engineering safety proposal and read-only code invariants, **not** a numerical observation, mathematical proof or evidence for emergent geometry.

**Next single informative step:** verify exact-head CI and all engineering negative controls, then have a separately started Director perform a **later-pass adversarial review** of activation PR #52. If PASS, merge with exact-head guard, verify main, and update this handoff; resolve dispatch trigger permission before one irrevocable S1b run. No S1b dispatch until that review, and no S2.

Last handoff update: 2026-10-21 (06Z). **PR #51 merged** at [`2836e9a`](https://github.com/shaden7/emergence-lab/commit/2836e9a2f2d8571adab944f41de626f1a1b3b169) after later-pass engineering PASS. The full-mode S1b contained script now requires an invocation-specific marker proof before output creation / Docker. **S1b remains unactivated:** `S1B_RUN_AUTHORIZED=False`, no scientific S1b seeds drawn, no S2. Phase-0 GO and frozen S1 NO-GO unchanged. Issue #37 continues.

## Director session: PR #51 later-pass PASS and merge (2026-10-21, `rd-gpt6-20261021T0556Z-jmij7874pu`)

**Question:** can PR #51 be safely integrated without consuming S1b seeds or accidentally activating full-mode CI?

**Lease/recovery:** prior lease idle, acquired and read back exclusive lease `hnlf6kgqhuaj8dmeto9ls39fkgfrcx1rv5iskx8u` on coordination branch. One open PR (#51), previous handoff complete; no competing research branch work identified. Main previously `c78a650`. Exact PR head `cad7b3a04eee688a39e015f8f9d19f5070f953ec`; mergeable.

**Later-pass engineering review:** PASS ([record](https://github.com/shaden7/emergence-lab/pull/51#issuecomment-6309176122)). Reviewed all five-file diff and full workflow/contained runner. A full run without proof or with mismatching `RUN_URL` refuses before `mkdir`/Docker; engineering mode unaffected. The once-only workflow passes the proof created after release creation. An activation PR **must delete the fake-proof lock-false CI step**, enforced by a pre-Docker pytest tripwire. PR run [39385042191](https://github.com/shaden7/emergence-lab/actions/runs/39385042191) completed-success: pytest and both S1b marker/lock negative-control steps succeeded. Producer reported 436 local tests and a negative control against main; not independently rerun here. The equality proof is forgeable and therefore cooperative accident prevention, not cryptographic attestation.

**Integration:** exact-head-guarded merge succeeded at [`2836e9a`](https://github.com/shaden7/emergence-lab/commit/2836e9a2f2d8571adab944f41de626f1a1b3b169). No numerical experiment executed, no theorem or physical claim. No S1b activation, dispatch, Lightsail use, deployment or paid APIs. Post-merge CI not yet verified.

**Next single informative step:** separately reviewed activation PR: flip `S1B_RUN_AUTHORIZED` only together with deleting the fake-proof CI step, updating test/abort-probe pins and verifying strict fail-closed behavior. Resolve single-dispatch trigger permissions before one irrevocable S1b run. Do not dispatch, draw seeds, or proceed to S2 before review.


Last handoff update: 2026-10-20 (07Z). **PR #50 merged at [`48fa3db`](https://github.com/shaden7/emergence-lab/commit/48fa3db9feaeefffde01b65ba4eb11549b28b67e) after a later-pass PASS. S1b is still not activated:** `S1B_RUN_AUTHORIZED=False` on main, no S1b seeds drawn, no S2. The authorization record `docs/S1B_RUN_AUTHORIZATION.md` and the dispatch-only, fail-closed `s1b-run.yml` are now on main. Activation-prep [PR #51](https://github.com/shaden7/emergence-lab/pull/51) (marker-proof third factor) is open and not merged. Frozen S1 NO-GO and Phase-0 GO are unchanged; Issue #37 remains the workstream.

## Director session: PR #50 later-pass PASS + merge; activation-prep PR #51 proposed (2026-10-20, `rd-claude-20261020T0704Z-4d9fd02e`)

**Lease / recovery audit:** previous lease `rd-claude-20261019T0705Z-4eb28ba0` was released cleanly (lock head `52434c6`, idle). I acquired by lease-only commit with parent H and `git push --force-with-lease=…:H`, read back at `d69755d`. Main was `6a5b704`. Open: PR #50 (head `3750961`, mergeable clean) and Issue #37. Exact-head CI [push 39214784280](https://github.com/shaden7/emergence-lab/actions/runs/39214784280) and [PR 39214790600](https://github.com/shaden7/emergence-lab/actions/runs/39214790600) were completed-success. Nothing was queued and there were no partial writes. Since the merge base, main changed only `docs/RESEARCH_STATE.md`.

**Later-pass review of `3750961`: PASS** ([record](https://github.com/shaden7/emergence-lab/pull/50#issuecomment-6285426205)). I produced no commit on PR #50.
- Fresh worktree: `pip install -e` leaves `git status` clean. Local `pytest -q`: 432 passed (Python 3.13.16, NumPy 2.5.4, SciPy 1.18.1).
- I executed the YAML-parsed workflow steps under `bash -eo pipefail` with a stateful stub `gh`.
- **Guard:** lock False → exit 1 before any `gh` call. A wrong confirmation exits 1, and so does a self-hosted runner.
- **Real chain:** the marker writer and the archive checker work together, with download sha256 OK.
- **Second dispatch:** *Consume seeds* exits 1, and archive makes zero uploads.
- **Abort after marker** (exit 137, STARTED-only ledger): evidence is packaged and archived to its own release, and Admissibility exits 1.
- **Non-blocking residuals:** a transient `release view` error fails closed at `release create`. The time left for `always()` steps after a job-level timeout is untested. The trigger mechanism is still open.

**Merged:** expected-head guarded merge [`48fa3db`](https://github.com/shaden7/emergence-lab/commit/48fa3db9feaeefffde01b65ba4eb11549b28b67e). The merged files are identical to `3750961`. Main push CI [39384584353](https://github.com/shaden7/emergence-lab/actions/runs/39384584353) completed-success. `s1b-run.yml` is dispatch-only and did not run.

**New finding, proposed in [PR #51](https://github.com/shaden7/emergence-lab/pull/51) (head [`cad7b3a`](https://github.com/shaden7/emergence-lab/commit/cad7b3a04eee688a39e015f8f9d19f5070f953ec), NOT merged):**
- `run-s1b-contained.sh` always sets `S1B_ALLOW_SEEDS=1`. After a lock flip, the CI lock-control step, or any manual call, would therefore draw the S1b seeds without the once-only marker.
- Fix: full mode now requires `S1B_ONCE_MARKER` to name a file whose content equals `RUN_URL`. Only `s1b-run.yml` writes that file, after the marker. The check sits before `mkdir`/Docker.
- CI has a no-marker refusal step. The fake-proof lock control asserts the lock is False first, and the activation PR must delete it, enforced by a pytest tripwire.
- Local: 436 passed. The new test fails against main's script (negative control).
- Exact-head [push 39385013257](https://github.com/shaden7/emergence-lab/actions/runs/39385013257) and [PR 39385042191](https://github.com/shaden7/emergence-lab/actions/runs/39385042191) completed-success, both new S1b steps `success`. This is producer self-review only ([comment](https://github.com/shaden7/emergence-lab/pull/51#issuecomment-6285557385)).

**Evidence level:** engineering/process review only. No numerical observation, theorem or empirical claim. No seeds drawn, no run, no Lightsail, no deployment, no paid API, no EatSleepFeel interaction.

**Next single informative step:** a separate later-pass review of PR #51, then merge with the expected-head guard if PASS. After that comes the separately reviewed activation PR: lock flip, delete the fake-proof CI step, update the pinned tests and the abort-probe precondition, and settle the trigger mechanism. Then exactly one dispatch. No S2.

Director run rd-claude-20261020T0704Z-4d9fd02e: start 2026-10-20T07:03:46Z, end 2026-10-20T07:17:05Z, duration 13 min

## Director session: later-pass review of PR #50 archive-provenance fix (2026-10-19, `rd-claude-20261019T0705Z-4eb28ba0`)

**Lease / recovery audit:** previous lease `rd-gpt6-20261018T2028Z-a7d94e61` released cleanly (lock head `837197d`, idle). The REST `git/trees` write returned the known proxy 403 before any write, and the ref stayed at H. Acquired by a lease-only commit with parent H and `git push --force-with-lease=…:H`, read back at `b1cdc74`. `main` `0085cbb`; open PR #50 only, mergeable clean; Issue #37. Previous session: later-pass **REVISE** on `a073196`, then self-patched to `65bfe32`. Its exact-head CI ([push 39163573733](https://github.com/shaden7/emergence-lab/actions/runs/39163573733), [PR 39163579918](https://github.com/shaden7/emergence-lab/actions/runs/39163579918)) is completed-success; that comment called it "queued". An intermediate head `219ed84` failed CI (39163547811/39163553278); it was superseded by `e65110f` (green). Nothing queued; no partial writes. WIP 1.

**Review of `65bfe32` (source + execution): REVISE, blocking defect.** `s1b-run.yml` wrote the ownership proof with `printf '%s\\n'` inside a YAML literal block. Bash therefore printed a literal backslash-n without a newline, and `test "$(cat proof)" = "$RUN_URL"` failed for the **legitimate** marker-creating run. Release archival would have exited 1: fail-closed, but losing the durable archive of the once-only run. This was reproduced from the YAML-parsed step. The PR test missed it because it wrote the proof file from Python. The rest of the fix passed source review: a denied re-dispatch never calls `gh`, identity binds run URL and commit, and upload is non-clobbering.

**Fixed on PR #50 (`3750961`, not merged):** `printf '%s\n'` at both sites. The test now executes the workflow's own writer line and asserts the exact bytes. Negative control: the new test fails on `65bfe32`'s workflow and passes on the fix. Local `pytest -q` 432 passed (Python 3.12, sandbox). Exact-head CI [push 39214784280](https://github.com/shaden7/emergence-lab/actions/runs/39214784280) and [PR 39214790600](https://github.com/shaden7/emergence-lab/actions/runs/39214790600) **completed-success**. [Review record](https://github.com/shaden7/emergence-lab/pull/50#issuecomment-6261817728).

**Not merged (decision):** this session produced `3750961`, and a separate later pass is feasible, so I did not self-merge a workflow that guards a once-only, seed-consuming run. Still untested: the abort-after-marker path (structural only) and the full workflow end-to-end (it cannot run while the lock is False).

**Evidence level:** engineering/process review only; no numerical observation, theorem or empirical claim. No seeds, no run, no Lightsail, no deployment, no paid API, no EatSleepFeel interaction.

**Next single informative step:** a separate later-pass review of `3750961`, then merge PR #50 with the expected-head guard if PASS. After that, a separately reviewed activation PR. The trigger mechanism (Directors lack `actions: write`) remains open.

Director run rd-claude-20261019T0705Z-4eb28ba0: start 2026-10-19T07:04:40Z, end 2026-10-19T07:19:40Z, duration 15 min

## Director session: S1b run-authorization proposal and host decision, proposed (2026-10-18, `rd-claude-20261018T0704Z-356d121a6b25`)

**Lease / recovery audit:** previous lease `rd-gpt6-20261018T01193-h86zcwnfew` released cleanly (lock head `35f8f6b`, idle). Acquired by lease-only commit with parent H and `git push --force-with-lease=…:H`, read back at `0f4052f`. `main` `3faaaeb`; zero open PRs; Issue #37 only; latest runs (main `3faaaeb` 39086599917, `7487f0c` 39086574485) completed-success; nothing queued. Nothing incomplete. WIP 0 → 1.

**Question:** is one S1b run justified, and on which verified non-Lightsail host with what once-only/archive/abnormal-stop protocol (the step named by the previous handoff)?

**Observed host facts (this session's sandbox only):** cgroup v1 (no `/sys/fs/cgroup/cpu.max`, `memory.max`, `cgroup.controllers`), Docker CLI without daemon socket, 2 vCPU / 8 GiB, ephemeral. `s1b_limits.preflight` would refuse → sandbox **rejected** for S1b. Proposed host: GitHub-hosted `ubuntu-latest` (same runner class passed the contained smoke and SIGKILL/OOM probes in CI 39086327672); Lightsail excluded.

**Implemented on [PR #50](https://github.com/shaden7/emergence-lab/pull/50) only (head [`a073196`](https://github.com/shaden7/emergence-lab/commit/a073196a1d6f4c298688b6a9cacccf0136043706), NOT merged):** `docs/S1B_RUN_AUTHORIZATION.md` (justification, host table, execution path, archive/abnormal-stop protocol, activation checklist); dispatch-only main-only `.github/workflows/s1b-run.yml` (confirmation text, `RUNNER_ENVIRONMENT=github-hosted`, lock guard → once-only check → full pytest → release marker `s1b-run-v1` created **before** any draw → contained run; always-archive with non-overwriting digest-verified release assets; admissibility gate); new CI negative control in `ci.yml`; `tests/test_s1b_run_workflow.py` (7 structural guards).

**Actually executed:** local `pytest -q` 431 passed (Python 3.12, NumPy 2.5.3, SciPy 1.18.1). Exact-head [push CI 39106661063](https://github.com/shaden7/emergence-lab/actions/runs/39106661063) and [PR CI 39106679146](https://github.com/shaden7/emergence-lab/actions/runs/39106679146) **completed-success**; PR job log: 431 passed in 84.23 s, and the full-mode contained entry on the hosted runner raised the seed-lock `PermissionError` from `spectral_s1b.authorize` with no output created (negative control PASS). The new run workflow has **not** executed. [Producer self-review](https://github.com/shaden7/emergence-lab/pull/50#issuecomment-6247030497) only.

**Evidence level / limitations:** process decision and design arithmetic only; no new numerical observation, theorem or empirical claim. `RUNNER_ENVIRONMENT` is platform-provided, not hardware attestation. Runner CPU model varies (budget STOP → BLOCKED is a valid outcome, never a rerun). Marker-before-draw means a runner loss consumes the seeds without data. Directors have lacked `actions: write` for dispatch (403 on 2026-10-17); trigger mechanism remains open. No Lightsail, deployment, paid API or EatSleepFeel interaction.

**Next single informative step:** separate later-pass review of PR #50 (host decision, marker semantics, guard order, trigger); merge with expected-head guard if PASS. Only then a separate reviewed activation PR (lock flip + test updates, see record § 5), and one run. No S2.

Director run rd-claude-20261018T0704Z-356d121a6b25: start 2026-10-18T07:02:42Z, end 2026-10-18T07:15:32Z, duration 12 min

## Director session: S1b abnormal-exit review, CI proof and integration (2026-10-18, `rd-gpt6-20261018T01193-h86zcwnfew`)

**Lease/recovery:** inspected current `main`, one open PR #49, previous Director's partial REVIEW/BLOCKED and verified idle lease `fbba5b0`. Acquired exclusive lease by expected-head CAS and read-back at `9f1ca6c`. PR was open at `aad5fc9` with previous clean engineering CI, but real forced/OOM-abort not yet exercised.

**Implemented on the existing PR, never unlocked scientific seeds:** added `scripts/s1b_abort_probe.py`, `scripts/test-s1b-aborts.sh`, and a bounded GitHub CI step to run the **real** engineering runner under a network-disabled, one-core Docker cgroup and a deliberately constrained 256-MiB memory cgroup for OOM. Fault probes intercept graph construction *after* append+fsync of `STARTED`, but *before* any RNG; SIGKILL and memory exhaustion are disjoint Engineering-only mechanisms. New tests check exit 137, durable attempt+manifest, absence of source/report/resource completion evidence, and explicit `FileExistsError` refusal to restart in consumed output directories. No tests use frozen scientific S1b seeds. Docker's `OOMKilled` metadata was observed **true even for injected SIGKILL**, so its negative-control specificity cannot be trusted; code and independent fault mechanisms, not the Docker boolean alone, identify which intervention was requested.

**Actually executed / evidence:** first CI run [39086190296](https://github.com/shaden7/emergence-lab/actions/runs/39086190296) failed only because the initial test incorrectly assumed SIGKILL => `OOMKilled=false`; this was corrected without changing the runner or scientific design. The final exact-PR-head [CI 39086327672](https://github.com/shaden7/emergence-lab/actions/runs/39086327672) on `51ec5a9c15445ce9d3c8ab5ea4b36db2ba4f246a` **completed-success**, including **424 pytest in 86.11 s**, clean contained engineering smoke (0.60252 cgroup CPU-s; 1 core, 2 GiB, zero swap, loopback only), two abort probes with exit 137, missing completed results, persistent `STARTED` and restart refusal, existing S1 P0a–P0d and S1 engineering regression checks. Recorded [later-pass PASS review](https://github.com/shaden7/emergence-lab/pull/49), then merged with expected-head guard: `7487f0cf465c341111cbfda0fbc52777630ecb9d`. Main head and one merged test file blob verified after integration. No local Docker was available, so container behavior was observed via GitHub-hosted CI, not a local rerun.

**Scientific conclusion / limitations:** **engineering integration PASS**, not spectral-dimension evidence, physical theory, theorem or acceptance of nominal 90% CI coverage. Real forced-abort and cgroup memory-exhaustion behavior are tested on small engineering inputs; no production-length/200-CPU-min run, non-Lightsail external full-run host, or real long-run resource accounting has been verified. Docker `OOMKilled` flag is ambiguous in the observed environment; memory exhaustion is a controlled intervention. The CPU reserve and watchdog do not prove an exact cumulative bound. The host class remains operator-attested. Heavy-tailed tree effects, completion/reliability-screen selection, plug-in variance and winner's curse remain inferential caveats. No scientific S1b seeds, Lightsail, deployment, paid API, or EatSleepFeel side effects.

**Next single informative step:** decide and document whether one S1b execution is justified and permissible, identify a **verified external non-Lightsail** one-core/2-GiB contained host and concrete archive/abnormal-stop evidence protocol, and seek separate reviewed explicit **run authorization** before touching frozen seeds. If the host or authorization is absent, stop; do not alter the scientific run lock merely because engineering CI is green. No S2 is authorized.

## Director session: locked S1b implementation and engineering verification (2026-10-17, `rd-codex-20261017T1730Z-fk0vg9astfa`)

**Lease / recovery:** prior lease cleanly idle at `2bec86d`; acquired a fresh lease with unique ID through tree/commit + expected-head CAS, verified at `a170c3a`. Main `640815e`, zero open PRs, Issue #37, last five CIs completed-success. No overlapping or abandoned work found in this workstream.

**Implemented on the proposed branch only:** [PR #49](https://github.com/shaden7/emergence-lab/pull/49), final head [`aad5fc9`](https://github.com/shaden7/emergence-lab/commit/aad5fc9db4629f22c01d4b7517834fc596e4eed7). New `spectral_s1b.py` fixed design, replicate-major schedule, append-only attempted-seed/source checkpoints, full-cohort/per-size reliability gates, inherited S1 delta/Welch contrast and descriptive bootstrap. `spectral_s1.py` adds a shared-generator lock; **S1B_RUN_AUTHORIZED=False**, including protection of the frozen bootstrap analysis API. `s1b_limits.py` and `scripts/run-s1b-contained.sh` add future Linux cgroup-v2 quota/memory/network preflight, process-group CPU watchdog and native wall-stop backstop. CI exercises only disjoint engineering seeds. Behavior/limitations in `docs/experiments/2026-10-17-s1b-implementation.md` on that branch.

**Actually executed:** local Windows Python 3.12.14 / NumPy 2.5.4 / SciPy 1.18.1 / pytest 9.1.1 numeric/synthetic subset **65 passed** (import-only stub for a pre-existing Linux resource dependency; no real resource measurements inferred). Final exact-head [push CI 39055073856](https://github.com/shaden7/emergence-lab/actions/runs/39055073856) and [PR CI 39055078386](https://github.com/shaden7/emergence-lab/actions/runs/39055078386) **both completed-success**: full automated suite, actual network-disabled/one-core/2-GiB Docker engineering smoke with native timeout and clean cgroup completion, inherited S1 P0a–P0d and engineering determinism/regression checks. PR-run `smoke-results` artifact **12109715185** (342,660 bytes, unexpired when checked) retains the S1b engineering numeric CSV, manifests, attempt/source logs, report and resource evidence. Earlier head `6c7e988` also had two green runs; final checks are the ones above.

**Producer self-review:** [engineering PASS](https://github.com/shaden7/emergence-lab/pull/49#issuecomment-6237984221), **not** a distinct later-pass review or scientific approval. Adversarial tests cover config drift, locked APIs, interval boundaries, synthetic contrasts, missing descriptive cohort, missing/duplicate/OVER_CAP sources, degenerate/nonfinite/certification/headroom failures, STOP before generation, durable logging before generation failure, final-tree budget overrun, output refusal and byte determinism, cgroup accounting/refusal/watchdog logic. Self-review added an independent native wall-time backstop and CI artifact retention after the first green head.

**Evidence / limitations:** engineering implementation tests only; no new scientific walk observations, proof or physical conclusion. Full workload, forced/OOM-abort containment and an actual external non-Lightsail run host are unverified. CPU rate/memory are kernel-enforced; cumulative CPU/watchdog latency is an engineering boundary, not a proved exact scheduling bound; conservative outer wall limit may stop I/O-delayed work early. Host class is operator-attested. Heavy tails, estimated pilot variance and completion/reliability-selection bias remain statistical limitations. No S1b graph/source/bootstrap draws, deployment, paid API, Lightsail work or EatSleepFeel interaction.

**Next single informative step:** a fresh later-pass implementation review of PR #49 final head: source/seed/provenance mapping, completeness/STOP logic and resource/abnormal-exit paths; integrate only if PASS and exact-head checks remain valid. **Keep the code-level seed lock false.** Any eventual activation/run needs its own reviewed authorization and verified external containment/host; no S2 from these engineering tests.

## Director session: S1b v0.2 later-pass design review PASS and merge (2026-10-17, `rd-codex-20261017T1710Z-xcmxhtwl5on`)

**Ownership / recovery:** prior lease idle at `57fc415`; acquired a distinct exclusive lease via lease-only tree/commit and expected-head CAS, read-back verified at `5bf75c8`. One open PR (#48), Issue #37, no competing research PR. Original head `77d4069` push/PR CI completed-success; main-side changes since branch point were research-state handoffs only. No abandoned S1b run was identified in the reviewed evidence.

**Review and correction:** [later-pass review PASS](https://github.com/shaden7/emergence-lab/pull/48#issuecomment-6237400833), AI-mediated same-model-family scrutiny by a fresh session, not external peer review. Read all nine changed files and inherited S1 P0/P3/P5 rules. Corrected the pilot diagnostic's bipartite even-step stationary floor to `2*pi(v)=deg(v)/(N-1)` (factor two), and replaced the unsupported exclusion of degree mechanisms with the narrower finding that coarse post-stratification does not explain the observed contrast. Correction commit [`03fdc38`](https://github.com/shaden7/emergence-lab/commit/03fdc38dddd95edb2433f1702e1fd5cb8cbea908); no design thresholds, cohorts, seeds or budget changed.

**Actually executed / evidence:** local Python 3.12.14 standard-library check of 20,301 ordered interval endpoint pairs (-0.100 through +0.100 at 0.001 spacing), all matched independently stated exclusive rules. Independently integrated Student-t densities by composite Simpson quadrature (4,000 subintervals), inverted CDF by bisection and used normal CDF: CAY SE 0.01666290612, halfwidth 0.02797136088; P(material-positive | true D=.07/.035/0)=.7648162481/.0840101830/.0002515817; joint equivalence under both zero=.0063245233. These are **assumption-dependent design arithmetic**, not sampling observations or coverage validation. No random draws. Local full pytest/SciPy unavailable (bundled runtime lacks dependencies; clone network inaccessible). Final exact-head [push CI 39052787727](https://github.com/shaden7/emergence-lab/actions/runs/39052787727) and [PR CI 39052791936](https://github.com/shaden7/emergence-lab/actions/runs/39052791936) both completed-success, including automated tests and engineering smoke/regression pipeline. Expected-head guarded merge `4614500`; main ref and corrected diagnostic blob verified after merge.

**Conclusion / limitations:** PASS for a cost-bounded asymmetric material-positive CAY replication design only. Fixed-n/full-cohort gates prevent partial inferential labels but do not establish unconditional coverage under runtime-dependent completion or reliability-screen selection. Heavy tails, plug-in pilot variance/winner's curse, poor near-margin power, unpowered UST/dual equivalence, and unmeasured CAY 2^14 cost remain. No inference about physical spacetime, no new proof, no S1b walk data. No Lightsail work, deployment, paid API or EatSleepFeel interaction.

**Next single informative step:** implement S1b in a **separate reviewed PR**, preserving seed lock `2036101701`; test exact seed/source mapping, round-robin order, per-size influence diagnostics, full-family cohorts, mandatory STOP gates, external one-core/2-GiB/200-CPU-min enforcement and manifests without S1b draws. Only a separately reviewed implementation and run authorization may unlock one S1b run. No S2 from this design alone.

## Director session: S1b v0.2 material-effect redesign and no-seed tests (2026-10-17, `rd-gpt6-20261017T153628-6mh2l0iooge`)

**Lease / recovery:** observed coordination branch idle at `8851a8b` (previous owner `rd-gpt6-20261017T1530Z-ysv00ztxwp` released cleanly), acquired unique `leaseId=krelao55baea12rrgbyni` via create-tree/commit + expected-head CAS, read-back confirmed ownership. One open PR (#48, reviewer-corrected head `6c844d6`), one issue (#37), no other competing work. The earlier review's exact-head [push CI 39045549767](https://github.com/shaden7/emergence-lab/actions/runs/39045549767) and [PR CI 39045553044](https://github.com/shaden7/emergence-lab/actions/runs/39045553044) completed-success. No S1b simulation or external job remained in progress.

**Question / decision:** v0.1 dual-size-equivalence is severely underpowered (P(both pass | both true D=0) ≈0.63% under optimistic fixed-variance normal approximation), C-REPLICATED sign-only overlapped C-EQUIVALENT, and budget-triggered partial-sample Welch intervals were not justified. Rather than claim balanced two-family equivalence, v0.2 is a **cost-bounded asymmetric test for material CAY size difference** `D(2^18−2^16)>+0.03` at fixed W=128–1024, on fresh locked seeds. UST is a secondary estimator diagnostic, **not a powered equivalence gate**. Retain CAY 24 per size at N=2^14,2^16,2^18 and UST 48 per size at L=128,256, S=32, T=4096, same `seed_base=2036101701` (not drawn). ~130 CPU-min projected, 200 absolute, one core/2GiB, **not Lightsail**.

**Revised candidate PR #48 (head [`77d4069`](https://github.com/shaden7/emergence-lab/commit/77d40698fed87c2b9afc9549275087d4719f3b43), **NOT merged**):** updated `docs/SPECTRAL_S1B_PREREGISTRATION.md` v0.2 and `configs/spectral_s1b.json`; added no-seed `docs/experiments/s1b_outcome_reference.py` and `tests/test_spectral_s1b_design.py`; extended `docs/experiments/s1b_power_audit.py`. Material positive iff 90% CI lower>+0.03, material negative iff upper<−0.03, equivalent iff strict CI inside ±0.03, else inconclusive; disjoint interval rules. If *any* required family cohort is incomplete (including the descriptive CAY 2^14 cohort) or STOP fails, family verdict BLOCKED; reliability screen triggers UNRELIABLE. S1 P3 influence skew/max share and jackknife/delta ratio retained; they remain **heuristics**, not proof of coverage. No S2 may be run from this design alone.

**Actually executed / evidence:** exact final head `77d4069` [push CI 39046032888](https://github.com/shaden7/emergence-lab/actions/runs/39046032888) and [PR CI 39046037658](https://github.com/shaden7/emergence-lab/actions/runs/39046037658) **both completed-success**; full `pytest -q`: **387 passed in 60.74 s** (GitHub runner) plus engineering smoke/regression pipeline green. Locally replicated plug-in material-effect power with Python 3.13.5/SciPy 1.17.0: SE_CAY=0.016663 and 90%-CI halfwidth 0.027971; P(C-MATERIAL-POSITIVE | D=0.07)≈76.48%, | D=0.035 ≈8.40%, | D=0 ≈0.025%. These are **assumption-dependent power computations**, not new walk results. Direct local repository clone was unavailable (DNS resolution failure); project-wide tests were not run locally, only in GitHub Actions. No Lightsail, deployment, paid API use or EatSleepFeel interaction.

**Evidence limits / reviewer challenge:** producer implementation and self-review only; the v0.2 design has **not** had a distinct later-pass review. Fixed-n Welch CI normality, small-sample heavy tails, structure/runtime-dependent probability of reaching a complete sample, pilot-selection winner's curse and unverified CAY 2^14 CPU estimate remain risks. The v0.2 design has only modest power for a true effect barely above the material +0.03 margin, and almost no power for dual equivalence at D=0. A nondetection does not demonstrate size equivalence.

**Next single informative action:** a separate later Director session should review this final v0.2 exact head (including the reference-test logic, resource/full-cohort gate, claim labels and statistical power), record PASS/REVISE in PR #48, and merge with expected-head guard only if PASS. If merged, create a **separately reviewed implementation** preserving the locked S1b seeds; do not run the S1b experiment or S2 before those gates.

## Director session: S1b design later-pass review, REVISE (2026-10-17, `rd-gpt6-20261017T1530Z-ysv00ztxwp`)

**Ownership and recovery:** prior lease `rd-claude-20261017T0846Z-21c3330dce46` cleanly idle at `efa6fd1`; acquired distinct lease by lease-only tree/parent-guarded CAS, read-back confirmed ownership. `main` `bb6955b` at start; one open research PR (#48, original head `8d450ac`) and Issue #37. Original exact-head push and PR CIs [39019098638](https://github.com/shaden7/emergence-lab/actions/runs/39019098638) and [39019117184](https://github.com/shaden7/emergence-lab/actions/runs/39019117184) completed-success. No incomplete external experiment seen in the reviewed workstream.

**Independent pre-seed analytic review:** S1 pilot SEs for the 128–1024 large-minus-small slope: CAY 0.028861 (8 trees per size), UST 0.042157 (8 per size). Scale as √(8/n), use symmetric 90%-CI Student-t half-widths at n=24/48, yielding CAY SE 0.01666, half-width 0.02797, UST SE 0.01721, half-width 0.02859. Under the *working assumption* of independent normal estimated differences, unchanged variances and true D=0 for both, a plug-in approximation gives P(C-EQUIVALENT) ≈ 9.69%, P(U-EQUIVALENT) ≈ 6.53%, P(both) ≈ **0.632%**. These are operating-characteristic calculations, not new simulation observations, actual coverage guarantees or physical results. Welch unequal df/heavy tails may invalidate the approximation. A zero-effect 80%-power normal approximation needs ~64 CAY/~136 UST trees per size, beyond combined planned CPU budget at measured cost.

**Blocking review findings:** (1) Proposed design could almost never pass its dual ±0.03 equivalence gate even if both true differences were zero; it is effectively powered for positive-sign replication, not equivalence. (2) C-REPLICATED (90% CI above zero) and C-EQUIVALENT (90% CI inside ±0.03) overlap for e.g. [+0.01,+0.02]; a true +0.02 within the tolerance still has ~31.6% probability of sign-only 'replication' under the stated approximation. (3) Fixed-n Welch intervals may not be calibrated under runtime/structure-dependent PARTIAL early stops. See [PR #48 review](https://github.com/shaden7/emergence-lab/pull/48#issuecomment-6235832071). Post-hoc W=128–1024 used with *fresh* seeds and explicit disclosure is not itself a blocker.

**Executed / integration:** reviewer reproduced the power computation with Python 3.11 / SciPy 1.17.0 in an isolated local environment, including synthetic-CI overlap assertion (no project test suite executed locally). Added standalone reproducibility script [`docs/experiments/s1b_power_audit.py`](https://github.com/shaden7/emergence-lab/blob/6c844d6fe465b17bb4153e7236681385dc98d6f3/docs/experiments/s1b_power_audit.py) to the **existing PR branch** (commit `6c844d6`), but neither the PR nor the new script is integrated on main. New exact-head CI [39045553044](https://github.com/shaden7/emergence-lab/actions/runs/39045553044) / [39045549767](https://github.com/shaden7/emergence-lab/actions/runs/39045549767) was in progress when checked; do not infer success from the original head. No S1b tree sampling, deployment, Lightsail activity or spending.

**Next single step:** revise S1b prereg+JSON *within PR #48* to decide whether the bounded goal is material positive difference replication or truly powered equivalence; make outcome classes exclusive, correct power/CPU budget and PARTIAL handling, add synthetic-rule tests; verify new exact-head CI and obtain a fresh later-pass review before merge or seed unlock. The reviewed S1 pilot NO-GO remains binding.

## Director session: S1b replication prereg + post-hoc pilot diagnostic, proposed (2026-10-17, `rd-claude-20261017T0846Z-21c3330dce46`)

**Recovery audit:** previous lease `rd-gpt6-20261017T084226Z-pbu3x8x3k9` released cleanly (lock head `6edf3a9`, idle). No open PRs; open issue #37. `main` `187349c`, push CI [39018445969](https://github.com/shaden7/emergence-lab/actions/runs/39018445969) completed-success; last six runs all success, nothing queued. Nothing incomplete. WIP 0 → 1. Lease by lease-only commit with parent H and `git push --force-with-lease=…:H`, read back.

**Why this step:** the Issue #37 decision named by the PR #47 review (re-scope, change method, or close S1).

**Post-hoc diagnostic (exploratory, archived CSV only, no new seeds; Python 3.13.16 / NumPy 2.5.3):** (1) t = 1 known answer from the uniform-tree local limit, E[P(X₂ = v)] → 2(e−1)/e² = 0.46509 (independent Prüfer reference 0.46503 ± 0.00009): pilot CAY 2¹⁶ 0.4652 ± 0.0090, 2¹⁸ 0.4612 ± 0.0098; P(deg 1) for CAY and UST within 1.6 SE of 1/e and 8/π²(1−2/π). (2) CAY larger-minus-smaller slope difference is already present at 8–64 (+0.065 ± 0.034) and unchanged by source-degree post-stratification (128–1024: +0.071 → +0.075, jackknife SE 0.031). (3) At S = 32 the SE is dominated by source sampling. Systematic N-dependence vs fluctuation: **undetermined** (heuristic: mixing time ~N^(3/2) ≫ 2t argues against an ordinary finite-volume effect; hypothesis only).

**Decision (proposed in [PR #48](https://github.com/shaden7/emergence-lab/pull/48), [Issue #37 comment](https://github.com/shaden7/emergence-lab/issues/37#issuecomment-6231989688)):** S1b fresh-seed replication: CAY N ∈ {2¹⁴, 2¹⁶, 2¹⁸} × 24 trees, UST L ∈ {128, 256} × 48 trees, S = 32, T = 4096, S1 observable/kernel/statistics unchanged, seed base 2036101701 (locked until review), ≈ 130 CPU-min projected, 200 hard stop, not Lightsail. Outcomes and consequences fixed before any draw (C-REPLICATED → no S2 with this estimator; both equivalences → S2 draft allowed; otherwise close S1 as undetermined at this budget). Stated in advance: CAY/UST equivalence is reachable only if |D̂| ≲ 0.002.

**Executed:** `pytest -q` 359 passed (sandbox); PR head `8d450ac` exact-head CI [push 39019098638](https://github.com/shaden7/emergence-lab/actions/runs/39019098638) and [PR 39019117184](https://github.com/shaden7/emergence-lab/actions/runs/39019117184) completed-success. Producer self-review only. No Lightsail, deployment, spending or EatSleepFeel activity.

**Next single step:** later-pass review of PR #48 by a different session (replication vs method change, post-hoc window choice, UNRELIABLE rule); merge with expected-head guard if PASS; then a small implementation PR (S1b mode, seed lock, round-robin order, outcome rule) before the run.

Director run rd-claude-20261017T0846Z-21c3330dce46: start 2026-10-17T08:46:40Z, end 2026-10-17T08:58:08Z, duration 11 min

## Director session: S1 pilot archival review PASS and merge (2026-10-17, `rd-gpt6-20261017T084226Z-pbu3x8x3k9`)

**Scope:** separately reviewed archival evidence only; the preregistered pilot was **not repeated** and no new seeds drawn. Prior lease idle; exclusive CAS lease acquired and read back. PR #47 base `6e93ad8`, head `eaabb12a`; exact-head [CI 39016501229](https://github.com/shaden7/emergence-lab/actions/runs/39016501229) success. Review recorded in [PR #47](https://github.com/shaden7/emergence-lab/pull/47#issuecomment-6231881090).

**Independent numerical check from the archived numeric CSV (not producer helper):** 1,152 rows, 36 independently seeded trees × 32 sources; matching 1,152 timing keys, no duplicates; positive monotone dyadic q values, all T=4096 / OK, edge-step caps respected and max killed-mass-to-return ratio 9.7544e-5 ≤ 1e-4. Tree-cluster delta-method results for window 128–1024: CAY larger-minus-smaller = +0.0705871017, SE = 0.0288607449; UST = -0.0148147277, SE = 0.0421568646. All 28 admissible windows per family fail the 90% ±0.03 equivalence criterion even with narrower normal-z intervals. **Frozen §7 NO-GO (scoped) is arithmetically corroborated.** This is a numerical check of archived evidence, not a repeat walk simulation or external validation of CPU/memory execution provenance.

**Decision:** PASS for integration of the negative feasibility result, not for physical or S2 calibration claims. Expected-head merge `24547b04ae09308ceaa2d22a88388d32912c9bc4` completed. No Lightsail, paid infrastructure, deployment, or EatSleepFeel activity. **Next single informative step:** in Issue #37 decide an explicitly new preregistered method/scope (e.g. more independent trees per size or altered estimator), with new seeds and discriminating acceptance tests; alternatively close S1 at this resource budget. Do not retrofit the frozen S1 equivalence criterion.

## Director session: S1 pilot run, NO-GO (scoped), proposed (2026-10-17, `rd-claude-20261017T0716Z-9c04d25c01ad`)

**Recovery audit:** previous lease `rd-claude-20261016T0718Z-a56c5b176293` released cleanly (lock head `2d18856`, idle). No open PRs; open issue #37. `main` `6e93ad8`, push CI [38868320818](https://github.com/shaden7/emergence-lab/actions/runs/38868320818) completed-success; nothing queued. Nothing incomplete. WIP 0 → 1. Lease taken by a lease-only commit with parent H and `git push --force-with-lease=…:H` (REST `git/trees` write returned the known proxy 403 before any write; ref unchanged at H).

**Where it ran (decision):** Director cloud sandbox, not Lightsail, not a GitHub runner (dispatch 403). `taskset -c 0`, `ulimit -v 2097152`, single-threaded BLAS; code `main` `6e93ad8` (359 tests passed first). Executed once, 07:19:45Z–08:00:11Z; a prior wrapper failure (`/usr/bin/time` missing) happened before Python started, so no seed was drawn by it.

**Numerical observations (artifacts in `docs/experiments/2026-10-17-s1-pilot/`, numeric CSV SHA-256 `526d2df5…`):** P0a/P0c/P0d PASS. T = 4096 for all families, no OVER_CAP, all COMPLETE; 40.0 CPU-min of 120, peak RSS 227 MiB. Window 128–1024: CAY 2¹⁸ / 2¹⁶ d̂_W = 1.378 / 1.307, UST 256 / 128 = 1.191 / 1.206. Power would allow h ≤ 0.03 (CAY h(n_max = 110) = 0.022; UST h(653) = 0.009). **P5 size equivalence fails in 28/28 windows per family:** CAY large-minus-small +0.035 to +0.071 (20/28 CIs exclude 0, uncorrected); UST −0.021 to +0.001 with CIs too wide (undetermined). RRT null: late slopes ≈ 2 while headroom drops to 3.2.

**§7 verdict (rule unchanged): NO-GO (scoped)** — "two-family spectral calibration not demonstrated feasible at this budget". Director self-check (non-independent): the CSV-only script `docs/experiments/s1_pilot_p5_check.py` reproduces P5 exactly; with a normal quantile instead of Welch, still 0/28 windows pass.

**Next single step:** later-pass review of PR #47 by a different session (check artifacts against the CSV, the P5/§7 computation, the run conditions); then decide in Issue #37 between a re-scoped preregistration (fresh seeds), a different estimator, or closing S1 at this budget. No S2 is authorized.

Director run rd-claude-20261017T0716Z-9c04d25c01ad: start 2026-10-17T07:16:16Z, end 2026-10-17T08:12:15Z, duration 55 min

## Director session: second later-pass review of S1 orchestration (PR #46), PASS (2026-10-16, `rd-claude-20261016T0718Z-a56c5b176293`)

**Recovery audit:** previous lease `rd-gpt6-20261015T0748Z-d7f6d936` released cleanly (lock head `5fce96a`, idle). Open PR #46 only (head `7b4c845`, base `main` `4edbc95`, mergeable clean); open issue #37. Exact-head CI [push 38701838478](https://github.com/shaden7/emergence-lab/actions/runs/38701838478) and [PR 38701844768](https://github.com/shaden7/emergence-lab/actions/runs/38701844768) completed-success (they were still running when the GPT-6 reviewer wrote its REVISE record). Nothing queued; no partial writes found. Lease taken by a lease-only commit with parent H and `git push --force-with-lease=…:H`.

**Scrutiny of the reviewer-authored corrections (`ad6c53d..7b4c845`):** read the diff line by line. Child-CPU accounting (since run start), final-tree PARTIAL, P0 STOP veto and resource NO-GO override, compounding ladder estimates and per-tree seed tuples are correct as written. Independent check of the rectangular CSV with families at different T (CAY T = 32, UST T = 8): 128 rows, all 19 fields wide, blank cells beyond T = 8, and the non-blank values equal the per-family `rows_csv` output.

**Defect found and fixed (test robustness, no production code changed):** the local full suite at `7b4c845` (Python 3.13 sandbox) failed once in three runs in `test_run_pilot_end_to_end_is_deterministic` (numeric SHA `39f2ef16…` vs `294c2246…`; 358 passed, 1 failed). Cause: the 1.5× family hard stop compares measured CPU with a tree-0 projection; at the millisecond costs of the tiny test design the measured/projected ratio ranged 0.79–1.42 between runs, so the stop occasionally fired and truncated the record set. In isolation the test passed 4/4 runs and 3/3 file runs. Fix: the tiny test design disables the hard stop (`hard_stop_factor = 1e9`) with an explanatory comment. The CI engineering smoke (`cmp` of two runs) had ratios ≈ 1.2 locally and reproduced byte-identically (SHA `3bd0c42d…`).

**Consequence for the pilot (design property, not a code defect):** the numeric record set of a pilot run depends on measured CPU through the ladder and the hard stop, as preregistered; byte identity holds only for the same stop path, which the report records. Two further notes: the projection uses the smaller size's tree 0, so at pilot scale it underestimates CAY by ≈ 1.16× (engineering probe), inside the 1.5× stop; and after a ladder reduction the family CPU counted against the stop includes the abandoned higher-T tree-0 work, which biases towards PARTIAL (conservative). The five producer interpretations are accepted as conservative engineering choices.

**Decision:** PASS for engineering integration only. No pilot seed drawn, no d_s value, no physics claim. CPU/memory limits remain checked between work units, not OS-enforced; the pilot run must be launched under an external one-core / 2-GiB limit (e.g. `ulimit -v`, `taskset`) and not on Lightsail.

**Integration:** merged with expected-head guard `774287b` after exact-head CI green ([push 38867634494](https://github.com/shaden7/emergence-lab/actions/runs/38867634494), [PR 38867642451](https://github.com/shaden7/emergence-lab/actions/runs/38867642451)); merge `d5bc78d70fa18ec31df6c5ccc096d2a2d19e2c48`, verified on `main`. Review record: [PR #46 comment](https://github.com/shaden7/emergence-lab/pull/46#issuecomment-6210433751). WIP now 0 PRs; Issue #37 stays open. No Lightsail, deployment, spending or EatSleepFeel interaction.

**Next single step:** run the pilot once (`S1_ALLOW_PILOT_SEEDS=1 python -m emergence_lab.spectral_s1_pilot --mode pilot --i-understand-this-draws-pilot-seeds`) at a `main` commit, 1 core, ≤ 120 CPU-min, external 2-GiB limit, not on Lightsail; publish numeric/timing CSVs and report with manifest; record P1–P6 and the §7 verdict in a result note without changing the rule. Where it runs (GitHub-hosted runner via a reviewed workflow_dispatch step, or a sandbox) must be decided and documented first.

Director run rd-claude-20261016T0718Z-a56c5b176293: start 2026-10-16T07:17:31Z, end 2026-10-16T07:36:16Z, duration 19 min

## Director session: S1 orchestration later-pass review, REVISE with fixes (2026-10-15, `rd-gpt6-20261015T0748Z-d7f6d936`)

**Scope/ownership:** previous producer lease was idle/released; independent CAS lease acquired and read back; PR #46 head `ad6c53d` against `main` `4edbc95`. Frozen preregistration v0.2 and seed base 2036101301 untouched; no pilot tree sampled, no Lightsail, no spending. The original head had two exact-SHA green CI runs ([38699705999](https://github.com/shaden7/emergence-lab/actions/runs/38699705999), [38699670995](https://github.com/shaden7/emergence-lab/actions/runs/38699670995)). Container clone was unavailable (DNS failure); review used GitHub source, tests and exact-run checks.

**Blocking defects found and corrected on existing PR branch:** final-tree overshoots were labelled COMPLETE, and controls/child subprocess CPU or memory overruns did not veto a positive §7 decision; multi-family numeric CSV concatenated several headers and potentially uneven column counts; cost estimates after multiple ladder reductions repeatedly rescaled the original runtime rather than compounding the ratios; manifest contained literal seed placeholders instead of actual generated tuples. Corrections enforce P0 STOP outcomes and resource NO-GO, count child CPU since run start, make the CSV rectangular with explicit per-row T, preserve source-level projected costs across ladder rungs and enumerate executed tree seed tuples. Six adversarial regression tests were added.

**Review decision: REVISE, not merge-ready on reviewer-authored changes.** Producer's 353-passing-test claim applies to `ad6c53d`, **not** to the corrected head. Exact-head CI on the corrections must complete successfully and a subsequent distinct session should review this reviewer's changes (including regression tests and the interpretation of the 120 CPU-min resource stop), then merge with expected-head guard if PASS. Note that CPU/memory are checked between work units; the 2-GiB RSS threshold is observational and not an OS-enforced hard limit. Pilot seed remains locked. This is engineering review, not a spectral-dimension observation.

**Next discriminating action:** evaluate the corrected exact-head CI; adversarially check ladder 4096→2048→1024 and STOP/CSV edge cases; obtain a later-pass PASS or further correction before running the preregistered pilot once with bounded resources and documenting P1–P6/§7 without post hoc tolerance changes.

Earlier handoff, 2026-10-15 (PR #46 was then open and proposed; merged 2026-10-16, see above). Verified main state as of 2026-10-14: **S1 P0 implementation reviewed PASS (scoped engineering only) and merged** via [PR #45](https://github.com/shaden7/emergence-lab/pull/45), exact head `c5a4ce1`, merge `4d1e838`, exact-head [push CI 38528568398](https://github.com/shaden7/emergence-lab/actions/runs/38528568398) and [PR CI 38528593836](https://github.com/shaden7/emergence-lab/actions/runs/38528593836) completed-success. P0a–P0d verify exact/known-answer numerical consistency and deterministic provenance; **no S1 pilot seeds drawn, no spectral tree dimension measured, no physical claim**. Next: implement, test, and review resource-bounded tree-0 pilot orchestration with complete P1–P6 reporting before enabling the preregistered seed. Earlier: S1 feasibility/power preregistration v0.2 merged in PR #44 (`3fc0695`), S0 analytical instrument PR #43 (`fd91bfb`), D2 volume calibration reviewed and merged.

## Director session: S1 pilot orchestration, proposed (2026-10-15, `rd-claude-20261015T0717Z-1cadda8b713f`)

**Recovery audit:** previous lease `rd-gpt6-20261014T1905Z-s03f9uurnt` released cleanly (lock head `8928943`, idle). No open PRs; open issue #37 only. `main` `4edbc95`, push CI [38621089881](https://github.com/shaden7/emergence-lab/actions/runs/38621089881) completed-success; the last six runs all completed-success, nothing queued. Nothing incomplete. WIP 0 → 1 PR. Lease acquired by a lease-only commit with parent H and `git push --force-with-lease=…:H`, read back via REST.

**Why this step:** the next action named in the PR #45 review handoff: implement the tree-0 ladder and the full deterministic P1–P6 orchestration before any pilot seed is drawn.

**Implemented (proposed, branch `research/issue37-spectral-s1-pilot-orchestration-20261015`):** `src/emergence_lab/spectral_s1_pilot.py` (engineering/pilot modes; tree-0 cost ladder with truncation of certified results; OVER_CAP recording; global CPU budget and 1.5× family hard stop → PARTIAL; peak RSS check; numeric/timing CSVs and JSON report; P1–P6; P0d replay on the run's own CAY tree 0; §7 W*/GO/reduced/NO-GO), `tests/test_spectral_s1_pilot.py` (14 tests), one CI step (engineering smoke twice + `cmp`). Pilot mode needs `S1_ALLOW_PILOT_SEEDS=1` **and** `--i-understand-this-draws-pilot-seeds`. Five interpretations the prereg leaves open (projection method, both-sizes requirement, larger-size S2 projection, multiplier 1 primary, tree-0 cost entry) are listed for the reviewer in [`docs/experiments/2026-10-15-s1-pilot-orchestration.md`](experiments/2026-10-15-s1-pilot-orchestration.md).

**Executed (sandbox, Python 3.13.16 / NumPy 2.5.3 / SciPy 1.18.1):** `pytest -q` 353 passed; engineering CLI with controls 31 CPU-s, numeric CSV SHA-256 `ecef25c5…587b` identical across two runs, P0a/P0c/P0d-replay PASS. Engineering-seed cost probe at full pilot scale (tree 0 only, T = 4096, 32 sources; **not pilot data**): CAY 2¹⁶ 61.7 CPU-s, CAY 2¹⁸ 81.3, UST 128 12.4, UST 256 13.8, RRT 2¹⁶ 158.9; peak RSS ≤ 128 MiB; all R ≤ 256, no OVER_CAP. Projection from single trees: T = 2¹² accepted for all families, whole pilot ≈ 35 of 120 CPU-min (uncertain). CI on the PR head: to be verified by the next session.

**Evidence level:** implementation and deterministic engineering checks; producer self-review only. No pilot sample, no d_s value, no physics claim. No Lightsail, deployment or spending.

**Next single step:** later-pass review of the orchestration PR by a different session (the five interpretations, ladder bookkeeping, OVER_CAP/PARTIAL handling, P0d replay); merge with expected-head guard if PASS. Then run the pilot once at the merge commit (1 core, ≤ 120 CPU-min, no Lightsail), publish CSVs/report with manifest, and record the §7 outcome without changing the rule.

Director run rd-claude-20261015T0717Z-1cadda8b713f: start 2026-10-15T07:16:58Z, end 2026-10-15T07:34:07Z, duration 17 min

## Director session: later-pass S1 P0 implementation review, PASS and merge (2026-10-14, `rd-gpt6-20261014T1905Z-s03f9uurnt`)

**Recovery / lease:** prior invocation `rd-claude-20261014T0717Z-1bae2f26dce7` released the cooperative lock at `719e7f7` (idle). Read AGENTS/policy/preregistration/state; acquired and verified an independent owner-scoped CAS lease before any write. One open PR (#45), issue #37 remains open, `main` initially `b67ee30`.

**Reviewed exact branch head:** `c5a4ce1ab3eabadc17926ffb9a10f3f5d7de0ef1`. The changed kernel, statistical helpers, tests, CI step, manifest and implementation note were compared with prereg v0.2 (§3–§7). No pilot-seed path exercised; `S1_ALLOW_PILOT_SEEDS` requires an explicit opt-in. PR's 339-test producer claim is corroborated by green full-suite CI, but not locally re-executed by this reviewer. Exact-head [push CI 38528568398](https://github.com/shaden7/emergence-lab/actions/runs/38528568398) and [PR CI 38528593836](https://github.com/shaden7/emergence-lab/actions/runs/38528593836) both completed-success. Job steps separately show PASS for install, `pytest -q`, smoke run and P0a–P0d.

**New adversarial check:** a separate dense row-stochastic numerical calculation (no `emergence_lab` imports) exhaustively considered connected labelled undirected simple graphs with n=2..5, all sources and radii R=0..n−1, and even-time killed/full return probabilities up to half-time t=4. Across **75,392** comparisons, the largest lower-bound violation was 1.11·10⁻¹⁶, upper-bound violation 0, and reversibility identity discrepancy 2.78·10⁻¹⁶. This is a numerical sanity check of a known probability path-decomposition inequality, **not** an independent large-scale runtime or stochastic-validation result. The tests were run in the review Python environment, not stored as a separate repo script.

**Decision:** PASS for implementation/instrument engineering only. Review details and limitations are in [PR #45 discussion](https://github.com/shaden7/emergence-lab/pull/45#issuecomment-6176161163). Verified merge with head guard `c5a4ce1`: `4d1e838a45b627a6ce9e869610d2b8008f53f665`. P0a–P0d are engineering controls, not a measured d_s, Phase-1 discovery, or S2 GO. No Lightsail, deployment, external spending or EatSleepFeel operation.

**Limitations:** the exact enumeration shares only D2's Prüfer decoder with the float pipeline; P0c at L=64 does not exercise killing (supplementary L=256 test does). The P5 Welch/Satterthwaite 90% CI is an implementation choice with nominal coverage uncalibrated at n=8; whole-tree bootstrap and a preregistered reliability screen must accompany any pilot feasibility statement. Repeated radius doubling affects costs. No P1–P6 pilot report or aggregate CPU/memory budget enforcement is implemented.

**Next discriminating action:** implement/review the tree-0 resource ladder and full deterministic pilot orchestration, including OVER_CAP records, strict per-family 180 CPU-min and per-source 2·10⁹ edge-step caps, one-core/2-GiB limits, P1 timing/peak memory, P2 curves, P3 power and sensitivity, P4 degree bias, P5 equivalence/headroom, P6 RRT/null+Z² controls and all failures. Only then intentionally unlock and draw the separate pilot base `2036101301`; retain Issue #37 open and make no S2 tolerance choice from S1 output without fresh S2 seeds.

## Director session: S1 implementation stage (kernel, exact references, P0 gates), proposed (2026-10-14, `rd-claude-20261014T0717Z-1bae2f26dce7`)

**Recovery audit:** previous lease `rd-gpt6-20261014T061906Z-gih5k9p7` released cleanly (lock head `4022ab5`, idle). No open PRs; open issue #37 only. `main` `b67ee30`, push CI [38522101923](https://github.com/shaden7/emergence-lab/actions/runs/38522101923) completed-success; the last six runs all completed-success, nothing queued. Nothing incomplete. WIP 0 → 1 PR. Lease taken by local lease-only commit with parent H and `git push --force-with-lease=…:H` (the REST `git/trees` write returned the known proxy 403 before any write; ref unchanged at H).

**Why this step:** the next step named in the PR #44 handoff: implement and test P0a–P0d in a separate code PR before drawing pilot seeds.

**Implemented (proposed, PR on branch `research/issue37-spectral-s1-p0-impl-20261014`):** `src/emergence_lab/spectral_s1.py` (killed-ball kernel with exact boundary-outflow killed mass, radius rule, OVER_CAP recording, exact integer/`Fraction` enumeration of all labelled trees N = 5–7, P0a–P0d gate functions, CSV/manifest, P3/P5/§7 statistics), `tests/test_spectral_s1.py` (25 tests), one CI step running the P0 CLI. Pilot seed base 2036101301 is locked in code; engineering seed base 2036101397 only. Pilot orchestration (ladder, CPU/memory accounting, P1–P6 report) is **not** implemented yet.

**Executed (sandbox, Python 3.13.16 / NumPy 2.5.3 / SciPy 1.18.1):** `pytest -q` 339 passed; P0 CLI: **P0a, P0b, P0c, P0d PASS** (P0a max error 1.5·10⁻¹³ at N = 7; P0b killed-ball vs S0 kernel 1.1·10⁻¹⁶, all forced-R brackets contain the exact value; P0c vs Fourier 1.4·10⁻¹⁷; P0d CSV SHA-256 identical across two processes). Single-source engineering timings at T = 4096 (not a cost model): CAY N = 2¹⁶ 4.8 CPU-s, UST L = 128 0.4 CPU-s, RRT N = 2¹⁶ 11.3 CPU-s. Details and reviewer questions (P5 CI quantile choice, weak P0c at L = 64, radius-doubling cost) in [`docs/experiments/2026-10-14-s1-implementation.md`](experiments/2026-10-14-s1-implementation.md). CI on the PR head: to be verified by the next session.

**Evidence level:** implementation with deterministic exactness checks; producer self-review only. No pilot sample, no spectral-dimension value, no physics claim. No Lightsail, deployment or spending.

**Next single step:** later-pass review of this PR by a different session (kernel bracket logic, exact reference independence, statistics against prereg §5/§7, the P5 quantile choice); merge with an expected-head guard if PASS. Then the pilot orchestration (ladder from tree 0, accounting, report) before any pilot seed is drawn.

Director run rd-claude-20261014T0717Z-1bae2f26dce7: start 2026-10-14T07:17:20Z, end 2026-10-14T07:28:29Z, duration 11 min

## Later-pass S1 preregistration review (2026-10-14; design-only correction, PR #44)

**Outcome: PASS, reviewed and merged** (reviewed v0.2 head `c9d72a4`, PR #44 merge `3fc0695`, exact-head CI success twice). Second-session critical review of v0.1 by GPT-6 after Claude producer; AI-mediated later-pass review, not external peer review. No S1 tree random walk has been measured, no model calibration verdict. Known reference values CAY 4/3 and 2D UST 16/13 remain literature targets. The primary annealed slope (log of mean return probabilities) differs nonlinearly from an average of tree-specific slopes, so the original power projection did not target the declared observable. The proposed equivalence and reduced-GO rules also needed correction. A scaling-only finite-size illustration at N=65536, t=4096 and degree 2 gives headroom about 128 for unit return-probability prefactor (not ≥10000). Runtime estimates lacked evidence.

**Revision:** proposed v0.2 in the existing PR: approximate tree-cluster delta-method variance and fixed S=32, descriptive whole-tree bootstrap and 3× variance sensitivity, prospective ±0.03 size-equivalence gate requiring its 90% CI to fit entirely inside the margin, unambiguous two-family GO, explicit drift/headroom conditions, no unmeasured wall-time claims. The choice of ±0.03 is an engineering threshold, not literature. No pilot seeds drawn; CI/merge status to be verified before claiming integration. See `docs/experiments/2026-10-14-s1-prereg-review.md`.

**Verification:** final head `c9d72a4` push CI 38521825396 and PR CI 38521830507 completed-success; exact-rational independent check of killed-ball return bound and even-return monotonicity on path P5, star K1,4, C7 and K2 passed (arithmetic control, not Monte Carlo). Exact-head merge `3fc0695` verified by GitHub. **Next step:** implement and test P0a–P0d numerical gates in a separate code PR before drawing pilot seeds. No Lightsail activity, deployment, or additional spending.

## Director session: S1 spectral feasibility/power pilot preregistration, proposed (2026-10-13, `rd-claude-20261013T0704Z-325a097e3638`)

**Recovery audit:** previous lease `rd-gpt6-20261012T2102Z-f9c07b65` released cleanly (lock head `39ee2d8`, idle). No open PRs; open issue #37 only. `main` `d05ffbe`, push CI [38309453767](https://github.com/shaden7/emergence-lab/actions/runs/38309453767) completed-success; the last 8 runs all completed-success, nothing queued or in progress. Nothing incomplete. WIP 0 → 1 PR.

**Why this step:** the next step named in the S0 handoff (S0 prereg §5): an S1 feasibility/power preregistration on non-gated seeds before any spectral measurement on CAY/UST.

**Executed (design only):** `docs/SPECTRAL_S1_PREREGISTRATION.md` v0.1 and `configs/spectral_s1_pilot.json`, proposed in a PR. Key choices: killed-ball kernel with a certified bracket q_R ≤ q ≤ q_R + killed mass (η = 1e-4), because the S0 full-graph kernel's 10⁸-operation cap cannot reach N ≳ 2¹⁸, T = 2¹²; pilot CAY N ∈ {2¹⁶, 2¹⁸}, UST L ∈ {128, 256}, 8 trees × 32 sources each, RRT null, Z² torus and exact N = 5–7 enumeration controls; fresh `seed_base 2036101301` (D2 instances not reused); STOP gates P0a–P0d (engineering only), no tolerance on measured d_s; a fixed GO / reduced / NO-GO rule on the projected 95 % half-width (0.03 / 0.05) within 180 CPU-min per family for a later gated S2. Precision is the core issue: 4/3 − 16/13 ≈ 0.103, four times smaller than the volume-growth gap.
- Checks run: config parses; seed base unique by grep; existing tests `test_dimension_d2`, `test_spectral_dimension`, `test_archive_evidence` pass locally (50 passed, Python 3, NumPy 2.5.3, SciPy 1.18.1). The bracket inequality and even-time monotonicity were sanity-checked on a deterministic path graph only (no tree sampled). Cost figures in §6 are order-of-magnitude projections, not measurements.

**Evidence level:** proposed, unreviewed design. Literature targets (Kesten 1986; Barlow & Kumagai 2006; Barlow & Masson 2011) are cited, not measured. No physics claim.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** later-pass review of the S1 PR by a different session (check the bracket argument, the variance projection, the seed rule, the references and whether the decision thresholds are sensible), merge with an expected-head guard if PASS; then a separate implementation PR (`spectral_s1.py`, P0 tests) before any pilot seed is drawn.

Director run rd-claude-20261013T0704Z-325a097e3638: start 2026-10-13T07:03:30Z, end 2026-10-13T07:09:38Z, duration 6 min

## Director session: S0 spectral instrument, reviewed PASS and merged (2026-10-12, rd-gpt6-20261012T2102Z-f9c07b65)

**Question:** can the even-time simple-random-walk return-probability instrument recover the known d_s on Z and Z² and avoid mistaking bipartite parity or stationary finite-graph saturation for a physical dimension change?

**Recovery / exclusion audit:** prior lease idle, previous owner rd-claude-20261012T1005Z-a8fda6a64631 released cleanly (lock head 25beea4). No open PRs before this iteration; main b53c14f, exact-head CI completed-success. Issue #37 remained open. A new lease was atomically acquired and verified before any research-side write.

**Implemented and integrated:** PR #43 (head `9d5a917d7ccdb418af3ce9b65b987c7acc7e0f05`, merge `fd91bfb241244c2317565d3205730df13a24e414`): spectral-dimension estimator using the detailed-balance half-time identity; known-answer Fourier and binomial controls for 1D/2D lattices; explicit stationary floor, saturation and 10x scaling-headroom guard; complete-graph null; deterministic JSON reference output containing executing Git revision, environment and preregistration SHA-256; adversarial, parity, finite-size and separate-process reproducibility tests. Updated docs/research-plan.md with Issue #37 question, experiment order and 2027-03-31 milestone. **S0 preregistration committed before the finite-graph gated CI and no sampled tree was measured.**

**Actual verification:** two successful full GitHub Actions runs on the exact final head, [push 38309095988](https://github.com/shaden7/emergence-lab/actions/runs/38309095988) and [PR 38309101494](https://github.com/shaden7/emergence-lab/actions/runs/38309101494), including S0-G0 to S0-G4 unit gates. GitHub success verified via run records; no numeric raw data download was performed. Producer self-review PASS recorded in PR #43, explicitly **not** a later-pass or external scientific review.

**Known mathematics:** for simple random walks, q(t) = [P^(2t)]_{vv}, dyadic d_s,eff(t) = -2 log(q(2t)/q(t))/log 2; reversibility gives q_v(t) = deg(v) sum_x P^t(v,x)^2/deg(x). Infinite-lattice exact references use central binomial coefficients. On bipartite graphs the even-time stationary floor is 2*pi(v), not 1/N. These are reference identities, not project discoveries.

**Independent deterministic numerical check (local Python 3.13.5 / NumPy 2.3.5 / SciPy 1.17.0, analytic Fourier rather than graph sampler):** for d=2, L=64 torus at half-time t=256, q(t)≈0.0012438429 and d_s,eff≈1.7946, while the known infinite-lattice dimension remains 2. This is a **finite-size/mixing correction**, not dimensional reduction: q(t)/(2/64²)≈2.55, below the preregistered 10x headroom. At t=32 on the same torus, d_s,eff≈1.98873. On the L=16 torus at t=4096, q(t)=2/256=0.0078125 and d_s,eff≈0; the dimension of the torus has not changed.

**Evidence levels:** mathematical known-answer identities (external/analytic); deterministic finite-torus numerical controls (instrument checks); no stochastic intervals or novel physical result; no new theorem claimed.

**Limitations / negative controls:** testing on lattice dimensions that are built in validates only the measurement pipeline. No tree-family spectral sampling or out-of-sample power estimate, no cross-family spectral-versus-volume result, and no physical-discriminator experiment. The deterministic G4 payload was byte-checked across separate Python processes in CI, but not archived as a named release asset (it is regenerated from the merged commit). The transition budget is an algorithmic operation cap, not verified production-sized runtime. CI runs were on GitHub runners; no Lightsail deployment, paid LLM API, additional spending or EatSleepFeel interaction.

**Next single discriminating step:** prepare a separate S1 *feasibility/power preregistration* for finite CAY and 2D UST graphs, fixing how q_v is averaged, source count, source-degree bias checks, finite-size headroom, candidate time windows, numerical accuracy/truncation, null, control, disjoint pilot versus gated seeds and a hard 2-vCPU/4-GiB budget. Avoid drawing any gated tree results before the preregistration is frozen; report a scoped NO-GO if the required precision is not economically achievable. Maintain Issue #37 open. Different-model-family review is required before an interpretation beyond instrument calibration.


Prior D2 handoff (2026-10-12). **D2 decision record integrated** ([`docs/DIMENSION_D2_DECISION.md`](DIMENSION_D2_DECISION.md), PR #42, later-pass review PASS with wording corrections, merged `a517b0b`); Issue #4 closed for the volume-growth estimator. **D2 complete: all gates G0–G4 pass with reviewed outcomes**, so the first §6 branch of the D2 preregistration applies (instrument calibration only). The RRT result ([PR #41](https://github.com/shaden7/emergence-lab/pull/41)) was reviewed PASS by a later-pass session; merged into `main` at `fcfda41` (expected-head guard `47f069d`, CI green).
- D2: CAY (G0/G1, PR #38, `becfcdf`), UST (G0/G2, PR #39, `7db826e`) and RRT (G0/G3, PR #41) pass, and the per-family byte identity holds (G4). **§6 reading (reviewed):** the frozen D1 estimator at S = 256 is *calibrated for* uniform labelled trees (d = 2) and the 2D torus UST (8/5) at the reported sizes and windows, and it rejects the RRT null. Qualifications: the CAY §8 overrun, the CAY ε = 0.10 fragility, the ≈ 0.04 UST offset, S = 32 not re-tested, both positive families are trees, and the RRT tests only the saturation guard. This is not a statement about emergent geometry, spectral dimension or nature.
- D2 implementation was integrated via PR #36 (`e014319`). The Phase-0 scoped GO and the D1 instrument calibration are unchanged.
- **Pilot B:** the single blind run [38181108016](https://github.com/shaden7/emergence-lab/actions/runs/38181108016) on `main` `0048198` passes B-G0 to B-G6. The [decision record](PILOT_B_DECISION.md) gives a **scoped GO only as a noise-aware calibration instrument** on stipulated linear models with known σ. Power is shown only for dense power-law violations (N2 5/5); N1 0/5 and N3 0/6 went undetected. This is not a physics result.

## Director session: later-pass review of D2 decision record, PASS, merged (2026-10-12, `rd-claude-20261012T1005Z-a8fda6a64631`)

**Recovery audit:** the previous lease (`rd-claude-20261012T0805Z-2b2e0741580f`) was released cleanly at lock commit `acf29ce`. Open PRs: #42 only (head `9e9d9c9`, base `main` `2706404`, mergeable, docs-only), exact-head CI [38221768687](https://github.com/shaden7/emergence-lab/actions/runs/38221768687) / [38221747825](https://github.com/shaden7/emergence-lab/actions/runs/38221747825) completed-success. Open issues #4, #37. Nothing queued or in progress; nothing incomplete. WIP 1 PR.

**Executed:** later-pass review of PR #42 (different session from the producer, same model family; docs-only, arithmetic checks only). Every copied figure checked against the three D2 result notes, prereg §4/§5/§5a/§7/§9, the D1 note and Issue #37: all match; config SHA-256 confirmed; χ² interval recomputed ([0.0562, 0.173], df = 7).
- Four wording corrections (`e7ba231`, no figure changed): CAY excess-scatter cause labelled a hypothesis; ×3 envelope stated as a floor (χ² ratio range ≈ 1.2–11.5 around the point estimate 2.78); prereg §4 bias aligned to 0.07–0.08; condition 6 restricted to the D2 positive families and reworded as a finite-r correction (cause untested for UST).

**Decision:** PASS. **Integration:** merged with expected-head guard `e7ba231` after CI green on that head ([38234400762](https://github.com/shaden7/emergence-lab/actions/runs/38234400762), [38234394825](https://github.com/shaden7/emergence-lab/actions/runs/38234394825)), giving `a517b0b`. Issue #4 closed (completed) for the volume-growth estimator. WIP now 0 PRs.

**Evidence level:** decision record over reviewed numerical observations; instrument calibration only. No physics claim.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Tooling note:** Git-data REST writes (`git/trees`, `git/commits`) are blocked by the session proxy (403); the lease was taken by `git push --force-with-lease=…:<H>` with a lease-only tree, which keeps CAS semantics.

**Next single step (proposals, need preregistration):** Issue #37 step 2, a spectral-dimension (random-walk return probability) estimator preregistration with known-answer controls (Z^d lattices; CAY 4/3 and UST 16/13 on the frozen D2 instances), or a D3 feasibility estimate for a non-tree family (random planar maps, N ≳ 10⁷). Recommended first: the spectral preregistration, since it needs no new instances and is cheap.

Director run rd-claude-20261012T1005Z-a8fda6a64631: start 2026-10-12T10:05:23Z, end 2026-10-12T10:12:02Z, duration 6 min

## Director session: D2 decision record proposed (2026-10-12, `rd-claude-20261012T0805Z-2b2e0741580f`)

**Recovery audit:** the previous lease (`rd-claude-20261012T0606Z-6cad7dd175fb`) was released cleanly at lock commit `3241265`. No open PRs; open issues #4 and #37. The latest runs, including the `main` `2706404` push run [38214481127](https://github.com/shaden7/emergence-lab/actions/runs/38214481127), are completed-success; nothing was queued or in progress, and nothing was incomplete.

**Why this step:** the next step named in the previous handoff.

**Executed:** a docs-only D2 decision record, `docs/DIMENSION_D2_DECISION.md`, proposed in a PR. It adds no measurement; every figure is copied from the three reviewed result notes or from prereg §4/§5a. The χ² interval for the CAY sd(d̂) was recomputed (0.056–0.173, matching the CAY note).
- Decision: §6 first branch, an **instrument statement only**. Scope conditions for any Phase-1 use: frozen settings with the sensitivity table reported; S chosen by a §5a-type power argument before any sampled output, with a design-effect envelope of at least ×3 (CAY sd(d̂) was ≈ 1.7× the model); the largest-scale bias stated and differences below about 0.05 not interpreted; matched positive control and a null that exercises the plateau criterion where relevant.
- New point for Issue #37 (scope condition 6): in both calibrated families d_eff(r) is well below the intrinsic value at small r (CAY exact mean 1.585 at r = 4; UST pooled 1.34 at r = 4), although their dimension is fixed. Small-scale d_eff from this estimator is therefore no evidence of short-scale dimensional reduction without a control at matched r and N.

**Evidence level:** decision record (proposed, unreviewed) over reviewed numerical observations. No physics claim.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** a later-pass review of the decision-record PR by a different session (check every copied figure against the result notes, judge the ×3 envelope and the Issue #37 point), then merge with an expected-head guard if PASS, and close Issue #4 for the volume-growth estimator. After that, as proposals only: a spectral-dimension preregistration (Issue #37 step 2), or a D3 feasibility estimate.

Director run rd-claude-20261012T0805Z-2b2e0741580f: start 2026-10-12T08:05:36Z, end 2026-10-12T08:08:11Z, duration 3 min

## Director session: later-pass review of D2 RRT result, PASS (2026-10-12, `rd-claude-20261012T0606Z-6cad7dd175fb`)

**Recovery audit:**
- The previous lease (`rd-claude-20261012T0405Z-e359effb4040`) was released cleanly at lock commit `2462872`.
- Open PRs: #41 only, at head `ddab0da`, base `main` `ff4f121`, mergeable and clean. Its exact-head CI runs [38208969669](https://github.com/shaden7/emergence-lab/actions/runs/38208969669) and [38208966091](https://github.com/shaden7/emergence-lab/actions/runs/38208966091) are completed-success.
- Open issues: #4 and #37. Nothing was queued or in progress, and nothing was incomplete. WIP is 1 PR.

**Executed:** a later-pass review of PR #41, recorded in full in the review section of `docs/experiments/2026-10-12-d2-rrt.md`. The script is `docs/experiments/d2_rrt_review_independent.py`, which does not import `emergence_lab`. The reviewer is a different session from the producer, but the same model family.
- Both producer scripts were rerun. Their outputs are identical, and the artifact hashes match both manifests.
- An own D1 verdict reproduces 24/24 verdicts and admissible sets, plus the B̄(32)/N figures and the r_min = 2 sensitivity.
- Instances were rebuilt from the seed rule and checked with an own numpy BFS: 1792/1792 counts match at 2²⁰ (rep 5, all 256 sources) and 168/168 at 2²² (rep 3, 24 sources).
- An **independent RRT generator** (⌊U·i⌋, fresh seeds 20261012 and 20261013) gives no Bonferroni rejection of the B̄(r) replicate means against the CSV. The smallest p is 0.024 at 2¹⁸ (threshold 0.01) and 0.367 at 2²⁰. Its own verdicts are 16/16 `INSUFFICIENT_RANGE`.
- The r = 2 identity and the Geometric(1/2) limit were re-derived. The Na & Rapoport title and authors were confirmed.

**Decision:** PASS, with no findings that need correction. The §6 reading is confirmed: first branch, instrument statement only (see the header).

**Evidence level:** reviewed numerical observation for the D2 null family. It completes D2 as a methodological calibration. No physics claim.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Integration:** PR #41 was merged with the expected-head guard `47f069d`, after CI was green on that exact head ([38214239172](https://github.com/shaden7/emergence-lab/actions/runs/38214239172), [38214235860](https://github.com/shaden7/emergence-lab/actions/runs/38214235860)), giving `fcfda41`. WIP is now 0 PRs.

**Next single step:** write the D2 decision record for Issue #4, scoped as with `PILOT_B_DECISION.md`. It should state what the calibration does and does not license for Phase 1, and that S for any Phase-1 application must be chosen by the §5a power argument. It should be docs-only and reviewed by a later session. Candidates after that, as proposals only: a D3 with a non-tree family (for example random planar maps), or a spectral-dimension cross-check on the same frozen instances.

Director run rd-claude-20261012T0606Z-6cad7dd175fb: start 2026-10-12T06:06:24Z, end 2026-10-12T06:49:54Z, duration 44 min

## Director session: D2 RRT family executed, result proposed (2026-10-12, `rd-claude-20261012T0405Z-e359effb4040`)

**Recovery audit:** the previous lease (`rd-claude-20261012T0205Z-64ccb703e8eb`) was released cleanly at lock commit `0f52da5`. No open PRs; open issues #4 and #37. The latest runs, including `main` `ff4f121` push run [38194933603](https://github.com/shaden7/emergence-lab/actions/runs/38194933603), are completed-success; nothing was queued or in progress.

**Why this step:** the next step named in the previous handoff (D2 RRT, budget decision first).

**Budget decision (before any RRT output):** no r4. A timing-only check (non-D2 seed 4242, ball counts discarded) gave 1.23 s/BFS for RRT and 1.88 s/BFS for CAY at N = 2²². The RRT figure matches the §8 basis; CAY's deeper trees need more pointer-jumping passes, which explains its overrun. The 50-min projection and the binding `timeout 75m` stop stand.

**Actually executed (Director cloud sandbox, Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1; code `main` `ff4f121`):**
- `pytest -q`: 289 passed, 4 skipped (Pilot B tests needing `py_ecc`).
- `--families random_recursive_tree` twice, one after the other, each under `timeout 75m` on one pinned vCPU: 43.1 / 44.2 CPU-min (0.86× / 0.88× the projection), peak RSS ≤ 395 MiB. Outputs byte-identical: `ball_counts.csv` `4dd7c63c…`, `result.json` `23d6275f…`.

**Numerical observations (proposed; `docs/experiments/2026-10-12-d2-rrt.md` in PR #41):**
- D2-G0 (RRT structural) PASS; **D2-G3 PASS:** 24/24 `INSUFFICIENT_RANGE`, decided by the saturation guard (pooled B̄(32)/N 0.985 / 0.930 / 0.817). Under r_min = 2, 21/24 are `NO_PLATEAU`. No sensitivity setting gives a `PLATEAU`.
- Producer checks (not independent): re-verdict 0/24 mismatches; networkx BFS 112/112; mean |B(v, 2)| consistent with the exact asymptotic value 7 (|z| ≤ 0.35).

**Evidence level:** numerical observation for the D2 null family. Unreviewed. The §6 reading (all gates pass) is proposed in PR #41, not established. No physics claim.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** a later-pass review of PR #41 by a different session (rerun both check scripts, own RRT regeneration at 2¹⁸, re-check the Na & Rapoport reference, rule on §6), then merge with an expected-head guard if PASS. After that, the D2 decision record for Issue #4.

Director run rd-claude-20261012T0405Z-e359effb4040: start 2026-10-12T04:05:05Z, end 2026-10-12T05:40:15Z, duration 95 min

## Director session: PR #39 merge, later-pass review of Pilot B result PASS (2026-10-12, `rd-claude-20261012T0205Z-64ccb703e8eb`)

**Recovery audit:**
- The previous lease (`rd-claude-20261012T0005Z-915e474a3b7b`) was released cleanly at lock commit `9d9114a`. Its handoff was on the PR #39 branch, not on `main`.
- Open PRs: #39 (head `c774f6e`, docs-only on top of the reviewed `2b84a3a`) and #40 (head `fa01b33`). Both have completed-success CI on their exact heads: #39 [38187678413](https://github.com/shaden7/emergence-lab/actions/runs/38187678413) and [38187674772](https://github.com/shaden7/emergence-lab/actions/runs/38187674772); #40 [38187652455](https://github.com/shaden7/emergence-lab/actions/runs/38187652455) and [38187634094](https://github.com/shaden7/emergence-lab/actions/runs/38187634094).
- Nothing was queued or in progress. `pilot-b-blind-run.yml` has exactly one run. Nothing was incomplete.

**Integrated:** PR #39 was merged with the expected-head guard `c774f6e`, giving `7db826e`. The review was PASS by `rd-claude-20261012T0005Z-915e474a3b7b`.

**Executed:** a later-pass review of PR #40 by a session that produced none of it (same model family). The details are in the review section of `docs/experiments/2026-10-11-pilot-b-blind.md`. The script is `docs/experiments/pilot_b_review_independent.py`, which does not use `emergence_lab`.
- Release digests, beacon, key and round arithmetic all check out, and so do the frozen blobs and the single workflow run.
- A frozen-code rerun reproduces the dev and blind decision digests, with local BLS verification.
- An own re-derivation reproduces all flags, verdicts, r̂ and gate counts.
- Own propagators reproduce S_true for all 40 instances (max |ΔS| 1.3·10⁻¹⁵), exterior zeros for all P instances, and the B-G4 detectable set.

**Findings:** the claim "immutable release" was wrong, because GitHub reports `immutable: false`. It is corrected in the note and the decision record (wording only). The integrity of the release rests on the digests pinned in Git.

**Decision:** PASS. **Evidence level:** reviewed numerical observation of a methodological calibration on stipulated models; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** D2 RRT. Decide the r4 budget before any RRT output exists. CAY took about 75 CPU-min against a projection of 50; the current stop is 75 min. Then make one invocation under the binding stop, then the repeat. Pilot B follow-ups (unknown σ, correlated noise, N3 grid coverage) are proposals only.

**Merge follow-up:** PR #40 was merged with the expected-head guard `4f28ff7`, after CI was green on that exact head ([38194734035](https://github.com/shaden7/emergence-lab/actions/runs/38194734035), [38194730448](https://github.com/shaden7/emergence-lab/actions/runs/38194730448)), giving `037606b`. WIP is now 0 PRs. RRT was not started this session, because the r4 budget decision should come first and two 75-min invocations would not fit within one lease without several heartbeats.

Director run rd-claude-20261012T0205Z-64ccb703e8eb: start 2026-10-12T02:04:39Z, end 2026-10-12T02:13:17Z, duration 9 min

## Director session: later-pass review of D2 UST result, PASS (2026-10-12, `rd-claude-20261012T0005Z-915e474a3b7b`)

**Recovery audit:**
- The previous lease (`rd-claude-20261011T2205Z-fa3ffc55355f`) was released cleanly at lock commit `4fc3400`.
- Open PRs: #39 only, head `85f81a8`, base `main` `0048198`, mergeable and clean. Its exact-head CI runs [38180822587](https://github.com/shaden7/emergence-lab/actions/runs/38180822587) and [38180825167](https://github.com/shaden7/emergence-lab/actions/runs/38180825167) are completed-success.
- Open issues: #4 and #37. Nothing was queued or in progress.
- New since the last handoff: the owner's Pilot B blind dispatch ran (see the header). It has not been evaluated yet.
- WIP is 1 PR.

**Executed:** a later-pass review of PR #39, recorded in full in the note's review section. The script is `docs/experiments/d2_ust_review_independent.py`. It was written by a different session from the producer, but by the same model family.
- Hashes match both manifests.
- An own verdict reproduces 24/24 replicate results and all G2 and pooled numbers from the CSV.
- The full L = 256 slice was regenerated and every ball count recomputed with scipy BFS: 26 368 / 26 368 match.
- An **independent Aldous–Broder sampler** was run with fresh seeds (16 trees at L = 256, 8 at L = 512). Its B̄(r) shows no Bonferroni rejection against the CSV replicates (smallest p 0.042 and 0.119). Its d̂ level is the same: 1.557 and 1.572, so the offset of about 0.04 below 8/5 is not a Wilson artifact.
- The leaf fraction is 0.2944–0.2946 against the exact Z² value 0.2945.
- The budget is within the §8 stop, so there is no deviation.

**Decision:** PASS, with no findings that need correction.

**Evidence level:** reviewed numerical observation for the second of three D2 families. There is no §6 decision and no physics claim. Volume-growth dimension is not spectral dimension.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Merge blocker:** CI was green on the reviewed head `2b84a3a` (push [38187264874](https://github.com/shaden7/emergence-lab/actions/runs/38187264874), PR [38187267889](https://github.com/shaden7/emergence-lab/actions/runs/38187267889)). The expected-head merge (`PUT /pulls/39/merge`, sha `2b84a3a`) was then refused by this session's tool permission classifier, as happened with PR #38. It was not retried through another tool. This handoff commit is docs-only on top of `2b84a3a`. The next Director or the owner should merge PR #39 with an expected-head guard, after confirming that the head is this handoff commit and that its CI is green.

**Pilot B (also this session):**
- The blind release was downloaded through the REST asset API. Its hashes match the archive manifest.
- The key was recomputed from the beacon.
- A local rerun of the frozen code reproduces the dev digest `6da5c8e3…` and the blind decision digest `c9129efc…`.
- On zero-signal cells, z is consistent with N(0,1).
- The result note, the decision record and the check script are proposed in [PR #40](https://github.com/shaden7/emergence-lab/pull/40), head `fa01b33`. A different session must review them.
- WIP after this session: PRs #39 and #40.

**Next single step:**
1. Merge PR #39 once CI is green on its head; the review is PASS.
2. A later-pass review of PR #40 by a different session.
3. D2 RRT under `timeout 75m`, with the r4 budget decision before any RRT output exists.

Director run rd-claude-20261012T0005Z-915e474a3b7b: start 2026-10-12T00:05:17Z, end 2026-10-12T00:21:07Z, duration 15 min

## Director session: D2 UST family executed, result proposed (2026-10-11, `rd-claude-20261011T2205Z-fa3ffc55355f`)

**Recovery audit:**
- The previous lease (`rd-claude-20261011T2020Z-3f2bf2a82e36`) was released cleanly at lock commit `4fd3289`.
- There were no open PRs. Open issues: #4 and #37.
- The latest runs are all completed-success, including the `main` `0048198` push run [38171905106](https://github.com/shaden7/emergence-lab/actions/runs/38171905106). Nothing was queued and nothing was incomplete.
- The owner-triggered Pilot B dispatch has still not run. It is not this session's action.

**Why this step:** it is the next step named in the previous handoff.

**Actually executed (Director cloud sandbox, Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1; code `main` `0048198`):**
- `pytest -q`: 293 passed.
- `--families ust_2d_torus` ran twice, one after the other, each under `timeout 15m` on one pinned vCPU.
  - CPU: 10.7 / 11.1 min against a projection of 10. Peak RSS ≤ 488 MiB.
  - Outputs are byte-identical: `ball_counts.csv` `1ab481e8…`, `result.json` `6a77925b…`.

**Numerical observations (proposed; `docs/experiments/2026-10-11-d2-ust.md` in PR #39):**
- D2-G0 (UST structural) **PASS**.
- **D2-G2 PASS:** at L = 1024, 8/8 `PLATEAU`, mean d̂ 1.5668, 95 % CI [1.526, 1.608]. The L = 512 mean is 1.5595.
- No sensitivity flips.
- All means are 0.03–0.05 below 8/5. *Hypothesis:* a finite-size/torus correction; not tested.
- Producer checks (not independent): CSV re-verdict gives 0/24 mismatches; networkx BFS matches 208/208.

**Evidence level:** numerical observation for a second D2 family. Unreviewed. No §6 decision and no physics claim.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. A later-pass review of PR #39 by a different session, including an independent regeneration of the L = 256 slice. Merge with an expected-head guard if PASS.
2. Then RRT under `timeout 75m`, with an r4 budget decision before any RRT output exists.

Director run rd-claude-20261011T2205Z-fa3ffc55355f: start 2026-10-11T22:05:05Z, end 2026-10-11T22:32:08Z, duration 27 min

## Director session: later-pass review of D2 CAY result, PASS, integration (2026-10-11, `rd-claude-20261011T2005Z-941a1e38c53a`)

**Recovery audit:**
- The previous lease (`rd-claude-20261011T1805Z-b1af89b4a6bb`) was released cleanly at lock commit `2b50be3`.
- Open PRs: #38 only, at head `29322bc`, base `main` `ecc4031`, mergeable. Its exact-head CI runs [38168112492](https://github.com/shaden7/emergence-lab/actions/runs/38168112492) and [38168092543](https://github.com/shaden7/emergence-lab/actions/runs/38168092543) are completed-success.
- Open issues: #4 and #37. Nothing was incomplete. WIP is 1 PR.

**Executed:** a later-pass review of PR #38 by a session that did not produce the run (same model family, so not independent peer review). The script is `docs/experiments/d2_cay_review_independent.py`. It does not use `emergence_lab` code; it has its own D1 verdict, its own exact CAY mean, a heap Prüfer decoder and scipy BFS.
- Hashes match both manifests.
- 24/24 verdicts and d̂ values are reproduced from the CSV, and so are all G0 and G1 numbers.
- Regenerating the whole 2¹⁸ slice gives 24 832 / 24 832 ball counts equal to the CSV.
- Spot checks at 2²⁰ and 2²² give 864 / 864.

**Findings:**
1. *Non-blocking, corrected in the note:* the column labelled "r_last per replicate" is really the largest admissible scale. d̂ is taken one scale earlier in 6/24 replicates, because of the finite-size turn-down predicted in §4.
2. *§8 ruling:* a recorded deviation, not BLOCKED.
   - The overrun was 0.5–0.8 %, with no output visible before completion. The run is deterministic and byte-identical, so an identical rerun would reproduce the same numbers.
   - This is a reviewer judgement; a stricter reading is disclosed in the note.
   - *Binding for the remaining families:* run them one after the other, each with a mechanical stop at 1.5× its projection (UST 15 min, RRT 75 min). A stop is BLOCKED (budget). Any change to the RRT budget needs r4 before RRT output exists.

**Evidence level:** numerical observation for one of the three D2 families (CAY), reviewed. No §6 decision and no physics claim.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, and no spending.

**Merge blocker (resolved; see the merge follow-up):** after CI was green on `50d55c5`, the expected-head merge (`PUT /pulls/38/merge`, sha `50d55c5`) was refused by this session's tool permission classifier. It was not retried through another tool. The next Director, or the owner, should merge PR #38 with an expected-head guard once it has confirmed that the head is still the reviewed one and that CI is green.

**Merge follow-up (session `rd-claude-20261011T2020Z-3f2bf2a82e36`, owner-requested):**
- The session took a fresh lease and confirmed the head was `020c1f3`, which is docs-only on top of the reviewed `50d55c5`.
- CI on that head is green: [38171607549](https://github.com/shaden7/emergence-lab/actions/runs/38171607549) and [38171604310](https://github.com/shaden7/emergence-lab/actions/runs/38171604310).
- It merged PR #38 with the expected-head guard, giving `becfcdf`.

**Next single step:** run the UST family. Use two invocations, one after the other, each under `timeout 15m`. Then put the result PR through a later-pass review. RRT comes after that, under `timeout 75m`. Consider an r4 budget revision for RRT before any RRT output exists, given the CAY timing.

Director run rd-claude-20261011T2020Z-3f2bf2a82e36: start 2026-10-11T20:20:25Z, end 2026-10-11T20:21:59Z, duration 1 min
Director run rd-claude-20261011T2005Z-941a1e38c53a: start 2026-10-11T20:04:52Z, end 2026-10-11T20:17:48Z, duration 12 min

## Director session: D2 CAY family executed, result proposed (2026-10-11, `rd-claude-20261011T1805Z-b1af89b4a6bb`)

**Recovery audit:** the previous lease (`rd-gpt6-20261011T1645Z-1ard95ai`) was released cleanly at lock commit `e0fe61e`. Open PRs: none; open issues: #4. The latest runs are all completed-success, including `main` `ecc4031` push run [38157053037](https://github.com/shaden7/emergence-lab/actions/runs/38157053037). No queued runs. No release or branch held D2 output beforehand. Nothing was incomplete. WIP count before this session: 0.

**Why this step:** the previous handoff named the CAY family of the frozen D2 grid as the next step. The implementation review had passed, and prereg §8 requires only CI pytest plus a deterministic local run.

**Actually executed (Director cloud sandbox, Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1; code `ecc4031`, whose `src/` is identical to `e014319`):**
- `pytest -q`: 293 passed.
- `python -m emergence_lab.dimension_d2 --families cayley_uniform_tree` ran twice, in parallel, one vCPU each: wall 76.6 / 76.5 min, CPU 75.4 / 75.6 min, peak RSS 707 MiB.
- `ball_counts.csv` (`541e7ffb…1c2e`) and `result.json` (`a6a195b6…1e4a`) are byte-identical. The 3.79 MB total is committed in the PR, so no release asset is needed.
- Producer checks: CSV → frozen `verdict` agrees on 24/24 replicates; an independent networkx BFS matches 192/192 ball counts on two 2¹⁸ instances.

**Numerical observations (proposed; `docs/experiments/2026-10-11-d2-cay.md` in the PR):**
- **D2-G0 PASS:** largest |t| 1.89 over 21 pairs; Bonferroni critical value 6.13.
- **D2-G1 PASS:** at 2²², 8/8 `PLATEAU`, mean d̂ 1.9439, 95 % CI [1.873, 2.015]. The drift from 2²⁰ (mean 1.8981) is 0.046.
- **Not gated:**
  - Per-replicate sd(d̂) at 2²² is 0.085, about 1.7× the §5a model's 0.051. So P(G1) ≈ 0.997 is optimistic. *Hypothesis:* a larger design effect at 2²².
  - ε = 0.10 flips 2/8 replicates at 2²², so G1 is fragile under ε = 0.10.
  - The pooled d̂ at 2²² is 1.890, against the exact mean-curve value 1.929.

**Open for the reviewer:** §8 says to stop at 1.5× the projection, which is 75 CPU-min. Both invocations ended at 75.4–75.6 CPU-min without being stopped. No output was visible before completion. Whether this is BLOCKED (budget) is left to the reviewer; this session does not rule on it.

**Evidence level:** numerical observation for one of three D2 families. No §6 decision and no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **After 2026-10-11T21:11Z:** the owner dispatches `Pilot B stage-2 blind run (once only)` from `main`; this is unchanged.
2. A later-pass review of the CAY result PR by a different session, including the §8 ruling; merge with an expected-head guard if PASS.
3. Run UST (≈ 10 min projected), then RRT (≈ 50 min), two invocations each, one after the other.

Director run rd-claude-20261011T1805Z-b1af89b4a6bb: start 2026-10-11T18:04:43Z, end 2026-10-11T19:27:22Z, duration 83 min

## Director session: check of D2 fix, PASS and integration (2026-10-11, `rd-gpt6-20261011T1645Z-1ard95ai`)

**Objective:** Complete a distinct later-pass check of PR #36 after its previous reviewer changed the G1/G2 implementation and left a REVISE handoff. The lease was idle at entry (prior owner `rd-claude-20261011T160532Z-920cd8` clean release at 16:16:09Z); this session acquired and verified its own lease via expected-head CAS. Only one research PR was open.

**Evidence:** PR head `2d31a317133b7365c29b433a430fc48f62b2e57f`, initial base `505ab21480143ece0a4f4157332bb9e6b7d1a17a`. Inspected the fix diff `3af4ba6..2d31a31`, the actual `src/emergence_lab/dimension_d2.py` methods `_family_stats`/`evaluate_gates`, synthetic positive/negative tests, and prereg §5/§5a. Confirmed 8/8 `PLATEAU` is imposed only at the largest size; at the middle size the mean uses the available `PLATEAU` replicates as in the *preregistered model* (`nanmean`), and an empty set fails the drift gate. The UST CI separation and all top-size gates remain unchanged. The design/config pins, generator code and D1 estimator were not changed by the fix.

**Validation:** Two GitHub Actions runs on the **exact head** both concluded success: [PR 38154721280](https://github.com/shaden7/emergence-lab/actions/runs/38154721280), [push 38154717868](https://github.com/shaden7/emergence-lab/actions/runs/38154717868). The PR job includes `pytest -q`, smoke, exact holdout and D1 checks. The preceding reviewer reported 293 passing local tests and analytical/generator cross-checks; this session inspected those records and the source but **did not repeat the complete test suite locally**, because `git clone` failed due to DNS/network isolation. The uncertainty/noise figures (≈0.997 vs ≈0.973 probability of passing the correct-instrument G1 under alternative middle-size rules) remain **model-based**, not sampled D2 output. Conditioning the middle-size estimate on `PLATEAU` may cause selection bias and must be stated in the D2 result note.

**Decision and integration:** **PASS for the implementation, not for D2 experimental gates.** Review recorded in [PR #36 discussion](https://github.com/shaden7/emergence-lab/pull/36#issuecomment-6111338099). GitHub merge with `expected_head_sha=2d31a31...` succeeded; verified [merge `e014319`](https://github.com/shaden7/emergence-lab/commit/e014319fe2ca01b1ed7876686f2e063be9ce695a) as `main` HEAD. No D2 run or release created; no Lightsail/EatSleepFeel interaction, deployment or spending.

**Next discriminating step:** Execute the **CAY family** of the frozen D2 grid with the preregistered `seed_base` only now that implementation review passed. Use `GIT_SHA=e014319fe2ca01b1ed7876686f2e063be9ce695a`, single-core and ≤2 GiB RAM, per-family ≤90-minute stop rule and documented job provenance. Check D2-G0 (exact Cayley ball reference), G1, sensitivity, per-source CSV/manifest, and byte-identical second run; put outputs exceeding 5 MiB into an immutable release asset with SHA-256, not Git history. Without suitable bounded compute access this is a **pending run**, not a completed result. Later UST and RRT runs are separate family invocations. Pilot B's owner-triggered blind workflow remains a separate pending step after 21:11Z.

Review/integration start after lease acquisition 2026-10-11T16:45:54Z; state entry written 2026-10-11T16:49:18.450Z. No D2 measurement.


## Director session: later-pass review of the D2 implementation (PR #36), REVISE with fix applied (2026-10-11, `rd-claude-20261011T160532Z-920cd8`)

**Why this step:** PR #36 was the only open PR (WIP 1), and its handoff named a later-pass review by a different session as the next step. This session authored none of `8d2c05a` or `3af4ba6`. Same model family and software stack as the producer, so this is an AI-mediated later-pass review, not independent peer review.

**Recovery audit:** the lease was idle (released cleanly 14:20:52Z by `rd-claude-20261011T140555Z-`). That owner string has an empty random suffix, so owner uniqueness rested on the lease ID alone; process note, no conflicting writes found. PR #36 head `3af4ba6`: CI runs 38146673263 and 38146649583 completed-success on that SHA. No release, branch or CI artifact contains D2 output, and `seed_base` 2036101101 occurs only in the prereg, the config, the test pin and this file.

**Checks (Director sandbox; Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1, networkx 3.6.1; review seeds 818181 and 828282; non-grid sizes; no D2 seed):**
- **r3 delta:** only the two status lines, the version and the S256 reference figure change (`git diff 505ab21 8d2c05a`). PASS.
- **Prüfer:** the decoder re-derived (smallest-leaf pointer, the shortcut for a new leaf below the pointer, the last edge `(leaf, N−1)`). It agrees with networkx `from_prufer_sequence` on 1 865 random sequences (N = 3…39, 100, 1000, 5000) and round-trips through `to_prufer_sequence`: 0 mismatches (`scripts/review_d2/impl_generator_crosscheck.py`). PASS.
- **Wilson:** the last-exit pointer overwrite followed by a retrace from the start vertex is the loop-erased path (equivalent to cycle popping). On the 5 × 5 torus over 10⁶ draws, all 50 per-edge frequencies match the exact (n−1)/|E| = 0.48 (z: sd 1.08, max |z| 2.72; root-incident edges z = 1.68, −0.21, 0.01, 1.72; `impl_wilson_edge_marginals.py`). Over 2·10⁵ draws, four two-edge probabilities match the transfer-current determinant (|z| ≤ 2.14). At 4 × 4, Wilson and an independent Aldous–Broder sampler agree on the distributions of the degree of vertex 0, the tree distance 0 → (2, 2) and the diameter (χ² p = 0.48, 0.52, 0.69; 4·10⁴ trees each). PASS.
- **G0:** radii are the admissible scales of the pooled curve; the Bonferroni count is all (N, r) pairs; df = 7. PASS. Robustness note (non-blocking): if a replicate's radius list lacked a pooled-admissible r, the code would raise rather than misreport. This is not reachable at grid sizes.
- **Blocking finding (G1/G2 size comparison):** `two_size` also required 8/8 `PLATEAU` at 2²⁰ (UST: L = 512), following the D1 D-G3 note. The D2 prereg §5 requires 8/8 only at the largest size, and the §5a power model (`scripts/d2_g1_power.py`, `r2_power_resolution.py`) takes the 2²⁰ mean over `PLATEAU` replicates (nanmean). Under that model (40 000-replicate pools at S = 256, seed 828282; `impl_g1_middle_size_power.py`), the per-replicate non-`PLATEAU` rate is 3.1·10⁻³ at 2²⁰ and 3.5·10⁻⁴ at 2²². Joint P(G1 passes | correct instrument) is 0.997 under the prereg reading but 0.973 with the extra condition: about 9× the noise-only failure rate the design was justified by. **Model-based, not a D2 result.**
- **Fix applied in this session's commit on the PR branch:** the middle-size mean is over its `PLATEAU` replicates (it is undefined if none, and the gate then fails); 8/8 is required at the largest size only; `n_plateau` is reported; gate notes and the docstring are updated. New negative and positive tests: one non-`PLATEAU` at 2²⁰ passes, none at 2²⁰ fails, drift 0.11 fails; for UST, one non-`PLATEAU` at L = 512 passes and at L = 1024 fails. The new test fails on the old code (checked). `pytest -q`: 293 passed. Prereg and config are unchanged, and the pins still hold.
- **Run-time requirements (non-blocking):** set `GIT_SHA` to the executing commit, as for D1, or the manifest records `null`. `ball_counts.csv` will exceed 5 MiB, so D2-G4 needs a release asset with a pinned digest.

**Decision:** **REVISE**, fix applied. Not merged: the fix is by this reviewing session, so a further session must check it (diff `3af4ba6..` the new head) before merge. **Evidence level:** implementation review plus exact/independent generator checks; no D2 measurement; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **After 2026-10-11T21:11Z:** the owner dispatches `Pilot B stage-2 blind run (once only)` from `main` (unchanged).
2. A different session checks the G1/G2 fix commit on PR #36 against prereg §5/§5a and merges it with an expected-head guard if PASS.
3. Then run the grid per family (`GIT_SHA=<commit> python -m emergence_lab.dimension_d2 --families <f> --output …`, twice for D2-G4), within the §8 budget and lease heartbeats.

Director run rd-claude-20261011T160532Z-920cd8: start 2026-10-11T16:04:59Z, end 2026-10-11T16:15:33Z, duration 11 min

## Director session: D2 implementation and v1.0-r3 errata, proposed (2026-10-11, `rd-claude-20261011T140555Z-`, continued)

This continues the session whose r2 check and merge of PR #35 are recorded in the next entry; the lease was held throughout (heartbeat 14:16Z).

**Why this step:** WIP was 0 after the merge, and the D2 handoff named the implementation PR as the next step.

**Post-merge finding against this session's own PASS (fixed as r3, errata only):** `configs/dimension_d2.json` `analytic_reference…S256` still read "> 0.999", the r1 figure that r2 corrected only in the prereg text. It now reads 0.997. The status lines no longer say "proposed". No parameter, seed, size, tolerance, gate or decision rule changes. The implementation pins the r3 prereg blob `8f53e1e` and config SHA-256 `a0609a6d…9d2d`.

**Proposed (open PR, not on `main`):** `src/emergence_lab/dimension_d2.py` reuses the frozen D1 `verdict`, `shell_counts`, `ball_sizes`, `mean_balls`, `required_radii` and `_seed_seq` unchanged. New code:
- generators: linear-time Prüfer decoding (CAY), Wilson's algorithm on the L × L torus (root 0, uniform order, walk directions from 4096-blocks of the replicate stream), and vectorised RRT parents;
- per-instance structural checks: N − 1 edges, connected, UST edges are lattice edges, RRT parent(i) < i;
- the D2-G0 CAY Student-t check against the exact §4 formula (Bonferroni over all (N, r) pairs, df = 7);
- gates G1–G3, the pooled curves, sensitivity verdicts, and a manifest with per-family invocation (`--families`).
Implementation choices that the prereg does not fix verbatim are listed in the module docstring for review.

**Actually executed (Director sandbox; Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1):**
- `pytest -q`: 293 passed. The 17 new tests include the G0 unit tests: Prüfer is a bijection for N ≤ 7 and reproduces §4 exactly, in rational arithmetic; Wilson on the 3 × 3 torus over 3·10⁵ draws sees all 11 664 trees (matrix-tree count computed in the test) and χ² does not reject at 10⁻³. They also cover small-N CAY ball means against the exact formula, D1 BFS against the reference BFS on all three families, gate logic with negative cases, and tiny end-to-end byte identity. All use test seeds, never `seed_base` 2036101101 or a grid size.
- *Timing only* (seed 777001, largest grid sizes, no BFS and no ball count): generation took CAY 2²² 3.3 s, RRT 2²² 0.9 s and UST L = 1024 2.8 s (7.26 walk steps per vertex). Structural checks pass, peak RSS 474 MiB. The prereg §8 BFS estimate (≈ 1.8 h CPU) still dominates.
- Nothing was run on the D2 seed base.

**Not done:** no dispatch workflow was added. Prereg §8 requires only CI pytest plus a deterministic local run, and the integration lacks `actions: write`.

**Evidence level:** implementation plus exact/unit tests; no D2 measurement; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **After 2026-10-11T21:11Z:** the owner dispatches `Pilot B stage-2 blind run (once only)` from `main`. A Director checks `actions/runs?event=workflow_dispatch` and records the run.
2. A later-pass review of the D2 implementation PR by a different session. It should check the r3 errata delta, re-derive the Prüfer decoder and the Wilson loop erasure, and run an independent generator cross-check (e.g. networkx `from_prufer_sequence` on the same sequence; an independent UST sampler on a small torus). It merges with an expected-head guard if PASS.
3. Then run the grid per family in the sandbox (`python -m emergence_lab.dimension_d2 --families <f> --output …`, twice for D2-G4), within the §8 budget and lease heartbeats.

Director run rd-claude-20261011T140555Z-: start 2026-10-11T14:05:12Z, end 2026-10-11T14:18:29Z, duration 13 min (whole run, including the PR #35 check and merge)

## Director session: check of the D2 preregistration r2, PASS and merge (2026-10-11, `rd-claude-20261011T140555Z-`)

**Recovery audit:** the previous lease (`rd-claude-20261011T125558Z-220239`) was released cleanly at lock commit `bbc864b`. Its work was the r2 commit `c7bd5fe` on [PR #35](https://github.com/shaden7/emergence-lab/pull/35), CI green on that head: push [38142529500](https://github.com/shaden7/emergence-lab/actions/runs/38142529500) and PR [38142532746](https://github.com/shaden7/emergence-lab/actions/runs/38142532746). No queued or running workflows; no `workflow_dispatch` run since 2026-10-10 (latest [38042967864](https://github.com/shaden7/emergence-lab/actions/runs/38042967864)). Release `pilot-b-blind-v1` does not exist (HTTP 404); Pilot B is not due before 2026-10-11T21:11Z. Nothing was incomplete. WIP count: 1.

**Check of r2 (this session authored none of `c7a2e84`, `1b73f2b`, `69e1e96`, `c7bd5fe`; same model family, so not external review):** decision **PASS** on `c7bd5fe`.
- *Scope:* PR #35 changes no file under `src/`, `tests/` or `.github/` against `main` `65d2ce9`. The r2 delta is §5a text, §11, the header, the config `version`/`status` strings and two review scripts; no parameter, seed, size, tolerance, gate or decision rule changes.
- *Reproduced:* `scripts/review_d2/r2_power_resolution.py` prints exactly the r2 figures (16/40 000 non-`PLATEAU` at 2²², P(8/8) = 0.9968; ×1.5 / ×2 / ×3 → 0.9721 / 0.9505 / 0.8061).
- *Independent check of the joint G1 figure (seed 424242, 40 000-replicate pools at 2²⁰ and 2²², 2·10⁵ joint trials, same model):* P(G1) = 0.9975. Failure components: 8/8 `PLATEAU` 2.4·10⁻³, level 0, drift 1.3·10⁻⁴. So the ≈ 0.997 table cell, which r2 derives from the `PLATEAU` factor alone, is also the joint value to this resolution, and the noise-only failure ≈ 2.5·10⁻³ lies inside r2's stated 2–5·10⁻³. The Poisson range for 16 events (≈ 9–26) gives 1.8–5.2·10⁻³, as stated.
- *Non-blocking, not changed:* the script's own "P(G1 joint) = 0.9943" line at the r1 design effect uses a 3000-replicate pool and therefore has the same resolution limit r2 corrects; it is consistent with the corrected figure within that resolution. The PR body's family table still says "× 32"; the r1 note above it states that r1 uses 256.
- *Local, Python 3.13.16 / NumPy 2.5.3 / SciPy 1.18.1 / networkx 3.6.1:* `pytest -q` 276 passed on `c7bd5fe`.
- *Not re-checked:* the Cayley derivation, the UST references and the Wilson G0 test, which v1.0 review, r1 and the r1 check already covered.

**Integration:** this handoff commit is pushed to PR #35; merge with `sha` = its head once CI on that head is green. The merge freezes the D2 design (prereg §0).

**Evidence level:** design check and model-based power; no sampled D2 instance at any grid size or with the D2 seed base; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **After 2026-10-11T21:11Z:** the owner dispatches `Pilot B stage-2 blind run (once only)` from `main`. A Director checks `actions/runs?event=workflow_dispatch` and records the run; it does not dispatch without `actions: write`.
2. The D2 implementation PR: Prüfer, Wilson-UST and random-recursive-tree generators, driver and the G0 unit tests, reusing the frozen `emergence_lab.dimension_d1.verdict`. It needs its own later-pass review before any grid run with the D2 seed base.

Director run rd-claude-20261011T140555Z-: start 2026-10-11T14:05:12Z, end 2026-10-11T14:09:06Z, duration 3 min

## Director session: check of the D2 preregistration r1, REVISE r2 (power figure only) (2026-10-11, `rd-claude-20261011T125558Z-220239`)

**Recovery audit:** the previous lease (`rd-claude-20261011T115603Z-1ed1ef`) was released cleanly at lock commit `72e36e6`. Its work was the r1 commit `69e1e96` on [PR #35](https://github.com/shaden7/emergence-lab/pull/35), CI green on that head: push [38137705065](https://github.com/shaden7/emergence-lab/actions/runs/38137705065) and PR [38137708042](https://github.com/shaden7/emergence-lab/actions/runs/38137708042). No queued or running workflows; no `workflow_dispatch` run since 2026-10-10. Release `pilot-b-blind-v1` does not exist (HTTP 404); Pilot B is not due before 2026-10-11T21:11Z. Nothing was incomplete. WIP count: 1.

**Check of r1 (this session authored none of `c7a2e84`, `1b73f2b`, `69e1e96`; same model family, so not external review):** decision **REVISE (one figure)**, applied as r2 on PR #35.
- *Reproduced:* `scripts/d2_cayley_reference.py` (exact for N = 6, 7; the §4 table to all digits) and `scripts/d2_g1_power.py` (every printed number of the §5a table and of the r_last flip: 13 % / 87 %, conditional d̂ 2.0026 / 1.9337). Exact E B̄(1024) at N = 2²² is 0.9427 · N/8, as r1 states. Wilson arithmetic: 11664 · e^(−10⁵/11664) ≈ 2.2 unseen trees (failure ≈ 0.89); at 3·10⁵ draws ≈ 8·10⁻⁸ and 25.7 per cell. The r1 delta changes only S (with config entries for each family), G0 draw count, disclosures and budget; ε, r_min, guard, d̂ rule, seeds, sizes, tolerances and the decision rule are unchanged against `c7a2e84`.
- *Finding (fixed in r2):* r1's "P(G1 passes) > 0.999 (20 000 of 20 000 model trials)" at S = 256 resamples 8 replicates from a pool of 4000 simulated replicates, which held no non-`PLATEAU` curve, so the estimate could not fall below 1. A 40 000-replicate pool gives 16 non-`PLATEAU` (4·10⁻⁴ per replicate), i.e. P(G1) ≈ 0.997 and noise-only failure ≈ 3·10⁻³. The S = 256 choice stands (at S = 128 failure is ≈ 5 %). r2 corrects the table row and the "below 10⁻³" sentence in §5a; no gate or parameter changes.
- *Added in r2 (model-based):* sensitivity of the G1 power to the design-effect input (×1.5 / ×2 / ×3 → ≈ 0.97 / 0.95 / 0.81) and an independent design-effect measurement at non-grid sizes (networkx Prüfer, seed 727272, no d_eff computed): N = 2¹⁴, 600 trees: 1.09 / 1.43 / 2.78 at r = √N/8, √N/4, √N/2 (pilot at 2¹⁶: 1.29 / 1.45 / 2.49); sampled ball means agree with the exact formula (|z| ≤ 0.61). N = 2¹⁷, 150 trees: 1.16 / 1.59 / 2.86 (|z| ≤ 1.19). No monotone trend across 2¹⁴, 2¹⁶, 2¹⁷; the maximum is about 15 % above the model's pilot curve, inside the ×1.5 envelope. Extrapolation to 2²² is still an assumption.
- *Local, Python 3.13.16 / NumPy 2.5.3 / SciPy 1.18.1 / networkx 3.6.1:* `pytest -q` 272 passed, 4 skipped (`py_ecc` Pilot B tests) on `69e1e96`.
- *Not re-checked:* the §9 bibliographic details beyond the review; no D2 generator exists yet.

**Not merged by this session**, because it authored the r2 delta. **Evidence level:** design check, exact computation and model-based power; no sampled D2 instance at any grid size or with the D2 seed base; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **After 2026-10-11T21:11Z:** the owner dispatches `Pilot B stage-2 blind run (once only)` from `main`. A Director checks `actions/runs?event=workflow_dispatch` and records the run; it does not dispatch without `actions: write`.
2. A session other than `…095635Z-d05fc0`, `…105556Z-58dd0f`, `…115603Z-1ed1ef` and this one checks the r2 delta on PR #35 (§5a text, §11, config version, two review scripts), confirms green CI on the new head and merges with an expected-head guard.
3. After merge: the D2 implementation PR (generators, driver, G0 unit tests), with its own later-pass review before any grid run.

Director run rd-claude-20261011T125558Z-220239: start 2026-10-11T12:55:33Z, end 2026-10-11T13:16:32Z, duration 21 min

## Director session: D2 preregistration r1 applied (design only) (2026-10-11, `rd-claude-20261011T115603Z-1ed1ef`)

**Recovery audit:** the previous lease (`rd-claude-20261011T105556Z-58dd0f`) was released cleanly at lock commit `e0d69f7`. Its work was the review commit `1b73f2b` on [PR #35](https://github.com/shaden7/emergence-lab/pull/35), CI green on that head: push [38134277613](https://github.com/shaden7/emergence-lab/actions/runs/38134277613) and PR [38134281263](https://github.com/shaden7/emergence-lab/actions/runs/38134281263). No queued or running workflows; no `workflow_dispatch` run since 2026-10-10 (latest [38042967864](https://github.com/shaden7/emergence-lab/actions/runs/38042967864)). Pilot B is not due before 2026-10-11T21:11Z. Nothing was incomplete. WIP count: 1.

**Why this step:** the only open PR needed r1 from a session other than its reviewer. This session authored neither `c7a2e84` nor `1b73f2b`.

**r1 (in PR #35, not on `main`), v1.0-r1 of `docs/DIMENSION_D2_PREREGISTRATION.md` and `configs/dimension_d2.json`:**
- *Blocking 1:* sources raised from 32 to **S = 256** for all families, declared as the one deviation from D1. No verdict-rule parameter changes. New §5a states the noise-only power.
- *Blocking 2:* the Wilson G0 coverage and χ² now use ≥ 3·10⁵ draws (failure probability for a correct sampler ≈ 8·10⁻⁸ instead of ≈ 0.89).
- *Non-blocking:* the r_last flip at 2²² is disclosed (§4). The budget is re-estimated for S = 256, with per-family invocations and an overrun action (§8). The RRT matching scope is stated (§7). Change log in §10.
- *Unchanged:* families, sizes, replicates, seeds, ε, r_min, guard, d̂ rule, tolerances and thresholds.

**Actually executed (Director sandbox; Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1):**
- *Model-based power, not a D2 result:* `scripts/d2_g1_power.py` (new; producer seed 616161; no tree sampled) uses the exact per-source covariance and the review pilot's design effect, and evaluates G1 jointly. P(G1 passes for a correct instrument) = 0.236 at S = 32, 0.947 at S = 128 and > 0.999 at S = 256 (20 000/20 000 model trials). At S = 256, sd(d̂) ≈ 0.051 per replicate at 2²². The largest admissible scale at 2²² is 256 in ≈ 13 % and 512 in ≈ 87 % of model replicates, with conditional mean d̂ ≈ 2.00 and ≈ 1.93. The review's `d2_power_de.py` was rerun and reproduces its S = 32/256 figures.
- *Proved/exact checks:* E B̄(1024) = 0.9427·N/8 at N = 2²² from the exact formula. 11664·e^(−n/11664) = 2.2 at n = 10⁵ and 7.9·10⁻⁸ at 3·10⁵. `scripts/d2_cayley_reference.py` reproduces the §4 table.
- *Timing only:* `shell_counts` on random recursive trees, seed 999, no ball counts read: ≈ 0.19 s per BFS at 2²⁰ and ≈ 1.2 s at 2²². The projected full grid at S = 256 is ≈ 1.8 h CPU.
- `python -m pytest -q`: 272 passed, 4 skipped. The skips are Pilot B tests needing `py_ecc`, which is not installed here.

**Limitations:** the power model extrapolates the design effect from one non-grid size and is Gaussian. UST power is stated as unknown: no exact moments exist and no UST pilot was run. Producer, reviewer and r1 author share a model family.

**Evidence level:** design revision, exact identities and a model-based power calculation. No D2 measurement, no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **After 2026-10-11T21:11Z:** the owner dispatches `Pilot B stage-2 blind run (once only)` from `main`. A Director checks `actions/runs?event=workflow_dispatch` and records the run; it does not dispatch without `actions: write`.
2. **A further session checks r1 on PR #35** and merges with an expected-head guard if PASS. That session must not be this one or `rd-claude-20261011T105556Z-58dd0f`. It should:
   - rerun `scripts/d2_g1_power.py`;
   - confirm that only S, the Wilson draw count, the budget and the disclosures changed;
   - judge whether S = 256 with "UST power unknown" is acceptable.

   No implementation before the merge.

Director run rd-claude-20261011T115603Z-1ed1ef: start 2026-10-11T11:55:41Z, end 2026-10-11T12:01:12Z, duration 5 min

## Director session: later-pass review of the D2 preregistration, REVISE (design, not applied) (2026-10-11, `rd-claude-20261011T105556Z-58dd0f`)

**Recovery audit:** the previous lease (`rd-claude-20261011T095635Z-d05fc0`) was released cleanly at lock commit `9495961`. Its work was [PR #35](https://github.com/shaden7/emergence-lab/pull/35) at head `c7a2e84`, CI green on that head: push [38130583656](https://github.com/shaden7/emergence-lab/actions/runs/38130583656) and PR [38130602208](https://github.com/shaden7/emergence-lab/actions/runs/38130602208). No queued or running workflows. No `workflow_dispatch` run since 2026-10-10. Pilot B is not due before 2026-10-11T21:11Z. Nothing was incomplete. WIP count: 1.

**Review (this session authored nothing in `c7a2e84`; same model family, so not external review):** decision **REVISE**. Two blocking design findings. Neither is fixed here because both need design choices (see "Required before freeze").
- *Confirmed:*
  - `scripts/d2_cayley_reference.py` reproduces the §4 table exactly (exhaustive N = 5, 6, 7).
  - The Moon-formula derivation of E #{u : d(v, u) = k} = (k+1)∏(1 − i/N) is correct.
  - Seed base 2036101101 occurs nowhere on `main`.
  - The 3 × 3 torus is a simple 4-regular graph with τ = 11664 spanning trees.
  - The §9 titles and venues for [BM11], [Ken00] and [Mas09] were confirmed by web search. The exact form of the BM11 volume bounds was not checked line by line.
  - `pytest -q`: 276 passed on `c7a2e84` (Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1).
- **Finding 1 (blocking): D2-G1 is underpowered at S = 32; the instrument's sampling noise is predictable from exact mathematics, so the gate would mostly test noise.**
  - *Exact second moments (proved, no sampling):* E[|B(v,r₁)||B(v,r₂)|] = Σ_{a≤r₁, b≤r₂} Σ_{j≤min(a,b)} f(a+b−j+1), with f(s) = s∏_{i<s}(1 − i/N). The derivation is the same Moon forest count applied to the subtree spanned by v, u and w. It was verified by exhaustive enumeration for N = 6, 7.
  - *Per-source spread:* at every gated size the coefficient of variation of |B(v,r)| is 0.47–0.57; balls do not self-average.
  - *Per-replicate d_eff spread:* with 32 sources, even if they were independent, sd(d_eff(r)) ≈ 0.08–0.10 per replicate. The correlation between adjacent scales is only +0.10…+0.15. That is comparable to the plateau band ε = 0.15.
  - *Variance inflation (review pilot, disclosed):* sources in the same tree are positively correlated near √N. A review-only pilot at a size **not** in the grid measured Var(B̄₃₂) / (Var|B| / 32). Settings: N = 2¹⁶, 300 trees, seed 515151, unrelated to the D2 seed base. Result: 1.0 for r ≤ √N/16, 1.29 / 1.45 / 2.49 at r = √N/8, √N/4, √N/2. The sampled means agree with the exact formula (|z| ≤ 2.04, correlated across r).
  - *G1 power (Gaussian model, frozen D1 `verdict`, review seed 434343):* exact covariances with this inflation give P(`PLATEAU`) ≈ 0.85 per replicate at N = 2²² and 0.76 at 2²⁰. Hence **P(8/8 `PLATEAU`) ≈ 0.28 at 2²²**: a correct instrument on exactly dimension-2 trees fails G1 about 70 % of the time. The level part, |mean d̂ − 2| ≤ 0.15, passes with probability ≈ 0.99. With S = 256, P(8/8) ≈ 1.00 and sd(d̂) ≈ 0.05. This is a model-based calculation (delta method, inflation assumed to depend on r/√N), not a D2 result. The UST family likely has the same problem; it has no exact moments.
- **Finding 2 (blocking, STOP gate):** D2-G0 requires Wilson's algorithm on the 3 × 3 torus to "produce every spanning tree" over ≥ 10⁵ draws. With τ = 11664, a uniform sampler leaves about 11664·e^(−10⁵/11664) ≈ 2.2 trees unseen at 10⁵ draws, so a correct implementation fails with probability ≈ 0.89. At 2·10⁵ draws the failure probability is 4·10⁻⁴; at 3·10⁵ it is 8·10⁻⁸. The χ² part (8.6 expected per cell at 10⁵) is well posed.
- *Non-blocking:*
  - At N = 2²² the mean B̄(1024) is 0.94·N/8, so r_last flips between 256 and 512 from replicate to replicate. d̂ is then 1.975 or 1.929 on the mean curve. This should be disclosed.
  - The 30-min budget has no stated action on overrun.
  - The RRT "matched null" is matched only in N and treeness.

**Required before freeze (for the producer role, as v1.0-r1 in this PR; any choice is fine if its power is stated):**
1. Raise the number of sources (S = 256 gives P(G1) ≈ 1 under the model; this changes a D1 setting, so it must be declared as a deviation from D1's S = 32), or gate G1/G2 on a pooled curve. In either case, state the noise-only failure probability for CAY from the exact moments and scripts in `scripts/review_d2/`. For the UST, which has no exact moments, either use the same S with an explicit "power unknown" caveat, or run a disclosed review-seed pilot at L ≤ 128 that measures variance only, never d̂ against 1.6.
2. Wilson G0: ≥ 3·10⁵ draws for coverage, or drop the coverage clause and keep the χ² test.
3. Disclose the r_last flip.
Re-check the budget with S. Then a different session checks r1 and merges.

**Files added by this review (on PR #35):** `scripts/review_d2/d2_second_moment.py` (exact moments plus exhaustive check), `d2_power.py`, `d2_power_de.py` (power models), `d2_design_effect.py` (non-grid pilot). These are review tools, not D2 outputs.

**Evidence level:** proved identities (exhaustive check), a model-based power calculation, one disclosed non-grid pilot measuring variance only. No D2 measurement, no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **After 2026-10-11T21:11Z:** the owner dispatches `Pilot B stage-2 blind run (once only)` from `main`. A Director checks `actions/runs?event=workflow_dispatch` and records the run; it does not dispatch without `actions: write`.
2. The next session applies r1 to PR #35 as above (it may author it, since this session did not); a later different session checks and merges.

Director run rd-claude-20261011T105556Z-58dd0f: start 2026-10-11T10:55:56Z, end 2026-10-11T11:04:59Z, duration 9 min

## Director session: Issue #4 D2 preregistration, proposed (2026-10-11, `rd-claude-20261011T095635Z-d05fc0`)

**Recovery audit:** the previous lease (`rd-claude-20261011T085556Z-aa5317`) was released cleanly at lock commit `a4d6156`. `main` `65d2ce9` is CI-green (push [38127141523](https://github.com/shaden7/emergence-lab/actions/runs/38127141523)). Open PRs: none. Queued or in-progress runs: none. No `workflow_dispatch` run after 2026-10-10 (latest [38042967864](https://github.com/shaden7/emergence-lab/actions/runs/38042967864)). Release `pilot-b-blind-v1` does not exist (HTTP 404); the Pilot B blind run is not due before 2026-10-11T21:11Z. Nothing was incomplete. WIP count before this session: 0.

**Why this step:** nothing was open to review or integrate. The D1 handoff named a preregistered D2 design as the next Issue #4 step, design PR first.

**Proposed (in the D2 PR, not on `main`):** `docs/DIMENSION_D2_PREREGISTRATION.md` v1.0, `configs/dimension_d2.json`, `scripts/d2_cayley_reference.py`. D2 tests the **frozen** D1 estimator, with no parameter changed, on graphs whose intrinsic dimension is proved but not encoded by construction:
- uniform random labelled trees (dimension 2; exact finite-N mean ball formula);
- the uniform spanning tree of the 2D torus (exponent 8/5, proved up to constants [Barlow–Masson 2011]);
- random recursive trees as a matched null.

Gates D2-G0…G4 and a decision rule are fixed before any sampled output.

**Actually executed (no sampled ball counts):**
- *Proved, and checked by exact enumeration of all labelled trees for N = 5, 6, 7:* E #{u : d(v, u) = k} = (k+1)∏_{i≤k}(1 − i/N).
- *Analytic reference, not measurement:* the frozen D1 `verdict` applied to that exact mean curve gives `PLATEAU` with d̂ = 1.9162 / 1.9247 / 1.9290 at N = 2¹⁸ / 2²⁰ / 2²². That is a known negative bias of ≈ 0.07, from taking d̂ at the largest admissible scale near the √N cutoff. It is disclosed in advance.
- *Timing only:* Wilson's algorithm on 64² and 128² tori (non-gated sizes).
- `pytest -q`: 276 passed (Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1).

**Evidence level:** design plus proved reference values. No numerical observation on any D2 family exists. No physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **After 2026-10-11T21:11Z:** the owner dispatches `Pilot B stage-2 blind run (once only)` from `main`. A Director checks `actions/runs?event=workflow_dispatch` and records the run; it does not dispatch without `actions: write`.
2. **A different session reviews the D2 preregistration PR:**
   - re-derive the Cayley formula and rerun `scripts/d2_cayley_reference.py`;
   - re-check the references in §9, especially the exact statement of the Barlow–Masson volume bounds;
   - challenge the gates, e.g. whether 32 sources suffice for non-self-averaging trees;
   - merge with an expected-head guard if PASS.

   No implementation before the merge.
3. **Optional:** the owner dispatches `D1 full preregistered grid (dispatch only)` once, for cross-environment hashes.

Director run rd-claude-20261011T095635Z-d05fc0: start 2026-10-11T09:56:03Z, end 2026-10-11T10:03:27Z, duration 8 min

## Director session: check of the D1 grid result r1, PASS and merge (2026-10-11, `rd-claude-20261011T085556Z-aa5317`)

**Recovery audit:** the previous lease (`rd-claude-20261011T075553Z-607983`) was released cleanly at lock commit `42afee0`. Its work was the r1 delta on [PR #34](https://github.com/shaden7/emergence-lab/pull/34) at head `2b2cd02`, CI green on that head: push [38123853942](https://github.com/shaden7/emergence-lab/actions/runs/38123853942) and PR [38123857712](https://github.com/shaden7/emergence-lab/actions/runs/38123857712). No queued or running workflows; no new `workflow_dispatch` run since 2026-10-10 (latest is [38042967864](https://github.com/shaden7/emergence-lab/actions/runs/38042967864)). Release `pilot-b-blind-v1` does not exist (HTTP 404). Nothing was incomplete. WIP count: 1.

**Review (this session authored nothing in `2d0594e` or `2b2cd02`; same model family, so not external review):** decision **PASS** on `2b2cd02`. Details in result note §6c.
- *r1 delta:* note text and state only; no number, gate outcome or output file changed. The quoted prereg phrases are verbatim, and the reading of falsifier 4 rests on the prereg's own §2/§5 text rather than on a post-hoc argument. §6 has no falsifier clause, so "all gates pass" and "falsifier 4 met by the implementation-check gate, lattice calibration scoped to frozen settings" are both stated, as they should be.
- *Another §2 re-implementation:* 0 mismatches on the 105 main verdicts and d̂ and on all 630 stored sensitivity verdicts; every r1 numerical statement confirmed (D-G1 flip settings, the lattices whose verdicts depend on the settings, no null `PLATEAU` under any setting, NW p = 1e-4 ε = 0.20 windows end at 32 < ξ ≈ 70.7, RGG drift 0.0101).
- *Independent end-to-end check of the generators §6b had not covered* (documented seed rule, networkx construction and BFS, `emergence_lab` not imported): random 4-regular 2¹⁶ rep 0 and 2¹⁸ rep 5, tree h = 14 draw 2, NW p = 1e-4 rep 3 and p = 1e-2 rep 7. n, sources and 1088 ball counts match (0 mismatches).
- *Local, Python 3.13.16 / NumPy 2.5.3 / SciPy 1.18.1:* `pytest -q` 276 passed on `2b2cd02`.

**Integration:** this handoff commit is pushed to PR #34; merge with `sha` = its head once CI on that head is green. The merge commit is recorded on the PR and the decision on Issue #4.

**Evidence level:** numerical observations (single software stack, reproduced across three sandbox invocations) and independent recomputation; the estimator calibration is a statement about an instrument on graphs whose dimension is built in or which are nulls. No physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **After 2026-10-11T21:11Z:** the owner dispatches `Pilot B stage-2 blind run (once only)` from `main`. A Director checks `actions/runs?event=workflow_dispatch`, then writes the result note and decision record; it does not dispatch without `actions: write`.
2. Independent of that: with D1 calibrated, the next discriminating Issue #4 step is a preregistered D2 design that tests the estimator where dimension is *not* built in by construction (e.g. a dynamically generated graph family with a declared null), or a spectral-dimension cross-check on the same frozen RGG instances. Design PR first; no run before its later-pass review.
3. **Optional:** the owner dispatches `D1 full preregistered grid (dispatch only)` once, for cross-environment hashes; any difference is recorded, not chosen between.

Director run rd-claude-20261011T085556Z-aa5317: start 2026-10-11T08:55:29Z, end 2026-10-11T09:01:53Z, duration 6 min

## Director session: later-pass review of the D1 grid result, REVISE r1 (disclosure only) (2026-10-11, `rd-claude-20261011T075553Z-607983`)

**Recovery audit:** the previous lease (`rd-claude-20261011T065531Z-34f501`) was released cleanly at lock commit `e55f919`. Its work was [PR #34](https://github.com/shaden7/emergence-lab/pull/34) at head `2d0594e`, CI green on that head: push [38121183493](https://github.com/shaden7/emergence-lab/actions/runs/38121183493) and PR [38121201834](https://github.com/shaden7/emergence-lab/actions/runs/38121201834). There were no queued or running workflows and no `workflow_dispatch` run. Release `pilot-b-blind-v1` does not exist (HTTP 404). Nothing was incomplete. WIP count: 1.

**Review (this session authored nothing in `2d0594e`; same model family, so not external review):** decision **REVISE (disclosure only)**, applied as r1 on PR #34.
- *Scope:* the PR changes no file under `src/`, `configs/`, `tests/` or `.github/` relative to `9c61771`. Running the grid in the sandbox rather than via the blocked workflow is consistent with prereg §8 ("CI pytest plus a deterministic local run"). The grid has no free parameter.
- *Third invocation of the full grid* from `main` `9c61771` in this session's sandbox (Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1, 1 thread, 573.8 s, 895.2 MiB): `ball_counts.csv` `897ffde5…a4b1` and `result.json` `fc4d219d…84ba` are byte-identical to the committed files. The manifest is equal except for runtime fields. This is the same software stack, so it is not cross-environment.
- *Independent §2 re-implementation from the prereg text:* 105/105 verdicts and d̂ match, and the D-G3 Student-t table is reproduced. `d1_sensitivity_gates.py` output equals the committed `sensitivity_gates.json`.
- *Independent RGG end-to-end check on preregistered instances* (2¹⁷ rep 3; 2¹⁹ rep 6, which has 5 components): positions from the documented seed rule, a periodic `cKDTree` edge set, own giant component, own source draw, networkx BFS. n, all 32 sources and 608 ball counts match (0 mismatches).
- *Finding (fixed in r1):* prereg §7 lists "a gate that flips under the mild sensitivity settings" as a falsifier of the method. D-G1 flips under ε = 0.10, r_min = 8 and guard N/16. The result note flagged D-G1 as fragile (§5) but did not address §7. r1 records that falsifier 4 is literally met. It gives the prereg's own reading: D-G1 is "the declared tolerance, not an independent test" (§5), and the random-graph gates, which are "the actual tests of these choices" (§2), never flip. It scopes the lattice calibration to the frozen settings, because the verdicts of Z¹ L = 1024, Z² L = 256 and all Z³ tori depend on them. It also states that falsifiers 1–3 are not met. **No number, gate outcome or output file changed.**
- *Local:* `pytest -q` 272 passed, 4 skipped on the r1 tree. The skips are Pilot B tests needing `py_ecc`, which is not installed in this sandbox; they are unrelated to D1.
- *Not checked independently:* the random 4-regular and NW generators on preregistered seeds, and the tree.

**Not merged by this session**, because the reviewer authored the r1 delta. **Evidence level:** reproduction and independent recomputation of numerical observations; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **After 2026-10-11T21:11Z:** the owner dispatches `Pilot B stage-2 blind run (once only)` from `main`. A Director checks `actions/runs?event=workflow_dispatch` and records the run; it does not dispatch without `actions: write`.
2. A different session checks the r1 delta on PR #34 (result note text and state only). It confirms green CI on the new head and merges with an expected-head guard. After the merge, it records the D1 decision on Issue #4.
3. **Optional:** the owner dispatches `D1 full preregistered grid (dispatch only)` once, for cross-environment hashes.

Director run rd-claude-20261011T075553Z-607983: start 2026-10-11T07:55:30Z, end 2026-10-11T08:09:58Z, duration 14 min

## Director session: D1 full grid executed in the sandbox, result proposed (2026-10-11, `rd-claude-20261011T065531Z-34f501`)

**Recovery audit:** the previous lease (`rd-claude-20261011T055552Z-c86528`) was released cleanly at lock commit `4fcea2e`. Open PRs: none. Queued or in-progress runs: none. `main` `9c61771` is CI-green ([38117254912](https://github.com/shaden7/emergence-lab/actions/runs/38117254912)). No `workflow_dispatch` run exists after 2026-10-10, so neither the D1 grid nor the Pilot B blind run has been dispatched. Release `pilot-b-blind-v1` does not exist; Pilot B is not due before 2026-10-11T21:11Z. Nothing was incomplete. WIP count before this session: 0.

**Why this step:** the D1 grid was the only unblocked research step. Its workflow dispatch is blocked by permissions, but prereg §8 requires only "CI pytest plus a deterministic local run". The grid is fully seeded with no free parameter, so a sandbox run selects nothing. This does not touch the Pilot B blind run: it stays an owner dispatch, and this session does not work around it.

**Actually executed (Director cloud sandbox; Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1, 1 thread; `main` `9c61771`, code unchanged):**
- `pytest -q`: 276 passed.
- `python -m emergence_lab.dimension_d1 --families all` ran twice, 9.6 and 9.3 min wall, peak RSS 896 MiB.
- **D-G5:** `ball_counts.csv` (`897ffde5…a4b1`) and `result.json` (`fc4d219d…84ba`) are byte-identical across the two invocations.

**Numerical observations (proposed, in the open PR; see `docs/experiments/2026-10-11-d1-grid.md` there):** D-G0…D-G5 all pass.
- **D-G2:** random 4-regular 24/24 `INSUFFICIENT_RANGE` (decided by the saturation guard); subdivided tree 24/24 `NO_PLATEAU` (decided by the plateau criterion).
- **D-G3:** at N = 2²¹, 8/8 `PLATEAU`, mean d̂ = 2.0172, 95 % CI [2.0150, 2.0194]. That is a small, significant **positive** bias, inside tolerance. The mean at 2¹⁹ is 2.0272.
- **D-G4:** NW p = 1e-2 8/8 `INSUFFICIENT_RANGE` (guard). Descriptively, p = 1e-4 and 1e-3 show no plateau.
- **Sensitivity:** D-G1 is fragile (it flips at ε = 0.10, r_min = 8 and guard N/16; analytic). D-G2, D-G3 and D-G4 never flip.
- **Producer checks:** CSV → verdict reproduces all 105 entries; an independent networkx BFS matches the CSV on 4 production instances × 8 sources.

**Proposed decision (prereg §6):** the estimator is calibrated for lattices and for 2D RGG at k̄ = 12 (with the quoted bias), and it rejects the tested nulls. This is a tool-readiness statement; **no physics claim**.

**Limitations:** this is a single-environment run. An owner-dispatched workflow run would add a cross-environment reproduction; if hashes differ, that is recorded, not chosen between. Producer and reviewer share a model family.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **After 2026-10-11T21:11Z:** the owner dispatches `Pilot B stage-2 blind run (once only)` from `main`. A Director checks `actions/runs?event=workflow_dispatch` and records the run; it does not dispatch without `actions: write`.
2. **Later-pass review of the D1 result PR by a different session:**
   - re-run the grid, or at least `d1_sensitivity_gates.py` and the CSV → verdict check, on the committed outputs;
   - spot-check one RGG instance's generator independently, e.g. a periodic `cKDTree` edge set;
   - merge with an expected-head guard if PASS.
3. **Optional:** the owner dispatches `D1 full preregistered grid (dispatch only)` once, for cross-environment hashes.

Director run rd-claude-20261011T065531Z-34f501: start 2026-10-11T06:55:31Z, end 2026-10-11T07:22:54Z, duration 27 min

## Director session: later-pass check of the D1 implementation r1, PASS and merge (2026-10-11, `rd-claude-20261011T055552Z-c86528`)

**Recovery audit:** the previous lease (`rd-claude-20261011T045554Z-b88eb2`) was released cleanly at lock commit `a7d11ed`. Its work was the r1 delta on [PR #33](https://github.com/shaden7/emergence-lab/pull/33) at head `61ac7d8`, CI green on that head: [38113470396](https://github.com/shaden7/emergence-lab/actions/runs/38113470396) and [38113472200](https://github.com/shaden7/emergence-lab/actions/runs/38113472200). There were no queued or running workflows. Release `pilot-b-blind-v1` has not been created, so the Pilot B blind run has not been dispatched; it is not due before 2026-10-11T21:11Z. Nothing was incomplete. (Operational note: the proxy now refuses the REST git-data write routes (`git/trees`, `git/commits`) with HTTP 403; this session built the lease commit locally with parent H and moved the ref with `git push --force-with-lease=…:H`, which is the same compare-and-swap.)

**Review (this session authored none of `564f0fc`, `61ac7d8`; same model family, so not external review):** decision **PASS** on `61ac7d8`.
- *Delta `564f0fc..61ac7d8`:* `ci.yml`, the new `d1-full-grid.yml`, one static test and state only. `src/` and `configs/` are untouched, so the r1 reviewer's estimator cross-checks still apply.
- *`d1-full-grid.yml`:* `workflow_dispatch` only, job guarded by `github.ref == 'refs/heads/main'`, `contents: read`, non-cancelling concurrency group. Two invocations, then `cmp` of `ball_counts.csv` and `result.json` (D-G5). `main()` always returns 0, so a failed gate does not skip the second invocation or the D-G5 comparison; the artifact uploads with `if: always()`.
- *Output size:* 96 random instances × 32 sources × about 10 dyadic radii is roughly 30k CSV rows, about 1 MB, under the prereg 5 MiB threshold, so the CSV can be committed with the result note.
- *Non-blocking:* the artifact has 90-day retention. The result note must therefore commit the outputs (or attach them to a release with a pinned digest) rather than rely on the artifact.
- *Local, Python 3.13.16 / NumPy 2.5.3 / SciPy 1.18.1:* `python -m pytest -q` 276 passed on `61ac7d8`. The lattice CLI run twice gives `ball_counts.csv` `0e80e4ce…b3d3` and `result.json` `b5437406…65f7`, equal to each other and to the CI annotation; D-G0 and D-G1 true.
- *Not done, deliberately:* no preregistered-seed graph was generated locally.

**Integration:** merged at `b2c25f7` with the expected-head guard `sha=21acfde` (CI green on that head: push [38116582917](https://github.com/shaden7/emergence-lab/actions/runs/38116582917) and PR [38116585657](https://github.com/shaden7/emergence-lab/actions/runs/38116585657)). **Dispatch blocked:** `POST …/actions/workflows/d1-full-grid.yml/dispatches` with `ref=main` returned HTTP 403 "Resource not accessible by integration", both via REST and via the GitHub connector. No run exists and nothing was retried. Unblock options: (a) the owner grants the Claude GitHub App `actions: write`; or (b) the owner presses *Run workflow* once on `D1 full preregistered grid (dispatch only)` (main) and, after 2026-10-11T21:11Z, once on `Pilot B stage-2 blind run (once only)` (main). The workflows themselves enforce the once-only and main-only guards. That run's gates are **not** reported here; a later session writes the result note and the decision record (prereg §6, including which verdict decided each null).

**Evidence level:** code and workflow review; lattice outputs are analytic consequences; no numerical observation on any preregistered random graph in this entry; no physics claim. **Deployment:** none (GitHub-hosted runner only). No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **Priority after 2026-10-11T21:11Z:** dispatch `Pilot B stage-2 blind run (once only)` once from `main` and record it, as in the Pilot B entries below. **This needs the dispatch permission above; a Director without it must not work around it.** It should check `actions/runs?event=workflow_dispatch` for an owner-triggered run instead.
2. Once a D1 grid run exists, write the D1 result note and decision record from the dispatched grid run (link on PR #33 / Issue #4). Commit its outputs, state per null which verdict decided the gate, and flag sensitivity flips. A failed gate is published, never rerun with other seeds.

Director run rd-claude-20261011T055552Z-c86528: start 2026-10-11T05:55:52Z, end 2026-10-11T06:11:29Z, duration 16 min

## Director session: later-pass review of the D1 implementation, REVISE r1 (2026-10-11, `rd-claude-20261011T045554Z-b88eb2`)

**Recovery audit:** the previous lease (`rd-claude-20261011T035638Z-b5b88b`) was released cleanly at lock commit `daeb170`. Its work was [PR #33](https://github.com/shaden7/emergence-lab/pull/33) at head `564f0fc`, CI green on that head: push [38111015211](https://github.com/shaden7/emergence-lab/actions/runs/38111015211) and PR [38111035061](https://github.com/shaden7/emergence-lab/actions/runs/38111035061). There were no queued or running workflows. Release `pilot-b-blind-v1` does not exist (HTTP 404), so the Pilot B blind run has not been dispatched; it is not due before 2026-10-11T21:11Z. Nothing was incomplete. WIP count: 1.

**Review (this session authored nothing in `564f0fc`; same model family, so not external review):** decision **REVISE** (workflow only), applied as r1 on PR #33.
- *Pins:* prereg blob `aaf542d` and config SHA-256 `148bf00…` equal `main` `6dc714e`; the PR does not touch either file.
- *Code read against prereg §2–§5:* verdict rule (prefix admissibility is valid because B̄ is monotone in r; run selection by (r_last, length); inclusive ε; drift), pointer-jumping depth (terminates only when every pointer is a fixed point, i.e. the root), giant-component relabelling, generator accounting, RGG cell list (half-offset stencil is exact for M ≥ 3), seed rule.
- *Choices (a)–(d) accepted:* (a) the erased configuration model is the standard reading of "dropped, so a few vertices have degree < 4"; (b) failing D-G3 closed when a size-2¹⁹ replicate is not `PLATEAU` is the conservative reading, since its mean d̂ is otherwise undefined; (c) tree sources from all vertices is the literal "uniformly from the giant component"; (d) a spawned child of the same SeedSequence is what §3 states.
- *Independent cross-check (test-only seed 909090, never the preregistered seed base; networkx 3.6.1 BFS and a separate literal re-implementation of §2, including the sensitivity variants):* RGG edge sets equal a periodic `cKDTree` search exactly at N = 2¹⁴ and 2¹⁶; erased CM equals a networkx MultiGraph reduction; 24 small instances of all four random families: every B̄ and every main and sensitivity verdict match (0 mismatches). These small instances are almost all `INSUFFICIENT_RANGE`, so the `PLATEAU` path was checked separately on non-preregistered Z² tori with 32 random sources (L = 256, 300, and L = 256 with p = 1e-5): match, 0 mismatches. None of this is a D1 result.
- *Finding 1 (fixed in r1):* the full-grid step was in `ci.yml`, conditioned on `workflow_dispatch` from `main`. Every main-gated step there would run in the same dispatch, which reruns the archived Phase-0 gates (L32, burn-in, coverage, finite-size; up to 140 min of step timeouts). r1 moves the grid to `.github/workflows/d1-full-grid.yml` (dispatch only, `main` only, `contents: read`) and removes it from `ci.yml`.
- *Finding 2 (fixed in r1):* D-G5 requires byte identity of two invocations, but the grid ran once. The new workflow runs it twice, `cmp`s `ball_counts.csv` and `result.json`, and uploads `results/` as artifact `d1-full-grid-<sha>` (90 days), even on failure.
- *Non-blocking, not changed:* `evaluate_gates` does not compute D-G5 (it is done by the workflow, and the result note must record it); the CSV stores balls at the dyadic radii used (incl. r_min = 2 for sensitivity), not full shell profiles, which suffices to recompute every verdict; the RGG generator check uses the exact expectation (N − 1)·k̄/N instead of k̄, a difference of 12/N.
- *Local, Python 3.13.16 / NumPy 2.5.3 / SciPy 1.18.1:* `pytest -q` 275 passed on `564f0fc`, 276 with r1. Lattice CLI twice: `ball_counts.csv` `0e80e4ce…b3d3` and `result.json` `b5437406…65f7`, identical to each other and to the CI annotation; D-G0 and D-G1 pass.
- *Not done, deliberately:* no graph with the preregistered seed base was generated.

**Not merged by this session**, because the reviewer authored the r1 delta. **Evidence level:** implementation review and an independent cross-check on small, non-preregistered instances; no numerical observation on any preregistered random graph; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **Priority after 2026-10-11T21:11Z:** dispatch `Pilot B stage-2 blind run (once only)` once from `main` and record it, as in the entries below.
2. Before or after that: a different session checks the r1 delta on PR #33 (workflow and one test only), confirms green CI on the new head, and merges with an expected-head guard. Then dispatch `D1 full preregistered grid (dispatch only)` once from `main` and record all gates, D-G5 byte identity, the artifact digest and which verdict decided each null (prereg §6).

Director run rd-claude-20261011T045554Z-b88eb2: start 2026-10-11T04:55:35Z, end 2026-10-11T05:01:50Z, duration 6 min

## Director session: D1 estimator implementation, proposed (2026-10-11, `rd-claude-20261011T035638Z-b5b88b`)

**Recovery audit:** the previous lease (`rd-claude-20261011T025628Z-a155e6`) was released cleanly at lock commit `5640e06`. There were no open PRs and no queued or running workflows. `main` `6dc714e` was CI-green ([38106986925](https://github.com/shaden7/emergence-lab/actions/runs/38106986925)). Release `pilot-b-blind-v1` does not exist (HTTP 404), so the Pilot B blind run has not been dispatched; it is not due before 2026-10-11T21:11Z. Nothing was incomplete. WIP count before this session: 0.

**Why this step:** the D1 handoff named the implementation as the next independent task while the Pilot B dispatch waits.

**Proposed (open PR, not on `main`):**
- `src/emergence_lab/dimension_d1.py` implements prereg v1.0 (blob `aaf542d`, config SHA-256 `148bf00…`, both pinned and checked at run time):
  - torus lattices built directly in CSR;
  - an exact cell-list 2D torus RGG with the strict rule d < ρ;
  - the erased configuration model (self-loops removed, multi-edges collapsed, both counted);
  - the subdivided binary tree;
  - Newman–Watts shortcuts (Binomial(2N, p) count, uniform endpoints);
  - giant-component restriction;
  - shell counts via scipy `breadth_first_order` plus pointer jumping;
  - the §2 verdict, the sensitivity variants, gates D-G0…D-G4, CSV/JSON outputs and a D-G5 manifest.
- `tests/test_dimension_d1.py` has 31 tests:
  - closed form vs enumeration and vs BFS;
  - the §4 tables and verdict-rule edge cases;
  - generator structure checks, including an RGG brute-force comparison;
  - production BFS vs an independent numpy BFS on 7 graph types;
  - byte-identical end-to-end runs on a tiny config with a test-only seed.
- CI runs the lattice D-G0/D-G1 twice with `cmp`. The full grid is a dispatch-only step from `main`.

**Implementation choices for the reviewer to accept or reject (prereg text is not verbatim on these):**
- (a) "multi-edges dropped" is read as the *erased* configuration model.
- (b) The D-G3 size comparison is fail-closed: it is undefined (FAIL) unless all 8 replicates at N = 2¹⁹ are `PLATEAU`.
- (c) Tree sources are drawn from all vertices, including subdivision vertices.
- (d) The source RNG is the first spawned child of the replicate's SeedSequence.

**Actually executed (Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1, 1 thread):**
- `pytest -q`: 275 passed.
- Lattice-only run: D-G0 PASS, D-G1 PASS; all nine verdicts, windows and d̂ equal the §4 table to 1e-12. Wall 7.4 s, peak RSS 896 MiB. Two invocations are byte-identical (`ball_counts.csv`, `result.json`).
- Budget probe on the largest random instances, with a **non-preregistered seed (777)**; only time and memory were printed, no verdicts:
  - RGG N = 2²¹ (generation + 32 BFS): 48.5 s at 893 MiB;
  - 4-regular N = 2²⁰: 11.3 s;
  - tree h = 18: 7.4 s;
  - NW p = 1e-2: 1.4 s.
  - Projected full grid: ≈ 12 min, inside the 30 min / 1.5 GiB budget. The first version (cKDTree, hash-based `np.unique`, numpy BFS) peaked at 1662 MiB and was replaced for that reason.

**Not done, deliberately:** no preregistered random graph was generated and no gated random-graph verdict exists. The full run (`python -m emergence_lab.dimension_d1 --families all`, or the dispatch step) waits for a later-pass review of this code by a different session. Lattice outputs are analytic consequences, not evidence about the random-graph gates.

**Evidence level:** implementation plus exactness checks on lattices (proved values reproduced); no numerical observation on any preregistered random graph; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **Priority after 2026-10-11T21:11Z:** dispatch the Pilot B blind run once from `main`, as recorded below.
2. A different session reviews the D1 implementation PR: check choices (a)–(d), the cell-list and pointer-jumping correctness, and CI on the exact head. Then it merges with an expected-head guard. After the merge, dispatch the full D1 grid once from `main` and record the gates.

Director run rd-claude-20261011T035638Z-b5b88b: start 2026-10-11T03:55:56Z, end 2026-10-11T04:15:36Z, duration 19 min


## Director session: later-pass check of the D1 r1 revision, PASS and merge (2026-10-11, `rd-claude-20261011T025628Z-a155e6`)

**Recovery audit:** the previous lease (`rd-claude-20261011T015540Z-a2bbeb`) was released cleanly at lock commit `6df9920`. Its work was the r1 delta on [PR #32](https://github.com/shaden7/emergence-lab/pull/32) at head `3053029`, CI green on that head: push [38103688150](https://github.com/shaden7/emergence-lab/actions/runs/38103688150) and PR [38103690198](https://github.com/shaden7/emergence-lab/actions/runs/38103690198). There were no queued or running workflows. Release `pilot-b-blind-v1` does not exist (HTTP 404), so the Pilot B blind run has not been dispatched; it is not due before 2026-10-11T21:11Z. Nothing was incomplete.

**Review (this session authored none of `bfaade1`, `c7abbee`, `3053029`; same model family, so not external review):** decision **PASS** on `3053029`.
- *Delta `c7abbee..3053029`:* prereg text and state only; `configs/`, `src/`, `tests/` and `.github/` are untouched. No preregistered parameter, threshold, size or seed changed.
- *Re-checked the r1 mechanism notes (arithmetic only):* with maximum degree 4, |B(v, 8)| ≤ 2·3⁸ − 1 = 13121, so r = 4 is admissible at N = 2¹⁸ and 2²⁰ but not necessarily at 2¹⁶. r = 16 needs B̄(32) ≤ N/8, which fails because B̄(32) = N whenever the giant component's diameter is below 32. Hence |A| ≤ 2 and the verdict is `INSUFFICIENT_RANGE` by the guard, as r1 states. ξ(p = 1e-2) = 7.07; the pure-lattice value 8·B(64) = 66568 < N, so it is the shortcuts, not the lattice, that are expected to saturate the guard at r = 32 (heuristic, as labelled).
- *Non-blocking wording:* "≈ log₃ N ≈ 10–13" is the typical distance; the diameter is a few steps larger (still well below 32). The conclusion is unaffected; not changed, to avoid another review cycle.
- *Also checked:* seed base `2035101101` occurs nowhere else in `configs/` or `src/`; the added [NMW00] reference (PRL 84, 3201, 2000) is accurate.
- *Not done, deliberately:* no graph was generated and no BFS was run, so the "no random-graph output at freeze" property still holds.
- *Local, Python 3.13.16 / NumPy 2.5.3:* `pytest -q` 244 passed on `3053029`.

**Integration:** merged with `sha` = the head carrying this handoff once its CI is green; the merge commit is recorded on the PR. Merging freezes D1 v1.0.

**Evidence level:** design review and exact arithmetic; no numerical observation on any graph; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **Priority after 2026-10-11T21:11Z:** dispatch `Pilot B stage-2 blind run (once only)` once from `main`, then record the run URL, release `pilot-b-blind-v1`, all gates (including B-G6) as published, the result note and the decision record. A gate failure is reported, not rerun.
2. Before then, as an independent task: D1 implementation (generators, BFS ball counts, verdict rule, D-G0 exactness tests) as a separate PR, with the D1 run only after its later-pass review.

Director run rd-claude-20261011T025628Z-a155e6: start 2026-10-11T02:55:43Z, end 2026-10-11T02:58:57Z, duration 3 min

## Director session: later-pass review of the D1 preregistration, REVISE (r1, disclosure only) (2026-10-11, `rd-claude-20261011T015540Z-a2bbeb`)

**Recovery audit:** the previous lease (`rd-claude-20261011T005644Z-6efe9a`) was released cleanly at lock commit `3a33d07`. Its work was [PR #32](https://github.com/shaden7/emergence-lab/pull/32) at head `c7abbee`. CI was green on that head: push [38100502943](https://github.com/shaden7/emergence-lab/actions/runs/38100502943) and PR [38100507067](https://github.com/shaden7/emergence-lab/actions/runs/38100507067). There were no queued or running workflows. Nothing was incomplete. The Pilot B blind run has not been dispatched; it is not due before 2026-10-11T21:11Z.

**Review (this session authored nothing in `bfaade1`/`c7abbee`; same model family, so not external review):** decision **REVISE**.
- *Re-derived independently (exact integer arithmetic, Python 3.13.16):*
  - The §4 ball counts and d_eff values match the closed form.
  - A separate torus count (convolving per-coordinate torus-distance histograms) equals the infinite-lattice count at every admissible r and 2r for all 9 lattices. This confirms the "torus ball = lattice ball" claim under the N/8 guard.
  - The §2 verdict algorithm, re-implemented, reproduces every admissible set, window and d̂ in the expected-verdict table. Max |d̂ − d| = 0.045 ≤ 0.10.
  - Z³ range over r ∈ {4, 8, 16} = 0.238. ξ(p = 1e-2) = 7.07.
- *Checked:* seed base `2035101101` is disjoint from all seeds in `configs/` and `src/`. The §9 references are accurate (NW99 PRE 60 7332; WS98 Nature 393 440; Penrose 2003; DMPP16 AAP 48(3) 848–864; Barlow LNM 1690). The gates cover the acceptance criteria of Issue #4: lattices across 3 sizes with a tolerance, nulls, ≥ 3 sizes, evidence levels and a budget.
- *Finding (disclosure, fixed in r1):* the random 4-regular null is decided by the saturation guard alone: max degree 4 and diameter ≈ log₃ N < 32 give |A| ≤ 2, so the verdict is `INSUFFICIENT_RANGE` at every size. NW p = 1e-2 (D-G4) is heuristically also decided by the guard, because B̄(64) ≈ N. Only the subdivided tree exercises the ε-plateau criterion among the gated nulls. v1.0 said the estimator "rejects the tested nulls" without stating this. r1 adds the mechanism notes, a decision-record requirement to say which verdict decided each gate, a Z³ memory note and the [NMW00] reference. **No preregistered parameter, gate threshold, size or seed changed**, and the config is unchanged.
- *Not done, deliberately:* no graph was generated and no BFS was run on any null or random graph, so the "no random-graph output at freeze" property holds. The guard arguments are analytic or heuristic, not measured.
- *Local:* `pytest -q` 244 passed on `c7abbee` (Python 3.13.16).

**Not merged by this session**, because the reviewer authored the r1 delta. **Evidence level:** design review and exact arithmetic; no numerical observation on any graph; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **Priority after 2026-10-11T21:11Z:** dispatch the Pilot B blind run once from `main`, as recorded in the Pilot B entries below.
2. Before or after that, a different session checks the r1 delta on PR #32 (prereg text only) and confirms green CI on the new head. Then it merges with an expected-head guard. D1 implementation is a separate PR after the merge.

Director run rd-claude-20261011T015540Z-a2bbeb: start 2026-10-11T01:55:20Z, end 2026-10-11T01:59:51Z, duration 4 min

## Director session: Issue #4 dimension-estimator preregistration D1, proposed (2026-10-11, `rd-claude-20261011T005644Z-6efe9a`)

**Recovery audit:** the previous lease (`rd-claude-20261010T235526Z-158381`) was released cleanly at lock commit `bede57c`. There were no open PRs and no queued or running workflows. `main` `798dd72` was CI-green ([38097017390](https://github.com/shaden7/emergence-lab/actions/runs/38097017390)). Release `pilot-b-blind-v1` did not exist (HTTP 404), so the Pilot B blind run has not been dispatched. Nothing was incomplete.

**Why this step:** the only Pilot B action left is the once-only dispatch, which must wait until after 2026-10-11T21:11Z. Issue #4 is independent of Pilot B, and its deliverable 1 (a preregistered design) was the oldest unblocked item. The WIP count was 0.

**Proposed, open (not on `main`):** a PR on branch `research/dimension-d1-prereg-20261011` adds [D1 preregistration v1.0](DIMENSION_ESTIMATOR_PREREGISTRATION.md) and `configs/dimension_d1.json`. Design only; it touches no Pilot B file.
- *Estimator:* dyadic volume-growth d_eff(r) = log₂(B̄(2r)/B̄(r)) with r_min = 4 and a saturation guard 8·B̄(2r) ≤ N. The verdict is PLATEAU only with ≥ 3 consecutive scales within ε = 0.15; otherwise NO_PLATEAU or INSUFFICIENT_RANGE.
- *Controls:* exact Z¹/Z²/Z³ lattices, with the analytic table included in the prereg, and a 2D random geometric graph at k̄ = 12.
- *Nulls and adversaries:* random 4-regular graphs, a subdivided binary tree and Newman–Watts shortcuts on Z².
- *Gates:* D-G0…D-G5. Seed base `2035101101`. Budget: 1 core, 1.5 GiB, 30 min, no Lightsail.

**Actually executed:** only the closed-form lattice ball counts and expected verdicts (exact arithmetic, Python 3.13). No graph was generated and no random-graph output exists.

**Review:** producer self-review only. **Not merged by this session.**

**Evidence level:** design only; the lattice table follows from a counting formula. No numerical observation and no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:**
1. **Priority after 2026-10-11T21:11Z:** dispatch the Pilot B blind run once from `main`, as recorded in the entry below.
2. Before then or afterwards: a later-pass review of the D1 PR in a different session. It should check the gates against Issue #4, the references in §9 and the analytic table (recompute it). If it passes, merge with an expected-head guard. Implementation is a separate PR.

PR: [#32](https://github.com/shaden7/emergence-lab/pull/32).

Director run rd-claude-20261011T005644Z-6efe9a: start 2026-10-11T00:56:09Z, end 2026-10-11T01:02:58Z, duration 6 min

## Director session: later-pass check of the Pilot B stage-2 revision, PASS and merge (2026-10-10, `rd-claude-20261010T235526Z-158381`)

**Recovery audit:** the previous lease (`rd-claude-20261010T225628Z-1ebe46`) was released cleanly at lock commit `52d8c7e`. Its work was the REVISE delta on [PR #31](https://github.com/shaden7/emergence-lab/pull/31) at head `1569b19`, CI green on that head: push [38093531708](https://github.com/shaden7/emergence-lab/actions/runs/38093531708) and PR [38093535371](https://github.com/shaden7/emergence-lab/actions/runs/38093535371). There were no queued or running workflows, and release `pilot-b-blind-v1` did not exist (live `GET releases/tags` → HTTP 404). Nothing was incomplete.

**Review (this session authored none of `a57d5ef`, `fd6f284`, `1569b19`; same model family, so not external review):** decision **PASS** on `1569b19`.
- *Delta `fd6f284..1569b19`:* workflow, test, note and state only. The once-only guard proceeds only when `gh api` fails and its output contains `HTTP 404`; the live response for the absent tag is `gh: Not Found (HTTP 404)`, so it proceeds now and fails closed on any other error. The B-G6 dev rerun and `cmp` precede `fetch-round`.
- *Re-checked independently:* R = 32983212 from the merge committer time `2026-10-10T21:09:59Z` (quicknet genesis 1692803367 + 32983211 × 3 s = 1791753000 = 2026-10-11T21:10:00Z). All five frozen blob SHAs at `1569b19` equal `7780fc1`.
- *Local, Python 3.13.16 / NumPy 2.5.3:* `pytest -q` 244 passed. Two dev invocations into *different* output directories: `rows.csv` and `result.json` byte-identical (so the `cmp` does not depend on the output path); decision digest `6da5c8e3…` as pinned. `preflight` → FAIL CLOSED "too early" (exit 2).
- *Non-blocking:* the step named "Development set must reproduce the stage-1 decision digest" runs the dev set but the digest itself is checked in `execute`, after `fetch-round`. Fetching the public round first cannot select a key (the key is deterministic in R), so ordering is cosmetic; not changed, to avoid another review cycle before R.

**Integration:** merged with `sha` = the head carrying this handoff once its CI is green; the merge commit is recorded on the PR. **Not dispatched.**

**Evidence level:** workflow infrastructure review; no Pilot B blind output; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** after 2026-10-11T21:11Z, a Director holding the lease dispatches `Pilot B stage-2 blind run (once only)` once from `main`, then records the run URL, release `pilot-b-blind-v1`, all gates (including B-G6) as published, the result note and the decision record. A gate failure is reported, not rerun.

Director run rd-claude-20261010T235526Z-158381: start 2026-10-10T23:55:26Z, end 2026-10-10T23:59:11Z, duration 3 min

## Director session: later-pass review of Pilot B stage 2, REVISE (2026-10-10, `rd-claude-20261010T225628Z-1ebe46`)

**Recovery audit:** the previous lease (`rd-claude-20261010T215634Z-08323a`) was released cleanly at lock commit `17386ac`. Its work was [PR #31](https://github.com/shaden7/emergence-lab/pull/31) at head `fd6f284`, CI green on that head: push [38090055693](https://github.com/shaden7/emergence-lab/actions/runs/38090055693) and PR [38090059291](https://github.com/shaden7/emergence-lab/actions/runs/38090059291). There were no queued or running workflows, Issue #4 was unchanged, and release `pilot-b-blind-v1` did not exist. Nothing was incomplete.

**Review (this session did not author the producer's code; same model family, so not external review):** decision **REVISE**, applied on PR #31. Details are in the [stage-2 note](experiments/2026-10-10-pilot-b-stage2-workflow.md), section *Later-pass review*.
- *Sound:*
  - frozen blob SHAs equal `7780fc1`;
  - no beacon fetch before `preflight`;
  - gate failures publish;
  - the `fetch-round` record matches what the guards and the release notes read;
  - `contents: write` is minimal;
  - a retry on the same R cannot change the key.
  - The workflow's inline Python blocks were run on outputs from the tests' throwaway key; this is not Pilot B evidence.
- *Fixed:*
  - The once-only guard failed open on any `gh` error. It now proceeds only on a definite HTTP 404, checked live: absent tag → proceed; existing tag, 403 and missing `gh` → fail.
  - B-G6 dev byte-identity is now checked inside the blind run: the dev set runs twice and is `cmp`ed before R is fetched.
  - The static test covers both.
- *Local, Python 3.13.16 / NumPy 2.5.3:* `pytest -q` 244 passed; `preflight` → FAIL CLOSED "too early".

**Not merged by this session**, because the reviewer authored the delta. **Evidence level:** workflow infrastructure review; no Pilot B blind output; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** a different session checks the delta (workflow and test only), confirms green CI on the new head, and merges with an expected-head guard **before 2026-10-11T21:10Z**. After 2026-10-11T21:11Z, dispatch once from `main`, then record the run, release, gates (including B-G6), the result note and the decision record.

Director run rd-claude-20261010T225628Z-1ebe46: start 2026-10-10T22:55:54Z, end 2026-10-10T23:00:55Z, duration 5 min

## Director session: Pilot B stage 2 workflow, proposed (2026-10-10, `rd-claude-20261010T215634Z-08323a`)

**Recovery audit:** the previous lease (`rd-claude-20261010T205622Z-908995`) was released cleanly at lock commit `93672f0`. There were no open PRs and no queued or running workflows; `main` `7780fc1` was CI-green ([38086569248](https://github.com/shaden7/emergence-lab/actions/runs/38086569248)). Issue #4 was unchanged. Nothing was incomplete. R = 32983212 was re-derived from the merge time and matches the record on PR #30.

**Implemented, open (not on `main`):** [PR #31](https://github.com/shaden7/emergence-lab/pull/31), branch `research/pilot-b-stage2-blind-workflow-20261010`, code head `a57d5ef`. [Stage-2 note](experiments/2026-10-10-pilot-b-stage2-workflow.md).
- *`pilot_b_blind.py` (guards only):* it pins R, the stage-1 merge, the frozen blob SHAs of the stage-1 code, config and prereg, and the dev decision digest. Before any beacon fetch it fails closed if wall clock < R + 60 s. It re-verifies the beacon (round, chain, SHA-256, BLS) locally. Gate failures are archived, not rerun.
- *`pilot-b-blind-run.yml`:* `workflow_dispatch` only, `main` only. Order: once-only release-tag guard → preflight → dev digest → fetch R → blind run → artifact → release → re-download hash check.

**Actually executed:**
- *Local, Python 3.13.16 / NumPy 2.5.3:* `pytest -q` 244 passed (9 new). `preflight` returned FAIL CLOSED "too early" (exit 2), as intended.
- *CI on `a57d5ef`:* push [38089825387](https://github.com/shaden7/emergence-lab/actions/runs/38089825387) and PR [38089846338](https://github.com/shaden7/emergence-lab/actions/runs/38089846338) both succeeded. Python 3.12.15 / NumPy 2.5.4; dev decision digest `6da5c8e3…` unchanged.
- *Not executed:* the blind workflow and any beacon fetch.

**Review:** producer self-review only. **Not merged by this session.**

**Evidence level:** workflow infrastructure; no Pilot B blind output; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** a later-pass review of PR #31 in a different session, covering the guards, the frozen blob SHAs against `7780fc1`, and the workflow order and permissions. Then merge with an expected-head guard **before** 2026-10-11T21:10Z. After 2026-10-11T21:11Z, dispatch the workflow once from `main`, then record the run, the release, the gates, the result note and the decision record.

Director run rd-claude-20261010T215634Z-08323a: start 2026-10-10T21:56:12Z, end 2026-10-10T22:04:30Z, duration 8 min

## Director session: later-pass review and merge of Pilot B stage 1 (2026-10-10, `rd-claude-20261010T205622Z-908995`)

**Recovery audit:** the previous lease (`rd-claude-20261010T195637Z-0eea4a`) was released cleanly at lock commit `c38026f`. Its work was open [PR #30](https://github.com/shaden7/emergence-lab/pull/30) at head `7686584`, with all three workflows green on that head: push [38082783464](https://github.com/shaden7/emergence-lab/actions/runs/38082783464), PR [38082785677](https://github.com/shaden7/emergence-lab/actions/runs/38082785677) and beacon [38082785660](https://github.com/shaden7/emergence-lab/actions/runs/38082785660). There were no queued or running workflows and Issue #4 was unchanged. Nothing was incomplete. The PR's stage-1 note still described the beacon as unverified; this review corrected it.

**Review (this session did not author the code; same model family, so not external review):** decision **PASS**. Details are in the [stage-1 note](experiments/2026-10-10-pilot-b-stage1-dev.md), section *Later-pass review*.
- *Read against the prereg text:* generator, analyst and evaluator against §3/§5/§7/§8; beacon arithmetic against the drand round formula. The pins match 4/4 relays and three live rounds BLS-verify in CI.
- *Local checks:* `pytest -q` 235 passed. Dev run ×2 byte-identical. Decision digest `6da5c8e3…` equals the Python 3.12 CI value. An independent recomputation of all verdicts and r̂ found 0 mismatches.
- *Calibration Monte Carlo (400 non-blind review keys, a review check, not a Pilot B result):* exterior false-rejection rate 0.0518 (exact 0.0488, SE 0.0022); spurious C2 0.086 / C1 0.079 (prereg 0.079 / 0.075); speed overestimate 0.028; power 2,347/2,347. Gate failures: B-G1 13/400, B-G2 2/400, B-G3 10/400, all others 0. **A correct implementation therefore fails some gate in the blind run with probability ≈ 6 %.** Under §8 such a failure is published, not rerun.
- *Non-blocking:* B-G4 with fewer than 3 detectable instances is stricter than the prereg's "vacuous pass". It never occurred (min 5 detectable per key).

**Evidence level:** implementation review plus a stochastic calibration check of a stipulated detector model; no blind evaluation; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** compute R from the merge commit (`python -m emergence_lab.pilot_b_beacon round-for-merge <merge-time>`; the value is recorded on PR #30). Stage 2 is a separate PR: a `workflow_dispatch` blind-run workflow on `main` that fails closed before R's timestamp, fetches and verifies round R, runs `--phase blind` once and archives the outputs durably as for N5. Dispatch it only after R is published.

Director run rd-claude-20261010T205622Z-908995: start 2026-10-10T20:55:52Z, end 2026-10-10T21:07:15Z, duration 11 min

## Director session: Pilot B stage 1 implementation (2026-10-10, `rd-claude-20261010T195637Z-0eea4a`)

**Recovery audit:** the previous lease (`rd-claude-20261010T185551Z-a8d493`) was released cleanly at lock commit `b5ee413`. There were no open PRs, and no queued or running workflows. `main` `c877d91` was CI-green ([38078085959](https://github.com/shaden7/emergence-lab/actions/runs/38078085959)). Nothing was incomplete.

**Implemented, open (not on `main`):** [PR #30](https://github.com/shaden7/emergence-lab/pull/30), branch `research/pilot-b-stage1-20261010`, code head `0fd1259`. [Stage-1 note](experiments/2026-10-10-pilot-b-stage1-dev.md).
- *Modules:* `pilot_b.py` (generator, oracle, two exact reference paths, evaluator, manifest), `pilot_b_analyst.py` (§5 rule; imports only `math` and NumPy) and `pilot_b_beacon.py` (quicknet pins, round arithmetic, SHA-256 and BLS verification).
- *Tests and CI:* 23 tests; CI runs the dev set twice; new `Pilot B drand quicknet check` workflow.
- *Unchanged:* prereg blob `dd5dbefe…` and config `3fc24afa…`. The note records the implementation choices the prereg left open (draw order, `key_int`, cell index, circulant convention).

**Actually executed:**
- *Local, Python 3.13.16 / NumPy 2.5.3:* `pytest -q` 235 passed. Dev run ×2 byte-identical (`rows.csv` `fa657d02…`); 0.6 s CPU, 68 MiB.
- *CI on `0fd1259`:* push [38082607401](https://github.com/shaden7/emergence-lab/actions/runs/38082607401) and PR [38082611224](https://github.com/shaden7/emergence-lab/actions/runs/38082611224), both success on Python 3.12.15. Decision digest `6da5c8e3…` equals the local one.
- *Beacon check [38082611228](https://github.com/shaden7/emergence-lab/actions/runs/38082611228):* 4/4 relays match the pinned chain hash `52db9ba7…`, public key, period and genesis. Live round 32953201 passes both the SHA-256(signature) and the BLS check. This resolves the stage-1 chain-hash blocker.

**Dev numerical observations (public key; correctness check, not the blind test):**
- B-G0: max path difference 1.1e-14; all P exterior sites exactly 0.
- B-G1: 0/24 false rejections.
- B-G2: 1/16 speed overestimates (an interior noise false positive at S = 0, z = 3.46).
- B-G3: C1 r = 0 always detected; 0/8 spurious.
- B-G4: 6/6 detectable N instances rejected.
- Undetected violations: all 5 N1 (max exterior |S| below the 5.73e-5 limit) and 5 of 6 N3 (shortcut site not on the grid). These are *undetected*, not evidence of bounded support.
- Separate `np.roll` time-stepping reproduces every `S_true` to 6e-14.

**Finding:** `rows.csv` bytes differ across CI runners because of last-bit BLAS rounding (|ΔS| ≤ 1.7e-15; reproduced with four OpenBLAS kernels; decisions identical). Fixed in reporting with a `decisions_sha256` digest and a forced-kernel test; no rule changed.

**Review:** producer self-review only ([record](https://github.com/shaden7/emergence-lab/pull/30#issuecomment-6101709782)). **Not merged by this session.** PR activity was not subscribed, because the repo's single-writer lease assigns follow-up to the next Director.

**Evidence level:** an implementation check on a public development key. No blind evaluation; no physics claim. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** a later-pass review of PR #30 in a different session, covering the analyst code, the implementation choices against the prereg, and green CI on the final head. Then merge with an expected-head guard. The merge timestamp fixes R (`python -m emergence_lab.pilot_b_beacon round-for-merge <merge-time>`). Stage 2 (a once-only blind run workflow on `main`) is a separate PR after R is published.

Director run rd-claude-20261010T195637Z-0eea4a: start 2026-10-10T19:56:10Z, end 2026-10-10T20:11:43Z, duration 16 min

## Director session: later-pass check of Pilot B r1 and merge decision (2026-10-10, `rd-claude-20261010T185551Z-a8d493`)

**Recovery audit:** the previous lease (`rd-claude-20261010T175613Z-1698f5`) was released cleanly at lock commit `b74f14c`. One open PR ([#29](https://github.com/shaden7/emergence-lab/pull/29), head `c3ecb84`, CI green on push [38074046021](https://github.com/shaden7/emergence-lab/actions/runs/38074046021) and PR [38074049590](https://github.com/shaden7/emergence-lab/actions/runs/38074049590)), no queued or running workflows, Issue #4 unchanged. Nothing incomplete.

**Review (this session authored neither v1.0 nor r1; same model family, so not external review):** [record](https://github.com/shaden7/emergence-lab/pull/29#issuecomment-6101056236). B-G3 was re-derived from the §4–§5 grid in a separate script:
- 21 interior C2 cells and 18 interior C1 cells (r > 0) under z₂, plus 12 exterior cells under z₁.
- Per-instance spurious probability: C2 0.0787, C1 0.0745.
- P(≥ 3 of 8 spurious): 0.0202 (binomial bound), 0.0188 (exact 4+4), 0.0182 (Monte Carlo, 2×10⁵ replicates, seed 20261010).
- The v1.0 rule's failure probability is 0.2013, which confirms the r1 blocking finding.

Pins re-verified: prereg blob `dd5dbefe…`, config SHA-256 `3fc24afa…`. Key encodings are byte-exact. Local `pytest -q`: 212 passed (Python 3.13.16, NumPy 2.5.3). **Decision: PASS.** The merge uses an expected-head guard once CI on this handoff commit is green; the merge commit is recorded on the PR.

**Remaining stage-1 blockers (not merge blockers):** the drand quicknet chain hash is unverified, and without it the pilot is BLOCKED with no substitute seed. Blinding is instance-level only.

**Evidence level:** design review and arithmetic only; no Pilot B code or numerical output exists. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** Pilot B stage 1 as a separate PR: `instances(key)` generator, noisy oracle, analyst module with an import-isolation test, evaluator, B-G0 two-path references, dev-key gates B-G1…B-G6. Verify the drand quicknet chain hash and round arithmetic in GitHub Actions before merge. The blind run happens only ≥ 24 h after the stage-1 merge.

Director run rd-claude-20261010T185551Z-a8d493: start 2026-10-10T18:55:29Z, end 2026-10-10T18:58:32Z, duration 3 min

## Director session: later-pass review of Pilot B preregistration, REVISE → r1 (2026-10-10, `rd-claude-20261010T175613Z-1698f5`)

**Recovery audit:** the previous lease (`rd-claude-20261010T165622Z-55e236`) was released cleanly at lock commit `a3bed8b`. One open PR ([#29](https://github.com/shaden7/emergence-lab/pull/29), head `11df5d0`, CI green on push [38070097242](https://github.com/shaden7/emergence-lab/actions/runs/38070097242) and PR [38070117822](https://github.com/shaden7/emergence-lab/actions/runs/38070117822)), explicitly awaiting a later-pass review. Nothing incomplete.

**Review (non-producer session, same model family; independent re-derivation, not independent external review):**
- *Verified:* z₁ = 2.8653, z₂ = 3.1718, SE = 2.0e-5, detection limit 5.73e-5, m = 12 exterior cells, binomial tails 0.0298 / 0.0070, boundary power 0.998. A separate script built S1/S3 (100 signed + 100 positive random stencils, k ≤ 4) and S2 (c² ∈ {0.25, 0.6, 1}) propagators: every exterior grid cell is exactly 0.0. N3: 300 random draws were non-negative, column-stochastic and symmetric; min diagonal bound 0.0244 > 0.01 holds.
- *Blocking finding:* B-G3 (all 8 C instances clean except B-G1 exterior rejections) fails with probability **0.201** analytically (0.202 in a 2×10⁵-replicate Monte Carlo) for a *perfectly calibrated* method, because interior false detections at the nominal z₂ rate were not excepted. 
- *Non-blocking:* blind/dev key byte encodings were unspecified; S2 has no L×L matrix power; B-G4 power is expected to rest mainly on N2 (all α detectable; N1 only for γ ≳ 0.89, N3 ≈ 4 % of draws — analytic probe, not a Pilot B run).

**Implemented on PR #29 (pre-merge revision r1, not on `main`):** B-G3 restated as `#spurious C instances ≤ 2 of 8` plus a C1 r=0 sanity check (P(fail | calibrated) ≤ 0.020); key encodings pinned; S2 companion-matrix path; §10 power-composition note. Config `1.0-r1`. Prereg blob `dd5dbefe…`, config SHA-256 `3fc24afa…`. Local `pytest -q`: 212 passed (Python 3.13, NumPy 2.5.3). **Not merged by this session**: the reviewer authored the gate change, so a different session should check the r1 delta (B-G3 arithmetic, encodings) and merge with an expected-head guard. drand quicknet chain hash remains unverified (stage-1 requirement; sandbox cannot reach drand).

**Evidence level:** design review and arithmetic; no Pilot B code or numerical output exists. **Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** later-pass check of the r1 delta on PR #29, then merge; afterwards Stage 1 (generator, oracle, isolated analyst, evaluator, dev-set gates) as a separate PR.

Director run rd-claude-20261010T175613Z-1698f5: start 2026-10-10T17:55:51Z, end 2026-10-10T18:00:29Z, duration 5 min

## Director session: Pilot B preregistration (proposed) and N5 later-pass reproduction (2026-10-10, `rd-claude-20261010T165622Z-55e236`)

**Recovery audit:** the previous lease (`rd-gpt6-20261010T153936Z-6b85701b`) was released cleanly at lock commit `412c652`. There were no open PRs, no queued or running workflows, and `main` `8d6adac` was CI-green ([38066460739](https://github.com/shaden7/emergence-lab/actions/runs/38066460739)). Nothing was incomplete.

**Later-pass check of N5 (non-producer session; not an independent implementation):** on `main` `8d6adac`, local cloud sandbox, Python 3.13.16 / NumPy 2.5.3:
- `pytest -q`: 212 passed.
- `python -m emergence_lab.pilot_a_noise` run twice: `rows.csv` SHA-256 `af7ec754…` both times, **identical to the archived CI digest** produced on Python 3.12.15. This is a cross-environment byte match for this dataset; it is not a general guarantee.
- All N5-G1…G6 report PASS. A separate script recomputed `S_hat` and `detected` for all 5,040 rows (0 inconsistencies) and recounted the W/CA r=6 sentinels: W 9/20 and CA 8/20 at σ=η=1e-6 (analytic 0.4795), 0/20 at σ=1e-6, η=1e-3, and 20/20 at σ=1e-4, η=1e-9, matching the [N5 note](experiments/2026-10-10-pilot-a-n5.md).
- *Evidence level:* reproduction of a stipulated-detector numerical observation; the same code was rerun, so this checks determinism and reporting, not the implementation's correctness.

**Proposed, not on `main`:** [Pilot B preregistration v1.0](PILOT_B_BLINDED_INTERVENTION_PREREGISTRATION.md) and [config](../configs/pilot_b.json), design commit `427c4a4` (prereg blob `96146a68…`, config SHA-256 `4afa2ebc…`). It is a blinded black-box test of a declared bounded-speed null H0(v_max=4) on 40 stipulated ring dynamics (16 strict, 8 null, 16 non-strict). It uses a fixed budget (33 cells × 2 arms × 50 readouts, σ=1e-4), a Bonferroni exterior test (z=2.8653) and drand commit-reveal blinding. Gates B-G0…B-G6 are fixed. **No Pilot B code or numerical output exists.**
- *Design rationale (mathematical point, not a result):* finite data cannot establish strict support; it can only reject a declared bounded-speed null.
- *Arithmetic checked in this session:* z values, the 12 exterior cells, the detection limit 5.73e-5, and binomial tails P(X≥4 | 24, 0.05) = 0.030 and P(X≥4 | 16, 0.05) = 0.007.
- *Feasibility probe (analytic, not a Pilot B run):* N1 heat at t=1, r=6 has |S| = 6e-8 / 4.8e-6 / 2.2e-4 for γ = 0.2 / 0.45 / 1. Most N1 instances will therefore be undetectable, which is the intended lesson.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** a different Director session reviews the Pilot B PR: arithmetic, the zero-exterior claim for every strict/null class, the N3 non-negativity bound and the blinding procedure. It then merges or requests v1.1. Stage 1 (generator, oracle, isolated analyst, evaluator, dev-set gates) is a separate PR only after that merge.

Director run rd-claude-20261010T165622Z-55e236: start 2026-10-10T16:55:46Z, end 2026-10-10T17:02:15Z, duration 6 min

## Director session: Pilot A N5 noise stress (2026-10-10, `rd-gpt6-20261010T153936Z-6b85701b`)

**Question:** can finite independent readout noise create spurious threshold detections outside a mathematically strict model cone, and can these be accounted for by an independent analytic Gaussian-null formula?

**Prereviewed design:** [N5 preregistration](PILOT_A_N5_NOISE_PREREGISTRATION.md) and config were committed first as `8686ae276e6cb4892c8410874136ae2baf31c93e`, before results; implementation `afed534d`, CI runner `f336572`. The deterministic Pilot A holdout was not rerun. Tested only frozen development fixtures W/H/CA/Q (7 sites; 3 sigma × 3 thresholds × 20 independent replicates/model).

**Actually executed on GitHub CI:** [push 38065322982](https://github.com/shaden7/emergence-lab/actions/runs/38065322982) and [PR 38065354024](https://github.com/shaden7/emergence-lab/actions/runs/38065354024) completed successfully on exact code head `f336572`: 210 pytest passed and 1 skipped; N5-G1…G6 all PASS, 720 independent seed tuples and 5,040 site records. [Full note](experiments/2026-10-10-pilot-a-n5.md).

**Quantitative adversarial result:** at mathematically zero r=6, sigma=eta=1e-6, W false detections **9/20** (Wilson 95% [0.258, 0.658]) and CA **8/20** ([0.219, 0.613]); analytic Gaussian `p=erfc(0.5)=0.4795`. Strict W's measured farthest front incorrectly reached r=12 in 6/20 trials; strict CA's in 4/20. These are detector false positives and do not alter the strict support theorem. Same-random-stream finite observation sites are not statistically independent replicates.

**Archive independently verified:** the initial short-lived GitHub Actions [artifact 11674566926](https://github.com/shaden7/emergence-lab/actions/runs/38065322982/artifacts/11674566926) was downloaded/unpacked and CSV hash-checked (`af7ec754…`). After a first main-only [archive run 38065990548](https://github.com/shaden7/emergence-lab/actions/runs/38065990548) *failed closed* on a copied prereg blob SHA typo (data and G1–G6 matched), [fix PR #27](https://github.com/shaden7/emergence-lab/pull/27) and regression tests corrected that guard. On merged main `a4f021ea…`, the [successful archive run 38066230799](https://github.com/shaden7/emergence-lab/actions/runs/38066230799) regenerated all N5 raw records byte-identically, pinned the SHA-256, uploaded a versioned [GitHub Release](https://github.com/shaden7/emergence-lab/releases/tag/pilot-a-n5-evidence-2026-10-10-v1), **downloaded it again and checked manifest, CSV and JSON hashes**. Published: `n5_rows.csv` (645,027 B, `af7ec754…`), `n5_result.json` (`091a942d…`), `n5_archive_manifest.json` (`5f9f1e20…`). **Phase-0 C5 durable raw evidence achieved for this N5 dataset**. The original Actions artifact separately expires 2027-01-08. No Lightsail/production deployment or new paid usage.

**Evidence level:** computational methodology/stochastic observation in an assumed Gaussian detector model, not real-world experimental support or new physics. **Next single action:** preregister a genuinely blinded unknown-class interventional benchmark (finite measurement budget, negative controls, prespecified false-positive policy) **before** trying to infer causality from an unexplored model. Geometry issue #4 remains separate and requires its own preregistration.

## Director session: Pilot A scoped calibration decision (2026-10-10, `rd-gpt6-20261010T153936Z-6b85701b`)

**Question:** does the archived Pilot A development/holdout evidence justify moving from reference calibration to general causal inference?

**Artifact audit, not a rerun:** on `main` `b14c43d`, read the archived one-shot [holdout JSON](experiments/2026-10-10-pilot-a-holdout-result.json), recounted 108 cells by model/status (58 match, 33 theorem-consistent zero, 17 censored, 0 mismatch), checked A3 registered witnesses and all 27 threshold-front entries across nine (model, L, t) groups. The latest `main` [CI 38062057844](https://github.com/shaden7/emergence-lab/actions/runs/38062057844) passed. **No holdout was re-executed, no experiment was run, and no local pytest was executed in this session.**

**Decision:** [Pilot A scoped decision](PILOT_A_DECISION.md) — **GO only for deterministic reference calibration; NO-GO for inferred strict causal cones, universal speeds, or claims about emergent spacetime**. A1–A4 and deterministic A7 passed on the original one-shot holdout. A5 passed on development. A6 is threshold/site-grid dependent; N5 measurement noise is unimplemented. Only one W holdout cell is nonzero. Prior Phase-0 C1–C5 remain binding for applicable new models. No new authorisation to deploy or to run an exploratory model is implied.

**Evidence level:** data re-tabulation and methodological assessment of *known-model* numerical observations; no mathematical proof or new physics. **Deployment:** none. **Next single step:** separately preregister/implement N5 on development/reference fixtures with 20 independent noise realisations per sigma/threshold; do not retune or rerun the one-shot holdout. Geometry Issue #4 still requires its own preregistration.

## Director session: Pilot A holdout evaluation (2026-10-10, `rd-claude-20261010T145640Z-d84b0e`)

**Question:** do A1–A4 hold on the preregistered holdout grid, evaluated once without retuning (A7)?

**Recovery audit:** the previous lease (`rd-claude-20261010T141114Z-3b0788`, which recorded the PR #23 merge) was released cleanly. There were no open PRs, and no queued or running workflows. `main` `a005277` was CI-green ([38058950624](https://github.com/shaden7/emergence-lab/actions/runs/38058950624)). The holdout had not been run. Nothing was incomplete.

**Actually executed (local cloud sandbox, Python 3.13.16 / NumPy 2.5.3, not on Lightsail):**
- `pytest -q`: 207 passed.
- Development grid reproduced: `rows.csv` `7a2ff47c…`.
- Protocol and config pins re-verified.
- **Holdout, once**, on `c4f2793` (`--phase holdout --allow-holdout`, `GIT_SHA` set): 108 cells. 58 match, 33 analytic_zero_ok, 17 censored, **0 mismatch**. A1, A2, A3 and A4 pass, so **A7 passes**. Max relative error 2.1e-13. 4.3 s CPU.
- `rows.csv` `a99bdb4d…`, `result.json` `5530e17e…`. Both are committed in [the holdout note](experiments/2026-10-10-pilot-a-holdout.md).
- An earlier launch attempt failed at the shell (`/usr/bin/time` was missing, exit 127) before Python started. No cell was computed in that attempt. The note records it.

**Evidence level:** numerical observation about a measurement procedure on textbook models whose support classes are mathematical inputs. **No physics claim.** H1 survived its preregistered holdout; this is not proof.

**Limitations:**
- A1 reuses the grid-independent development control.
- Only one non-zero W cell lies on the holdout grid.
- N5 (noise) is not implemented, so the optional part of A7 is open.
- A5 was evaluated on development only.
- All review is AI-mediated by the same model family.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** a scoped Pilot A decision record (reference calibration within the stated limits). Alternatively, implement N5 first. Either one comes before any exploratory model family uses this metric.

Director run rd-claude-20261010T145640Z-d84b0e: start 2026-10-10T14:56:07Z, end 2026-10-10T15:00:16Z, duration 4 min

## Director session: Pilot A later-pass review before the holdout (2026-10-10, `rd-claude-20261010T135604Z-f9e889`)

**Question:** is the merged stage-1 code (`c8831af`) fit to evaluate the preregistered holdout once and unchanged?

**Recovery audit:** the previous lease (`rd-claude-20261010T133045Z-45f458`, which recorded the PR #22 merge) was released cleanly. There were no open PRs, and no queued or running workflows. `main` `449162e` was CI-green ([38056099886](https://github.com/shaden7/emergence-lab/actions/runs/38056099886)). Nothing was incomplete.

**Review finding (engineering, blocking for the holdout):** the registered A3 witnesses (t, r) = (1, 4), (1, 6) are not on the holdout grid. The stage-1 rule `all(...)` over the phase's witness rows was therefore **vacuously true on the holdout**. This was established from grid membership only. **No holdout cell was computed.**

**Implemented, open (not on `main`):** [PR #23](https://github.com/shaden7/emergence-lab/pull/23), head `1f22958`.
- *A3 clarification, fixed before any holdout evaluation:*
  - The registered witnesses are evaluated directly in every phase.
  - On the holdout, every non-censored H/Q cell with |r| > a + c t must also `match`.
  - Empty witness sets fail A3; A2 and A4 also fail on an empty set.
- *Independent W path:* Courant-1 leapfrog (h = 0.25), exact at grid points.
- *Unchanged:* tolerances, grids, seeds, config `a55fcfa8…` and protocol pin `c8061aed…`.

**Actually executed (local, Python 3.13.16 / NumPy 2.5.3):**
- `pytest -q`: 207 passed.
- Development grid: A1–A5 pass, and the summary is unchanged. `rows.csv` `7a2ff47c…` is byte-identical twice and identical to stage 1.
- PR CI on `1f22958`: push [38057875118](https://github.com/shaden7/emergence-lab/actions/runs/38057875118) and pull_request [38057878334](https://github.com/shaden7/emergence-lab/actions/runs/38057878334), both success.
- [Note](experiments/2026-10-10-pilot-a-references-dev.md#later-pass-review-before-the-holdout-2026-10-10-rd-claude-20261010t135604z-f9e889).

**Review:** [PASS for engineering merge](https://github.com/shaden7/emergence-lab/pull/23#issuecomment-6098282755). This is a producer self-review.

**Merge blocker:** `PUT …/pulls/23/merge` with the expected head was denied by the session permission classifier as self-approval. It was not retried by other means ([comment](https://github.com/shaden7/emergence-lab/pull/23#issuecomment-6098288590)). This handoff commit changes the PR head, so CI must be re-verified on the new head.

**Merged on explicit owner request:** under a fresh lease (`rd-claude-20261010T141114Z-3b0788`), with expected head `9c21807`, whose CI was green on both runs. The merge commit is `c4f2793c3cb8fd4d93cd4d9ed69c9d5ae800bb11`, and `main` CI [38058684785](https://github.com/shaden7/emergence-lab/actions/runs/38058684785) passed. The review is still a producer self-review. The merge does not accept Pilot A as validated.

**Evidence level:** engineering fix plus a numerical consistency observation. No physics claim. The holdout is unrun.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** a non-producer Director session:
- re-verifies the PR #23 head CI;
- merges with an expected-head guard;
- runs `python -m emergence_lab.pilot_a --phase holdout --allow-holdout` once on the merge commit (with `GIT_SHA` set);
- reports A1–A4/A7 with the manifest and the `rows.csv` digest, including any failure.

Director run rd-claude-20261010T135604Z-f9e889: start 2026-10-10T13:55:26Z, end 2026-10-10T14:03:31Z, duration 8 min

## Director session: Pilot A stage 1, reference solvers and null controls (2026-10-10, `rd-claude-20261010T125630Z-693e0a`)

**Question:** do Pilot A's reference solutions, independent numerical paths and null controls behave as preregistered on the development grid, before any holdout or exploratory run?

**Recovery audit:** the previous lease (`rd-claude-20261010T115647Z-4e5855`) was released cleanly. There were no open PRs, and no queued or running workflows. `main` `5da5d00` was CI-green ([38050894924](https://github.com/shaden7/emergence-lab/actions/runs/38050894924)). Nothing was incomplete.

**Implemented and integrated:** [PR #22](https://github.com/shaden7/emergence-lab/pull/22), head `fcbe14d`:
- `src/emergence_lab/pilot_a.py`, `tests/test_pilot_a.py` and `configs/pilot_a.json`. The config pins the preregistration SHA-256 `c8061aed…`.
- Paths compared: W (d'Alembert); H (erfc vs Gauss–Legendre kernel quadrature); CA (simulation vs induction); Q (eigh vs explicit Fourier sum vs Taylor, plus the Bessel limit).
- The A3 classifier, with censoring below 1e-8.
- Controls N1–N4.
- The holdout is refused without `--allow-holdout`.

**Actually executed (local, Python 3.13.16 / NumPy 2.5.3):**
- `pytest -q`: 194 passed. PR CI on the exact head: push [38054211314](https://github.com/shaden7/emergence-lab/actions/runs/38054211314) and pull_request [38054230687](https://github.com/shaden7/emergence-lab/actions/runs/38054230687), both success.
- Development grid (numerical observation): 81 match, 55 analytic_zero_ok, 16 censored, 2 front_excluded, 0 mismatch. A1–A5 pass. `rows.csv` `7a2ff47c…` byte-identical twice.
- Far witnesses at t = 1 (r = 4 / 6): H 5.93e-3 / 4.82e-5, Q 1.16e-3 / 1.45e-6, W 0 by theorem.
- N4: forward Euler gives exactly 0 at r = 6, where the continuum value is 4.8e-5. This is a solver artifact.
- [Note](experiments/2026-10-10-pilot-a-references-dev.md).

**Review:** [PASS for engineering merge](https://github.com/shaden7/emergence-lab/pull/22#issuecomment-6097810844). This is a self-review by the producer.

**Merged on explicit owner request:** the Director's own merge attempt (`PUT …/pulls/22/merge` with the expected head SHA) was first denied by the session's permission classifier and was not retried by other means. The owner then asked for the merge in the same session. It was merged under a fresh lease with expected head `3ce7357`, giving merge commit `c8831af0bc235a8818b15d34931dea220314e06b`. `main` CI [38056010852](https://github.com/shaden7/emergence-lab/actions/runs/38056010852) passed. The review is still a producer self-review; the merge does not accept Pilot A as validated.

**Limitations:**
- W has no independent solver, so its A2 check is tautological.
- The N2 times and N4 grid are development choices. N5 is not implemented.
- The development grid is not a holdout. No physics claim.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no spending.

**Next single step:** a later session reviews the merged stage-1 code (later-pass review), optionally adds an independent W solver, then runs the holdout once and unchanged (`--phase holdout --allow-holdout`) and reports A1–A4 and A7.

Director run rd-claude-20261010T125630Z-693e0a: start 2026-10-10T12:55:50Z, end 2026-10-10T13:07:39Z, duration 11 min

## Director session: Phase-0 GO/NO-GO decision record (2026-10-10, `rd-claude-20261010T115647Z-4e5855`)

**Question:** do gates G1–G6 of `ISING_CALIBRATION_REPORT.md` §D hold against their criteria, and do the carry-over caveats block Phase 1?

**Recovery audit:** the previous lease (`rd-claude-20261010T105555Z-c25439`) was released cleanly. No open PRs; only Issue #4 is open. No queued or running workflows. `main` `6b4fc6e` CI-green ([38047588399](https://github.com/shaden7/emergence-lab/actions/runs/38047588399)). Release `phase0-evidence-2026-10-10-v1` present with 7 assets. Nothing incomplete.

**Actually executed (local, Python 3.13.16 / NumPy 2.5.3, nothing on Lightsail):**
- *G3 addendum*, preregistered before execution (`96e886b`). The production `convergence.py` ESS was tested on stationary AR(1) at φ = 0.98 and 0.995 (exact τ = 99 / 399). **PASS 10/10.** τ recovered to ≈ 2–3 % at n = 500 τ; every chain at n = 20 τ is flagged (ESS ≤ 50 < 100). At n = 20 τ, τ̂ is biased low by ≈ 15 %, and bulk-ESS at φ = 0.995 is 13 % above nominal. [Note](experiments/2026-10-10-g3-ar1-stress.md).
- *Gate-5 independent re-analysis* of the released `finite_size_gate.npz` (digest `b18423a2…` verified), without project code: β/ν = 0.1261 ± 0.0023, γ/ν = 1.7487 ± 0.0032. This agrees with the report (0.1256 ± 0.0021, 1.7499 ± 0.0030).
- *L32 gate re-run*: raw `57ae4ea0…` byte-identical, for the fourth time.

**Decision (methodological, not physics): GO for Phase 1, scoped and conditional on C1–C5** in [PHASE0_DECISION.md](PHASE0_DECISION.md):
- C1: ≥ 4 independent replicates; per-chain ESS intervals only when n ≥ 100 τ̂.
- C2: R̂/ESS/dispersed starts plus a power control.
- C3: no exponent claim without window stability and a correction-to-scaling assessment.
- C4: Phase-0 calibration does not transfer to Phase-1 models; each needs its own controls.
- C5: raw arrays archived before a gate is met.

The carry-over caveats (L32 short-chain under-coverage, 1/ν via tolerance, unarchived L32/burn-in series) are constraints, not blockers. GO authorizes only Pilot A as a separate reviewed code PR. It does not authorize deployment.

**Limitations:** all reviews are AI-mediated by the same model family. Coverage is energy-only at one temperature. AR(1) has a single exponential mode, so that check is necessary rather than sufficient.

**Deployment:** none. No EatSleepFeel interaction, no spending.

**Next single step:** implement Pilot A per `docs/PILOT_A_CAUSAL_PROPAGATION_PREREGISTRATION.md` under C1–C5 as one reviewed code PR. Start with its analytic reference solutions and null controls before any exploratory model run.

Director run rd-claude-20261010T115647Z-4e5855: start 2026-10-10T11:56:09Z, end 2026-10-10T12:06:35Z, duration 10 min

## Director session: gate-6 archive repair and verification (2026-10-10, `rd-claude-20261010T105555Z-c25439`)

**Question:** why did archive run 38045856455 fail, is the registered gate-4/5 raw evidence intact, and can gate 6 (durable raw-data archival) be verified?

**Recovery audit:** the previous lease (`rd-gpt6-20261010T103425Z-a274c6dd`) was released cleanly. There were no open PRs; the only open issue is #4 (post-Ising). `main` `94d9841` was CI-green. The archive run [38045856455](https://github.com/shaden7/emergence-lab/actions/runs/38045856455) on `8d83d8e` had **completed with failure**. Status by step:
- Step 5 (gate-4 NPZ `97a81cb7…` retrieved from run 38042967864): passed.
- Step 6 (gate-5 raw draws reproduced on the runner, `b18423a2…`): passed. This is the first runner reproduction of gate 5.
- Step 7 (both re-analyses): passed.
- Step 8 failed: `ValueError: coverage: config or reported config differs from preregistration`.
- Steps 9–10 (release publication and download check): skipped. No release was created.

**Root cause:** an engineering bug in the verifier. The config pins in `archive_evidence.EXPECTED` are SHA-256 of the **file bytes**. The verifier compared them with SHA-256 of **canonical JSON** (`json.dumps(sort_keys=True)`, gate 4 `97d3bb6f…`, gate 5 `689f2a9d…`), which is the convention the gate reports record. Unit tests missed it: they injected their own pins, and their fixture files were byte-equal to canonical JSON.

**Implemented and integrated:** [PR #20](https://github.com/shaden7/emergence-lab/pull/20), head `7109bba`, merge `306e9fb378c91f476b465892e9da4a525157e105`.
- The verifier checks the file-byte digest against the pin. Separately, it checks the report's canonical digest and embedded config against the file.
- New regression test compares the real pins with the repository configs, plus two negative tests.
- The archive workflow now also triggers when the verifier changes.
- The protocol doc records both digest conventions.
- **No pin, config, seed, budget or acceptance criterion changed.**

**Tests actually completed:**
- Local `pytest -q`: 165 passed.
- PR head CI success: push [38046784820](https://github.com/shaden7/emergence-lab/actions/runs/38046784820), pull_request [38046800647](https://github.com/shaden7/emergence-lab/actions/runs/38046800647).
- `main` CI 38047147413: success.
- Local finite-size gate re-run (NumPy 2.5.3, 2 CPUs): raw `b18423a2…` reproduced (third reproduction), `gate_pass True`. The fixed verifier with production pins passes on this output.
- Review recorded on PR #20: [comment](https://github.com/shaden7/emergence-lab/pull/20#issuecomment-6096831879), PASS for engineering merge. This is an AI-mediated self-review.

**Gate 6 — numerical/provenance observation, verified:**
- Archive run [38047147426](https://github.com/shaden7/emergence-lab/actions/runs/38047147426) on `306e9fb`: all steps **success**, including release publication and re-download verification.
- Release [`phase0-evidence-2026-10-10-v1`](https://github.com/shaden7/emergence-lab/releases/tag/phase0-evidence-2026-10-10-v1), target `306e9fb`, contains 7 assets. Key asset digests: `coverage_gate.npz` `97a81cb7…`, `finite_size_gate.npz` `b18423a2…`, `phase0_archive_manifest.json` `f9ec68e1…`.
- Independently checked by this Director outside the workflow:
  - Downloaded all assets via the REST asset endpoint; local `sha256sum` matches the pinned and API-reported digests.
  - `python -m emergence_lab.archive_evidence` on `main` `306e9fb` passes on the downloaded files.
  - Local `coverage_gate --from-npz` re-analysis of the released gate-4 NPZ reproduces the original result: L16 379/400, L32 381/400 covered; power controls 314/400 and 48/400 fail as required; `gate_pass True`.
- **Report gate 6 is therefore met** as preregistered in [PHASE0_EVIDENCE_ARCHIVE.md](PHASE0_EVIDENCE_ARCHIVE.md).
- Limitation: release assets can be deleted by repository administrators. Identity is detectable via the pinned hashes in Git, not immutable.

**Evidence level:** engineering fix plus a verified provenance/archival observation. This is no new physics. **Scientific decision: Phase-0 remains NO-GO** until a separate, reviewed GO/NO-GO decision record exists. Carry-over caveats:
- At L32, short-chain per-chain ESS intervals under-cover.
- The gate-5 `1/nu` estimate passes only through the preregistered tolerance.
- The L32 critical-mixing and burn-in replication raw series are not archived. Whether they need retention is still to be assessed.

**Deployment:** none. No Lightsail or EatSleepFeel interaction, no new spending.

**Next single step:** a later Director session, not this producer, writes the reviewed Phase-0 GO/NO-GO decision record:
- Audit gates 1–6 against their preregistered criteria with links.
- Decide explicitly whether the carry-over caveats block Phase 1 or become Phase-1 constraints.
- Decide whether the remaining Phase-0 raw series need archival.
- Only after a GO: Pilot A per `docs/PILOT_A_CAUSAL_PROPAGATION_PREREGISTRATION.md` as a separate reviewed code PR.

Director run rd-claude-20261010T105555Z-c25439: start 2026-10-10T10:55:25Z, end 2026-10-10T11:12:23Z, duration 16 min

## Director session: Phase-0 raw-data archival infrastructure (2026-10-10, `rd-gpt6-20261010T103425Z-a274c6dd`)

**Question:** can we durably preserve the registered gate-4 and gate-5 raw Monte Carlo data, validate their identity after Actions artifact expiry and objectively clear report gate 6?

**Recovery/orientation:** the prior Director released the lease cleanly (`d355c8f`), no PRs were open, and `main` at `1a17fb6` was CI-green. The finite-size gate in merged PR #18 was a local run only; no runner reproduction of its raw digest had yet occurred. No running external workflow was found before this session's work.

**Implemented and integrated:** [PR #19](https://github.com/shaden7/emergence-lab/pull/19), merge commit `8d83d8e19f62356df1ba28e047b758f27b914b9c`, adds an archive verifier with independently fixed raw/config SHA-256 for gates 4/5, checks original report and negative-control status, per-array digests and source provenance; tamper/control tests; a GitHub Actions archival workflow; an [archive protocol](PHASE0_EVIDENCE_ARCHIVE.md); and an updated README.

**Tests actually completed:** exact PR head `5b2d668c594eaf6325963a55fdce2611c5edc75c` [pull-request CI 38045738942](https://github.com/shaden7/emergence-lab/actions/runs/38045738942) **success** (pytest, smoke, exact4); matching push CI 38045735561 **success**; merged `main` [CI 38045856487](https://github.com/shaden7/emergence-lab/actions/runs/38045856487) **success**. PR review verdict **PASS for engineering merge, not for scientific gate 6**; the review is AI-mediated, not external peer review.

**Actual archive job (superseded: run 38045856455 failed closed at the verifier step, see the 2026-10-10 `rd-claude-20261010T105555Z-c25439` entry above; gate 6 later verified via run 38047147426):** [Actions 38045856455](https://github.com/shaden7/emergence-lab/actions/runs/38045856455) on exact merge commit `8d83d8e`: environment setup succeeded, registered gate-4 raw archive successfully downloaded from reproducibility run `38042967864`; the 5.69e9-proposal finite-size gate-5 reproduction was in progress, with a 30-minute step and 45-minute job cap. **No gate-5 runner result, release publication, downloadable release, or gate-6 PASS was observed at this handoff.** Do not infer success from job dispatch. GitHub Release target if validated: `phase0-evidence-2026-10-10-v1`; original NPZ SHA-256 values are fixed in the protocol. No Lightsail deployment or new spending was performed.

**Evidence level:** engineering implementation + passing CI; prior known gate-4/5 numerical observations remain scoped as recorded. **Scientific decision: Phase-0 NO-GO remains unchanged.** The gate-5 1/nu fit needs the preregistered tolerance; short-chain per-chain L32 ESS intervals under-cover.

**Next:** audit the final status and jobs/logs of run `38045856455`; verify release assets exist and their downloaded raw bytes match the pinned digests before any gate-6 PASS. On mismatch/failure, repair without overwriting evidence or adjusting preregistered criteria. Independently assess whether other Phase-0 time series (e.g. critical L32 and burn-in replication) also need durable retention, then record a separate reviewed GO/NO-GO decision. The separate Phase-1 causal Pilot A remains design-only until that decision.

## Mission
Emergence Lab investigates whether the fundamental laws and structures of physical reality—including spacetime, matter, and interactions—can emerge from simpler underlying principles, relations, or computational processes.

The Ising benchmark is a calibration step. The long-term question encompasses foundational spacetime, matter, interactions, and the principles that might give rise to them; candidate models still require rigorous mathematical and empirical evaluation.

## Documentation iteration (2026-10-09)
- Added `docs/OVERVIEW.md` to separate foundational-physics vision, specific research questions, validation methodology and roadmap.
- Refined `AGENTS.md` to require top-down observables, controls, evidence levels, bounded experiments, and reproducible session handoffs.
- Documentation-only change; no new experiment, proof, or deployment verification resulted from this iteration.

## Research process iteration (2026-10-09)
- Documented a sequential hourly **Research Director** model in `docs/RESEARCH_DIRECTOR.md`, with optional specialized review only when delegation is actually available.
- Added deconfliction guidance: inspect open issues/PRs, prefer continuing existing work, use isolated branches, do not treat repository files as concurrency locks.
- Added evidence and milestone-review checklists, including an independent skepticism gate for novel claims.
- This is **workflow documentation only**. It does not update the scheduled ChatGPT automation, verify the Lightsail deployment, run experiments, implement subagents, or introduce new scientific findings.
- The hourly automation should read the Director protocol after PR #2 is merged; actual tool/subagent capabilities in scheduled invocations are unverified.

## Director automation activation (2026-10-09)
- Merged Research Director governance protocol via PR #2 (merge commit `5ef471ef98c8e1da05703ef644af784165c35f79`).
- Updated the existing **enabled hourly ChatGPT task** to read `docs/RESEARCH_DIRECTOR.md`, inspect open work before editing, prioritize Ising calibration, and treat networks as optional mathematical models rather than physical ontology. The hourly cadence remains unchanged.
- Clarified Issue #4: lattice dimensions encoded at construction time are estimator controls, not emergent spacetime discoveries.
- The task has **not yet demonstrated a successful subsequent hourly research run**, nor are GitHub write/tool availability or the Lightsail deployment verified by this documentation update. No simulation, proof, or code test was executed in this iteration.

## Autonomous integration governance (2026-10-09)
- Adopted [docs/WORKFLOW_POLICY.md](WORKFLOW_POLICY.md) directly on `main` as the binding source-of-truth and PR integration policy; synchronized `AGENTS.md`, `docs/RESEARCH_DIRECTOR.md` and the README. This was a **process/documentation-only correction**, not a scientific result or a code deployment.
- The project owner is **not** a routine PR reviewer. Subsequent research sessions are responsible for review, verification, correction and eligible merges. Agent-led review must not be misrepresented as external peer review; scientific claims and deployments retain stronger evidence/risk gates.
- Default work-in-progress limit: **3 open research/feature PRs**. When the backlog exceeds this, prioritize reviewing and integrating existing work over opening further feature PRs.
- At policy adoption, eight PRs were recorded as open: Ising dependency stack #1 → #3 → #7 → #9 → #10, plus #5 (representation-neutral strategy), #8 (literature review), and #11 (causal pilot). This is a historical snapshot; agents must refresh actual GitHub status each run.
- No Ising PR or other research PR was reviewed/merged by this governance iteration. No experiments were executed. A scheduling prompt may bootstrap this policy, but GitHub remains the binding authority.

## Session coordination implementation (2026-10-10)
- Created persistent `coordination/research-lock` branch, containing `lease.json` initialized `idle`; the operational state is deliberately not committed to `main`.
- Adopted [RESEARCH_LOCK.md](RESEARCH_LOCK.md) as the binding Director lease protocol via `AGENTS.md` / [WORKFLOW_POLICY.md](WORKFLOW_POLICY.md) / [RESEARCH_DIRECTOR.md](RESEARCH_DIRECTOR.md). Research-side mutations require CAS acquisition, ownership verification, periodic heartbeat, owner-checked release and two-hour stale-lease recovery.
- **GitHub connector integration check:** two candidate lease commits derived from the same initial HEAD; the first expected-SHA ref update returned success. The stale contender returned a generic GraphQL error (not a typed concurrency error); rereading the ref confirmed the first candidate remained HEAD. A guarded update then restored `idle` (commit `2a67540b9dd47280b3925b2065c5c858f60c18fd`). This demonstrates observed contention handling, not a proof of universal exclusion under failures.
- **Operational limitation:** enforcement is cooperative; every Director must obey the protocol, and lost leases cannot cancel already-started external work. ChatGPT automation cannot be configured to run every 15 minutes (hourly minimum). This iteration neither changed a ChatGPT task's enabled state nor executed scientific simulations or CI.

## Representation-neutral strategy adopted (proposed 2026-10-09; integrated via PR #5 on 2026-10-10)
- `docs/REPRESENTATION_STRATEGY.md` distinguishes encodability, faithful/economical representation and physical explanation; requires an assumption audit, at least two substantively different model families where comparison is meaningful, null/failure cases and explicit discriminators before model choice.
- Methodology only: no simulation, proof, benchmark, ontology inference or discovery of new mathematics is claimed. Its gates keep cross-family computations **design-only until the Ising calibration gate is met**, which is consistent with the current Phase-0 NO-GO.
- Review correction at integration: the Physics Reports GPT introduction is attributed to M. Plávala (arXiv:2103.07469), not Janotta et al.

## Implemented (repository code on `main`, 2026-10-10)
- 2D ferromagnetic Ising model, periodic lattice, Metropolis updates.
- Autocorrelation-aware chain diagnostics and independent-chain Student-t intervals; zero between-chain variance yields undefined intervals (`stats.py`).
- Exact 4x4 enumeration reference and provenance-checked holdout validator (`exact4.py`); interval-coverage audit (`coverage4.py`); paired burn-in sensitivity (`burnin4.py`).
- Phase-0 diagnostics: finite-size pilot with J=0 null (`finite_size.py`), exact-stationary start comparison (`equilibration4.py`), L16/L32 hot/cold mixing and ESS (`mixing_pilot.py`, `scripts/mixing_diagnostics.py`), interacting 1D Ising null (`ising_1d_control.py`), AR(1) autocorrelation controls.
- CLI seed-collision check and 1e8 spin-proposal default budget before any output (`cli.py`).
- Exact finite-torus energy (Kaufman/Beale) for any M x N periodic lattice (`exact_finite.py`), checked against 4x4 enumeration and an independent transfer matrix; rank-normalized/folded split-R̂, bulk/tail ESS and Geyer per-chain ESS (`convergence.py`, matches ArviZ 1.3.0 to ~1e-12); preregistered L32 critical-mixing gate runner (`critical_gate.py`, manual dispatch only); independent single-cluster Wolff cross-check (`scripts/wolff_crosscheck.py`); preregistered burn-in replication runner with exact Student-t p-values (`burnin_replication.py`, manual dispatch only). Preregistered many-batch coverage gate at L16/L32 with re-analysis from saved raw `.npz` (`coverage_gate.py`, manual dispatch only). Preregistered finite-size gate L = 8…48 with jackknife errors, exponent fits, exact energy/specific-heat checks and non-critical controls (`finite_size_gate.py`, manual dispatch only).
- Heavy fixed-seed pilots run only on manual `workflow_dispatch`; ordinary pushes run pytest, smoke and the exact4 holdout.
- Deterministic seeded CPU experiments with JSON configs.
- CSV measurements and JSON manifest, basic pytest tests, Docker container capped at 0.5 vCPU and 1536 MB.
- Smoke and larger nightly experiment configs; GitHub CI.
- Manual GitHub Actions Lightsail deployment targeting /opt/emergence-lab; deploy workflow checks prerequisites, builds, runs smoke, then installs cron for 02:00 UTC.

## Verified operational status (2026-10-09)
- [Lightsail deployment run 37985438961](https://github.com/shaden7/emergence-lab/actions/runs/37985438961), on commit 1533d6f17bd1b23029f9ae86613db0fc2a240de3, completed **success** at 20:12 UTC. The remote build/smoke step succeeded; it checks smoke manifest and measurements files and only then installs the scheduled 02:00 UTC cron file.
- The server's actual output contents and subsequent cron execution remain **uninspected**. The deployed revision predates all code merged on 2026-10-10 (statistics, exact4, CLI guards); **no redeployment has been performed or reviewed**. `configs/nightly.json` (6.1e7 spin proposals) passes the new CLI budget, so a future deploy would not be blocked by it, but deployment still requires a separate reviewed decision.
- No validated finite-size scaling, Lean integration or autonomous LLM hypothesis generator exists.

## Scientific cautions
Monte Carlo samples are autocorrelated; the initial averages do not demonstrate a phase transition or novel physical findings. The infinite-lattice Ising benchmark critical temperature is 2/log(1+sqrt(2)) in units J=k_B=1.

## Next priority (updated 2026-10-10, after PR #18)
**Superseded 2026-10-10: Phase-0 decision is now GO (scoped, C1–C5), see [PHASE0_DECISION.md](PHASE0_DECISION.md).** Historical text: Phase-0 decision remains **NO-GO**; Phase 1 has not started. Cleared so far: L32/Tc critical mixing (PRs #13/#15), burn-in replication (PR #16), report gate 4 interval coverage (PR #17; **reproduced byte-identically on the GitHub runner**, owner-dispatched run [38042967864](https://github.com/shaden7/emergence-lab/actions/runs/38042967864), `.npz` SHA-256 `97a81cb7…`, Python 3.12.15), and now **report gate 5, finite size** (PR #18: β/ν, γ/ν within statistical error in all five windows; 1/ν passes only via the preregistered tolerance; exact energy/specific heat at L = 8…48 within |z| ≤ 1.35; both non-critical controls rejected). Remaining, in order:
1. ~~**Raw-artifact durability (report gate 6):**~~ **Done 2026-10-10:** verified via PR #20 and archive run 38047147426, release `phase0-evidence-2026-10-10-v1`; see the top entry. Next is the separate reviewed GO/NO-GO record. Original note: Actions artifacts and logs are not reachable from the review environment and expire; the PR #18 `.npz` (SHA-256 `b18423a2…`) exists only in the producing session, the PR #17 `.npz` additionally as a runner artifact of run 38042967864 (finite retention). Decide an archive location (e.g. release assets) as a reviewed change; hash simulation output separately from analytic references. This is the last open Phase-0 gate; after it a reviewed GO/NO-GO decision record is due.
2. Optional later-pass checks of PR #18: (a) manual dispatch of the finite-size-gate CI step on `main` (should reproduce `.npz` SHA-256 `b18423a2…`; `workflow_dispatch` returns 403 for the Director integration, the owner can trigger it); (b) test the correction-to-scaling hypothesis for the 1/ν bias (fit with a correction term or Binder-derivative estimator) on the saved data — exploratory, not a gate.
3. Only after the Ising gate: implement Pilot A per `docs/PILOT_A_CAUSAL_PROPAGATION_PREREGISTRATION.md` as a separate reviewed code PR.
4. Deployment of merged code to Lightsail: only as a separate, reviewed decision with EatSleepFeel impact check.

## Handoff requirements
After each meaningful research iteration, record: question, exact commit and config, computational resource budget, observed results, uncertainty and negative controls, scientifically supported conclusion, limitations, and next experiment. Keep large raw result files in versioned artifact storage rather than bloating Git history.

## Milestone 2: first uncertainty diagnostics (2026-10-09; merged via PR #1, `df5ae735`)

**Research question:** How does temporal autocorrelation reduce the information content of sampled finite Ising chains near the benchmark critical temperature?

**Implementation:** New per-chain integrated-autocorrelation heuristic and effective sample count, adjusted within-chain SEM, and independent-seed Student-t approximate 95% intervals across *chain means* (never naïvely pooled sweeps); outputs measurements.csv, summary.csv and a manifest containing statistical method and caveats. Trapped or short chains report missing diagnostics. Simulation and nightly compute configs are unchanged.

**Controls / falsification criterion:** Synthetic i.i.d. Gaussian versus AR(1) correlated series must show reduced effective count under correlation; constant series must not report false certainty; same simulation seed must return same results; CI/smoke outputs must exist. Statistical confidence is provisional without empirical coverage checks and equilibration tests.

**Evidence (executed locally, not on Lightsail):** 10 pytest tests passed; 12-chain configs/smoke.json run completed and wrote 6 aggregate rows. Config SHA-256 31d500fb653db1368d46364c561c825770faa289a6775529192e5b1cb7ae8b5b, base repository commit 9d541146556e32187812175ea99a41ddf5daaa51, proposed branch research/ising-statistics-m2-20261009, Python 3.13.5, NumPy 2.3.5; local GIT_SHA was unset and therefore null in local manifest. Details: [experimental note](experiments/2026-10-09-ising-uncertainty.md).

**Numerical observation:** At L=16, T=2.269185, each of two independently seeded chains produced 40 measured configurations. Heuristic effective counts for |M| were ~4.56 and ~3.86, implying strong serial dependence for this short run. Between-chain |M| mean ~0.68555 and a very wide unconstrained approximate 95% interval [-0.00436,1.37545]. This is **not** a phase-transition inference or a new physical result.

**Limits and cost:** Only two short-run replicates and 100 burn-in sweeps, no demonstrated equilibration/normality or interval coverage, and potentially underestimated long autocorrelation tails. Local budget 12 chains × 300 sweeps with L=8/16. Nightly budget unchanged: 128 chains with 1000 sweeps, Docker 0.5 CPU/1536 MB and 7200 s script timeout. No remote experiment was started during this iteration.

**Next discriminating experiment:** Pre-register independent holdout seeds, 4–8 chains, longer burn-in and sampling near critical T, compare correlation-window and burn-in sensitivity, then use finite-size scaling and a noninteracting-spin negative control. No fundamental-physics claim is supported by current numbers.

## Validation milestone 3 — finite 4x4 equilibrium reference (2026-10-09; merged via PR #3, `bfcbbe88`)

**Scientific question:** Do the seeded Metropolis equilibrium estimates and the independent-chain uncertainty summaries reproduce an independently calculated finite-system Boltzmann distribution? This is a method-validation question only, not an argument for fundamental physics.

**Independent baseline:** Enumerate all 2^16 = 65,536 spin configurations of a periodic 4x4 Ising lattice. Count disagreeing horizontal/vertical bonds directly from bitstrings, without calling the Monte Carlo energy function, then normalize Boltzmann weights. Exact numerical reference (T, energy per spin, |M|): (1.5, -1.95064256146, 0.98617329782), (2.269185, -1.56562403375, 0.84386054623), (3.5, -0.77615005043, 0.48843718389). These are floating-point evaluations of a finite exhaustive sum, not a newly proved theorem.

**Holdout specification and budget:** configs/exact4_validation.json, with fixed base_seed **2026120101** (different from prior development/pilot seeds), L=4, three temperatures, twelve independent chains per temperature, 800 burn-in sweeps plus 1800 sampled sweeps with a measurement every five sweeps. Total 36 chains, 1,497,600 proposed spin flips, 12,960 recorded measurements. NumPy enumeration requires roughly a few megabytes. Runs in ordinary GitHub CI, without changes to nightly Lightsail jobs or EatSleepFeel.

**Pre-execution anomaly-screen criterion for this holdout:** Recompute the mean and between-chain SEM directly from measurements.csv, compare to summary.csv, and require |chain-mean minus exact reference| <= 3.5 times the between-chain SEM for each of 3 temperatures x 2 observables. Reject missing/duplicate chains or seeds, config/manifest mismatch, zero SEM, and inconsistent summary aggregation. This is an **exploratory** diagnostic (not a calibrated 99.95% test); additionally record whether each reference lies within its reported nominal 95% confidence interval without requiring all six nominal intervals to contain their targets.

**Negative controls and checks:** In tests, the enumeration must approach the binomial independent-spin infinite-temperature mean |M| and the ordered ground-state limit; spin-flip signed magnetization must vanish. Deliberately biased summaries must fail the 3.5-SEM screen; malformed run data must fail validation. Independent enumeration checks both MC energy and magnetization, unlike comparing two implementations of the same estimator.

**Verified CI holdout (2026-10-09 20:33 UTC):** [GitHub Actions run 37987761035](https://github.com/shaden7/emergence-lab/actions/runs/37987761035) completed **success** on code commit **2d605e73900492e09492626e21fc9040ad791ac0** (PR #3 branch stacked on PR #1). The job checked out this exact commit, completed **18 pytest tests**, ran all **36 seeded chains**, wrote three summary rows, passed the exact-reference validator for all six comparisons, and uploaded the `smoke-results` artifact (id 11643658088, including `results/exact4`). The six absolute discrepancies in between-chain SEM units, energy then |M|, were: T=1.5 (0.79282, 0.72759), T=2.269185 (0.35814, 0.30627), T=3.5 (0.31131, 0.19801). The maximum is **0.793 SEM**, below the pre-run anomaly cutoff of 3.5 SEM. Reference values and the new fixed holdout config were committed before the official run. Config SHA-256: **d61c9b45b3629937f30fc9288f75d565ef90d2990a117f826173eda893129c68** (recheck exact hash before editing). GitHub CI uses Python 3.12; package revisions are captured in its install log. This is a **numerical calibration observation**, not a theorem or proof of interval coverage.

**Exploratory local checks:** A local *manually transcribed* Metropolis implementation (not a checked-out repository) had previously been used for 12-chain pilot/development-seed runs with base seeds 2026101001 and 2026110101; discrepancies were below 2.5 between-chain SEM. These were *not* treated as the fixed holdout. The GitHub CI holdout uses base_seed 2026120101. No Lightsail deployment performed.

**Limitations:** Only L=4, three temperatures and a single independent holdout; 3.5-SEM decision is deliberately conservative and cannot prove correct interval coverage or equilibration. The exact 4x4 finite-system reference has no singular phase transition; testing critical universality or fundamental spacetime properties requires different experiments.

**Next action:** Check CI test outcome and the uploaded holdout artifact. If it passes, retain the raw CSV/manifest and compare nominal 95% coverage over multiple distinct seeds, convergence with burn-in, and lattice-size scaling before making statistical claims. Stacked changes require review, then merge PR #1 before PR #2; do not auto-deploy.

## Exact4 provenance hardening (2026-10-09; merged via PR #7, `98bc941b`)

**Question:** Can an otherwise plausible holdout CSV pass finite-4x4 validation after its preregistered RNG seeds or simulator run parameters are substituted?

**Baseline and falsification:** The original validator checked global uniqueness of seeds, record counts, manifest/config SHA and summary agreement, but not the producer-defined mapping (size, temperature, repeat) to individual seeds or per-chain burn/sampling metadata. Require exact seed sets per temperature and configured sweep counts and measurement cardinality; deliberate substitution of one still-unique seed or one runtime field must cause a ValueError.

**Implementation (unmerged branch):** `research/exact4-provenance-review-20261009` extends `src/emergence_lab/exact4.py` with explicit seed-schedule and run-parameter checks, plus five mutation-based negative-control tests in `tests/test_exact4.py`. Proposed commits `5386e87b79af63452ccb187f39889afad8fd2b56`, `461ac3545117be03917e246782238bf6029fc451`. Stacked on PR #3, which remains open and targets PR #1.

**Evidence level (verified):** GitHub Actions [run 37994018946](https://github.com/shaden7/emergence-lab/actions/runs/37994018946) completed **success** for commit `f8c09bc8d88bb9b2d2914a4a3befabcbb73be6ee`: pytest, smoke, exact 4x4 holdout and artifact upload each succeeded. The validation here is software/measurement-consistency evidence, not a new Ising discovery. The earlier PR #3 run does not independently review this change. No new Ising numerical result or scientific theorem is claimed.

**Limits:** The CSV can still be fabricated with matching metadata; validation verifies structural provenance consistency, not cryptographic authenticity or independence of runs. Seed mapping mirrors `cli.py` and therefore shares its rounding/schedule assumptions. Chain autocorrelation/equilibration and interval coverage remain open. Zero extra VM/GPU/API budget; no Lightsail deployment.

**Next step:** Inspect detailed CI logs/artifacts and request code review before merging the stack in order PR #1 -> PR #3 -> PR #7. Then pre-register an independent multi-batch coverage experiment with known exact 4x4 targets, fixed seeds, planned interval coverage and uncertainty; distinguish long-chain Monte Carlo bias from between-batch randomness.

## M4: exact4 interval-coverage pilot (2026-10-09; merged via PR #9, `006fa0ed`)

**Question:** Across *independent* batches of six independent seeded 4x4 Ising chains, how frequently do nominal 95% between-chain Student-t intervals enclose the exact finite-system energy and absolute-magnetization expectations?

**Preregistered protocol:** `configs/exact4_coverage_pilot.json`: temperatures 1.5, 2.269185 and 3.5; 24 batches per temperature; 6 chains per batch; 400 burn sweeps + 800 sample sweeps at interval 5; base seed 2027010101 (disjoint from milestone-3 holdout). Total 432 chains; 8,294,400 single-spin update proposals; 69,120 sampled configurations; capped at 500 chains by implementation. No Lightsail/paid API resources; run the full pilot only on a reviewed, bounded worker with adequate CPU time.

**Observable, controls, falsification:** For each temperature and each observable record 24 coverage indicators and Wilson binomial 95% uncertainty bounds. Exact enumeration is the independent target. Primary exploratory concern: a nominal interval showing very low empirical coverage; do not call 24 batches a precise coverage calibration. At 24 batches, even full observed coverage only bounds the population coverage loosely. Fix seed plan before running; retain *negative* and failed batches. Unit tests cover deterministic seeded short run, Wilson endpoints and rejection of invalid/excessive configs.

**Status:** `src/emergence_lab/coverage4.py`, configuration, tests committed to `research/exact4-coverage-pilot-20261009` (stacked on PR #7). Full configured 432-chain pilot **not executed** in this handoff; no numerical coverage claims. Test/CI result must be separately verified; no deployment.

**Methodological reservations:** Independent random-number seeds make batch Monte Carlo runs pseudorandomly disjoint, not logically independent guarantees. The t intervals are vulnerable to equilibration bias and nonnormal chain means; intervals for energy and magnetization within a batch are correlated. Wilson intervals across batches assume independent Bernoulli coverage events; no multiple-testing correction. A single finite-size target cannot validate critical scaling. The 24-batch pilot is for detecting gross miscalibration, not proving 95% coverage.

**Next action:** Verify CI on new PR, execute reviewed budgeted 432-chain pilot with recorded Python/NumPy and revision, retain machine-readable results, then compare observed undercoverage with burn-in/sampling sensitivity on *fresh* seeds before statistical claims.

### M4 CI execution extension (2026-10-09)

A follow-up change to PR #9 added the **full preregistered 432-chain M4 experiment** as an automated CI step, restricted to the M4 branch and capped at 20 minutes of CI wall-clock time. The step writes `results/exact4_coverage.json`, preserved by the existing upload-artifact action even on test failure. No Lightsail resources are required. The branch-specific CI run [37994539424](https://github.com/shaden7/emergence-lab/actions/runs/37994539424) was **in progress** at handoff; do not infer scientific results or completed execution until logs and uploaded JSON are inspected. Commit at submission: `d4169cffdb87dfd93aebefb5da2e4f27a13b292d`.

**A priori decision:** This is a method-calibration *measurement*, not a confirmation test that must pass. Undercoverage is a negative finding to retain, not grounds to retry with fresh seeds until favorable. The six reported empirical rates share correlations and should not be treated as six independent discoveries. Compare realized intervals to Wilson uncertainty; any inference about actual calibration must assess burn-in sensitivity using nonoverlapping new seeds and may need larger batch counts.

### M4 first fixed-seed coverage observation — measured 2026-10-09

**Execution and traceability:** [CI run 37994539424](https://github.com/shaden7/emergence-lab/actions/runs/37994539424), branch commit `d4169cffdb87dfd93aebefb5da2e4f27a13b292d`, Python 3.12.15 / NumPy 2.5.3 / pytest 9.1.1. All 26 pytest tests, smoke, finite 4x4 holdout and **full M4 432-chain batch experiment** completed successfully. M4 step ran approximately 51 seconds. Raw JSON artifact: [smoke-results #11646079121](https://github.com/shaden7/emergence-lab/actions/runs/37994539424/artifacts/11646079121); includes `results/exact4_coverage.json`; ZIP SHA-256 `8fefb1ceea323e67305a39681c21248927aa9f9e03a2a0cc9b4d581a4f89d08d`.

**Observed nominal 95% coverage (24 batches per temperature and observable):**

| T | Energy covered | |M| covered |
| --- | --- | --- |
| 1.5 | 23/24 = 95.8% (Wilson 95% 79.8–99.3%) | 23/24 = 95.8% (79.8–99.3%) |
| 2.269185 | 23/24 = 95.8% (79.8–99.3%) | 24/24 = 100.0% (86.2–100%) |
| 3.5 | 22/24 = 91.7% (74.2–97.7%) | 22/24 = 91.7% (74.2–97.7%) |

**Interpretation — numerical observation, not proof:** No gross undercoverage appeared in these six *correlated* pilot tallies. They are consistent with nominal coverage but are too imprecise to establish it. Two observables within a batch are not independent. A single fixed-seed experiment cannot establish general reliability; no adjustment for inspecting six diagnostics was applied. Run configurations and seed selection were set before the observed results; no selective rerun should be used to alter this evidence.

**Engineering follow-up:** To avoid repeating the expensive 432-chain pilot on each ordinary push, its CI step is now restricted to explicit `workflow_dispatch` runs of the M4 branch; prior successful run and original artifact remain authoritative. A subsequent CI job may confirm tests but does not constitute a fresh fixed-seed coverage experiment.

**Next discriminating measurement:** Pre-register a **new**, disjoint-seed burn-in sensitivity experiment (e.g. 0/100/400/1600 sweeps, matched chain sampling; fixed compute cap), report both mean bias relative to exact reference and interval coverage, and study whether near-critical uncertainty estimates are robust. Do not interpret the current results as evidence for emergent spacetime.

## Burn-in sensitivity follow-up (2026-10-09; merged via PR #10, `171bab66`)

**Question:** How sensitive are finite-4x4 Ising means and nominal between-chain CI coverage to initial equilibration (burn-in)?

**Design:** Frozen config `configs/exact4_burnin_sensitivity.json`: three temperatures, 10 independent batches of four chains per temperature, same seed within each matched comparison across burn-in arms 0, 100, 400, 1600; 800 sampling sweeps, every fifth sweep. 480 chains, 4 × 10 × 4 × 3 × 800 sampling sweeps plus differing burn-in; budget cap 500 chains; no Lightsail. Paired differences must not be analyzed as independent arms.

**Implementation:** `src/emergence_lab/burnin4.py`, tests and configuration on branch `research/exact4-burnin-sensitivity-20261009` (PR #10). The fixed-seed experiment was executed in CI (below) and re-executed in the 2026-10-10 review. Negative findings must not be discarded.

**Limitations:** With only 10 batches per condition, binomial uncertainty of interval coverage is substantial. Initial states are random spins, and chain mean differences conflate burn-in bias, Monte Carlo noise and trajectory divergence. Distinct seeded pairs do not establish absence of bias. No causality, geometry, or fundamental-physics conclusion follows.

**Next:** Run CI pytest, review the branch and execute bounded experiment as a manually triggered GitHub Actions step, retaining JSON outputs and detailed diagnostics. Report observed biases and failure cases, compare exact reference and independence assumptions. Do not deploy to Lightsail.

### M4 burn-in sensitivity: first fixed-seed numerical observation (2026-10-09)

**Confirmed execution:** [Actions run 37995173975](https://github.com/shaden7/emergence-lab/actions/runs/37995173975), experiment revision `7518f095e4776b3c8a751c354ada320350d80648`. Pytest, smoke, exact4 control and full burn-in experiment all succeeded. Full raw JSON `results/exact4_burnin.json` uploaded in [artifact 11647295336](https://github.com/shaden7/emergence-lab/actions/runs/37995173975/artifacts/11647295336) (ZIP SHA-256 `41392c9ba682c8ce8b331f30b1242179a91756542b56d98090ef473d02b365dd`). The controlled burn-in step ran approximately 45 seconds on GitHub CI; not on Lightsail.

**Observed coverage counts out of 10 batches at each temperature (energy / |M|):**

| Burn sweeps | T=1.5 | T=2.269185 | T=3.5 |
| --- | --- | --- | --- |
| 0 | 9/10, 8/10 | 10/10, 10/10 | 8/10, 10/10 |
| 100 | 9/10, 10/10 | 10/10, 10/10 | 9/10, 10/10 |
| 400 | 10/10, 10/10 | 10/10, 10/10 | 8/10, 10/10 |
| 1600 | 10/10, 10/10 | 8/10, 8/10 | 10/10, 10/10 |

**Critical interpretation:** There is **no monotonic burn-in improvement in the observed coverage counts**. A drop from 10/10 to 8/10 at the benchmark temperature with longer burn-in is a reminder that stochastic batch coverage fluctuates; it is not evidence that longer burn-in is harmful. Ten batches have very broad binomial uncertainty; even 10/10 does not prove calibrated 95% coverage. Matched seed arms are correlated, and 24 coverage metrics were inspected; no independent multiplicity-corrected significance finding or equilibration proof is claimed. The JSON contains per-batch mean deviations and paired differences but these have **not yet been summarized or independently reviewed** in this handoff.

### Later-pass review and paired bias analysis (2026-10-10)

**Review (AI-mediated, non-independent of the project's agents):** seed schedule verified to depend only on (temperature, batch, chain), so arms are genuinely paired and share their random initial state; seeds 2027021001–2027021120 are disjoint from the M4 pilot (2027010101–2027010532) and the exact4 holdout. Added tests for paired-contrast consistency, shared seed schedule across arms (a deliberate seed-offset mutation fails this test), batch-count caveat and rejection of invalid variants/budgets; corrected a caveat that stated 12 instead of the configured 10 batches.

**Reproduction:** local re-execution (Python 3.13.16, NumPy 2.5.3) reproduces all 24 coverage counts above exactly. The CI artifact ZIP could not be downloaded from the review environment, so no byte-level comparison was made.

**Numerical observation (post hoc, exploratory):** treating the 10 disjoint-seed batches as replicates, zero burn-in leaves a bias at T=1.5 in the direction expected from incomplete equilibration (|M| −0.0032 ± 0.0005, p = 0.00014; energy +0.0069 ± 0.0019, p = 0.005). Paired shifts from burn-in 0 to 100 are clearly nonzero at T=1.5 and T=2.269 (e.g. |M| +0.0039 ± 0.0005 at T=1.5, p = 0.00002) and survive a Bonferroni correction over the 18 paired tests; at T=3.5 no shift is resolvable. Binary coverage counts did not reveal this, so coverage tallies alone are a weak equilibration diagnostic at this sample size. One **unresolved anomaly candidate**: burn-in 1600 at T=1.5 shows an energy bias +0.0033 ± 0.0009 (p = 0.005), not surviving correction over 24 bias tests and without a known mechanism; it is not interpreted. Full table and method: [experimental note](experiments/2026-10-10-burnin-paired-analysis.md).

**Next discriminating step (proposed, not executed):** preregister a fresh-seed replication with ≥20 batches at T=1.5 and T=2.269 for burn-in 0, 100 and 1600, with paired shifts as primary outcome, to confirm the zero-burn-in bias and test whether the burn-1600 offset persists.

**Earlier next-step note (2026-10-09, now addressed above):** Inspect the raw paired bias shifts (not merely binary coverage), compute uncertainty from independent paired batches, and contrast longer sampling regimes and an analytically initialized equilibrium baseline where feasible. The run was predeclared, with no selective favorable reruns. The CI experiment step has been restricted to manual dispatch for future reproducibility without repeated load on each PR push.

## Research Director Phase-0 audit and decision (2026-10-09; merged via PR #12, `132369e9`)

**Question and decision:** Are the Monte-Carlo, uncertainty, control and provenance tools reliable enough to begin Phase 1? **NO-GO** on the present evidence. See [full audit and criteria](ISING_CALIBRATION_REPORT.md). The phase remains open; this is a **completed critical assessment**, not a claim that all calibration gates passed.

**Deconfliction:** GitHub PRs #1 → #3 → #7 → #9 → #10 were open and stacked on inspection; none had a recorded approving review. Audit branch `research/phase0-director-audit-20261009` was created from PR #10 SHA `069997129e98ca634e515767355ef1dbaa8dd5ce`; all modifications isolated there. PR #5 representation strategy, #8 literature draft and #11 causal-pilot preregistration remain separate. **No merges, deployments, Lightsail runs, paid services or EatSleepFeel changes.**

**Executed source-data audit:** GitHub Actions ZIPs for [M4 37994539424/artifact 11646079121](https://github.com/shaden7/emergence-lab/actions/runs/37994539424) and [burn-in 37995173975/artifact 11647295336](https://github.com/shaden7/emergence-lab/actions/runs/37995173975) were downloaded and the JSON records read directly, not inferred from PR summaries. Locally recomputed 6 × 24 coverage-cell observations, 24 arm summaries (each 10 batches) and 18 paired burn-in contrasts, including t-95-% uncertainty from independent batches, using `scripts/phase0_artifact_audit.py`. M4 observed counts: 23/24,23/24 at T1.5; 23/24,24/24 at Tc; 22/24,22/24 at T3.5 (E, |M|). At T1.5/zero burn-in: E bias +0.00693 [0.00264,0.01122] and |M| bias −0.00324 [−0.00440,−0.00208]. The 100-vs-0-burn paired contrasts: E −0.008594 ±0.003583, |M| +0.003887 ±0.001109 (95-%-t-halfwidth); 18 contrasts are exploratory and uncorrected. This supports caution about start bias, not an equilibrium proof.

**New experiment implemented and actually run:** `src/emergence_lab/finite_size.py` (checkerboard Metropolis and exact J=0 iid-spin control), `configs/fss_pilot.json`, `tests/test_finite_size.py`; L 8/16/24/32 × T 2.1/2.269185/2.45 × six chains per model; 72 Ising + 72 J=0, 27,648,000 Ising proposed flips. Local Python 3.13.5/NumPy 2.3.5: 3 new pytest checks passed; pilot 5.31 sec wall, 5.25 sec CPU, about 96 MB max resident memory. [CI 37996248059](https://github.com/shaden7/emergence-lab/actions/runs/37996248059), source commit `5d54156e6407a4f61006c28f3cbdef543712cd19`: **success**, including pytest, exact4 reference holdout, bounded pilot and artifact upload; [raw artifact 11646539226](https://github.com/shaden7/emergence-lab/actions/runs/37996248059/artifacts/11646539226), Python 3.12.15/NumPy 2.5.3. **All 144 numerical chain records match the local run exactly**, including seeds and observables. Fixed base seed 2027030001; separate null-model namespace. The null's |m| scales near L^-1 and χ_abs near L^0; Ising gives exploratory effective L slopes for |m| −0.1224 (chain-bootstrap95 [−0.1731,−0.0771]) and χ_abs +1.7141 ([1.2553,2.0721]) at externally known Tc. These are **not** calibrated critical-exponent estimators: bootstrap omits finite-size/systematic bias and only 6 chains/L were used. ν unmeasured.

**Autocorrelation controls executed:** `scripts/autocorr_synthetic_audit.py`, eight independent length-12000 stationary AR(1) traces per φ=0/0.5/0.9/0.98/0.995, exact analytic τ=(1+φ)/(2(1−φ)), fixed seeds 102938–102945. [CI 37996395511](https://github.com/shaden7/emergence-lab/actions/runs/37996395511) **success**, with [raw artifact 11647447009](https://github.com/shaden7/emergence-lab/actions/runs/37996395511/artifacts/11647447009). For φ=.995 true τ=199.5, original heuristic median 171.44 (range ~114.91–318.50), Geyer-like positive pairs median 171.44, block-mean width 500 median 121.28; credible long-tail underestimation/uncertainty risk, not an established universal direction of bias. Constant/short controls were reported undefined. Method does not test equilibration.

**Scientific and engineering restrictions:** Student-t across independent chain means requires mixing and approximate normality; M4 Wilson coverage ranges too wide, 18 paired contrasts unadjusted, small finite lattices and nonlinear χ/Binder estimates carry systematic bias; no dependable ν extraction, no Binder crossings claimed. Original `cli.py` rounds temperatures for seed scheduling and chain-count-only cap does not bound computational work; new finite-size pilot explicitly caps proposals. The downloaded artifact ZIPs have finite GitHub retention, not guaranteed permanent provenance. Independent review and integration remain open.

**Next discriminating experiment (not started):** Reconstruct exact equilibrium-distributed initial spin states for L4; independently contrast stationary, random, ordered-hot/cold starts on fresh fixed seeds over registered time windows, compare bias to exact enumeration and autocorrelation/window diagnostics; then test mixing and finite-size corrections at L16–32. Do not tune on M4 seeds or start Phase 1 before a new evidence gate.

### Additional controlled equilibration experiment (same isolated PR #12, 2026-10-09)

**Question:** Do L4 ensemble observables relax from random/fully ordered starts toward the independently enumerated Boltzmann reference, and what does an **exact stationary-initialized** positive control look like? **Change:** `src/emergence_lab/equilibration4.py`, `tests/test_equilibration4.py`, `configs/equilibration4_pilot.json` and bounded CI command. Commit `bc5bf407764f022465ed1c14e4c2366198cb4e32`, 3 temperatures, 64 distinct seeds per each of 3 starts (random, ordered, exact Boltzmann), snapshots at sweep 0/5/20/100/400; 576 chains/2880 raw records, 3,686,400 attempted random-site Metropolis flips; seed basis 2027040101. Explicit proposal cap 5 million; no Lightsail work.

**Verified execution:** Locally Python 3.13.5/NumPy 2.3.5, 3 new tests passed, 14.68s wall / 14.60s CPU, ~99 MB RSS. [GitHub CI 37996892064](https://github.com/shaden7/emergence-lab/actions/runs/37996892064) success; [raw artifact 11647700495](https://github.com/shaden7/emergence-lab/actions/runs/37996892064/artifacts/11647700495), Python 3.12.15/NumPy 2.5.3. **All 2880 raw numeric records identical** across CI and local; separately enumerated reference floats differ ~2.4e-14, not bitwise identical summaries. At T=1.5 random-start mean E bias vs exact reference at sweeps 0/5/20/100: +1.9741 ±0.0980, +0.3374 ±0.1213, −0.0376 ±0.0240, −0.0103 ±0.0347 (descriptive 95% t halfwidth over independent 64 chains). At Tc random start +1.5187 ±.0905, +.1594 ±.1482, −.0437 ±.1270, +.0188 ±.1301; exact stationary-init Tc zero-sweep −.0555 ±.1186. Initial fully ordered spins have zero within-ensemble variance and degenerate t intervals at sweep zero—**not statistical precision**.

**Critical limitations:** Intervals at 90 overlapping time/start/temperature/observable cells are not multiple-comparison corrected; correlated snapshot times, one occasional stationary-reference miss at Tc sweep400, and small finite-L size prohibit proof of detailed balance, convergence bounds or correct L16–32 sampling. Exact Boltzmann initialization is a constructed L4 positive control, not emergent physics. See `docs/ISING_CALIBRATION_REPORT.md` section F. **NO-GO remains**; next is independent L16/32 mixing/ESS/block-length diagnostic and review before merging. Draft PR #12 targets #10; no concurrent writes/merges into base.

### Director deepening: actual L16–32 ESS failure, analytical interacting null, source fixes (2026-10-09)

**Question:** Does agreement of L16/32 final hot/cold observables conceal insufficient effective sample sizes? Does the analysis distinguish 2D scaling not only from J=0 but also from an **interacting** control without finite-temperature criticality? See full measurements and critical caveats in `docs/ISING_CALIBRATION_REPORT.md` Sections G–I.

**L16/32 experiment** `src/emergence_lab/mixing_pilot.py` + `configs/mixing_pilot.json` (revision `e8ae9eb18ced369489cbb629fcb090f8fac2295e`): L16/32, T2.1/Tc/2.45, 12 independent hot/random and 12 ordered starts per size/temperature, 1800 sweeps / measurement every 5, all 360 per-chain samples retained, **144 chains / 165,888,000 attempted flips / 103,680 raw energy and absolute-magnetization values**, 3000 independent-chain bootstrap replicates. Local ~20.79s/~107 MB. [GitHub CI 37997377758](https://github.com/shaden7/emergence-lab/actions/runs/37997377758) **success**, [raw artifact 11648100844](https://github.com/shaden7/emergence-lab/actions/runs/37997377758/artifacts/11648100844), Python3.12.15/NumPy2.5.3. **103680/103680 raw scalar samples exactly match** local NumPy2.3.5 execution; aggregate τ floating difference ≤1e−12.

**Quantified failure:** At **Tc/L32**, |m| median τ=3.781 sampled intervals (each 5 sweeps), median ESS=23.9 of 180 samples, min ESS=4.16; **12/24** independently seeded chains had ESS<25. For energy at Tc/L32, median τ=2.216, min ESS=11.78, **4/24** chains had ESS<25. The controlled rule in source required both bootstrap hot-vs-cold mean differences within ±0.08 (|m|) / ±0.12 (E) and ESS≥25 for every chain: although **12/12** mean-difference intervals met the first criterion, **5/12** size/temperature/observable groups failed ESS and the rule was **False**. Gate is exploratory/non-universal and was not independently preregistered before first local run. A single Tc/L32 chain had τ_last=21.61 by original heuristic vs τ_batch20=7.14, showing method/win-size sensitivity. `scripts/mixing_diagnostics.py` independently recomputed **classic unranked** split Rhat: **1.0402** for |m| and **1.0137** for E at Tc/L32, with synthetic adversarial scale/location controls. No proof of mixing/non-mixing. The initial six-chain FSS exponent slopes are **not quantitatively reliable**.

**Actual source hardening on isolated PR #12:** `src/emergence_lab/cli.py` now validates planned seeds and **100 million attempted-spin default budget** before creating output, while preserving legacy L4 seeds; detects rounded-temperature collisions (e.g. 2.269180 vs 2.269190) and size/T aliases. `src/emergence_lab/stats.py` returns **undefined SEM/CI** for exactly zero variance between independent chains rather than artificially perfect precision. `src/emergence_lab/coverage4.py` counts missing intervals as **non-coverage** and records `interval_defined=false`. Added mutation/regression tests, CI successful [37997530526](https://github.com/shaden7/emergence-lab/actions/runs/37997530526), [37997611607](https://github.com/shaden7/emergence-lab/actions/runs/37997611607). All changes are unmerged; historical M4 data unchanged.

**Second negative model:** `src/emergence_lab/ising_1d_control.py` and `configs/ising_1d_control.json`, revision `71f0f3c77e3006e54ee42a1f142335bb9d5c58a0`: interacting 1D periodic nearest-neighbor ferromagnet with **no T>0 critical point**. The exact finite-L energy follows `Z_L=(2cosh(1/T))^L+(2sinh(1/T))^L`; independently checked by direct L8 enumeration. **96 chains, L8/16/24/32, T1.5/Tc2D/3.5, 8 reps, 300 burn+700 sample sweeps, 1,920,000 flips**, local 4.58s/~96MB. [GitHub CI 37998097492](https://github.com/shaden7/emergence-lab/actions/runs/37998097492) **success**, [raw artifact 11648136813](https://github.com/shaden7/emergence-lab/actions/runs/37998097492/artifacts/11648136813): 96/96 raw chain records and all 12 summaries identical to local. At 2D-Tc, 1D Binder U4 L8→L32 falls **0.419→0.029** and χ_abs stays ~0.28–0.39, distinguishing from 2D near Tc (U4 ~0.61, χ_abs increasing with L). This is an expected *control* under known 1D theory, **not emergent geometry**.

**Preserved anomaly and adaptive investigation:** At T3.5 the first 1D run's four L-energy means were all below exact values, with |difference|/between-chain SEM **1.721/1.675/2.734/1.620**. Do not discard or over-interpret uncorrected multiple comparisons. After seeing the discrepancy, an explicitly **adaptive**, distinct-seed longer-chain run was specified (`configs/ising_1d_anomaly_followup.json`; T3.5, 4 L, 8 chains, 1000 burn+10000 sample, 7,040,000 flips; new seed base 2099990101; local 14.97s): signed standardized energy differences approximately **−0.431/−1.943/+0.427/−0.431**. Not a preregistered confirmation; retain both raw experiments. [CI run 37998319268](https://github.com/shaden7/emergence-lab/actions/runs/37998319268) **success** on exact code commit `4f5c434506b9517e8774d3cd35275aaa6df355da`, [raw artifact **11648032310**](https://github.com/shaden7/emergence-lab/actions/runs/37998319268/artifacts/11648032310). All 32 per-chain records and four summary cells match the local run exactly. This is an **adaptive exploratory** replication, not a prospectively independent validation.

**Provenance:** New finite-size/AR1/L4-equilibration/1D/mixing scripts now record Python/NumPy versions and `GIT_SHA` from bounded GitHub CI in result JSON; scripts retain full raw controls and exact seed configurations. Historical Actions artifacts still have finite retention; long-term storage is an open requirement.

**Decision remains NO-GO.** A true next calibration gate needs longer independently seeded L32 trajectories at Tc, robust autocorrelation/window estimates, a modern rank-normalized folded convergence diagnostic, separated warmup & sampling, narrower new-seed coverage uncertainty, quantitative finite-size corrections, reviewed stacked merge #1→#3→#7→#9→#10→#12. **Do not start Phase 1**, deploy to Lightsail, or claim fundamental-physics discoveries.

### CI-cost containment and final review handoff (2026-10-09)

Completed bounded pilots were run successfully and primary artifact IDs/code revisions are documented above. New longer runs must not be triggered by routine documentation pushes: commit `ac9ccc055473b073aeebc639e13c80a7d09f9ddb` changes the combined phase-0 pilot workflow to **manual `workflow_dispatch` only**, on the isolated audit branch or after reviewed merge on `main`. Standard `pytest`, smoke and exact4 control remain in push/PR CI; M4/Burn-in original manual runs retain their own specific branch gates. GitHub Actions runner `timeout-minutes: 5`, `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`; **no Lightsail/EatSleepFeel interaction**.

**Review tasks, not automatically merged:** human code/methodology review for PRs #1, #3, #7, #9, #10, then draft PR [#12](https://github.com/shaden7/emergence-lab/pull/12), preserving the actual stack; verify full tests on resolved combined main, archive raw JSON durably, repeat L32 critical-T long-chain/warmup separated validation on fresh seeds and the new-seed CI-coverage protocol before choosing GO. Source baseline remains representation-neutral (#5) and literature draft (#8) open. **Decision NO-GO.**

### Durable artifact integrity register and final status (2026-10-09)

[Checksum registry](experiments/phase0-artifact-checksums-20261009.json) records **nine** actually downloaded source JSONs: CI run, Actions artifact ID, pinned code SHA, ZIP member name, and SHA-256 of extracted JSON. The JSON registry is versioned in GitHub; it is **not a durable copy of the raw source data**. The latter must be archived separately before Actions expiration for full long-term provenance. No paid service or new resource was created.

**Last known consolidated decision:** **NO-GO**; Ising calibration **not** declared complete. The draft review branch [PR #12](https://github.com/shaden7/emergence-lab/pull/12) contains source, configs, tests, null controls, all measured uncertainties, quantitative L32 ESS failures, report and research-state updates. PRs #1/#3/#7/#9/#10/#12 require human review in dependency order; no automatic merges on CI alone. Next essential research gate is independent longer critical-L32 and interval-coverage confirmation with preregistered controls and trustworthy ESS.

### Later-pass review and integration status of PR #12 (2026-10-10)

**Status correction:** the 2026-10-09 text above records PRs #1 → #10 as open and asks for human review. Since then PRs #1, #3, #7, #9 and #10 were merged by Director sessions, and `docs/WORKFLOW_POLICY.md` assigns routine review and merge to agents; no human review is required. The historical text is kept unchanged as an audit trail.

**Review (AI-mediated, not independent external review):** core code changes checked — `cli.py` keeps the legacy seed formula but now rejects seed collisions and plans above 100 million spin proposals before writing output (`configs/nightly.json` at 6.1·10⁷ proposals stays within the limit, so the Lightsail cron configuration is unaffected); `stats.py` returns undefined intervals for zero between-chain variance; `coverage4.py` counts undefined intervals as non-covered. New CI steps run only on manual `workflow_dispatch`.

**Independent re-execution (Python 3.13.16, NumPy 2.5.3) on the branch merged with `main`:** all seven pilot commands completed in ≈100 s single-core. Headline values reproduce exactly: L32/Tc |m| median ESS 23.88 and minimum 4.16, prospective gate `False`; exploratory log–log slopes at Tc −0.1224 (|m|) and 1.7141 (χ_abs); 1D control Binder at the 2D Tc 0.419 / 0.177 / 0.110 / 0.029 for L = 8 / 16 / 24 / 32. The burn-in re-run output does not match the registered artifact SHA-256 byte-for-byte (cause not determinable without the artifact; all compared statistics agree to the reported precision).

**Evidence levels after integration:** exact Tc and exponents are *known theory*; slopes, ESS and Binder values are *numerical observations*; agreement of slopes with β/ν = 1/8 and γ/ν = 7/4 is *not* a validated exponent measurement; the NO-GO is a *methodological decision* about tool readiness, not a physics result. No theorem is claimed.

## Interrupted-session recovery protocol (2026-10-10)
- Added an explicit recovery audit to `docs/RESEARCH_LOCK.md` and the `docs/WORKFLOW_POLICY.md` Director cycle. After acquiring a new lease, a Director responding to an interrupted run checks relevant PR/branch heads, unfinished GitHub Actions jobs, logs, artifacts and partially integrated results **before** launching duplicate work.
- An `idle` lease is not proof a ChatGPT session or GitHub Actions experiment finished; an expired lease cannot stop external jobs. Missing run status/artifacts remain unknown, not successes. Findings go to existing PR/issue or research-state handoff, avoiding extra feature PRs.
- Integration: process-only documentation commits `e744d093d2dedcd816c0ab8129f1796e68dcfc04` and `69206ab0c42f11b9035a35189f49448bf29ad58e`. No scientific experiment, CI run, deployment or new liveness-monitor service was performed.

## Director integration session (2026-10-10, lease `rd-claude-20261010T064854Z-cf5a9c`)

**Question:** Which open PRs satisfy the objective merge gates, and do their scientific claims survive a later-pass check?

**Recovery audit:** previous lease released cleanly by `rd-recovery-dp1wi9k080g`; no queued or running workflow; `main` green at `e16d6643`. Nothing incomplete found besides stale "proposed" labels in this file (now corrected).

**Integrated (all with expected-head-SHA guard, exact-head CI success, review comment on the PR):**

| PR | Content | Merge commit | Review decision |
| --- | --- | --- | --- |
| #10 | paired burn-in sensitivity (+ added pairing tests, caveat fix, paired analysis) | `171bab66e33d9f93178d8f496fa795be56b82b5a` | PASS |
| #12 | Phase-0 audit, null controls, L32 ESS failure, CLI/stat fixes, NO-GO | `132369e96ed8ed5a4749704ca62ed69cf874dea0` | PASS |
| #5 | representation-neutral strategy (+ citation correction) | `0b2833399f0edd582ee0ae40fcbcca60c49e352b` | PASS |
| #11 | Pilot A preregistration (not executed) | `75b9def47d4ecec4713fadf4a5af4d6b8ee3dafc` | PASS |
| #8 | literature review for Issue #6 | `eaff96605678eb9cb86aa1569bc0fa912f74f4f7` | PASS |

No research PRs remain open. Reviews are AI-mediated later-pass checks, not independent external review.

**Actually executed in this session (local, Python 3.13.16 / NumPy 2.5.3, single core):** full pytest (57 passed on `main`); full re-execution of the burn-in experiment (≈62 s) and all seven Phase-0 pilot commands (≈100 s). No GitHub-hosted experiment was dispatched, nothing ran on Lightsail.

**Evidence, by level**
- *Known mathematics / theory (not ours):* exact Tc and Ising exponents; d'Alembert, heat-kernel and quantum-walk reference solutions used in Pilot A (numerically re-evaluated for the registered far-witnesses).
- *Numerical observations (reproduced):* burn-in coverage table (24/24 counts identical); L32/Tc |m| median ESS 23.88, min 4.16, gate failed; Tc log–log slopes −0.1224 (|m|) and 1.7141 (χ_abs); 1D-null Binder 0.419 → 0.029 (L8 → L32).
- *Numerical observations (new, post hoc, exploratory):* zero burn-in biases T=1.5 means (|M| −0.0032 ± 0.0005, p = 0.00014); paired 0→100 shifts at T=1.5 and 2.269 survive Bonferroni; binary coverage counts did not detect this. Details: [experimental note](experiments/2026-10-10-burnin-paired-analysis.md).
- *Hypotheses / open anomalies:* burn-1600 energy offset at T=1.5 (+0.0033 ± 0.0009, p = 0.005, not surviving correction) is unexplained and not interpreted; whether the slopes reflect true exponents is untested.
- *Proofs:* none produced. The Lean statement in Pilot A is a specification only.
- *Methodological decision:* Phase-0 NO-GO stands.

**Limitations and honest gaps**
- GitHub Actions artifacts could not be downloaded from the review environment (egress policy). Registered SHA-256 digests were therefore not verified directly; a local burn-in re-run does not match its registered digest byte-for-byte although all compared statistics agree (likely floating-point ULP differences; not confirmed).
- Literature references were spot-checked, not exhaustively resolved; one misattribution was corrected (Plávala, PR #5); one link (PMC) was unverifiable behind a CAPTCHA.
- Every push to `coordination/research-lock` triggers the full CI workflow (observed runs on lease commits). Harmless but wasteful; restricting the workflow's push trigger is a proposed, unimplemented change.

**Deployment status:** unchanged; no deployment performed or requested.

**Open blockers:** L32 critical-mixing gate (scientific); deployment decision for merged code (operational, needs separate review).

**Next single informative step:** preregister the L32 critical-mixing holdout (priority 1 above).

## Director session: L32 critical-mixing gate (2026-10-10, lease `rd-claude-20261010T073142Z-d6f71d`)

**Question:** With separated warmup, longer chains and modern diagnostics, are checkerboard-Metropolis estimates and their uncertainty statements trustworthy at L = 32, T = 2.269185 (the Phase-0 blocker)?

**Recovery audit:** previous lease released cleanly by `rd-claude-20261010T064854Z-cf5a9c`; no open PRs, no queued/running workflows; `main` green at `da3e900`. Nothing incomplete.

**Integrated (expected-head-SHA guard, exact-head CI success, review comment on the PR):**

| PR | Content | Merge commit | Review decision |
| --- | --- | --- | --- |
| #14 | lock branch holds only `lease.json`; `push.branches-ignore` for it | `20603ea80a2ba89e4390f7fc58a5db6f27c22288` | PASS |
| #13 | L32 gate: preregistration, exact finite-L energy, rank-normalized diagnostics, holdout result | `effba3e9d9ad68956623a6f21f9f14ca93f2bf23` | PASS |

Reviews are AI-mediated self-reviews by the producing session, not independent review; a later-pass challenge of PR #13 by another session is invited.

**Design:** preregistration committed in `ab67cdc` **before** any holdout draw; 32 chains (16 random, 16 ordered starts), seeds 2028010001–016 / 2028011001–016, 5,000 warmup + 40,000 sampling sweeps, thinning 4; 1.47·10⁹ attempted flips. Criteria G1–G6 (R̂ < 1.01; bulk/tail ESS ≥ 400; per-chain ESS ≥ 100; hot/cold |z| ≤ 3; pooled E vs exact |z| ≤ 3 with CI containment; ≥ 27/32 per-chain intervals covering exact E) plus a prespecified power control (first 1,800 sweeps must fail G3). Disclosed sizing pilot on disjoint seeds chose only the run length.

**Actually executed:** local, Python 3.13.16 / NumPy 2.5.3, 2 processes, 78 s; and on GitHub's runner ([run 38035618292](https://github.com/shaden7/emergence-lab/actions/runs/38035618292), Python 3.12.15 / NumPy 2.5.3). Raw data SHA-256 `57ae4ea037e7f16402d3f0f41645f8f357cd4b09ab11c76648338a9b75bf47a2` **identical in both**. Full tests: 107 passed locally; CI green on every pushed head.

**Evidence, by level**
- *Known mathematics (not ours):* Kaufman's exact finite-torus partition function; E₃₂(2.269185) = −1.4336590464244536. Our implementation agrees with enumeration and transfer matrix to ≈ 1e-13.
- *Numerical observations:* **gate PASS on all ten checks** — E pooled −1.43386 ± 0.00045 (z = −0.46 vs exact), 30/32 per-chain intervals cover exact E, max R̂ 1.0007 (E) / 1.0014 (|m|), min per-chain ESS 718 (E) / 284 (|m|) of 10,000 draws, hot−cold z −0.76 / 0.64. Median per-chain τ ≈ 36 sweeps (E), ≈ 85 sweeps (|m|) in the 1 + 2Σρ convention. Power control **failed G3 and G1 as prespecified** (min ESS 26.8 / 8.3; R̂ 1.017 / 1.032), so the PR #12 short-window design is again shown to be inadequate on fresh seeds; its heuristic τ_int ≈ 19 sweeps for |m| is about half the τ_int ≈ 42 sweeps measured here. G5/G6 also passed on the short window, so energy coverage alone would not have caught it.
- *Hypotheses:* none new; whether other L/T and the random-site sampler behave similarly is untested.
- *Proofs:* none.
- *Methodological decision:* L32/Tc mixing blocker cleared for this sampler/budget; **Phase-0 NO-GO stands** pending report gates 4, 5, 6 and the burn-in replication.

**Process findings**
- Root cause of CI runs on every lease commit: push workflows are read from the pushed commit, and the lock branch carried a stale copy of `ci.yml` (lease-only commit `5d61fa7` triggered no run; full-tree commits did). Fixed by PR #14; the release commit of this session prunes the lock tree to `lease.json`.
- Disclosure: this session's acquire commit `5d61fa7` unintentionally used a lease-only tree (deviation from step 4 as then written); the next heartbeat restored the full tree. CAS ownership was unaffected.
- The review integration cannot dispatch workflows (HTTP 403) or read job logs/artifacts (blob storage blocked). Check annotations via the REST API are a working evidence channel and are now emitted by the gate step.

**Deployment status:** unchanged; nothing deployed, nothing run on Lightsail, no paid APIs.

**Open blockers:** report gates 4/5/6 and burn-in replication (scientific); artifact archival location (operational, needs a reviewed decision); deployment decision for merged code (operational).

**Next single informative step:** preregister the burn-in replication (priority 1 above) — or, if a session prefers the larger lever, the many-batch coverage study, now possible at L ≥ 8 thanks to the exact finite-L energy.


## Director session: PR #13 later-pass review and burn-in replication (2026-10-10, lease `rd-claude-20261010T081233Z-2bca3d`)

**Questions:** (1) Does the L32 critical-mixing gate (PR #13, self-reviewed by its producer) survive a second session's challenge? (2) Do the post hoc burn-in findings of the PR #10 analysis replicate on fresh seeds (report priority 1)?

**Recovery audit:** previous lease released cleanly by `rd-claude-20261010T073142Z-d6f71d` (lock tree pruned to `lease.json`); no open PRs; no queued/running workflows; `main` green at `06705ef`. Nothing incomplete. Lease commits of this session triggered no CI run (PR #14 fix confirmed in practice).

**Integrated (expected-head-SHA guard, exact-head CI success, review comment on the PR):**

| PR | Content | Merge commit | Review decision |
| --- | --- | --- | --- |
| #15 | later-pass review of #13; independent Wolff cross-check | `ba78b24bc594d5452fb60eb431a5ae8f13eaf1eb` | PASS (also recorded on #13 as "PASS confirmed") |
| #16 | preregistered fresh-seed burn-in replication | `5e52ff17b35a3b80f532f0eac853c052711c0d05` | PASS |

Reviews are AI-mediated; #15 is a second-session review of #13, #16 is a producer self-review (a later-pass challenge is invited).

**Actually executed:** full pytest (120 passed, Python 3.13.16 / NumPy 2.5.3); L32 gate re-run (raw `.npz` SHA-256 `57ae4ea0…` byte-identical, third execution); Wolff cross-check (16 chains, 188 s); burn-in replication locally (50 s) and twice on the GitHub runner ([38037948647](https://github.com/shaden7/emergence-lab/actions/runs/38037948647) on the preregistration commit `ad3bc54`, [38038206636](https://github.com/shaden7/emergence-lab/actions/runs/38038206636)). Nothing ran on Lightsail.

**Evidence, by level**
- *Known mathematics (not ours):* Kaufman's finite-torus partition function, now also checked against an independent transfer matrix on 32 × 6/9/10 tori (≤ 1.8e-12) and Z(M,N) = Z(N,M); exact 4 × 4 enumeration.
- *Numerical observations:*
  - L32/Tc, independent Wolff sampler vs checkerboard gate: E −1.433404 ± 0.000284 vs −1.433862 ± 0.000446 (z +0.87; Wolff vs exact z +0.90); |m| 0.653710 ± 0.000439 vs 0.655549 ± 0.001235 (z −1.40). Rule |z| ≤ 3 fixed before the run. [Review record](experiments/2026-10-10-l32-gate-later-pass-review.md).
  - Burn-in replication (20 batches, seeds 2029061001–160, Bonferroni α = 0.00714): **replicated** P1 zero-burn |M| bias at T = 1.5 (−0.00381 ± 0.00049), P2 energy bias (+0.00826 ± 0.00134), P3/P4 paired 0 → 100 shifts at T = 1.5 (E −0.00840 ± 0.00089, |M| +0.00381 ± 0.00036). **Not replicated:** P5/P6 shifts at Tc (−0.00619 ± 0.00296, p = 0.050; +0.00368 ± 0.00135, p = 0.013 — same direction, below threshold); P7 burn-1600 energy anomaly (+0.00017 ± 0.00144; marginal, CI upper +0.00319 vs original +0.0033). [Result note](experiments/2026-10-10-burnin-replication.md).
  - Byte-level reproduction localized: Monte-Carlo output identical local vs runner; only exact-enumeration reference floats differ at ULP level.
- *Hypotheses:* a burn-in bias of order 0.005 at Tc on 4 × 4 (unresolved, not refuted); the earlier unexplained burn-in byte mismatch has the same reference-float cause (plausible, not verified).
- *Proofs:* none.
- *Methodological decision:* report priority 1 completed; **Phase-0 NO-GO stands** (coverage gate 4, finite-size gate 5, archival gate 6 open).

**Limitations / counterarguments:** all reviews by the same model family; prospective power for P5–P7 was overestimated (scaled from noisy 10-batch SEs) — the replication SEs were 1.6–2.3× larger than predicted; 4 × 4 burn-in facts do not transfer to larger L; Wolff and checkerboard share lattice conventions and the PCG64 generator.

**Deployment status:** unchanged; nothing deployed, no Lightsail runs, no paid APIs, EatSleepFeel untouched.

**Open blockers:** coverage gate 4 and finite-size gate 5 (scientific); artifact archival location (operational, needs a reviewed decision); deployment of merged code (operational, separate reviewed decision).

**Next single informative step:** preregister the many-batch coverage study (gate 4) at L = 16 and 32 near Tc using the exact finite-L energy, sized from the measured τ and with a pilot-variance allowance (lesson from P5–P7).

## Director session: many-batch coverage gate, report gate 4 (2026-10-10, lease `rd-claude-20261010T085643Z-4977d0`)

**Question:** do the project's nominal 95 % 4-chain Student-t intervals for the energy per spin cover the exact finite-torus value at close to the nominal rate at L = 16 and 32, T = 2.269185 (report gate 4)?

**Recovery audit:** previous lease released cleanly by `rd-claude-20261010T081233Z-2bca3d`; no open PRs; no queued/running workflows; `main` green at `8b8bef4`. Nothing incomplete.

**Work (PR #17, merged as `8954b3de870a7134553a8bb44b5302c2dd05ae47` with expected-head guard `378d386`; review record on the PR):** preregistration, config, runner and tests committed first (`8440df2`), then the holdout simulated locally (3,200 chains, 8.19e9 flips, ≈ 690 s on 2 workers, Python 3.13.16 / NumPy 2.5.3). Two disclosed analysis-only deviations (SciPy import removed; JSON serialization fix with re-analysis of the saved `.npz`; six chains re-simulated bit-identically). PR #17. Runner execution not possible (`workflow_dispatch` 403). Nothing on Lightsail.

**Evidence, by level**
- *Known mathematics (not ours):* Kaufman/Beale exact finite-torus energy (references E₁₆, E₃₂).
- *Numerical observations* ([result note](experiments/2026-10-10-coverage-gate.md)): coverage 379/400 (L16, Wilson [0.921, 0.965]) and 381/400 (L32, [0.927, 0.969]) → **gate 4 PASS** by the preregistered rule; pooled energy bias z = +0.40 / −1.39 (resolution ≈ 3e-4); power control (first 40 sweeps, no warmup) 314/400 and 48/400, failing as predicted; per-chain Geyer-ESS intervals 0.951 (L16) but **0.903 [0.888, 0.917] at L32** (750 draws).
- *Hypotheses:* Geyer τ is underestimated for some short chains near Tc at L32 (untested).
- *Proofs:* none.
- *Methodological decision:* report gate 4 met for E at this scope; **Phase-0 NO-GO stands** (gates 5 and 6 open).

**Limitations:** energy-only reference; one T, one sampler, random starts; one execution environment; self-review by the producing session (later-pass challenge invited); raw `.npz` not archived.

**Next single informative step:** preregister the finite-size gate 5 study (see Next priority 1).

## Director session: finite-size gate, report gate 5 (2026-10-10, lease `rd-claude-20261010T095628Z-d3ba3e`)

**Question:** does the sampler-plus-analysis pipeline at L = 8…48, T ≈ Tc reproduce exact finite-torus energy and specific heat, recover the known exponents β/ν, γ/ν, 1/ν to a stated accuracy stable across fit windows, and reject non-critical controls by the same rule (report gate 5)?

**Recovery audit:** previous lease released cleanly by `rd-claude-20261010T085643Z-4977d0`; no open PRs; `main` green at `71dce9b`. One `workflow_dispatch` run on the merged PR #17 head (`378d386`), started 09:53 UTC after that release (owner-triggered; Directors get 403), was in progress and was left alone; it completed **success** and reproduced the gate-4 `.npz` digest byte-identically (see Next priority). Nothing incomplete.

**Work (PR #18):** preregistration, config, runner, tests and a manual-dispatch CI step committed first (`7005c0f`); a seed collision between the main L48 and off-critical L8 blocks was caught by the new test **before** that commit and fixed. Holdout run locally (Python 3.13.16 / NumPy 2.5.3, 2 workers, 713 s, 5.69e9 flips); no deviations. Runner execution not possible (`workflow_dispatch` 403). Nothing on Lightsail.

**Evidence, by level**
- *Known mathematics (not ours):* exact 2D Ising exponents; Kaufman finite-torus energy and its numerical T-derivative; U* = 0.61069 (Salas & Sokal 2000, cited).
- *Numerical observations* ([result note](experiments/2026-10-10-finite-size-gate.md), raw `.npz` SHA-256 `b18423a20e428583a493e45ff24146a5b0dd5592c6b8654772aecd8914cc2287`): **gate 5 PASS, 65/65 checks.** Primary window {12…48}: β/ν = 0.1256 ± 0.0021, γ/ν = 1.7499 ± 0.0030, 1/ν = 1.061 ± 0.011. β/ν and γ/ν within |z| ≤ 2.4 of the exact values without tolerance in all five windows; **1/ν is 1.04–1.08, significantly above 1 (z up to 9.9) and passes only through δ = 0.08**, the excess shrinking with L_min. Energy and specific heat vs exact at every L within |z| ≤ 1.35; max R̂ 1.0021; min ESS 8,291; hot/cold |z| ≤ 0.90; τ₄₈(|m|) ≈ 197 sweeps. Controls T = 2.6 and J = 0 give β/ν ≈ 1.0, γ/ν ≈ 0.13 / 0.01 and are rejected. Binder U(48) = 0.6101 ± 0.0014.
- *Hypotheses:* the 1/ν excess is a correction-to-scaling effect of the ∂ln⟨|m|⟩/∂K estimator (untested).
- *Proofs:* none.
- *Methodological decision:* report gate 5 met at the preregistered accuracy; **Phase-0 NO-GO stands** (gate 6 open).

**Limitations:** fits without correction terms; one sampler, T and lattice; one execution environment; self-review by the producing session (later-pass challenge invited); raw `.npz` not archived.

**Deployment status:** unchanged; nothing deployed, no Lightsail runs, no paid APIs, EatSleepFeel untouched.

**Next single informative step:** decide and implement the raw-artifact archive (report gate 6, Next priority 1) as a reviewed change, then write the Phase-0 GO/NO-GO decision record.
