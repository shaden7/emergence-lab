# Issue #37 engineering: opt-in lazy finite-hole filling for the Type-II UIPT sampler (2026-12-02)

**Status:** proposed (PR), not integrated. This is an engineering record. It is **not** an Issue #37 measurement, and Issue #37 remains **UNDECIDABLE**.

## Change

`sample_uipt_neighborhood(..., fill="lazy")` changes how cut-off finite components are handled. The default `fill="full"` is unchanged and byte-identical to before.

- When a UIPT peeling step cuts off a finite component, the component is not filled completely. It is kept as an open **hole** (a `"boundary"` face listed in `open_hole_face_indices`).
- A hole is peeled with the exact free Boltzmann kernel only while one of its edges touches a vertex at distance < R.
- Holes are peeled before the infinite boundary. Among holes, the order is ascending face id, then the first eligible dart.
- `_validate` now accepts open holes, but requires every hole vertex to be at distance ≥ R.

## Why it should preserve the law (hypothesis, argument not formalised)

1. **Spatial Markov property.** Given the revealed map, each hole holds an independent free Boltzmann triangulation of its polygon, and the infinite face holds a UIPT of its boundary. Peeling at any edge chosen measurably with respect to the revealed map has the correct law; this is standard peeling theory. This is cited, not proved here.
2. **Distances are final.** When every open-face vertex has distance ≥ R, any path through unrevealed territory enters and leaves it at vertices of distance ≥ R. Revealed distances ≤ R are therefore final.
3. **Incident edges are complete.** A vertex at distance < R lies on no open face, so all of its incident faces are triangles. All its incident edges, and hence its degree, are therefore revealed.

Hence the law of (distances ≤ R; all edges incident to vertices at distance < R) should agree between the two modes. Same-seed samples differ, because the RNG streams interleave differently. Edges between two distance-R vertices are not determined in either mode.

## Frozen distributional control

- **Protocol.** The control is frozen in `scripts/uipt_lazy_holes_equivalence.py` at commit 563580110f66e41a69d40fc1d0e71b046f4ae446 before execution. The script's sha256 is `4eecee51…c4b`.
- **Arms and seeds.** Two independent arms with fresh seed namespaces: full `8e12 + R·1e6 + i` and lazy `9e12 + R·1e6 + i`.
  - R=2: N=3000 per arm.
  - R=3: N=3000 per arm.
  - R=4: N=1500 per arm.
- **Observables.**
  - `n_r` for r = 1..R;
  - `deg_root`;
  - `E_in`, the number of edges, with multiplicity, incident to a vertex at distance ≤ R−1;
  - at R=2 only, the joint signature (`deg_root`, sorted degrees of distance-1 vertices, `n_2`).
- **Tests.** Each observable gets a chi-square homogeneity test, using bins pooled to ≥ 10. Each scalar observable also gets a two-sided Mann–Whitney U test. That gives 31 primary tests, with a Bonferroni family α = 0.01, i.e. a per-test threshold of 3.23e-4.
- **Power controls.** Validation is disabled for both. Neither is a valid sampler.
  - `no_fill`: holes are never peeled. It is a gross error and must be rejected at R=2 and R=3, or the run is UNINFORMATIVE.
  - `stop_Rm1`: holes are peeled only while touching distance < R−1. It is a subtle error and is reported as a power indication.
- **Budget.** One sequential process, ≤ 15 min.

### Result (numerical observation)

Artifacts are in `docs/experiments/2026-12-02-uipt-lazy-holes/result.json` and `raw_rows.json` (raw sha256 `e9445912…517a`).

- **Verdict: PASS.**
  - The smallest primary p-value was 0.0085 (chi2 on `n_3` at R=4), which is above the threshold. With 31 tests, a minimum p-value of this size is unremarkable under the null.
  - There were no cap failures in any arm.
  - Wall time was 102 s and peak RSS was 193 MiB.
  - Platform: Python 3.13.18, NumPy 2.5.3, 2-vCPU cloud sandbox.
- **`no_fill` was rejected** at R=2 (min p = 2.5e-38, `deg_root`) and at R=3 (min p = 4e-47, `n_3`).
- **`stop_Rm1` was rejected** at R=2 (p = 4.5e-20, `n_2`) and at R=3 (p = 3.6e-49, `n_3`).
- The R=2 joint-signature chi-square did **not** reject `no_fill` (p = 0.59). That statistic is too sparse to carry power at this N.

**Interpretation (bounded).** The tests show no detectable difference between the modes at R ≤ 4 for these marginal observables. That is consistent with the hypothesis. It is **not** a proof of law equivalence. It does not test the joint law of the whole ball beyond the listed statistics, and it says nothing about R > 4.

## Indicative cost comparison (not gated)

Script: `scripts/uipt_lazy_holes_cost.py`. Output: `cost_pilot.json`. The seeds are the cost-only seeds of the merged 2026-11-30 pilot (16 per radius). Each mode ran sequentially with a 120 s budget, using the merged table cache. Full mode and lazy mode yield **different samples** for the same seed, so this compares cost distributions only.

| R | mode | ok / attempted | cap failures | median wall | total wall | median V |
|---|---|---|---|---|---|---|
| 8 | full | 16/16 | 0 | 0.22 s | 6.3 s | 2757 |
| 8 | lazy | 16/16 | 0 | 0.18 s | 3.4 s | 1523 |
| 10 | full | 15/16 | 1 | 0.44 s | 18.5 s | 3628 |
| 10 | lazy | 16/16 | 0 | 0.81 s | 19.3 s | 3120 |
| 12 | full | 14/16 | 2 | 1.34 s | 42.8 s | 12654 |
| 12 | lazy | 16/16 | 0 | 1.88 s | 77.3 s | 4655 |

- **Observation.** Lazy mode reveals fewer vertices and had no cap failures on these 48 seeds. It is **not** faster in wall time at R ≥ 10.
- **Likely cause (hypothesis, not profiled).** Every lazy step rescans all open holes, which is O(#holes × hole length). An eligibility queue should remove that overhead. Any new scan order must keep the choice revealed-map-measurable.
- Sixteen seeds per radius is far too few to estimate cap-failure rates.

## Limitations and next steps

- The law-equivalence argument is not formalised, and the distributional check covers R ≤ 4 only.
- Optimise hole selection with an incremental eligibility structure. Then re-check:
  - lazy-mode same-seed determinism;
  - the frozen distributional control.
- Then repeat the resource-pilot protocol at R = 12–24 with lazy filling, before any window or power freeze for Issue #37.
