# Issue #37 engineering: incremental hole-eligibility index for `fill="lazy"` (2026-12-03)

**Status:** proposed (PR), not integrated. This is a **cost-only** engineering change. It is **not** an Issue #37 measurement, and Issue #37 remains **UNDECIDABLE**.

## Change

PR #105 (merged as 79b3e91) rescanned every open hole on every lazy step. Profiling showed that this rescan dominated the run time. On 4 seeds at R=12, `_first_inner_dart` accounted for about 16 s of 32 s.

This change replaces the rescan with an index:
- **Eligible holes** are kept in a min-heap of face ids.
- **Ineligible holes** are kept in an index from vertex to the ineligible holes that contain it.
- `_relax_edges` records the vertices whose distance decreased. This recording happens only in lazy mode.
- Before each step, only the ineligible holes that contain a decreased vertex are re-examined.
- The eligibility predicate is still `_first_inner_dart`. Because of that, the PR #105 power-control patches (`no_fill`, `stop_Rm1`) still act through it.

**Why the selected step is unchanged.** Eligibility is monotone:
- distances only decrease;
- a hole's cycle changes only when that hole itself is peeled.

So the step that gets selected is the same as under the full rescan: the smallest eligible face id, then the first eligible dart. The selection rule is therefore still revealed-map-measurable. At the end, the index is checked against `self.holes`, and the check fails closed on any mismatch.

## Evidence (numerical observations; code commit 1b62ef8, `uipt_peeling.py` blob 8391ad6)

Platform: 2-vCPU cloud sandbox, Python 3.13.18, NumPy 2.5.3.

1. **Byte identity.** Script: `scripts/uipt_lazy_eligibility_identity.py`. Artifact: `identity.json`.
   - The reference is `uipt_peeling.py` at 79b3e91.
   - It covers 212 fresh seeds `19e12 + R·1e6 + i` over R = 1–12.
   - The comparison covers the full sample: distances, darts, faces, holes, stats and step counts.
   - **Result: 0 mismatches.** Total wall time was 66.1 s for the reference and 41.5 s with the index.
2. **Frozen PR #105 control, re-run unchanged.** Script sha256 `4eecee51…0c4b`, on head 1b62ef8. Artifact: `equivalence_rerun_result.json`.
   - The raw rows have sha256 `e9445912…517a`. This is **identical to the PR #105 artifact**, including the `no_fill` and `stop_Rm1` arms.
   - The verdict is therefore the same PASS, with min p = 0.0085.
3. **Pinned regression tests.** `tests/test_uipt_lazy_eligibility.py` pins 9 lazy-sample fingerprints computed with the pre-index code. It also tests that full mode records nothing, and that a patched predicate is honoured.
4. **Indicative cost.** The PR #105 cost script was run unchanged on the same 16 seeds per R. Artifact: `cost_pilot.json`. The lazy rows reproduce the PR #105 outcomes and V exactly (48/48).

| R | full total wall | lazy total wall (PR #105) | lazy total wall (index) | lazy median wall (index) |
|---|---|---|---|---|
| 8 | 6.4 s | 3.4 s | 1.6 s | 0.09 s |
| 10 | 18.4 s | 19.3 s | 12.6 s | 0.47 s |
| 12 | 43.6 s | 77.3 s | 33.9 s | 0.72 s |

These are single-sandbox timings on 16 seeds per radius, and the table cache is shared within the process. They are indicative only. The remaining lazy-mode time is dominated by building exact transition tables.

## Interpretation and limits

- The law-equivalence of lazy and full filling is still a **hypothesis**. It has distributional support at R ≤ 5 from the PR #105 control and the later-pass review control. Byte identity carries that support over to the new code; it adds no new support.
- **Caps.** Cap firing differs between the modes. Lazy mode had 0 cap failures on these 48 seeds; full mode had 3. Conditional laws given "no cap" can therefore differ at large R, so cap rates must be reported per mode and not pooled.
- **Next step.** Run a lazy-mode resource pilot at R = 12–24, with a frozen protocol and budget, before any window or power freeze for Issue #37.
