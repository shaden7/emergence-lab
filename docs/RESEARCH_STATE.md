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

