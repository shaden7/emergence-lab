# Issue #37 engineering: calibrating a reference-free lazy-mode consistency check at R = 12 (2026-12-06)

**Status:** preregistered sampler-validation control (engineering). It is **not** an Issue #37 measurement, window freeze or power calculation. Issue #37 remains **UNDECIDABLE**.

## Frozen protocol (committed before execution)

**Background.** `fill="lazy"` is the only mode that is affordable at the radii an Issue #37 design would need: R = 20 is the recommended maximum (PR #113). Its law equivalence with `fill="full"` is a **hypothesis**. It has distributional support at R ≤ 5 (PR #105 and its review) and at R = 8, 10 (PR #114, integrated in 1287cd4). Full mode cannot serve as a reference at R ≥ 16 (PR #107: vertex caps). The PR #114 handoff therefore proposed a **reference-free consistency check**: if lazy mode is correct, a lazy sample at radius R′ > R, restricted to radius R, has the same law of the radius-R observables as a lazy sample at radius R. That check could later be run at R = 16 vs R′ = 20. Before it is relied on there, this control calibrates it at R = 12 vs R′ = 16, where the full reference still exists. It also asks whether the check has power against a subtle hole-filling error.

**Question.** At R = 12, are the laws of the radius-12 observables indistinguishable across three arms: full mode at R = 12, lazy mode at R = 12, and lazy mode at R′ = 16 restricted to radius 12? And does the reference-free comparison detect the subtle `stop_Rm1` error?

**Code.** New script `scripts/uipt_lazy_radius_consistency.py` (this commit) with mechanics tests `tests/test_uipt_lazy_radius_consistency.py`. Reused unchanged:
- the chi-square helper and the negative-control monkeypatch, from `scripts/uipt_lazy_holes_equivalence.py` (PR #105);
- the `observables` function, from `scripts/uipt_lazy_full_equivalence_midr.py` (PR #114).

The sampler `src/emergence_lab/uipt_peeling.py` is unchanged (main 1287cd4).

**Arms.** Fresh namespaces, never used before; seed = namespace + (sampling radius)·1e6 + i, with i = 0 … 239. N = 240 per arm. Caps in every arm: `max_vertices = 200000`, `max_total_peel_steps = 1000000`. Cap failures are recorded, never retried.

| arm | namespace | mode | sampling radius |
|---|---|---|---|
| `full12` | 36e12 | full | 12 |
| `lazy12` | 37e12 | lazy | 12 |
| `lazy16` | 38e12 | lazy | 16 (observables at radius 12) |
| `stop_Rm1` | 39e12 | lazy, holes peeled only while touching distance < 11 (validation disabled; not a valid sampler) | 12 |

These namespaces are excluded from any Issue #37 gated inventory. Their observable values must not be used for Issue #37 window selection, fitting or power.

**Observables** at radius 12, with the same definitions as PR #114: `n_r` for r = 1 … 12; `ball_R`; `deg_root`; `E_in`; `maxdeg_in`. That is 16 observables. Under the lazy invariant (distances ≤ R′ and all edges at vertices at distance < R′ are final), all of them are determined in a radius-16 lazy sample.

**Tests.** For each comparison and observable: chi-square homogeneity (frozen helper) and two-sided Mann–Whitney U, giving 32 tests per comparison.
- **Primary comparisons:** `lazy16` vs `lazy12` (the reference-free check), `lazy16` vs `full12`, and `lazy12` vs `full12`. That is 96 primary tests; Bonferroni family α = 0.01 gives a per-test threshold of 1.04e-4.
- **Gate (power of the reference-free design):** `stop_Rm1` vs `lazy16` **must** be rejected at the same per-test threshold. Otherwise the verdict is UNINFORMATIVE.
- **Reported, not gated:** `stop_Rm1` vs `full12`.

**Verdict rule.**
- INCOMPLETE if any part exhausts its wall budget (3600 s per part) or any arm lacks rows.
- Otherwise UNINFORMATIVE if the gate is not rejected.
- Otherwise PASS if the minimum primary p is ≥ 1.04e-4, and FAIL otherwise (the failing comparison is named).
- If any arm has caps, the comparison is of the laws conditioned on no cap, and that caveat is stated.

**Execution.** Run from a clean checkout of this protocol commit, with output written outside the repository and copied in afterwards. Three concurrent processes on the 2-vCPU sandbox: part A (`full12`, `lazy12`, `stop_Rm1`), part B1 (`lazy16`, i < 120) and part B2 (`lazy16`, i ≥ 120). Then the analysis:
```
python scripts/uipt_lazy_radius_consistency.py run A  <scratch>/out
python scripts/uipt_lazy_radius_consistency.py run B1 <scratch>/out
python scripts/uipt_lazy_radius_consistency.py run B2 <scratch>/out
python scripts/uipt_lazy_radius_consistency.py analyze <scratch>/out
```
The cost probe used the excluded namespace 41e12, with 12 seeds each, lazy mode only. It measured ≈ 12.7 s/sample at R = 16 (cold cache; max 53 s) and ≈ 1.9 s/sample at R = 12. Expected wall time is ≈ 30–45 min per part. No Lightsail or remote compute is used.

**Interpretation limits stated in advance.**
- PASS calibrates the reference-free design at one radius pair: the three laws are indistinguishable in these marginals at N = 240, and the design detects `stop_Rm1`.
- PASS extends full/lazy distributional support to R = 12. It does **not** prove law equivalence, does not test the joint ball law, and says nothing yet about R = 16 vs 20.
- With N = 240 per arm, only marginal shifts of roughly ≥ 0.35–0.4 standard deviations are likely to be detected after Bonferroni.
- The reference-free check cannot detect an error that is identical at R and at R′. One example is an error in the free Boltzmann filling law itself, which is shared by all lazy arms. Only the full-mode comparison or an analytic argument covers that case.
- A FAIL in `lazy16` vs `lazy12` alone would point to a radius-dependent lazy defect. A FAIL that involves only `full12` would point to a full/lazy discrepancy at R = 12.
