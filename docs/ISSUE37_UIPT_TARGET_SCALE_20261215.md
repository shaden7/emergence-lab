# Issue #37 UIPT arm: target-scale statement (WORKFLOW_POLICY §3a item 1)

**Status:** design record, proposed. No seeds drawn, no map sampled, nothing frozen or authorized. Issue #37 remains **UNDECIDABLE**. Written 2026-12-15 by scheduled Director session `rd-claude-20261215T123951Z-51dca3229f3a`.

**Inputs:** the committed non-gated pilot (200 maps, R = 20, namespace k = 70; [protocol and results](ISSUE37_UIPT_NONGATED_PILOT_PROTOCOL_20261209.md)). Only σ_U, admissibility, cost and the mean d_H curve are used. No UV−IR contrast was read.
**Reproduce:** `python scripts/uipt_target_scale.py OUT.json`; committed output in [`target_scale.json`](experiments/2026-12-15-uipt-target-scale/target_scale.json).

## 1. Question

Which R and how many maps would a discriminating UIPT result need, for each of the two cells (d_s transport, d_H volume growth)?

## 2. d_s cell: R = 20 is enough; N is the target

All d_s window pairs were admissible in the pilot, and the planar-lattice margin matches the theorem value d_s = 2. The missing quantity is N. The table gives the maps needed for 95 % marginal power of the one-sided t test (design memo §4.2), when the true decline exceeds the margin δ by e. It assumes Gaussian per-map contrasts.

| primary grid, σ_U over admissible pairs | e = 0.05 | e = 0.1 | e = 0.2 |
|---|---|---|---|
| min 0.304 | 403 | 102 | 27 |
| median 0.618 | 1656 | 415 | 105 |
| max 0.893 | 3451 | 864 | 217 |

- **Target:** 1700–3500 maps resolve 0.05 beyond δ for a typical to worst window pair.
- **Cost:** the pilot used 3.59 CPU-h for 200 maps, so 1700–3500 maps need ≈ 31–63 CPU-h. That is one batch run. The per-map tail is heavy (maximum 2927 s), so chunks need a wide timeout margin.
- The 200-map pilot resolves only e ≈ 0.15 at the median σ_U.

## 3. d_H cell: R = 20 cannot reach an IR reference

**Planning assumption (not a fitted law):** B(r) ≈ c (r + a)⁴, i.e. the asymptotic exponent 4 with a constant offset. Then d_H(r) = 4 log₂((2r + a)/(r + a)), about 4 − 5.8/r for a ≈ 2.

**Numerical observation (post hoc, pilot means):** solving for a at each r gives 1.51, 1.59, 1.87, 2.14, 2.24, 2.23, 2.17, 2.13, 2.08, 2.03 for r = 1…10. For r ≥ 4 it stays within 2.03–2.24, with a slow decrease from r = 5. The pilot curve is therefore consistent in shape with exponent 4 plus an offset. This is not a test of that form: the points are strongly correlated and no uncertainty is attached.

| d_H(r) within … of 4 | r | R = 2r | mean ball volume at R | typical boundary length relative to R = 20 |
|---|---|---|---|---|
| 0.3 | 18–20 | 36–40 | 0.31–0.45 × 10⁶ | 3–4 × |
| 0.2 | 28–31 | 56–61 | 1.6–2.3 × 10⁶ | 8–9 × |
| 0.1 | 57–63 | 114–126 | 27–39 × 10⁶ | 33–40 × |

Volumes scale the pilot mean B(20) = 35 413 by (r + a)⁴. Boundary lengths assume growth as R². Ball volumes are means; the largest maps are several times larger.

- **Target:** R ≈ 56–61 for a d_H reference within 0.2 of the asymptotic value.
- **The frozen sampler cannot get there.** It failed at R = 24 (PRs #112, #113). The limit is the exact rational transition tables, whose size grows roughly as m² bits for each boundary parameter m. At R = 20, m already reached 1799.
- A floating-point sampler (log-gamma transition probabilities with a bounded-error draw) might remove that limit. It would be a new sampler and needs its own validation against the exact one (freeze §5). Its cost has not been measured.

## 4. What even a target-scale UIPT result could mean

**Argument (hypothesis level; for the reviewer to challenge).** The UIPT has one length in its definition, the edge. Any drift of its effective dimension at small r is therefore a lattice-scale effect, and the asymptotic values are 4 and 2 by theorem. There is no second scale at which a "dimensional reduction" could start.

- A lower UV d_H is expected from the offset alone, with no scale flow in the continuum sense. The d_H margin must therefore come from a control with growth exponent 4 (pilot §9, correction 2). The Z⁴ value there is 1.18–1.24 for the example window pairs.
- The UIPT cells can show **whether the estimators produce an apparent reduction** in a model whose limits are known. They are best read as an estimator control for the ARTIFACT branch of Issue #37, not as a second model class that could support ROBUST.
- If this holds, the four-cell ROBUST conjunction (design memo §4.2) is not reachable with this pair of models. A ROBUST verdict would need a second model with an intrinsic scale separate from its discreteness scale.

## 5. Consequences (proposals, none adopted here)

1. Do **not** raise R for d_H under the current sampler. Record the d_H cell as undecidable with available resources, unless a validated floating-point sampler is judged worth its cost.
2. If the UIPT arm continues, the affordable discriminating step is one d_s design run at R = 20 with 1700–3500 maps and frozen windows. Whether to spend it depends on §4.
3. Decide explicitly on the model pair before the 2027-03-31 milestone, based on review of §4.

## 6. Limitations

- σ_U already contains an upper confidence margin, but the pilot that supplied it is small. Skewed contrasts would change N.
- The offset form is one choice. A different leading correction, such as r^(−1/2), would push the d_H target radius much higher; a faster one would lower it.
- Cost at R = 20 is extrapolated linearly in N from 200 maps with a heavy tail.
