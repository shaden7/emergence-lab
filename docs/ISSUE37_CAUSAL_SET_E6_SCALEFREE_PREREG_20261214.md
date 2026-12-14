# Issue #37 — causal-set arm: E6 preregistration (scale-free path calibration at the target scale)

**Status:** PREREGISTRATION, frozen at the merge of PR #147. First later-pass review 2026-12-14 (afternoon): REVISE; that reviewer added the boundary-proximity bound (§3 boundary class, §5a, commit e64a090) and the §9a transport row and once-only spec (cce0cf6). Second later-pass review 2026-12-14 (evening) of e64a090 and cce0cf6: **PASS** with a clarifying note in §5a that changes no rule, number or threshold. `PREREGISTERED = True` in `scripts/causal_set_e6_scalefree.py`; the once-only spec can be dispatched only from `main`, so the review/merge gate is what keeps namespaces 12–14 unused until then. Sections 1–8 are frozen. No seed of namespaces [20261212, 37, 12 | 13 | 14, rep] had been drawn at freeze. Builds on the [E6 design note](ISSUE37_CAUSAL_SET_E6_DESIGN_NOTE_20261214.md) (review PASS, incl. §7) and the memory-lean exact witness path (PR #146, review PASS).

## 1. Question and hypothesis

**Question.** On the ESV spatial graph of the 2+1 Minkowski slab (minimal-element antichain, vertex-count edge rule d̃ < ℓ), is the median path ratio d/s for core–core pairs described by a scale-free form d/s = μ + c/x, x = s/ℓ, whose parameters
(i) predict the curve beyond the fit range (x ∈ [2.5, 4]) without refitting, and
(ii) hold at another cutoff ℓ, at the same L/ℓ?

**Hypothesis H_SF (from E5, exploratory, chosen after seeing E5 data).** d/s = μ + c/x with μ ≈ 0.80, c ≈ 0.06. The E5 numbers chose the form. They are not evidence for it (design note §1).

**What a positive result would and would not mean.** A pass makes d_cal = (d − cℓ)/μ a *candidate* D1(b) estimator. Adopting it changes the gate-1 contract and needs its own reviewed PR (design note §4). A pass is a numerical observation about this construction. It is not evidence about physical spacetime.

## 2. Geometry and arms (review §7 items 1–2)

Margin rule as in E5: h = ℓ/2, T = h + 8, T_a = h + 4. New: **L = 5.5 ℓ in every arm**, so L/ℓ is fixed between the fit, held-out and transport arms. The core is |x|, |y| ≤ L/2 − h, with side 4.5 ℓ. This exceeds the largest analysed separation s = 4ℓ by the margin h.

| arm | ns | ℓ | T | T_a | L | ⟨N⟩ | role |
|---|---|---|---|---|---|---|---|
| fit | 12 | 24 | 20 | 16 | 132 | 348 480 | fit μ, c on x ∈ [0.5, 2.5) |
| heldout | 13 | 24 | 20 | 16 | 132 | 348 480 | P1: x ∈ [2.5, 4) in fresh draws of the same geometry |
| transport | 14 | 32 | 24 | 20 | 176 | 743 424 | P2, P3: other cutoff, same L/ℓ |

10 replicates per arm, seeds `SeedSequence([20261212, 37, ns, rep])`, rep = 0…9. max_elements = ⟨N⟩ + 10σ. A refusal is recorded and counts as a missing replicate.

Everything else is as in E4/E5: the frozen E4 helpers are imported unchanged. That covers sprinkling, side-safety, group order, antichain A, minimum suspended volume over the common future, the side-safe witness rule, d̃ = 2((V+1)/ζ₃)^{1/3}, and edges kept & d̃ < ℓ. The witness inputs come from `causal_set_lean`, which is byte-identical to the dense path, with the exact s < 2T pair cut.

## 3. Observables

- **Per pair (review §7 item 2).** Every unordered core–core pair is assigned to a fine bin of width 0.05 in x. Each fine bin carries its count, the sum of 1/x, and a histogram of d/s on [0.5, 1.5) with resolution 10⁻⁴, plus underflow and overflow bins. Unreachable pairs are counted separately and enter medians as +∞.
- **Band median** m(lo, hi): the lower median (order statistic ⌈n/2⌉) of d/s over the pairs with x ∈ [lo, hi). Its value is the centre of the histogram bin that holds that order statistic, so it is quantised at 10⁻⁴. **Effective x:** u(lo, hi) = mean of 1/x over the same pairs.
- **Weightings** on the same edge set: *vertex* (weight d̃, the observable) and *exact* (weight s, positive control).
- **Boundary class** (vertex weighting; added by the later-pass review, §5a). Each pair also carries b = the smaller of its two endpoints' distances to the nearest slab side, L/2 − max(|x|, |y|). The distance to the boundary of a square is concave, so b is also the closest approach of the straight segment between the pair. Classes in units of ℓ: [0.5, 0.75), [0.75, 1), [1, 1.5), ≥ 1.5 (core pairs have b ≥ h = ℓ/2). Per fine x bin and class: pair count and d/s histogram.
- **Hop counts** (vertex weighting) are recorded per fine x bin. They are descriptive only. Nothing is fitted or tested on hop-conditioned quantities (review §7 item 3).

## 4. Fit (fit arm only)

Analysis bins of width 0.25 on [0.5, 2.5), eight bins. For each bin, M_B is the median over replicates of m_B, and U_B is the median over replicates of u_B. Ordinary least squares of M_B on U_B gives **μ̂, ĉ**. Comparators are reported but not tested: a constant κ (c = 0) and the quadratic μ + c u + e u². Sensitivity: the leave-one-replicate-out range of ĉ.

## 5. Primary tests (no refit)

Within-replicate contrast **Δ = m(3, 4) − m(1, 2)**. It cancels the between-sprinkling level offset. In E5 the analogous contrast had about 0.5× the level spread (§6). The prediction is Δ_pred = ĉ · (u_far − u_near), where u_far and u_near are the medians over the tested arm's replicates.

- **P1 (extrapolation in x).** Heldout arm. Interval [Δ₍₂₎, Δ₍₉₎] (order statistics of 10; coverage of the population median 0.9785).
  - **PASS** if the interval lies in [Δ_pred − 0.005, Δ_pred + 0.005].
  - **FAIL** if the interval lies entirely outside that band.
  - **INCONCLUSIVE** otherwise.
- **P2 (shape transport in ℓ).** The same test on the transport arm, using its own u values.
- **P3 (level transport in ℓ).** R = median m_T(1, 2) / median m_fit(1, 2), with the conservative E5 ratio interval [x₍₂₎/y₍₉₎, x₍₉₎/y₍₂₎] (coverage ≥ 0.957).
  - **TRANSPORTS** if the interval lies in [0.98, 1.02].
  - **DRIFTS-UP** or **DRIFTS-DOWN** if it lies entirely outside on that side.
  - **INCONCLUSIVE** otherwise.

### 5a. Boundary-proximity bound on P1 and P2 (added by the later-pass review, 2026-12-14)

**Why.** Fixing L/ℓ (review §7 item 1) removes the geometry difference *between* arms, but not the one *within* an arm. In a core of side 4.5ℓ, far pairs must reach towards opposite sides. Value-free pair geometry (uniform points in the core): the median b is 1.00ℓ for x ∈ [1, 2) and 0.75ℓ for x ∈ [3, 4); the share of pairs with b < 1.5ℓ is 0.83 and 0.999. So Δ = m(3, 4) − m(1, 2) mixes the x dependence with any dependence on distance to the slab side (the side-safety rule removes witnesses near the sides; geodesics near a side cannot wander outwards). E5 showed a ≈ 0.01 level difference between L/ℓ = 2.5 and 3.5 at matched x (design note §1, review §7 item 1) whose origin is unknown. An effect of that size is twice TOL_D.

**Rule (per tested arm, heldout for P1 and transport for P2):**
- β_r = m_r(1, 2 | class [0.5, 0.75)ℓ) − m_r(1, 2 | class ≥ 1.5ℓ), vertex weighting, per replicate; B = max(|β₍₂₎|, |β₍₉₎|).
- tv = total-variation distance between the boundary-class compositions of the FAR and NEAR pair sets (pair counts pooled over the arm's replicates; value-free).
- Bias bound = B · tv. **Assumption:** a pair's boundary shift in d/s is monotone in its class, so no class shifts by more than the extreme class does.
- If the bias bound exceeds TOL_D/2 = 0.0025, a PASS or FAIL of that arm's contrast is reported as **INCONCLUSIVE (boundary-limited)**. The uncapped verdict and the bound are reported. An INCONCLUSIVE stays INCONCLUSIVE.
- For the planning composition (tv ≈ 0.35 with these classes), the cap binds when B ≳ 0.007.
- The fit arm's β, B and tv are reported descriptively. P3 compares arms with the same L/ℓ and class composition and is not capped.

**Review note (second later-pass review; clarification only, no rule changed).**
- Geometry re-derived independently (value-free Monte Carlo, 4 × 10⁶ uniform core pairs, L = 5.5ℓ): median b 1.003ℓ (x ∈ [1, 2)) and 0.752ℓ (x ∈ [3, 4)); class fractions NEAR 0.269 / 0.228 / 0.331 / 0.172, FAR 0.496 / 0.339 / 0.164 / 0.001; tv = 0.338. The concavity claim was checked on 2 × 10⁴ segments (segment minimum = endpoint minimum).
- B · tv is exact for a shift of means. For medians it is a first-order bound: when the classes have different d/s spreads, the narrower classes weigh more in the mixture median. In a synthetic check with class spreads differing by up to 5× and monotone shifts, the boundary part of the contrast reached at most 1.18 × B · tv. Comparing the bound with TOL_D/2 rather than TOL_D absorbs this: when the cap does not bind, the boundary part stays below ≈ 0.6 TOL_D in those cases.
- B uses the interval endpoints of β, so sampling noise alone can trigger the cap when the per-replicate spread of β is ≳ 0.005. A noise-driven cap gives INCONCLUSIVE (conservative), not a false PASS or FAIL.

**Limitation.** The bound does not see a boundary effect that varies inside class [0.5, 0.75)ℓ, and β is a median difference, not a per-pair shift. A capped result says the design cannot separate x from boundary proximity at this L/ℓ. It is not evidence for or against H_SF. Removing the confound needs a larger L/ℓ, which costs about (L/ℓ)² in N.

**Descriptive only:** observed versus predicted M_B in the six held-out bins of width 0.25 on [2.5, 4) for the heldout and transport arms.

## 6. Tolerances and power (planning values from already-seen E5 data; not E6 data)

- **Tolerance.** TOL_D = 0.005 is a bit less than the difference the test must resolve. Under H_SF, d/s falls from x = 2.5 to x = 3.5 by ĉ(1/2.5 − 1/3.5) ≈ 0.007. The closest alternative, "no further compression beyond the fit range", therefore misses Δ_pred by ≈ 0.007–0.008 at FAR = [3, 4). That is outside the band.
- **E5 spreads (hops arm, 10 replicates, core ≈ 3 160 antichain elements):**
  - Per-replicate level SD of sub-band medians: 0.0037–0.0042; x₍₂₎…x₍₉₎ width 0.007–0.008.
  - Within-replicate contrast m[48, 60] − m[24, 36]: SD 0.0014, width 0.0022.
  - Contrast m[48, 60] − m[12, 24]: SD 0.0022, width 0.0036.
- **E6 core sizes** are ≈ 10 300 (fit and heldout) and ≈ 18 300 (transport), that is 3.3× and 5.8× the E5 hops core. Assuming spreads scale no worse than at E5 size, the expected contrast interval width is ≤ 0.004. A PASS then needs |Δ_obs − Δ_pred| ≲ 0.003. A FAIL is reachable for deviations ≳ 0.007. This is a planning projection, not a guarantee. INCONCLUSIVE is a legitimate outcome.
- **Level tolerance.** TOL_L = 0.02. E5's fit-band level width was 0.026 at core ≈ 1 140, so E5's ±3 % band was not resolvable (E5 R_T INCONCLUSIVE). At 9× and 16× the core, the projected widths are ≈ 0.009 and ≈ 0.007, which makes ±2 % resolvable.
- **Fit uncertainty.** The leave-one-out range of ĉ is reported. If it moves Δ_pred by more than TOL_D/2, the P1 and P2 verdicts are reported with that caveat. The rule itself does not change.

## 7. Controls (all must pass, otherwise the overall verdict is INVALID)

- **Positive control.** Every replicate's exact-weight m(0.5, 4) ≤ 1.02, and no exact-weight d/s below 1 (asserted in-run).
- **Truncation (top-gate) control.** In every s-bin of width 2 up to s = 4ℓ, the fraction of core pairs whose edge status or weight changes under truncation at T_a is ≤ 0.01. The fraction is pooled over the replicates of each arm.
- **Completeness.** 10 status-ok replicates per arm. The Poisson-count z-score is reported.

## 8. Overall verdict (frozen order)

1. If any control fails → **INVALID**. (P1 and P2 verdicts are taken after the §5a boundary cap.)
2. If P1 = PASS, P2 = PASS and P3 = TRANSPORTS → **SCALE-FREE-SUPPORTED**. The form becomes a candidate for a D1(b) proposal in a separate PR.
3. If P1 or P2 = FAIL → **FORM-REFUTED**. The two-parameter form does not extrapolate or transport. Design note §5 alternatives follow.
4. Otherwise → **INCONCLUSIVE**.

No arm, ℓ, geometry, bin, tolerance, interval rule, verdict order or replicate count changes after any replicate of namespaces 12–14 is drawn. The analysis is `summarize_arms` in the script. Synthetic tests check that it recovers a planted form, returns FAIL for a curve that flattens beyond the fit range, detects a level drift, and caps an uncapped FAIL to INCONCLUSIVE when a planted boundary shift (+0.03 on class-0 pairs) drives it.

## 9. Compute and execution plan

- **Host.** GitHub-hosted `ubuntu-latest` (4 vCPU / 16 GB). Free for this public repository.
- **Batch.** One once-only spec with 30 work items (one per arm and replicate), written after the probe below. The chunk timeout is set from the probe with ≥ 1.5× margin.
- **Probe (value-blind).** Spec `configs/batch/issue37-e6-probe-v1.json` (`once: false`). It runs one item per geometry (fit and transport) in the timing namespace [20261212, 37, ns, 999, 0]. Rows and stderr progress lines contain sizes, wall times, peak RSS and host only.
  - Run [49250994496](https://github.com/shaden7/emergence-lab/actions/runs/49250994496), commit 0562188 (measurement code identical to this PR's head; the analysis code was added afterwards).
  - Results: §9a, filled in when the run completes.
- **Projection (after the fit probe and the culling change).** Fit/heldout ≈ 30 min per item. Transport ≈ 2.5–3 h per item: witness ≈ 6× fit (3.4× pairs × 1.7× |Fut(p)|), graph ≈ 5.7× fit (1.8× sources × 3.2× edges per node). This is a projection until the transport probe reports. The once-only spec's chunk timeout follows from the measured transport item, with ≥ 1.5× margin under the 350 min cap.

### 9a. Probe results (run 49250994496, commit 0562188, hosted `ubuntu-latest` 4 vCPU / 15.3 GiB; values from the job log)

| geometry | N | n_A | core | pairs computed / total | inputs s | witness s | graph s (both weightings) | wall min | peak RSS GB |
|---|---|---|---|---|---|---|---|---|---|
| fit (ℓ 24, L 132), ns 12 timing | 348 393 | 15 324 | 10 221 | 25.5 M / 117.4 M | 1 222 | 580 | 978 | 46.4 | 2.39 |
| transport (ℓ 32, L 176), ns 14 timing | 742 430 | 27 210 | 18 247 | 67.5 M / 370.2 M | 5 522 | 3 029 | 5 753 | 238.7 | 6.03 |

Transport job 151523358527 (read 2026-12-14 by the reviewing session from the redacted job log; N ≤ max_elements 752 047, status ok). Both items ran the pre-culling code. Peak RSS is reached at the inputs stage. The graph stage (40 source chunks, vertex weighting with hop counts, then exact) did not raise it. No cap bound.

**Cost-only change after the probe (byte-identical):** `relation_indegree` now culls column cells spatially. A related pair has |dx|, |dy| < dt ≤ t_max − t_min, so only the 3 × 3 neighbourhood of cells of side ≥ 1.01 (t_max − t_min) can hold one; the module docstring has the argument.
- Equality with the unculled reference (kept as `relation_indegree_unculled`) is tested on random slabs, a lattice with ties and null pairs, and degenerate equal-time sets.
- The fallback count is equal too.
- Sandbox check (T = 20, L = 100, N = 199 872, engineering namespace [77003, 1]): identical in-degree arrays; 101 s culled vs 549 s unculled.
- Projected inputs stage: fit ≈ 4–5 min, transport ≈ 15 min (was ≈ 93 min).
- **Projected per-item wall with culling:** fit/heldout ≈ 30 min; transport ≈ 239 − 92 + ≈ 17 ≈ 165 min (projection; the culled inputs stage has not been timed at transport size). The boundary-class bincount (§5a) adds one bincount per source chunk, small against ≈ 48 s of Dijkstra per transport chunk.
- **Once-only spec** `configs/batch/issue37-e6-scalefree-v1.json`: 30 items, `timeout_minutes` 350 (the hosted cap). That is ≥ 2.1× the projected culled transport item and 1.47× the measured unculled one. 7.5 GB headroom: measured 6.03 GB peak on 15.3 GiB.


## 10. Evidence level

Preregistration (frozen at merge). Gate 1 is not passed; Issue #37 is UNDECIDABLE. Nothing in this document is a numerical observation about E6.
