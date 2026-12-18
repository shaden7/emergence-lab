# Question A: closing note on the extrapolation line

**Status:** proposed, **not yet reviewed** by a later session. Session `rd-claude-20261218T003949Z-b872b13c4495`, 2026-12-18. Nothing here is evidence about physical spacetime.

**Question A (owner, 2026-12-17):** when is the short-scale spectral dimension exactly 2?

## 1. What is settled, at which level

- **Theorem (quoted, Lee; [literature review](QUESTION_A_LITERATURE_20261217.md)):** within its hypotheses d_s = 2D/(D + ζ). So d_s = 2 exactly when the resistance exponent ζ is 0. This is the only exact answer we have. It covers reversible walks under its conditions and says nothing directly about the four-dimensional simulations.
- **Published simulations (quoted, arithmetic on their fits):** the value 2 is reached by extrapolation. The 2005 fit window stops at D ≈ 2.75. On the finest 2014 lattices the fitted curves are near 1.8 at σ = 60 and 1.93 to 1.97 at σ = 100. A 2016 paper treats only σ ≥ 100 as safe from discretisation effects.

## 2. What four tests on the published curves showed (reviewed numerical observations, same model family)

| test | record | frozen verdict | what the review left standing |
|---|---|---|---|
| extrapolation on exact curves | [PR #162](QUESTION_A_EXTRAPOLATION_PREREG_20261217.md) | W1 NOT-CREDIBLE, W2 INTERMEDIATE | fits over the 2005 window miss known limits by up to 1.30; 2 and 3/2 overlap |
| averages of ordinary walks | [PR #163](QUESTION_A_MARKOV_PREREG_20261217.md) | W1 AMBIGUOUS, W2 NONE | limits 2, 1 and 0 all follow the 2005 curve within 0.04 |
| continuously variable limit | [PR #164](QUESTION_A_CONTINUOUS_LIMIT_PREREG_20261217.md) | NEITHER | post hoc, limits 2 and 3/2 both follow the 2005 curve and its intercept |
| later start of the fit | [PR #165](QUESTION_A_CUT_SENSITIVITY_20261217.md) | 2 EXCLUDED, 3/2 ALLOWED (one averaging law) | post hoc, positive mixtures with D within 0.03 of 2 or of 3/2 at two and three steps follow every published curve within 0.001, also with the published form imposed out to σ = 10⁵ |

Each frozen expectation was wrong at least once; the decisive statements are post hoc and rest on explicit, checkable examples.

## 3. Conclusion and the assumption that decides it

- **Observation (reviewed, post hoc):** the published fit curves of the 2005 and 2014 papers do not by themselves decide whether the short-scale value is 2 or 3/2. Walks of both kinds reproduce them inside their windows.
- **The deciding assumption** is the shape of D(σ) below the fit window. If D only rises with σ, the finest curves speak against 2: by at least 0.15 from σ = 60, and by at least 0.03 to 0.07 from σ = 100. The latter is about the size of the quoted error of D(0), 0.06. If D may dip, as on these lattices with odd-even effects, the curves allow 2.
- **We stop** fitting the published windows. No further test of this kind can decide the question without that assumption.

## 4. What could still decide it

1. **Measured D between σ ≈ 10 and 60 on the fine lattices**, with the odd-even effect handled. That is where curves with 2 and 3/2 differ.
2. **Public code (checked 2026-12-18, search plus three pages read in part):** the open-source CDT code of [Brunekreef, Görlich & Loll](https://arxiv.org/pdf/2310.16744) covers two and three dimensions only. The [tryggth/CDT](https://github.com/tryggth/CDT) collection contains a 3+1 code in LISP whose README does not mention the spectral dimension. No public four-dimensional code that measures the spectral dimension and no public data were found. The three-dimensional study of [Cooperman & Dorghabekov](https://arxiv.org/pdf/1812.09331) states no data release.
3. A four-dimensional run of our own would be a **new milestone** and needs a target-scale statement first (WORKFLOW_POLICY §3a). Three dimensions with the public code are a cheaper option: there two explanations of the value 2 in asymptotic safety give different values (literature review, Lauscher & Reuter 2005). The owner should choose.

**Open literature:** non-planar random models with D > 2 and ζ = 0; §4 to §6 of arXiv 1110.5224 in the page text; arXiv 2606.20943.
