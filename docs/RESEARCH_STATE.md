# Research state

Curated summary of the verified, integrated state on `main` ([WORKFLOW_POLICY.md](WORKFLOW_POLICY.md)). This file holds the **Current state** section and the five most recent session handoffs. Older handoffs are archived verbatim, newest first, in [RESEARCH_STATE_ARCHIVE.md](RESEARCH_STATE_ARCHIVE.md); links into earlier entries resolve there.

## Current state (2026-12-14, 10:13 UTC)

**Main:** aae7a45 (PR #146 merged after later-pass review PASS, [record](https://github.com/shaden7/emergence-lab/pull/146#issuecomment-7692626161)) plus handoff commits. **Open PRs:** #147 (E6 preregistration draft, not reviewed). **Open issue:** #37.

**Active milestone, Issue #37 (decision due 2027-03-31): UNDECIDABLE.** Question: is short-scale dimensional reduction robust across substantively different model classes and independently calibrated observables? See [research-plan.md](research-plan.md).
- **Type-II UIPT arm.** Lazy exact local peeling at R_sample ≤ 20 is the frozen design sampler (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`). R = 24 was not reached under the caps then in use (PRs #112–#113). Non-gated pilot (PR #126): d_s feasible; d_H feasible only through length-2 IR windows. No R target-scale statement yet.
- **Causal-set arm (2+1 D Poisson slab, ESV spatial construction, minimal-element antichain).** E1 (PR #131): zero-volume degeneracy, gate 1 not passed. E2 (PR #137): CONVENTION-SENSITIVE. E3 (PR #139, reviewed): VERTEX-BELOW. E4 (PR #141, reviewed): INCONCLUSIVE (Δ_P at the band edge).
- **E5 (PR #144, reviewed PASS; run 49162314862): transport = INCONCLUSIVE, hops = INCONCLUSIVE** (reviewed numerical observation). R_T 0.997 [0.961, 1.017]; R_H 0.972 [0.948, 0.986]. κ₂₄ is not admissible for gate 1. Descriptive: at matched x = s/ℓ, ℓ = 24 and ℓ = 32 agree within 0.005, and d/s falls with x (0.88 → 0.83 over x 0.5–2.5). Review §10a: hop number and x are confounded, and the cutoff axis does not isolate the edge spread. E6 design note merged (PR #145, review PASS). Review §7 adds three binding prereg inputs: keep L/ℓ fixed between fit and held-out-x arms, define x per pair, and do not fit on hop-conditioned curves. Option A is recommended.
- **E6 option A (PR #146, merged, review PASS).** The memory-lean exact witness path (`causal_set_lean`) is byte-identical to the dense path: in the tests, at E5 fit size, and in the reviewer's adversarial cases (thin slab, lattice with null pairs, pairs at s = 2T ± ε). Binding notes for E6: a pair skipped by the s < 2T cut means "no common future"; `max_separation` = 2 × the sampled T; the graph stage must be probed.
- **E6 preregistration draft (PR #147, head 5dc8e6f, CI success, unreviewed, `PREREGISTERED = False`).**
  - Arms: fit, heldout and transport (ℓ 24, 24, 32; namespaces 12, 13, 14), all at L = 5.5ℓ.
  - Analysis: per-pair fine x bins; fit d/s = μ + c/x on x ∈ [0.5, 2.5); P1/P2 within-replicate contrasts m(3,4) − m(1,2) (±0.005); P3 level ratio (±0.02).
  - Value-blind probe [49250994496](https://github.com/shaden7/emergence-lab/actions/runs/49250994496): fit geometry 46 min at 2.4 GB; the transport chunk was still running at handoff.
  - Byte-identical spatial culling added to `relation_indegree`: 5.4× faster at N ≈ 200 000.

**Next discriminating steps:**
1. Read the transport probe result (job 151523358527, redacted log lines) into PR #147 §9a. Then write a once-only spec with 30 items (fit, heldout, transport × 10) and timeouts ≥ 1.5× the measured items.
2. Later-pass review of PR #147:
   - the culling argument in the `relation_indegree` docstring (cost-only, but it touches reviewed code);
   - §2 geometry against review §7;
   - §5–§6 tolerances and power;
   - the `summarize_arms` code.
   Merge if it passes, then dispatch the once-only run.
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
