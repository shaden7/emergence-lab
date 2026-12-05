# Issue #37 engineering: lazy vs full law-equivalence control at R = 8 and R = 10 (2026-12-05)

**Status:** preregistered sampler-validation control (engineering). It is **not** an Issue #37 measurement, window freeze or power calculation. Issue #37 remains **UNDECIDABLE**.

## Frozen protocol (committed before execution)

**Background.** `fill="lazy"` (PR #105, indexed in PR #106) is the only mode that is affordable at R ≥ 16 (PR #107/#108). Its law equivalence with the default `fill="full"` is a **hypothesis**: the spatial-Markov / distance-finality argument is not formalised, and distributional support exists only at R ≤ 4 (frozen control, PR #105) and R = 3, 5 (reviewer control). PR #113 recommended R = 20 as the maximum design radius; any design at R ≫ 5 therefore relies on an untested extrapolation of equivalence. This control extends the distributional support to intermediate radii where full mode is still affordable.

**Question.** At R = 8 and R = 10, do the full and lazy modes give indistinguishable distributions of the radius-R local observables below, at the stated sample sizes?

**Code.** New script `scripts/uipt_lazy_full_equivalence_midr.py` (this commit) with mechanics tests `tests/test_uipt_lazy_full_equivalence_midr.py`. The chi-square helper and the negative-control monkeypatch are imported unchanged from the frozen R ≤ 4 script `scripts/uipt_lazy_holes_equivalence.py`. The sampler `src/emergence_lab/uipt_peeling.py` is unchanged (main 2fe8ac2).

**Arms and seeds.** Independent fresh namespaces, never used before: full `30e12 + R·1e6 + i`, lazy `31e12 + R·1e6 + i`, `no_fill` `32e12 + …`, `stop_Rm1` `33e12 + …`; i = 0 … N−1 in order.
- R = 8: N = 1000 per arm (full, lazy, no_fill, stop_Rm1).
- R = 10: N = 500 per arm (full, lazy).
- Caps raised in every arm to `max_vertices = 200000`, `max_total_peel_steps = 1000000` (PR #108 values); cap failures are recorded per arm, never retried.
- These namespaces are excluded from any Issue #37 gated inventory; their observable values must not be used for Issue #37 window selection, fitting or power.

**Observables** (each determined once every open face has distance ≥ R): `n_r` for r = 1 … R; `ball_R` = 1 + Σ n_r; `deg_root`; `E_in` (edges with multiplicity having an endpoint at distance ≤ R−1); `maxdeg_in` (largest degree among vertices at distance ≤ R−1).

**Tests.** Per observable: chi-square homogeneity (ordered categories pooled to ≥ 10, frozen helper) and two-sided Mann–Whitney U. That is 2 × 12 = 24 tests at R = 8 and 2 × 14 = 28 at R = 10, i.e. **52 primary tests**, Bonferroni family α = 0.01 → per-test threshold 1.92e-4. The same threshold is applied to the controls.

**Power controls** (R = 8, lazy sampler with validation disabled; not valid samplers):
- `no_fill` (holes never peeled, gross error): **must** be rejected at R = 8, otherwise the verdict is UNINFORMATIVE.
- `stop_Rm1` (holes peeled only while touching distance < R−1, subtle error): reported as a power indication, not a gate.

**Verdict rule.** INCOMPLETE if either part exhausts its wall budget (no verdict from a partial radius). Otherwise UNINFORMATIVE if `no_fill` is not rejected; else PASS if the minimum primary p ≥ 1.92e-4, FAIL otherwise. Cap counts are reported per arm; if any arm has caps, the comparison is of the laws conditioned on no cap and that caveat is stated.

**Execution.** From a clean checkout of this protocol commit, output outside the repository and copied in afterwards; the two parts run concurrently as two processes (2-vCPU sandbox, < 1 GiB each expected), then the analysis:
```
python scripts/uipt_lazy_full_equivalence_midr.py run R8  <scratch>/out
python scripts/uipt_lazy_full_equivalence_midr.py run R10 <scratch>/out
python scripts/uipt_lazy_full_equivalence_midr.py analyze <scratch>/out
```
Wall budget 2700 s per part (stop rule above). Expected from a cost probe in the excluded pilot namespace (40/30 seeds): ≈ 15 min per part. No Lightsail or remote compute.

**Interpretation limits stated in advance.**
- PASS means no detectable difference in these marginal observables at these N; it is **not** a proof of law equivalence, does not test the joint law of the ball, and says nothing about R > 10 (in particular not about R = 16–20).
- With N = 500–1000 per arm, only differences of roughly ≥ 0.2–0.25 standard deviations in a marginal (Mann–Whitney) are likely to be detected after Bonferroni; smaller discrepancies are not excluded.
- A FAIL would invalidate the use of lazy mode for Issue #37 until explained; it would not by itself locate the bug.
