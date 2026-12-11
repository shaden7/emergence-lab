# Issue #37 — causal-set gate 1: design proposal for d_m and d_c (and the resulting s_e and R_an)

**Status:** design only. This record proposes how the ESV meso-cutoff d_m, the spatial cutoff grid d_c, and from them the edge scale s_e and analysis radius R_an are to be chosen. It freezes no numerical value for a target run, draws no seeds (of any namespace) and runs no sprinkling. Gate 1 of the [calibration/power memo](ISSUE37_CALIBRATION_POWER_DESIGN_20261128.md) §5 is **not** passed. Issue #37 remains **UNDECIDABLE**.

The only computation is `scripts/causal_set_dm_dc_envelope.py`. It uses no random numbers. Its output is `docs/experiments/2026-12-11-causal-set-dm-dc-envelope/envelope.json`. It contains one exact integral; every other number in it is a labelled continuum or diffusive **planning heuristic**, not a measurement.

## 1. Question

The [PR #129 handoff](RESEARCH_STATE.md) asked for a proposal for d_m and d_c that checks two conditions: s_e < 3 and R_an + s_e ≤ 6. That is the envelope measured in PR #129 (pairs with s < 3, both endpoints within R ≤ 6 of one P2 root). If the conditions fail, the proposal must specify the extension measurement.

Answer of this record, in short:
- **The PR #129 envelope does not cover any admissible design.** The reason is the analysis radius, not s_e.
- An extension measurement **E1** is specified in §6. It fits under the merged scalable path's N ≤ 20 000 cap.

## 2. Definitions carried from merged records

These definitions are carried unchanged from the [spatial reference](ISSUE37_CAUSAL_SET_SPATIAL_REFERENCE_20261127.md) and the [finite-region audit](ISSUE37_CAUSAL_SET_FINITE_REGION_AUDIT_20261127.md).

- **Predistance:** d̃(a, b) = 2 (V(a, b)/ζ₃)^(1/3), with ζ₃ = π/3. Here V is the minimum exclusive suspended count over common-future witnesses. Units: ρ = 1, lengths in ρ^(−1/3). For the continuum flat t = 0 surface, the minimal witness of two points at separation s is the apex at height s/2. Its cone has volume (π/3)(s/2)³, so d̃ = s there. This is a continuum identity, not a finite-density statement.
- **d_m:** strict path-edge rule d̃ < d_m. The path metric d is the shortest-path sum (Dijkstra). It is a true metric on each component.
- **d_c:** inclusive neighbour rule d ≤ d_c. Only off-diagonal edges go into the input graph; the self-inclusive kernel adds the single self-choice.
- **Geometry channel:** d_H^eff(d_c) = log₂ n̄(2d_c)/n̄(d_c), using a grid of d_c values.
- **Transport channel:** self-inclusive walk on the d ≤ d_c graph at a fixed neighbour radius, here called d_c^(s). Q(σ) is the mean return probability after σ steps. The slope is d_s^eff(σ) = −2 log₂ Q(2σ)/Q(σ).

The memo writes "spatial cutoff grid d_c" for both channels. This record separates the roles explicitly, because they set different radii:
- the **geometry grid** d_c^H = {d_c,1 < … < d_c,K};
- the **single transport neighbour radius** d_c^(s), with one sensitivity value.

Both remain the same ESV d ≤ d_c rule.

## 3. Making s_e and R_an precise

**s_e (edge scale), as a function of d_m.** s_e(d_m) is the 0.999 quantile of the Euclidean separation s among central kept pairs with d̃ < d_m. "Central kept" means within the PR #129 root proximity and side-retained.

So s_e is a **measured** quantity: it is the spatial reach of a path edge. It is not simply d_m:
- Finite-density witnesses sit above the continuum apex (PR #127/#129: witness gap median ≈ 0.8, q99 1.5–1.8). This pushes d̃ above s at short range.
- Fluctuations of V can also push d̃ below s.

No repository artifact stores d̃, so s_e(d_m) is not known for any d_m.

**R_an (analysis radius), in the path metric d.** R_an = max(R_H, R_s), where:
- **Geometry:** R_H = 2 · d_c,K. The slope at the largest grid point needs n̄(2d_c,K).
- **Transport (exact):** a closed walk of m steps reaches at most hop ⌊m/2⌋. The vertex reached there needs its own neighbour count |N_c(e)|, which looks a further d_c^(s) out. Because d is a metric and each hop has d ≤ d_c^(s), Q(m) depends only on the path-metric ball of radius (⌊m/2⌋ + 1)·d_c^(s) around the root. The dyadic slope at σ_K also needs Q(2σ_K). Hence

  R_s = (σ_K + 1) · d_c^(s).

  This is an **exact support bound**, not a tail approximation. The walk can be computed exactly on that ball, with no truncation error. A Gaussian escape heuristic (in `envelope.json`) gives smaller radii, but it is not needed and is not proposed.

**Conversion to a Euclidean region.** R_an is a path-metric radius. Before the pair-inclusion region for a root can be fixed in Euclidean terms, the ratio d/s at scales up to R_an must be measured. The pair-inclusion region is the Euclidean disc around the root, of radius R_an + s_e + δ_p. The margin δ_p is fixed by a stability rule (§6, item E1.4).

## 4. Envelope check against PR #129 (R ≤ 6, s < 3)

The exact antichain area density is the side-safe minimal-element density λ = ∫₀^∞ exp(−πt³/3) dt = 0.8794 per unit area (`envelope.json`). The PR #129 artifacts agree: |A|/L² = 0.886 (k2), 0.886 (k3), 0.883 (k4), with the small excess coming from side-induced minimal elements.

Continuum heuristic (if d were s), from `envelope.json`:

| d (ρ^(−1/3)) | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 8 |
|---|---|---|---|---|---|---|---|
| n̄(d) = 1 + λπd² | 1.7 | 3.8 | 7.2 | 12.1 | 25.9 | 45.2 | 178 |
| P(no other point within d) | 0.50 | 0.063 | 0.002 | 1.6·10⁻⁵ | ≈0 | ≈0 | ≈0 |

**Geometry.** The finite-density predistance has an upward bias of order the witness gap, about 1–2 ρ^(−1/3), at short range. This is a hypothesis, to be measured in E1.
- A non-degenerate IR reference for the d_H slope therefore needs d_c,K well above that scale. The smallest grid that has any IR point clearly above it is dyadic up to d_c,K = 4 (R_H = 8). The proposed grid goes to 8 (R_H = 16).
- With R ≤ 6 and s_e ≥ 1, R_H ≤ 5, so d_c,K ≤ 2.5. Every grid point would then lie inside the discreteness scale. Under memo §2, this has no admissible IR reference, so the cell is **UNDECIDABLE**.

**Transport.** Exact R_s = (σ_K + 1)·d_c^(s):

| d_c^(s) | σ_K = 2 | σ_K = 4 | σ_K = 8 | σ_K = 16 |
|---|---|---|---|---|
| 1.5 | 4.5 | 7.5 | 13.5 | 25.5 |
| 2 | 6 | 10 | 18 | 34 |
| 3 | 9 | 15 | 27 | 51 |

With R ≤ 6 − s_e, only σ_K ≤ 2 at d_c^(s) ≤ 1.5 fits. That leaves at most the slope points σ ∈ {1, 2}, with no IR window. (Review note, §10: the off-grid value d_c^(s) = 1 would allow σ_K = 4, R_s = 5; it is excluded only by the D2 singleton heuristic, P_iso ≈ 0.063 > 0.01, and would still give no IR window.)

**Conclusion (conditional on the short-range bias hypothesis of §8 and the D2 heuristic; see §10):** the envelope check **fails** for every admissible combination. It fails through R_an; s_e < 3 alone is not the binding condition. An extension measurement is therefore required (§6).

## 5. Proposed selection rules (proposals; frozen only in a later reviewed contract)

**Grids** (all in ρ^(−1/3)):

| Quantity | Proposed values |
|---|---|
| d_m | {2.0, 2.5, 3.0, 4.0} |
| d_c^H (geometry) | {1, 2, 4, 8}; R_H = 16 |
| d_c^(s) (transport) | {1.5, 2, 3} |
| σ (transport slope points) | {1, 2, 4, 8}; needs Q up to 16 steps |

**D1 — d_m.** Choose the smallest grid value meeting both conditions below in the non-gated E1 data:
- (a) **Connectivity:** at least 0.99 of all P2 roots, pooled, have a single connected component under d̃ < d_m within their pair-inclusion disc.
- (b) **IR consistency:** the pooled median of d/s, over central pairs with R_an/2 ≤ s ≤ R_an, lies within [0.95, 1.05].

If no grid value passes, d_m stays open and gate 1 stays blocked. Thresholds are not relaxed afterwards.

**D2 — d_c^(s).** Choose the smallest grid value whose pooled fraction of singleton vertices (no off-diagonal neighbour) among vertices within R_s of a root is ≤ 0.01. The next grid value up is a mandatory sensitivity arm.

**D3 — σ_K and d_c,K.** Choose the largest values on their grids such that the resulting R_an + s_e + δ_p fits the E1 geometry (§6) with every P4 retained fraction ≥ 0.95.

**Selection rules apply only to the quantities named above.** The selection may not use:
- any d_H^eff or d_s^eff slope value;
- Q curves;
- UV/IR contrasts.

**Why D1(b) is allowed.** Tuning d_m against the flat-space answer d ≈ s in the IR is a **kinematical control**. The memo already labels the causal-set d_H channel as kinematical for this reason. It does not use the UV flow that Issue #37 asks about.

**Caution (hypothesis-level) on D2.** Sparse neighbour graphs at small d_c^(s) can by themselves produce a lower UV return-probability slope. Picking d_c^(s) large enough to remove singletons may therefore remove a discreteness effect rather than calibrate one. That is why the next grid value up is a mandatory arm and the outcome must be reported as conditional on the operator choice. Under memo §4.3, a UV decrease that disappears when d_c^(s) is raised one grid step would be ARTIFACT evidence only if the matched control shows it. It is not ARTIFACT by assumption.

**No cross-model map.** None of these values is compared with or derived from UIPT r or s windows. The memo forbids d_c = r, σ = s and r = √s.

## 6. Extension measurement E1 (specification for a later frozen record)

E1 is **non-gated**. Its script, configuration and seed namespace must be frozen in a separate commit before any seed is drawn, as was done for PR #127/#129. This record does not freeze it.

**E1.1 Region.** Slab T = 4.5, L = 65. The Poisson mean is 19 012.5. P(N > 20 000) = 6.0·10⁻¹³ (exact Poisson tail, 5.98·10⁻¹³; corrected in the §10 review from 5.8·10⁻¹³; z ≈ 7.2), so cap refusals are negligible; any refusal is recorded, not redrawn. The packed relation needs about 48 MiB at the cap.

**E1.2 Roots.** P2 roots restricted to the central disc |x| ≤ r_root = 5. That gives about λπ·25 ≈ 69 roots per sprinkling (heuristic). The disc replaces the L/4 square so that R can grow.

**E1.3 Radius budget.** r_root + R + s_e + h ≤ L/2, with side margin h = 3. The margin h covers the witness-height q99 of 2.9–3.3 measured in the PR #127 review. With s_e ≤ 3 this gives R ≤ 21.5 (`envelope.json`: 22.3 at L = 66.7).
- This covers R_H = 16.
- For transport it covers d_c^(s) = 2 with σ_K = 8 (R_s = 18), and d_c^(s) = 1.5 with σ_K = 8 (13.5).
- It does **not** cover d_c^(s) = 3 at σ_K = 8 (27). That arm would be limited to σ_K = 4 (R_s = 15).

**E1.4 Per sprinkling** (for each d_m on the grid):
- d̃ and s for all central kept pairs with s < 5;
- path metric d from every root, by Dijkstra over pairs within the pair-inclusion disc;
- **stability check:** recompute with δ_p doubled; neighbour sets at all radii ≤ R must be identical, otherwise the root is flagged;
- d/s ratios;
- connectivity and singleton fractions;
- P4 retained fractions at R ∈ {6, 10, 14, 18, 21.5};
- wall time and peak RSS.

**E1.5 Not computed in E1:** walks, Q, n̄ slopes or any UV/IR contrast.

**E1.6 Size and budget.** S = 20 sprinklings, after a 2-sprinkling timing run in a separate namespace. Budget ≤ 30 CPU-min, sandbox only, no Lightsail use. If the timing run projects more than the budget, reduce S and record the reduction **before** drawing any E1 seed.

**E1.7 Analytic control.** Mecke E[n_safe] for the disc-restricted root count, z < 3, as in PR #127/#129. On FAIL, no other output is used.

If s_e(d_m) ≥ 3 at the d_m chosen by D1, E1.3 shrinks R accordingly. If R_an then no longer fits, the next step is a larger-N path (bitset cap above 20 000 with its own oracle check), **not** a relaxed threshold.

## 7. Literature comparison: not done in this session

The published ESV values for the meso-cutoff and diffusion cutoff (Eichhorn, Surya & Versteegen 2018, [arXiv:1809.06192](https://arxiv.org/abs/1809.06192); 2019, [arXiv:1905.13498](https://arxiv.org/abs/1905.13498)) could not be read in this session. The page fetch was not permitted, and it was not retried or worked around. No value in this record comes from those papers.

A later pass must compare the grids in §5 with the published choices and their stated rationale before any freeze. The repository records already establish only:
- the definitions in §2;
- that the published 3D patch is underspecified (finite-region audit §1).

## 8. Evidence classification

- **Mathematical facts:**
  - the side-safe minimal-element area density λ = ∫₀^∞ e^(−πt³/3) dt = 0.8794;
  - d̃ = s for the continuum apex witness;
  - the exact support bound R_s = (σ_K + 1)·d_c^(s), which follows from the metric property of d and the self-inclusive transition rule.
- **Numerical observation (existing artifacts, re-read):** |A|/L² = 0.883–0.886 in PR #129 k2–k4, consistent with λ plus side-induced minima.
- **Planning heuristics (not measurements):** the continuum neighbour counts, isolation probabilities and Gaussian escape radii in `envelope.json`.
- **Hypotheses:** an upward short-range predistance bias of order 1–2 ρ^(−1/3), which implies that d_c below about 2 lies inside the discreteness scale; and that E1 fits the N ≤ 20 000 cap in the stated budget.
- **Proposals:** D1–D3, the grids, and the E1 specification.
- **Not established:** any frozen d_m, d_c, s_e, R_an, T, L, g_q or P1–P5; a gate-1 pass; any Issue-37 outcome.

## 9. Next single informative step

Freeze E1 (§6) as a script and record in one commit, run it once, and fill a §5-style result section. If D1 passes, that yields s_e(d_m) and the d/s calibration. Only then can the gate-1 contract (P1–P5 with d_m, d_c^H, d_c^(s), σ_K, T, L, g_q) be written for review.

## 10. Later-pass review (2026-12-11, Director run rd-claude-20261211T083956Z-5b6866eb8c57)

**Decision: PASS (scoped)** for integration as a **design proposal**. This is not acceptance of any frozen value, and not of E1 as specified. The review was AI-mediated, from the same model family as the producer, in a separate session. It is not external peer review. Reviewed head: 1f138e6. CI on that head: push 48716331794 and PR 48716361346, both success.

**Checks actually executed:**
- **Script reproduction.** `scripts/causal_set_dm_dc_envelope.py` was re-run. Its output is byte-identical to `envelope.json`.
- **λ, independently.** The closed form Γ(4/3)·(3/π)^(1/3) = 0.879357 agrees with the quadrature to 2·10⁻¹⁶.
- **E1 arithmetic.**
  - Poisson mean 19 012.5.
  - P(N > 20 000) = 5.98·10⁻¹³ (scipy `poisson.sf`). This **corrects** the 5.8·10⁻¹³ in §6, E1.1; no conclusion changes.
  - z = 7.16; packed relation 47.7 MiB; roots ≈ 69.1; R ≤ 65/2 − 5 − 3 − 3 = 21.5.
  - The R_s table entries were confirmed.
- **R_s support bound (argument checked; accepted).**
  - A closed walk of length 2σ_K reaches hop at most σ_K.
  - By the triangle inequality, that vertex is within σ_K·d_c^(s) of the root.
  - Its transition law needs only the membership of its own d ≤ d_c^(s) neighbours, which lie within (σ_K + 1)·d_c^(s).
  - Dijkstra distances ≤ R are determined by the subgraph of vertices at d ≤ R, so the ball itself is computable exactly. This holds provided the pair-inclusion disc contains every edge of that subgraph, which is exactly what the E1.4 δ_p stability check must establish.
- **No slope / Q / contrast use in D1–D3.** Confirmed: D1(a), D1(b), D2 and D3 use only connectivity, d/s, singleton fractions and P4 retention.
- **Envelope argument (§4).** Accepted as **conditional**. It relies on two hypotheses: the short-range bias hypothesis (§8), and the D2 singleton heuristic, which excludes the off-grid d_c^(s) = 1 (σ_K = 4 would fit R_s = 5). Neither changes the conclusion that the PR #129 envelope has no IR window, but the wording in §4 is now marked conditional. The decision it supports, to measure a larger region, is low-risk: E1 is a superset of the PR #129 envelope.

**Findings that bind the later E1 freeze** (not fixed here, because E1 is to be frozen in its own record):
1. **Censoring at s < 5 is not validated.**
   - T = 4.5 and h = 3 rest on witness heights measured only for s < 3. The PR #129 record itself (§5.4) gives t_c q99 = 3.38–3.47 already for 2 ≤ s < 3. That is above h = 3, and §6 E1.3 cites the smaller s < 2 values (2.9–3.3).
   - Continuum extrapolation (hypothesis, not a measurement): t\* ≈ (t_a + t_b + s)/2 ≈ 3 at s = 5, plus a gap q99 ≈ 1.5. This places q99 witnesses at or above T = 4.5 for s ≳ 4.
   - Top-censored witnesses bias V and hence d̃ **upward**. That would bias s_e, connectivity (D1(a)) and d/s (D1(b)).
   - **Required at freeze:** E1 must record top- and side-censored pair fractions per s-bin (width 0.5) and use for s_e and D1 only bins with censoring ≤ 1 %. Otherwise T and h must be raised, and the cap-implied R reduced, **before** any seed is drawn. If R then falls below R_s = 18, the d_c^(s) = 2, σ_K = 8 arm is reported as not covered rather than truncated.
2. **Circular ordering in D1–D3.**
   - D1(b) uses the band R_an/2 ≤ s ≤ R_an, but R_an depends on D2/D3.
   - D2 uses "within R_s of a root", but R_s depends on σ_K from D3.
   - D3 uses s_e(d_m) from D1.
   - **Required at freeze:** a fixed, value-blind evaluation order and radii. One admissible choice:
     1. D1(b) on a fixed Euclidean band 8 ≤ s ≤ 16;
     2. D2 on all vertices within the fixed radius R = 14 of a root;
     3. D3 last.
   The chosen values must be written before E1 runs.
3. **Literature comparison (§7) still not done.** The arXiv fetch was attempted again in this run, for abstract and PDF of both papers. It failed on an unanswered permission request and was not retried or worked around. The §5 grids remain unchecked against the published ESV choices. This must be resolved (or explicitly waived with rationale) before the E1 freeze.

**Not changed:** no grid, rule or E1 number other than the Poisson tail figure. Issue #37 remains **UNDECIDABLE**; gate 1 is not passed.
