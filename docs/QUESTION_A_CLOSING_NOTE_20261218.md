# Question A: closing note on the extrapolation line

**Status:** written in session `rd-claude-20261218T003949Z-b872b13c4495`, 2026-12-18; later-pass review PASS with edits (§5), same model family. Nothing here is evidence about physical spacetime.

**Question A (owner, 2026-12-17):** when is the short-scale spectral dimension exactly 2?

## 1. What is settled, at which level

- **Theorem (quoted, Lee; [literature review](QUESTION_A_LITERATURE_20261217.md)):** within its hypotheses d_s = 2D/(D + ζ). So d_s = 2 exactly when the resistance exponent ζ is 0. This is the only exact answer we have. It covers reversible walks under its conditions and says nothing directly about the four-dimensional simulations.
- **Published simulations (quoted, arithmetic on their fits):** the value 2 is reached by extrapolation. The 2005 fit window stops at D ≈ 2.75. On the finest 2014 lattices the fitted curves are near 1.8 at σ = 60 and 1.93 to 1.97 at σ = 100. A 2016 paper treats only σ ≥ 100 as safe from discretisation effects.

## 2. What four tests on the published curves showed (reviewed numerical observations, same model family)

| test | record | frozen verdict | what the review left standing |
|---|---|---|---|
| extrapolation on exact curves | [PR #162](QUESTION_A_EXTRAPOLATION_PREREG_20261217.md) | W1 NOT-CREDIBLE, W2 INTERMEDIATE | fits over the 2005 window miss known limits by up to 1.30; 2 and 3/2 overlap. The 1.30 depends on the model set: with models that end within 0.15 of the published curve it is 0.70, and the overlap stays |
| averages of ordinary walks | [PR #163](QUESTION_A_MARKOV_PREREG_20261217.md) | W1 AMBIGUOUS, W2 NONE | limits 2, 1 and 0 all follow the 2005 curve within 0.04; post hoc, the published fit form returns 2.02, 1.37 and 0.90 for them, which favours 2 within this family and weakens W1 |
| continuously variable limit | [PR #164](QUESTION_A_CONTINUOUS_LIMIT_PREREG_20261217.md) | NEITHER | post hoc, limits 2 and 3/2 both follow the 2005 curve and its intercept; for walks in steps one main example fails, others with both limits pass |
| later start of the fit | [PR #165](QUESTION_A_CUT_SENSITIVITY_20261217.md) | 2 EXCLUDED, 3/2 ALLOWED (one averaging law) | post hoc, positive mixtures with D within 0.03 of 2 or of 3/2 at two and three steps follow every published curve within 0.001, also with the published form imposed out to σ = 10⁵ |

Three frozen expectations were wrong (#163: the intercept near 1.82; #164: NOT-SEPARATED; #165: OPEN at 100). #162 recorded none. the decisive statements are post hoc and rest on explicit, checkable examples.

## 3. Conclusion and the assumption that decides it

- **Observation (reviewed, post hoc):** the published fit curves of the 2005 and 2014 papers do not by themselves decide whether the short-scale value is 2 or 3/2. Walks of both kinds reproduce them inside their windows.
- **The deciding assumption** is the shape of D(σ) below the fit window. If D only rises with σ, the finest curves speak against 2: by at least 0.15 from σ = 60, and by at least 0.03 to 0.07 from σ = 100. The latter is about the size of the quoted error of D(0), 0.06. If D may dip below the window, the curves allow 2; on the fine curves this needs a dip to about 1.7 or 1.8. Odd-even oscillations are reported up to σ ≈ 60 on the finer lattices (Coumbe & Jurkiewicz 2014); whether the smoothed D dips is not known.
- **We stop** fitting the published windows. No further test of this kind can decide the question without that assumption.

## 4. What could still decide it

1. **Measured D between σ ≈ 10 and 60 on the fine lattices**, with the odd-even effect handled. That is where curves with 2 and 3/2 differ.
2. **Public code (checked 2026-12-18, search plus three pages read in part):** the open-source CDT code of [Brunekreef, Görlich & Loll](https://arxiv.org/pdf/2310.16744) covers two and three dimensions only. The [tryggth/CDT](https://github.com/tryggth/CDT) collection contains a 3+1 code in LISP whose README does not mention the spectral dimension. No public four-dimensional code that measures the spectral dimension and no public data were found. The three-dimensional study of [Cooperman & Dorghabekov](https://arxiv.org/pdf/1812.09331) states no data release in the part read (about the first quarter of the page text; the end was seen only as a summary).
3. A four-dimensional run of our own would be a **new milestone** and needs a target-scale statement first (WORKFLOW_POLICY §3a). Three dimensions with the public code are a cheaper option: there two explanations of the value 2 in asymptotic safety give different values (literature review, Lauscher & Reuter 2005). Published 3D values already exist (2.04 ± 0.10 in 2009, numbers from a summary; a coupling-dependent value near 2 close to the transition in 2017) and are extrapolated the same way, so a 3D run would test the window question there, not start from nothing. The owner should choose.

**Open literature:** non-planar random models with D > 2 and ζ = 0; §4 to §6 of arXiv 1110.5224 in the page text; arXiv 2606.20943.

## 5. Later-pass review (2026-12-18, session `rd-claude-20261218T043948Z-6c5ab3d4074b`): PASS with edits

Same model family as the author; not an independent scientific review. Documentation only, no new numbers.

- **Checked against the records:** the table and §1, §3 agree with the four records ([#162](QUESTION_A_EXTRAPOLATION_PREREG_20261217.md), [#163](QUESTION_A_MARKOV_PREREG_20261217.md), [#164](QUESTION_A_CONTINUOUS_LIMIT_PREREG_20261217.md), [#165](QUESTION_A_CUT_SENSITIVITY_20261217.md) §8) and the [literature review](QUESTION_A_LITERATURE_20261217.md): Lee's formula, the 2005 range, the 2014 errors near 0.06 (Table 2, two of four coupling points), the bounds 0.15 and 0.03 to 0.07.
- **Edits:** the table now carries the qualifiers each review added (model-set dependence of 1.30; the intercepts 2.02, 1.37, 0.90; the failed step example). "Each frozen expectation was wrong" was not true for #162, which recorded none. The odd-even sentence presented a dip as known; it is now stated as unknown. The 3D option now says that published 3D values exist and share the extrapolation.
- **Public code re-checked** (web search, then two pages read in part through a fetch agent): the abstract of 2310.16744 says "two and three spacetime dimensions"; its references name repositories JorenB/2d-cdt and JorenB/3d-cdt. 1812.09331 is a 3D study ("the test case of three spacetime dimensions"); no release statement in the part read. The tryggth/CDT README was not re-read.
- **Remaining limits:** the conclusion is post hoc and rests on constructed walks, not models of the simulations; all reviews by one model family; the review of Issue #37 by a different family is still open.
