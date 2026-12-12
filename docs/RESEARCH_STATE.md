# Research state

Curated summary of the verified, integrated state on `main` ([WORKFLOW_POLICY.md](WORKFLOW_POLICY.md)). This file holds the **Current state** section and the five most recent session handoffs. Older handoffs are archived verbatim, newest first, in [RESEARCH_STATE_ARCHIVE.md](RESEARCH_STATE_ARCHIVE.md); links into earlier entries resolve there.

## Current state (2026-12-12, 04:55 UTC)

**Main:** 6848307 plus this handoff (PR #134 merged after later-pass review PASS, [record](https://github.com/shaden7/emergence-lab/pull/134#issuecomment-7640465192); Main CI on 5f2d1b8 and 6848307 completed-success). **Open PRs:** #132 (ESV literature comparison; later-pass review BLOCKED on arXiv access, [record](https://github.com/shaden7/emergence-lab/pull/132#issuecomment-7640486451)); #135 (causal-set target-scale statement + host-sized element ceiling; proposed, awaiting later-pass review). **Open issue:** #37.

**Active milestone, Issue #37 (decision due 2027-03-31): UNDECIDABLE.** Question: is short-scale dimensional reduction robust across substantively different model classes and independently calibrated observables? See [research-plan.md](research-plan.md).
- **Type-II UIPT arm.** Lazy exact local peeling at R_sample ≤ 20 is the frozen design sampler (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`). R = 24 was not reached under the caps then in use: the 300 s timeout, then the 200 000-vertex cap (PRs #112–#113). Non-gated pilot (PR #126): d_s feasible; d_H feasible only through length-2 IR windows.
- **Causal-set arm (2+1 D Poisson slab, ESV spatial construction).** Scalable path to N ≤ 20 000 (PR #128). E1 (PR #131): D1 selects no d_m (zero-volume degeneracy, compressed path metric), so gate 1 is not passed. PR #132 (proposed): ESV's own cutoff at ρ = 1 is ℓ ≈ 24–42, which the E1 slab cannot host.
- **Scale gap (inference).** Neither arm currently reaches the scale its question needs. The next design in either arm starts with a target-scale statement ([WORKFLOW_POLICY.md §3a](WORKFLOW_POLICY.md)).

**Next discriminating steps:**
1. **Owner action (blocker, re-confirmed 2026-12-12 04:4x UTC):** Director sessions get HTTP 403 "Resource not accessible by integration" on `workflow_dispatch`. Either grant the Claude GitHub App *Actions: write* on this repo, or dispatch the smoke run manually: Actions → "Batch run" → spec `configs/batch/smoke.json`, confirm `smoke`. Until one happens the batch path is merged but **unverified and not usable by Directors**.
2. Later-pass review of PR #132 needs arXiv access (fetch refused in unattended runs). Also check its Appendix A numbers: N = 75 510 is inconsistent with a 60³ box at ρ = 1 (mean 216 000).
3. Later-pass review of PR #135 (causal-set target scale: ℓ = 24, T = 20, L = 60, N ≈ 72 000, 10 paired sprinklings, ≈ 6.5 CPU-h; default 20 000 guard kept, explicit ceiling 150 000). UIPT R target statement still open.
4. Then a preregistered count-convention test or the larger-N causal-set path, sized from step 3, via the batch path.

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

**Process:** compute budget and run sizing, PR granularity and handoff economy follow [WORKFLOW_POLICY.md](WORKFLOW_POLICY.md) §3, §3a and §6 (adopted 2026-12-11). Lease: `scripts/lease.py` ([RESEARCH_LOCK.md](RESEARCH_LOCK.md); PR #134).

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
