# Research state

Curated summary of the verified, integrated state on `main` ([WORKFLOW_POLICY.md](WORKFLOW_POLICY.md)). This file holds the **Current state** section and the five most recent session handoffs. Older handoffs are archived verbatim, newest first, in [RESEARCH_STATE_ARCHIVE.md](RESEARCH_STATE_ARCHIVE.md); links into earlier entries resolve there.

## Current state (2026-12-12, 09:14 UTC)

**Main:** 6a579d0 (PR #135 merged after later-pass review PASS, scoped, [record](https://github.com/shaden7/emergence-lab/pull/135#issuecomment-7648624604)). **Open PRs:** #136 (E2 preregistration, awaiting later-pass review). **Open issue:** #37.

**Active milestone, Issue #37 (decision due 2027-03-31): UNDECIDABLE.** Question: is short-scale dimensional reduction robust across substantively different model classes and independently calibrated observables? See [research-plan.md](research-plan.md).
- **Type-II UIPT arm.** Lazy exact local peeling at R_sample ≤ 20 is the frozen design sampler (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`). R = 24 was not reached under the caps then in use: the 300 s timeout, then the 200 000-vertex cap (PRs #112–#113). Non-gated pilot (PR #126): d_s feasible; d_H feasible only through length-2 IR windows.
- **Causal-set arm (2+1 D Poisson slab, ESV spatial construction).** Scalable path to N ≤ 20 000 by default, explicit ceiling 150 000 (PRs #128, #135; target scale ℓ = 24, N ≈ 72 000). E1 (PR #131): D1 selects no d_m (zero-volume degeneracy, compressed path metric), so gate 1 is not passed. PR #132 (merged, quotes verified verbatim): ESV's own cutoff at ρ = 1 is ℓ ≈ 24–42, which the E1 slab cannot host; neither ESV paper states the discrete inclusion convention or a V = 0 rule.
- **Scale gap (inference).** Neither arm currently reaches the scale its question needs. The next design in either arm starts with a target-scale statement ([WORKFLOW_POLICY.md §3a](WORKFLOW_POLICY.md)).

**Next discriminating steps:**
1. **Later-pass review of PR #136** (E2 count-convention test, H3): exclusive vs closed count on 10 paired sprinklings at T = 20, L = 60, ℓ = 24; frozen verdict rules; once-only spec `configs/batch/issue37-e2-convention-v1.json` (≈ 2.3 CPU-h, 10 × 60 min chunks). Also contains the spatial-reference correction (exclusive convention = project choice). After merge: dispatch from main (`gh api -X POST .../actions/workflows/batch-run.yml/dispatches -f ref=main -f 'inputs[spec]=configs/batch/issue37-e2-convention-v1.json' -f 'inputs[confirm]=issue37-e2-convention-v1'`), record the run ID.
2. A later session downloads the `batch-issue37-e2-convention-v1` release asset (release downloads work from the sandbox; workflow-artifact downloads do not) and runs `--summarize`.
3. UIPT R target-scale statement still open. ESV Appendix A sizes remain unverified; do not size designs from them.
4. Batch path verified (smoke run [48948922102](https://github.com/shaden7/emergence-lab/actions/runs/48948922102)); once-only release path not yet exercised (E2 would be the first).

**Completed calibration (scoped; see [research-plan.md](research-plan.md)):**
- Phase 0: 2D Ising, scoped GO.
- D1/D2: volume-growth estimator.
- S0 and C0-v2: exact spectral controls.
- S1/S1b and the SE audit: qualified, size stability not certified.
- D3-E0/M0: fixed-input control.

None of these is evidence about physical spacetime.

**Infrastructure:**
- Lightsail was deployed once, on 2026-10-10 (run 37985438961, commit 1533d6f, success). The nightly cron's output has never been inspected, and no Director session has used the server since.
- Director sessions run in the cloud sandbox: 4 vCPU / 15 GB observed on 2026-12-11, 2 vCPU / 8 GB on 2026-12-12 (host varies).
- The repository is public, so GitHub-hosted Actions runners are free of charge.
- Scheduled Director prompt (outside Git) updated 2026-12-12: arXiv URLs may be opened (`https://arxiv.org/*`), with search-first fallback if a fetch still needs approval.

**Process:** compute budget and run sizing, PR granularity and handoff economy follow [WORKFLOW_POLICY.md](WORKFLOW_POLICY.md) §3, §3a and §6 (adopted 2026-12-11). Lease: `scripts/lease.py` ([RESEARCH_LOCK.md](RESEARCH_LOCK.md); PR #134).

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
