# Issue #37 — causal-set gate 1: frozen extension measurement E1 (d_m / d_c calibration inputs)

**Status:** sections 1–7 are **frozen** in the commit that adds this file. That is before any E1 seed (namespace `[20261211, 37, 5, arm, rep]`) is drawn. E1 is **non-gated** and **non-confirmatory**: it draws no Issue-37 target seeds and computes no walk, Q curve, n̄ slope or UV/IR contrast. Gate 1 of the [calibration/power memo](ISSUE37_CALIBRATION_POWER_DESIGN_20261128.md) is **not** passed by this record. Issue #37 remains **UNDECIDABLE**.

- Script: `scripts/causal_set_e1_extension.py`. Its sha256 at freeze is recorded in the run manifest.
- Tests: `tests/test_causal_set_e1_extension.py`.
- Specification source: [d_m / d_c proposal](ISSUE37_CAUSAL_SET_DM_DC_PROPOSAL_20261211.md) §6 (E1), as amended by its §10 later-pass review, conditions 1–3. Each amendment is listed in §5.

## 1. Question

At the merged scalable path (PR #128, N ≤ 20 000), what do the proposal's selection inputs look like for the d_m grid {2, 2.5, 3, 4}?
- the edge reach s_e(d_m);
- connectivity;
- the IR ratio d/s of path metric to Euclidean separation;
- singleton fractions for d_c^(s) ∈ {1.5, 2, 3};
- root-ball stability;
- P4 retention.

Does D1 select a d_m?

## 2. Arms, geometry and seeds

| Arm | Purpose | Slab | Pairs analysed | S |
|---|---|---|---|---|
| **E1-T** (runs first) | top-censoring check (condition 1) | sprinkled at T′ = 6.5, L = 38 (Poisson mean 9386); analysed truncated to t < 4.5 and untruncated | antichain pairs, s < 5, both ends within Euclidean 8 of the origin | 10 |
| **E1-M** | main measurement | T = 4.5, L = 65 (Poisson mean 19 012.5) | antichain pairs, s < 5, both ends in disc_out | 20 |

- **Seeds:** `numpy.random.default_rng(SeedSequence([20261211, 37, 5, arm, rep]))`, with arm 0 = E1-T and arm 1 = E1-M.
- **Timing namespace:** `[20261211, 37, 5, 999, arm, rep]`, 2 reps per arm; values not reported.
- **Cap:** a Poisson draw above 20 000 is recorded as a refusal and not redrawn. P(N > 20 000) = 6·10⁻¹³ for E1-M.
- **E1-M geometry:**
  - Roots: P2 minimal elements, side-safe, with |xy| ≤ R_ROOT = 3.
  - disc_in: |xy| ≤ 25.5, which is R_ROOT + R_MAX (21.5) + δ_p (1).
  - disc_out: |xy| ≤ 26.5 (δ_p doubled).
  - Side margin: L/2 − 26.5 = 6.

## 3. Definitions and frozen rules

All definitions are carried unchanged from the merged [spatial reference](ISSUE37_CAUSAL_SET_SPATIAL_REFERENCE_20261127.md):
- the exclusive suspended count;
- the minimum-common-future predistance d̃ = 2(V/ζ₃)^(1/3), with ζ₃ = π/3;
- strict edge rule d̃ < d_m;
- side-unsafe witnesses (class `side`);
- `nocf`.

**V = 0 is kept, not regularized** (spatial reference §2). It gives d̃ = 0, zero-weight edges, and a path *pseudometric*. See §6.

**3.1 Top censoring (condition 1, top part).** E1-T compares each pair's minimum volume with and without the elements above T = 4.5.

Three structural identities are asserted (the run aborts if any fails):
- truncation is a Poisson sprinkling of M(4.5, 38, 38);
- the minimal elements are identical;
- volumes below T are identical.

A pair is **edge-censored at d_m** if, between the two analyses, either:
- its edge status (kept and d̃ < d_m) changes, or
- its edge weight changes.

The fraction of pairs whose V changes at all is reported separately.

An s-bin (width 0.5) is **top-usable at d_m** iff its edge-censored fraction is ≤ 1 %.

*Rationale (planning heuristic, not a measurement):* an element above T has, in the continuum, roughly 40 non-minimal elements in its past, whereas an edge needs V ≤ 8 at d_m = 4. Edge-relevant censoring should therefore be rare even where nocf/V changes are common. This is exactly what E1-T tests.

**Gate on E1-T:** if any bin that contains E1-T edges at some d_m is not top-usable, E1-M is **not** run as frozen. Instead, a raised T is frozen in a new record before any E1-M seed is drawn.

**3.2 Side censoring (condition 1, side part).** E1-M records per-bin fractions of nocf, side and kept pairs, and of pairs that are future-unsafe at g = 2.

A bin is **side-usable** iff its side fraction is ≤ 1 %.

s_e(d_m) is **defined** only if every bin containing an edge (both ends in disc_in) is both top-usable and side-usable, and no edge falls in the last fine bin [4.95, 5). Otherwise s_e(d_m) is reported as **not covered**, and D1 fails at that d_m.

s_e is the upper edge of the 0.05-wide histogram bin holding the q99.9 of edge s.

**3.3 Radius coverage.** For each root and d_m, Dijkstra is run twice: on the disc_in graph and on the disc_out graph. A root is **stable at R** iff both runs give the same vertex set with d ≤ R and the same distances (within 10⁻⁹).

R is **covered** iff ≥ 0.99 of the pooled roots are stable at R.

If R = 18 is not covered at the D1-selected d_m, the d_c^(s) = 2, σ_K = 8 transport arm is reported as **not covered**, not truncated. The same holds for R = 16 (taken as R = 18 coverage) and the d_c^H = 8 geometry point.

**3.4 Fixed, value-blind evaluation order (condition 2).** Evaluate in this order. The radii are fixed now.

1. **D1 — d_m:** the smallest grid value with
   - (a) ≥ 0.99 of pooled roots whose disc_in graph reaches **every** vertex within Euclidean 14 of the root;
   - (b) pooled median of d/s in [0.95, 1.05], over root–vertex pairs with Euclidean 8 ≤ s ≤ 16 whose distance is stable (identical in both graphs);
   - (c) s_e(d_m) defined (§3.2).

   The d/s median is read from a 0.01-wide histogram on [0.5, 2.5]. If no d_m passes, d_m stays open, gate 1 stays blocked, and no threshold is relaxed.
2. **D2 — d_c^(s)** (only if D1 selects): the smallest of {1.5, 2, 3} whose singleton fraction is ≤ 0.01.
   - Singleton: no other vertex within path distance d_c^(s). Equivalently, the minimum incident edge weight is > d_c^(s).
   - Computed among vertices within path distance 14 of any root, at the selected d_m.
   - The next value up is the mandatory sensitivity arm.
3. **D3 — σ_K, d_c,K:** last. It uses the s_e from D1 and §3.3 coverage, and requires every P4 retained fraction (kept and future-safe g = 2, s-bins [0, 3) and [3, 5), pairs with both ends within path distance R of one root) ≥ 0.95 at the needed R.

None of D1–D3 uses a slope, a Q curve or a UV/IR contrast.

**3.5 Analytic controls (Mecke; no fitted parameter).** For each arm:
- E[n_safe] = ∫₀^min(T, L/2) (L − 2t)² e^(−πt³/3) dt;
- E[n_roots] = π R_ROOT² ∫₀^T e^(−πt³/3) dt (exact because R_ROOT + T < L/2).

PASS iff |z| < 3 for both controls in both arms. On FAIL, no other output is used.

## 4. Budget

Timing (namespace 999, this sandbox, 2 vCPU, 1 process): about 2.8 s per E1-T and 10 s per E1-M sprinkling, and 0.53 GB peak RSS. Projection: 10 × 3 + 20 × 11 ≈ 4 CPU-min, against a budget of ≤ 30 CPU-min. Sandbox only; no Lightsail use.

## 5. Amendments to proposal §6 (with reasons)

| Item | Proposal | Frozen | Reason |
|---|---|---|---|
| Top censoring | not addressed | arm E1-T, edge-relevant definition, gate on E1-M | review condition 1 |
| Root disc | r_root = 5 | 3 (≈ 25 roots per sprinkling, ≈ 500 pooled) | room for the doubled-δ_p stability graph inside a 6-unit side margin |
| δ_p, h | unspecified, h = 3 | δ_p = 1 (doubled to 2); side margin 6 | review: witness heights at s < 5 exceed 3 |
| D1(a) region | "pair-inclusion disc" | Euclidean 14 around each root | condition 2 (value-blind radius) |
| D1(b) band | R_an/2 ≤ s ≤ R_an | Euclidean 8 ≤ s ≤ 16 | condition 2 |
| D2 region | within R_s | path distance 14 | condition 2 |
| R coverage | "flag root" | ≥ 0.99 of roots stable at R | needed for a decision |

## 6. Disclosure: what was seen before freezing

**Timing-run inspection.** The producer inspected the timing-run summary (namespace 999, 2 + 2 sprinklings) to find bugs before freezing.

It showed:
- **Many V = 0 pairs** (thousands per E1-M sprinkling), hence zero-weight edges. These are a definitional consequence of the exclusive count: a common-future link with nothing between A and it.
- d̃ is quantized: d̃(V = 1) = 1.97 < 2 < d̃(2) = 2.48. **So d_m = 2 admits exactly V ∈ {0, 1}.**
- Path balls of radius 6 already reach the disc edge, so root stability was low at every R.
- d/s medians are well below 0.95.
- Edges reach the s < 5 cap at d_m = 4.

These timing values are **not results**. They are disclosed because they make a **D1 failure at every d_m likely**, and that expectation exists before the frozen run.

**Changes made after the inspection** (diagnostics and guards only):
- per-bin V histograms and the median d̃ − s;
- an assertion that zero-weight edges reach scipy's Dijkstra (explicit sparse zeros are edges);
- the `s_e_capped` flag;
- the R-coverage rule (§3.3);
- warning suppression.

**No grid, threshold, radius, T, L, S, seed namespace or rule order was changed** in response to the timing values.

**Correction to PR #130 (mathematical).** The proposal (§2) calls the path metric "a true metric on each component". With V = 0 edges allowed, it is a **pseudometric**: d(u, v) = 0 for distinct u, v is possible. The R_s support bound uses only the triangle inequality and is unaffected.

## 7. Literature comparison (condition 3): explicit waiver for E1 only

The ESV papers (arXiv:1809.06192, 1905.13498) could not be read. The fetch failed for the third time on an unanswered permission request, in this run and the two before it, and it was not retried or worked around.

**Waiver, scoped to E1:**
- E1 measures *all four* grid values of d_m with value-blind rules, and reports per-bin V distributions independent of d_m. A published d_m inside [2, 4] is covered directly. One outside it is visible from the V histograms (d̃ < d_m ⟺ V < ζ₃(d_m/2)³).
- E1 freezes nothing for gate 1.

**Not waived:** the comparison remains a **hard blocker for the gate-1 contract** (the P1–P5 freeze). In particular, whether ESV use the exclusive count with V = 0 allowed, as the merged spatial reference states, or a convention that removes the zero-volume degeneracy, must be checked against the papers.

---

*Sections 8 onwards (results) are added only after the frozen run.*
