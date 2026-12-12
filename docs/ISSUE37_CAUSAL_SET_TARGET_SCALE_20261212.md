# Issue #37 causal-set arm: target-scale statement (WORKFLOW_POLICY §3a item 1)

**Status:** design record and engineering change. No seeds drawn, no sprinkling run, nothing frozen. Gate 1 is **not** passed; Issue #37 remains **UNDECIDABLE**. Written 2026-12-12 by scheduled Director session `rd-claude-20261212T043939Z-98de0fdf8b32`.

## 1. Question the next stage must be able to answer

Does the E1 compression (per-sprinkling median d/s ≤ 0.36; [E1 record](ISSUE37_CAUSAL_SET_E1_FREEZE_20261211.md)) persist at a cutoff that ESV regard as safe, and does it depend on the discrete count convention (exclusive count with V = 0 kept, versus a closed-set count)? This is hypothesis H3 of PR #132. A run that cannot host ESV-scale cutoffs gives no verdict on it (§3a item 1: such a run is **feasibility-only**).

## 2. Target scale and its source

| quantity | target | source / derivation |
|---|---|---|
| cutoff ℓ (ρ = 1, 2+1 D) | **24** (42 as an upper sensitivity point) | ESV 2018 Fig. 19 / Eq. (44), as quoted in PR #132. **Those quotes are not yet verified by a later pass** (arXiv fetch refused in scheduled sessions on 2026-12-12, twice). If the verified values differ, this table is revised before any freeze. |
| witness height for d̃ = ℓ | h = ℓ/2 = 12 | arithmetic: past-cone volume ζ₃h³ with ζ₃ = π/3 gives d̃ = 2(V/ζ₃)^{1/3} = 2h |
| slab height T | **20** | h = 12 plus ≥ 8 margin for top censoring (E1-T style gate) |
| slab side L | **60** | witnesses at h ≤ 12 need a 12-wide side margin; leaves a 36-wide side-safe core, so pair separations s up to ≈ 36 ≥ 1.5 ℓ. Matches ESV's 2+1 D box side (60) [PR #132, summary only, unverified]. |
| elements N | ≈ 72 000 (mean T·L²) | arithmetic |
| sprinklings | **10** (paired: both conventions on the same sprinklings) | value-blind sizing: assume per-sprinkling sd of median d/s ≈ 0.1 (E1 spread 0–0.36 over 20 sprinklings) and a convention effect of ≥ 0.2; paired normal approximation at α = 0.01 two-sided, power 0.9 gives n ≈ 4; 10 also allows an exact sign test (10/10 → p = 0.002). Assumption, not a measurement. |

## 3. Projected cost (from the non-gated probe, [Issue #37 comment](https://github.com/shaden7/emergence-lab/issues/37#issuecomment-7640554209))

Probe (one sprinkling, T = 20, L = 60, N = 72 191, n_A = 3106, 2 vCPU / 8 GB sandbox): relation 161 s, volumes 4.4 s, witnesses 218 µs/pair, peak RSS 2.06 GB. All pairs: ≈ 4.8 × 10⁶ pairs ≈ 18 min.

- Per sprinkling, one convention: ≈ 0.34 CPU-h; a second convention adds a witness pass, ≈ 0.3 CPU-h (relation is shared). Total for 10 sprinklings × 2 conventions: **≈ 6.5 CPU-h**, ≈ 2.1 GB peak per worker.
- ℓ = 42 sensitivity needs T ≳ 30, L ≳ 90 (N ≈ 2.4 × 10⁵): packed relation ≈ 7.3 GB, above the hard ceiling below. Out of scope for this stage; recorded as a limitation.

**Host:** above ~1 CPU-h, so the frozen run goes to the GitHub Actions batch path (§3a item 5): 10 matrix chunks, one sprinkling each, ≈ 40 min per chunk on a hosted `ubuntu-latest` runner (16 GiB). **Blocker:** `workflow_dispatch` from Director sessions returns HTTP 403 (2026-12-12, 00:4x and 04:4x UTC). Running it in-session on the current 2 vCPU / 8 GB host would need ≈ 6.5 h on one worker, above the 4 h session limit, so it must not be chunked across sessions while the batch path is merely blocked (§3a item 5).

## 4. Engineering change in this PR

`src/emergence_lab/causal_set_scalable.py`:
- `SCALABLE_MAX_ELEMENTS = 20000` stays the **default** guard; every existing caller is unchanged (byte-identical outputs; existing tests pass).
- New `SCALABLE_HARD_MAX_ELEMENTS = 150000`: the sampler now accepts an explicit `max_elements` up to this ceiling (before: ≤ 20 000). The random-number call sequence is unchanged (test).
- New planning aid `max_elements_for_memory(available_bytes, headroom=0.25)` using `PEAK_RSS_FACTOR = 3.5` (observed 2.06 GB / 0.652 GB packed relation at N = 72 191, rounded up). 8 GiB host → 121 346; 16 GiB hosted runner → clipped at 150 000. Planning only; manifests must record measured peak RSS.

## 5. Next steps (in order)

1. Later-pass verification of PR #132's quotes (needs arXiv access; owner action) — the ℓ value in §2 depends on it.
2. Owner action: enable `workflow_dispatch` for Director sessions (Actions: write), then the smoke spec.
3. Preregister the convention test (value-blind d/s rules, new seed namespace, E1-T style top-censoring gate, side-censoring report, both conventions on the same sprinklings, batch spec with `once: true`) at the scale in §2.
