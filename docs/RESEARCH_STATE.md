# Research state

Curated summary of the verified, integrated state on `main` ([WORKFLOW_POLICY.md](WORKFLOW_POLICY.md)). This file holds the **Current state** section and the five most recent session handoffs. Older handoffs are archived verbatim, newest first, in [RESEARCH_STATE_ARCHIVE.md](RESEARCH_STATE_ARCHIVE.md); links into earlier entries resolve there.

## Current state (2026-12-11, 17:30 UTC)

**Main:** faca681 before PR #133. Main CI [48829909076](https://github.com/shaden7/emergence-lab/actions/runs/48829909076): completed-success. **Open PRs:** #132 (ESV literature comparison, proposed, awaiting later-pass review) and #133 (this process change). **Open issue:** #37.

**Active milestone, Issue #37 (decision due 2027-03-31): UNDECIDABLE.** Question: is short-scale dimensional reduction robust across substantively different model classes and independently calibrated observables? See [research-plan.md](research-plan.md).
- **Type-II UIPT arm.** Lazy exact local peeling at R_sample ≤ 20 is the frozen design sampler (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`). R = 24 was not reached under the caps then in use: the 300 s timeout, then the 200 000-vertex cap (PRs #112–#113). Non-gated pilot (PR #126): d_s feasible; d_H feasible only through length-2 IR windows.
- **Causal-set arm (2+1 D Poisson slab, ESV spatial construction).** Scalable path to N ≤ 20 000 (PR #128). E1 (PR #131): D1 selects no d_m (zero-volume degeneracy, compressed path metric), so gate 1 is not passed. PR #132 (proposed): ESV's own cutoff at ρ = 1 is ℓ ≈ 24–42, which the E1 slab cannot host.
- **Scale gap (inference).** Neither arm currently reaches the scale its question needs. The next design in either arm starts with a target-scale statement ([WORKFLOW_POLICY.md §3a](WORKFLOW_POLICY.md)).

**Next discriminating steps:**
1. Later-pass review of PR #132.
2. Write target-scale statements for both arms: the causal-set N needed for ℓ ≈ 24, and the UIPT R needed for the d_s windows, each with its projected cost on a GitHub-hosted runner.
3. Then either a preregistered count-convention test at fixed sprinklings, or the larger-N causal-set path, sized from that statement.
4. Implement a reusable dispatch-only batch workflow on the `s1b-run.yml` pattern.

**Completed calibration (scoped; see [research-plan.md](research-plan.md)):**
- Phase 0: 2D Ising, scoped GO.
- D1/D2: volume-growth estimator.
- S0 and C0-v2: exact spectral controls.
- S1/S1b and the SE audit: qualified, size stability not certified.
- D3-E0/M0: fixed-input control.

None of these is evidence about physical spacetime.

**Infrastructure:**
- Lightsail was deployed once, on 2026-10-10 (run 37985438961, commit 1533d6f, success). The nightly cron's output has never been inspected, and no Director session has used the server since.
- Director sessions run in the cloud sandbox: 4 vCPU and 15 GB observed on 2026-12-11.
- The repository is public, so GitHub-hosted Actions runners are free of charge.

**Process:** compute budget and run sizing, PR granularity and handoff economy follow [WORKFLOW_POLICY.md](WORKFLOW_POLICY.md) §3, §3a and §6 (adopted 2026-12-11).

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

