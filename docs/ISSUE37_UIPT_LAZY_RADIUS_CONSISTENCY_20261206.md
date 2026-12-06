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

## Results (numerical observations)

**Run details.**
- Executed 2026-12-06 01:02–01:55 UTC on protocol commit 0ad1050 (`git_head` 0ad1050, `worktree_dirty: false`, sampler loaded from that checkout in all three `meta_*.json`).
- The frozen run commands were wrapped in a one-line `runpy` call so that peak RSS could be printed afterwards. No arguments or code paths were otherwise changed. All three parts ran concurrently.
- Platform: 2-vCPU sandbox, Python 3.13.18, NumPy 2.5.5, SciPy 1.18.1.
- Exact-head CI on 0ad1050: push [47590972464](https://github.com/shaden7/emergence-lab/actions/runs/47590972464), completed-success.
- Artifacts are in `docs/experiments/2026-12-06-uipt-lazy-radius-consistency/`: `raw_rows_{A,B1,B2}.json` (sha256 `352b9d3bc23b…`, `0e52fd984eee…`, `d3063cf465c6…`), `meta_*.json`, `result.json` and the logs. Nothing was re-run or dropped.

| part | complete | wall (s) | peak RSS (MiB) | caps |
|---|---|---|---|---|
| A | yes | full12 1007, lazy12 997, stop_Rm1 836 (total 2840) | 583 | 0 / 0 / 0 |
| B1 | yes | lazy16 (i < 120) 3179 | 445 | 0 |
| B2 | yes | lazy16 (i ≥ 120) 2829 | 431 | 0 |

The three processes shared 2 vCPUs. B1 used 88 % of its 3600 s budget, so the budget margin was smaller than the cost probe suggested.

Per-sample wall time, median / p90 / max (s):
- full12: 1.6 / 10.1 / 108;
- lazy12: 1.3 / 8.4 / 110;
- lazy16: 5.2 / 59 / 474.

**Verdict: PASS.**
- 96 primary tests; per-test threshold 1.04e-4. No primary rejection.
- Minimum p by comparison:
  - `lazy16` vs `lazy12`: 0.019 (chi-square, `n_6`);
  - `lazy16` vs `full12`: 0.029 (Mann–Whitney, `maxdeg_in`);
  - `lazy12` vs `full12`: 0.040.
- **Gate:** `stop_Rm1` vs `lazy16` was rejected (min p = 7.8e-30, Mann–Whitney `n_12`). The reference-free comparison therefore has power against the subtle hole-filling error. For comparison, `ball_R` alone gave only p = 0.014 here: the error is visible mainly in the outer shells.
- **Reported:** `stop_Rm1` vs `full12` was rejected too (min p = 2.8e-29).
- No caps occurred in any arm, so the laws are compared unconditionally.
- Descriptive effect sizes, computed after the verdict and not gated: the largest absolute standardised mean difference was 0.135 for `lazy16` vs `lazy12`, 0.225 for `lazy16` vs `full12`, and 0.083 for `lazy12` vs `full12`. All three maxima were on `maxdeg_in`, which is heavy-tailed, so its SMD is driven by a few large values. Its rank and chi-square tests gave p = 0.029 / 0.11 (`lazy16` vs `full12`) and 0.15 / 0.69 (`lazy16` vs `lazy12`).

## Interpretation (bounded)

- **Numerical observation:** at R = 12 the three arms (full at 12, lazy at 12, and lazy at 16 restricted to radius 12) show no detectable difference in these 16 marginal observables at N = 240 per arm. The reference-free comparison `lazy16` vs `lazy12` rejects the subtle `stop_Rm1` error decisively.
- Two consequences follow:
  1. full/lazy distributional support for the equivalence **hypothesis** now extends to R = 12;
  2. the reference-free design is calibrated at one radius pair and can now be applied at R = 16 vs R′ = 20.
- **Not established:**
  - law equivalence itself (not a proof; joint ball law untested);
  - anything at R ≥ 16;
  - errors common to all lazy radii, such as an error in the free filling law. The reference-free design is blind to those by construction; at R ≤ 12 they are covered only by the full-mode comparisons.
- **Engineering note for the R = 16 vs 20 follow-up:**
  - lazy R = 16 cost 25 CPU-min per 120 samples on a shared core. Lazy R = 20 is several times more expensive: in PR #108, the mean was ≈ 45 s/sample with a p90 of 154 s.
  - N = 240 at R′ = 20 would therefore need roughly 3 CPU-hours. This exceeds a single 2-hour lease, so it needs either a design with restartable per-seed checkpoints across Director runs or a smaller N with an explicitly stated weaker power.
