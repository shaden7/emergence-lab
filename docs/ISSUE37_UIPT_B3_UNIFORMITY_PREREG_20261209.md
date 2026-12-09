# Issue #37 — B3 control: conditional uniformity of free Type-II polygon fillings (preregistration)

**Status: FROZEN before execution** (this file and `scripts/uipt_b3_conditional_uniformity.py` are committed and pushed before any seed in namespaces k = 67–69 is drawn). The results section (§7) is added only after the run; §1–§6 must not change after the freeze commit.

Issue #37 engineering control. It produces **no** evidence about emergent dimension and no Issue #37 verdict.

## 1. Question

Does the shared free-filling code path of the frozen sampler (`free_transition_probabilities`, `_add_triangle`, `_close_empty_digon`, `_fill_free_component` in `src/emergence_lab/uipt_peeling.py`, sha256 `58c82f59073b36b94d221b2baa813992e8fcafe4f3a921f6ca1a93484efd134f`) sample the free Boltzmann Type-II triangulation of an (m + 2)-gon **uniformly given its inner-vertex count n**, for m ∈ {1, 2, 3}? This is the B3 caveat of the design-sampler freeze (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`), with the targeted control proposed in `docs/ISSUE37_PREREG_READINESS_REASSESSMENT_20261209.md` §4.1.

**Established mathematics (cited, not tested here):** a free Boltzmann Type-II triangulation of an (m + 2)-gon with simple boundary gives each rooted map with n inner vertices probability α^(−n)/Z_m, α = 27/2 (Angel–Schramm). Given n it is uniform over the φ(n, m) = 2^(n+1)(2m+1)!(2m+3n)!/(m!² n!(2m+2n+2)!) rooted maps. The sampler does not use φ.

**What the existing controls do not cover:** A3 (`tests/test_uipt_peeling_independent.py`) checks the 3-gon count law and support for n ≤ 2, and checks equal probabilities only loosely for (m, n) = (1, 1). The volume law and reflection symmetry are both blind to a split-position error that keeps the multiset of piece sizes (see §4).

## 2. Design

### 2.1 Arms and seeds

Fresh namespaces (never used; `grep` for 67–69 × 10^12 on main finds nothing). seed = k·10^12 + m·10^9 + i, i = 0 … N − 1, N = **400,000** per (arm, m). One `random.Random(seed)` per map.

| arm | k | kernel | role |
|---|---|---|---|
| null | 67 | unmodified module | **primary** |
| mut25 | 68 | mirrored split-mass shift, f = 1/4 | **gate** |
| mut05 | 69 | same shift, f = 1/20 | descriptive only |

Caps: max_vertices = 5000, max_total_peel_steps = 10^6, max_boundary_parameter = 10^4. A capped map has n > 5000 − (m + 2), far beyond every tested n; caps are recorded, never reseeded, and cannot affect any test.

### 2.2 Polygon construction and injectivity

The root triangle leaves a 3-gon boundary (m = 1). For m = 2, 3 the script applies m − 1 deterministic `_add_triangle(boundary_face)` new-vertex steps, giving an (m + 2)-gon with m + 2 distinct vertices; then `_fill_free_component(boundary_face, rng)` runs unchanged. n = n_vertices − (m + 2).

The rooted map is encoded by the BFS code of `tests/test_uipt_peeling_independent.py::_rooted_code` (sha256 of its repr is stored). **Injectivity argument (to be checked by review):** the fixed part (root triangle plus m − 1 added triangles) is a triangulated disk whose internal edges are never boundary edges, so `_close_empty_digon` never re-glues them. Each fixed dart is therefore reached from the root dart by the same face-successor/twin word in every final map. A rooted isomorphism between two final maps fixes the fixed part dart by dart and so restricts to an isomorphism of the fillings that fixes the polygon boundary pointwise. Hence distinct fillings give distinct codes, and the code count per n is at most φ(n, m) (hard-checked below).

### 2.3 Mutant (frozen before any run)

For every boundary parameter m ≥ 2 met during filling: p′(split 1) = (1 − f)·p(split 1), p′(split m) = p(split m) + f·p(split 1); all other outcomes unchanged. The null kernel is exactly mirror-symmetric (tested for m ≤ 8). Splits at i and m + 1 − i give the same pair of piece boundary parameters {i − 1, m − i}, so the law of the multiset of child boundaries — and hence the **inner-vertex law — is exactly preserved** (unit test compares the piece-size law exactly for m ≤ 8). Only the conditional law given n changes. The mutant breaks reflection symmetry; a history-dependent mutant that keeps both symmetry and the volume law (the other option named in the PR #124 handoff) is **not** used, so the gate shows power only against this asymmetric family.

## 3. Tests (per arm)

Family: K = 15 tests, α_family = 0.01, Bonferroni per-test α = 0.01/15 ≈ 6.67·10^−4.

- **U(m, n) — conditional uniformity (12 tests).** χ² goodness of fit of the rooted-map counts against uniform over φ(n, m), conditional on the observed count c_n (expected c_n/φ per map; unobserved maps contribute their expected count; dof φ − 1). Cells are those with φ > 1 and predicted expected count per map N·α^(−n)/Z_m ≥ 5:

| m | n (φ; predicted expected per map) |
|---|---|
| 1 | 1 (4; 17558), 2 (24; 1301), 3 (176; 96.3), 4 (1456; 7.14) |
| 2 | 0 (2; 70233), 1 (15; 5202), 2 (120; 385), 3 (1040; 28.5) |
| 3 | 0 (5; 15607), 1 (56; 1156), 2 (560; 85.6), 3 (5600; 6.34) |

- **S(m) — Z-free size law (3 tests).** Counts of n = 0 … 29 conditional on n < 30, against probabilities ∝ φ(n, m)·α^(−n) (dof 29; smallest unconditional expected count 150, 453, 937 for m = 1, 2, 3). Independent of the module's Z_m.
- **Support size (hard check).** For every arm and every n ≤ 5: number of distinct codes ≤ φ(n, m).
- **Coverage.** Cells with predicted expected count per map ≥ 15 — m = 1: n ≤ 3; m = 2: n ≤ 3; m = 3: n ≤ 2 — must show every one of the φ(n, m) maps (null miss probability ≤ Σ φ·e^(−E) < 10^−9).
- **Structure (hard check).** Every completed map is a closed spherical Type-II triangulation (only triangle faces; V − E + F = 2; 3F = 2E); the module's own loop check in `_add_edge` and `_rotation_system` run for every map with n ≤ 5.
- **Descriptive only:** tail mass P(n ≥ 30) versus the module's Z_m (z-score); per-cell statistics of mut05; S(m) in the mutant arms (expected not rejected, as the mutant preserves the volume law); wall time.

## 4. Verdict rules (frozen)

1. **UNINFORMATIVE** if no U test of mut25 has p < α_family/K (gate not rejected).
2. **FAIL** otherwise, if any null test has p < α_family/K, or a support-size violation, a missing map in a coverage cell, or a structural check fails in the null arm.
3. **PASS** otherwise.

Null-arm caps above 5 % would be reported (not expected: P(n > 4995) ≈ 10^−5 order).

**Consequences.** FAIL reopens the freeze (freeze §6.2). PASS narrows B3 **for m ≤ 3 and the tested n only**: conditional uniformity at these sizes is consistent with the cited law at the stated resolution. Errors that appear only at larger m or n remain open, as does B4 (UIPT kernel at large m). PASS is a numerical observation about sampler correctness, not evidence about emergent dimension.

## 5. Resources

Sandbox, 2 worker processes; smoke timing ≈ 24 s per 10,000 maps per (arm, m) on one core, so ≈ 8 min wall on 2 vCPUs for the full 3.6 M maps. No Lightsail, no deployment, no paid services.

## 6. Namespaces

k = 67, 68, 69 are assigned to this control and are added to the freeze §3.3 exclusion list. Smoke tests use the already-used k = 99. None of these seeds or values may enter Issue #37 window selection, fitting, power or the target inventory.

Command: `python scripts/uipt_b3_conditional_uniformity.py run docs/experiments/2026-12-09-uipt-b3-uniformity --workers 2`

## 7. Results (added after execution; §1–§6 unchanged since freeze commit 01eaa78)

**Execution.** Frozen script at commit `01eaa783575fac810054b46ff08094b44afa9b04` (script sha256 `1f8e7632…`, module sha256 `58c82f59…` = frozen blob), Python 3.13.18, sandbox, 2 workers, 503.6 s wall, 3 × 3 × 400,000 maps. Artifact: `docs/experiments/2026-12-09-uipt-b3-uniformity/results.json` (all statistics, size counts and manifest; the per-map code counts are not stored). Run once; no re-runs, no other seeds in k = 67–69 drawn.

**Preregistered verdict: PASS.**
- **Gate (mut25):** all 12 U tests rejected (largest p = 3.5·10^−101, U(1,4): χ² = 2925 on 1455 dof). Gate valid.
- **Null:** 0 of 15 tests rejected at 6.67·10^−4. Smallest p = 0.083 (U(1, 2), χ² = 32.9 on 23 dof). Support size ≤ φ in all 18 (m, n ≤ 5) cells; coverage complete in all 11 coverage cells; structural checks passed for every completed map. Caps 3, 10, 11 of 400,000 (m = 1, 2, 3; max fraction 2.75·10^−5).

| null test | χ² / dof | p |
|---|---|---|
| U(1,1) / U(1,2) / U(1,3) / U(1,4) | 1.20/3, 32.9/23, 170.5/175, 1423.8/1455 | 0.75, 0.083, 0.58, 0.72 |
| U(2,0) / U(2,1) / U(2,2) / U(2,3) | 0.08/1, 12.3/14, 106.1/119, 1075.3/1039 | 0.78, 0.58, 0.79, 0.21 |
| U(3,0) / U(3,1) / U(3,2) / U(3,3) | 4.32/4, 46.6/55, 545.8/559, 5414.6/5599 | 0.36, 0.78, 0.65, 0.96 |
| S(1) / S(2) / S(3) | 24.7/29, 33.8/29, 21.1/29 | 0.70, 0.25, 0.86 |

**Descriptive only (do not change the verdict):**
- mut05 (f = 1/20): 9 of 12 U tests rejected (not U(1,3), U(1,4), U(3,3); p = 0.010, 0.16, 0.0032). At N = 400,000 the test resolves a mirrored split-mass shift of 5 % in the small cells; the n = 3–4 cells with ≈ 7 expected per map are weaker.
- Mutant S(m): not rejected in either mutant arm (p ≥ 0.13), as expected from exact volume-law preservation.
- Tail mass n ≥ 30 against the module's Z_m (null): z = +0.42, +0.38, −1.97 for m = 1, 2, 3. One |z| near 2 among 3 (and 9 across arms, all |z| < 2) is unremarkable; it is not a test.

**Interpretation (bounded).** Numerical observation: for m ≤ 3 and the listed n, the shared free-filling path produces every rooted map of the cited Angel–Schramm support and is consistent with conditional uniformity given n, at a resolution that rejects a 25 % mirrored split-mass shift in every cell and a 5 % shift in most cells. B3 is narrowed for **small polygons and small n only**; errors confined to larger m or n, history-dependent errors that keep symmetry at the resolution here, and B4 remain open. The injectivity argument (§2.2) is a reasoned claim checked only indirectly (no support-size violation in any of 54 arm-cells). This is a sampler-correctness control, not evidence about emergent dimension; Issue #37 remains UNDECIDABLE.

**Review status:** not yet reviewed. A separate later-pass session should check §2.2, the mutant construction, the test statistics and re-run a subset (e.g. the unit tests and a k = 99 smoke) before merge.

## 8. Later-pass review (2026-12-09, afternoon)

**Decision: PASS (scoped).** Reviewer: a separate scheduled Director session (`rd-claude-20261209T163943Z-07efd746ce95`), same model family as the author; AI-mediated, not external peer review. Reviewed head `5388d768f8e8ec5beeab5fc3971bbca2d89b9c3a`; CI on that head: push [48306645094](https://github.com/shaden7/emergence-lab/actions/runs/48306645094) and PR [48306693439](https://github.com/shaden7/emergence-lab/actions/runs/48306693439), success.

**Freeze integrity.** `git diff 01eaa78 5388d76` touches only this record (§7 heading and body added, the "*(added after execution)*" placeholder removed) and `results.json`; §1–§6 and the script are unchanged. Script sha256 `1f8e7632…` and module sha256 `58c82f59…` match the manifest; `src/` is not changed by the PR.

**Checks executed in this session (sandbox, Python 3.13.18, 2 vCPUs):**
- Unit tests: `tests/test_uipt_b3_conditional_uniformity.py` and `tests/test_uipt_peeling_independent.py`, 36 passed.
- **Mutant construction (independent re-computation):** for m = 2–8 the unmodified split probabilities satisfy p(i) = p(m+1−i) exactly; for f = 1/4 and 1/20 the mutant tables sum to one, change the split law, leave p(new) unchanged and give exactly the same law of the unordered piece pair {i−1, m−i}. Read against `_add_triangle`: split index i produces pieces with boundary parameters i−1 (arc of i darts plus one new dart) and m−i, as the record states. The patch is effective: `_fill_free_component` looks up the module-global `free_transition_probabilities` at each step, and `kernel()` is entered inside `run_chunk`, i.e. in the worker process.
- **Cell table:** `predicted_per_map` and φ(n, m) reproduce every entry of the §3 table. As a consistency check (not a test), the exact partial sums Σ_{n<300} φ(n, m)(2/27)^n fall below the module's Z_m by 4.2e−4, 4.7e−3 and 4.9e−2 for m = 1, 2, 3, consistent with the slowly decaying n^(−5/2) tail.
- **χ² handling of unobserved maps:** `uniformity_test` adds (φ − distinct)·E for unobserved maps and uses dof φ − 1 — the correct Pearson statistic over all φ cells.
- **Reproduction:** the full null arm for m = 1 (k = 67, 400,000 maps, 2 workers, 29 s wall) was re-run. Size counts, caps (3), the four U(1, n) statistics and p-values, and S(1) are **bit-identical** to `results.json`.
- **k = 99 smoke** (`run(..., 3000, 1, k_override=99)`): null arm 0 rejections (min p 0.12), gate already rejected in 5 cells, support ≤ φ everywhere. The smoke verdict is FAIL only because four coverage cells are incomplete at N = 3000 (e.g. m = 3, n = 2: 276/560 maps), which is expected: coverage is defined for N = 400,000. This is not a defect of the frozen run, but the verdict function does not guard against being called at a sample size the coverage rule was not designed for.
- `results.json` values agree with every number quoted in §7.

**Injectivity (§2.2).** The argument holds. The face successor equals twin∘σ, so every dart of the fixed disk (root triangle plus the m − 1 added triangles) is reached from the root dart by a fixed word in σ and twin through internal edges of the disk. `_close_empty_digon` re-twins only darts on the polygon boundary or inside the filling, never internal edges of the disk. A rooted isomorphism therefore fixes the disk dart by dart and restricts to a boundary-fixing isomorphism of the fillings, and such fillings have no non-trivial automorphisms. The evidence is also stronger than "indirect": in the 11 coverage cells, all φ(n, m) codes were observed. Since the sampler can produce at most φ(n, m) distinct fillings (structural checks) and the code count cannot exceed the filling count, the code map is a bijection on those cells. For U(1,4), U(2,3) and U(3,3), injectivity rests on the argument alone.

**Counterexample attempts and residual limitations.**
- The gate shows power only against a reflection-breaking split error. An error that keeps the volume law and reflection symmetry (history-dependent or non-Markov) is not covered, as §2.3 states.
- The sparse cells (≈ 6–7 expected per map in U(1,4) and U(3,3)) rely on the large-dof χ² approximation. They are not decisive for the verdict: the null passes every cell, and the gate is rejected at p ≤ 3.5e−101.
- B3 is narrowed for m ≤ 3 and n ≤ 4 only. B4, larger m or n, and the UIPT kernel remain open.

No revision required. Merge eligible with an expected-head guard on the head that carries this section, once CI on that head is green.
