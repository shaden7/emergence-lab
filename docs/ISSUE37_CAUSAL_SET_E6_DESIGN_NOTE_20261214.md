# Issue #37 — causal-set arm: design note for E6 (scale-free path calibration and its target scale)

**Status:** design proposal (2026-12-14). Nothing here is frozen. No seed of any new namespace has been drawn. A later preregistration PR must freeze the functional form, arms, tolerances and verdict rules before any run. This note builds on E5 ([prereg + results](ISSUE37_CAUSAL_SET_E5_TRANSPORT_PREREG_20261213.md), PR #144, later-pass review PASS incl. §10a).

## 1. What E5 shows when indexed by x = s/ℓ (descriptive, reviewed run 49162314862)

Sub-band medians of path d/s (vertex count, median of per-replicate medians) from the committed `summary.json`:

| x = s/ℓ | fit (ℓ = 24, L = 60) | transport (ℓ = 32, L = 80) | hops (ℓ = 24, L = 84) |
|---|---|---|---|
| [0.5, 1) | 0.871 | 0.866 | 0.882 |
| [1, 1.5] | 0.842 | 0.842 | 0.852 |
| [1.5, 2) | — | — | 0.837 |
| [2, 2.5] | — | — | 0.828 |

- **Numerical observation.** At matched x, ℓ = 24 and ℓ = 32 agree within 0.005. The frozen E5 primaries (R_T 0.997, R_H 0.972) say the same thing in one number each.
- **Numerical observation.** At the same ℓ and x, the hops arm, which has the larger slab and core, lies about 0.01 above the fit arm. The frozen consistency check (hops [12, 36] vs fit: 1.007 [0.983, 1.022]) does not resolve a difference of this size. The curve may therefore carry a geometry or core-size term of about 0.01.
- **Exploratory, same data, not a test.** A two-parameter form d/s = μ + c/x, fitted by least squares to the four hops-arm points, gives μ ≈ 0.802 and c ≈ 0.061. The residuals are ≤ 0.0014. In lengths this reads d ≈ μ s + c ℓ: an asymptotic slope plus an offset proportional to the cutoff, the generic first-passage-percolation shape "time constant plus a lower-order term". The same parameters over-predict the fit and transport arms by about 0.01 (the geometry term above). This fit was chosen after seeing E5. It may be used only to pick the form that E6 preregisters, never as evidence for it.

## 2. Question for E6

Is the vertex-count path length on the ESV spatial graph described, at these densities, by a scale-free calibration d = ℓ · g(s/ℓ) whose asymptotic slope μ = lim d/s is stable? If so, the estimator d_cal = (d − c ℓ)/μ, or the inverse of g, is a candidate for D1(b) that is not circular in the sense of the [E5 design note](ISSUE37_CAUSAL_SET_E5_DESIGN_NOTE_20261213.md) §2, **provided** g is fixed on one namespace and then tested without refitting on (i) a different cutoff ℓ at matched x and (ii) **larger x than the fit range**.

Per review §10a, E6 tests the joint form in x. It does not separate "hop number" from "x". With the edge rule d̃ < ℓ the two cannot be varied independently in this construction. A different edge rule would change the estimator under test.

## 3. Target-scale statement (WORKFLOW_POLICY §3a item 1)

- **Target:** x up to **4** at **ℓ ≥ 24** (the ESV-safe cutoff; [target-scale note](ISSUE37_CAUSAL_SET_TARGET_SCALE_20261212.md) §2).
- **Why x = 4.** Under the exploratory form, the c/x term is 0.027 at x = 2.25 and 0.015 at x = 4. Their difference is 0.012. In E5 the order-statistic interval of a 10-replicate median had width 0.008 (hops [36, 60]) to 0.026 (fit band). So 0.012 can be resolved only with care. The preregistration needs a power statement. Within-replicate contrasts between x-bins of the same sprinkling should be preferred to between-arm ratios, because they cancel the between-sprinkling spread. With x ≤ 2.5, μ and c are nearly collinear, and any extrapolation would be untested.
- **Cost at the target, ℓ = 24.** Margin rule: L = 2·12 + 4·24 = 120, T = 20, N ≈ 288 000. The packed relation is N²/8 ≈ 10.4 GB. At the E5 measured peak ≈ 1.96 × packed, that is ≈ 20 GB, above 75 % of the 16 GB hosted runner and above `SCALABLE_HARD_MAX_ELEMENTS` = 170 000. **The target is infeasible with the current dense-relation code on free hosted runners.** Larger runners cost money, so they are out of scope (§3a item 6).

### Options (choose in the preregistration PR)

- **(A) Memory-lean relation (engineering, preferred).** Witness volumes and the spatial graph need past/future cone counts for the antichain and the band pairs, not the full N × N relation. A blocked or row-streamed relation (for example time-sorted blocks, keeping only rows reachable from antichain elements) could bring the relation memory to O(N · n_A / 8) ≈ 0.45 GB at N = 288 000, n_A ≈ 12 400 (E5 fit n_A 3 110 scaled by area). This is a projection; whether the witness stage needs more is unverified. The price is more passes over the points. This needs its own engineering PR, with byte-identity tests against the current path at E5 sizes and one timing probe at the target geometry. It is the only option that reaches the stated target.
- **(B) ℓ = 16, x ≤ 4 (feasible now).** L = 16 + 64 = 80, T = 16, N ≈ 102 400, packed 1.3 GB, about the cost of an E5 transport item. ℓ = 16 is below the ESV-safe cutoff. A result would have to be labelled as such, and it doubles as a downward check of scale invariance (ρℓ³ = 4 096 vs 13 824 and 32 768). It does not meet the target and would be **feasibility-only** for the asymptotic question at ℓ ≥ 24.
- **(C) Keep x ≤ 2.5.** This tests interpolation and transport only and gives no statement about μ. Not recommended; it repeats E5's reach.

## 4. Candidate E6 (sketch, to be frozen later; fresh namespaces ≥ 12)

- **Form (frozen before any draw):** d/s = μ + c/x on core–core pairs. Plan to also report a one-parameter null (constant κ) and a three-parameter extension (μ + c/x + e/x²) for model comparison on held-out bins only.
- **Fit arm:** ℓ = 24, x ∈ [0.5, 2.5] (E5 hops geometry, ≈ 65 min per replicate on hosted runners), 10 replicates.
- **Test arms, no refit:** (i) ℓ = 32, x ∈ [0.5, 1.5] (E5 transport geometry); (ii) ℓ = 24, x ∈ [2.5, 4] (needs option A). Per held-out x-bin, compare predicted vs observed median with the E5 order-statistic interval and a tolerance to be set from E5 replicate spread **before** any draw.
- **Geometry term:** match core size across arms, or include a core-size contrast, because §1 suggests an offset of ≈ 0.01 between L = 60 and L = 84 at the same x.
- **Gate-1 consequence:** only if both test arms pass would (d − cℓ)/μ be proposed as the D1(b) estimator. That is a change to the gate-1 contract ([DM_DC proposal](ISSUE37_CAUSAL_SET_DM_DC_PROPOSAL_20261211.md)) and needs its own reviewed PR.

## 5. Alternatives kept open

- A different distance observable for D1(b), if no scale-free calibration transports.
- H1 (antichain choice) is still untested as a cause of the compression.
- The UIPT arm's R target-scale statement is still open and independent of this note.

## 6. Evidence level

§1 lists numerical observations (descriptive, reviewed run) plus one exploratory fit on the same data. §2–§4 are design proposals and projections. Gate 1 is not passed; Issue #37 is UNDECIDABLE.
