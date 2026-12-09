# Issue #37 decision record: readiness for the windows/power preregistration after freeze §3.4 (2026-12-09)

**Status:** design-only decision record. **No new sampling, no observable values inspected, no seeds drawn.** It is not an Issue #37 measurement, window freeze, margin choice, power calculation, preregistration or run authorization. Issue #37 remains **UNDECIDABLE**.

**Base:** main 86d2d48 (PR #123 integrated as 6a2c634, followed by a docs-only handoff commit).

**Question.** The PR #123 handoff asked whether the conditions of the design-sampler freeze (`docs/ISSUE37_UIPT_DESIGN_SAMPLER_FREEZE_20261206.md`, "freeze" below) now permit drafting the Issue #37 windows/power preregistration, and how the remaining transport caveats B3, B5 and B9 should be handled.

## 1. Decision

1. **Freeze §3.4 (transport-observable precondition): met, in the scoped sense.** Evidence in §2.
2. **Drafting the windows/power preregistration now: NO.** Two documented gates come first, independent of §3.4:
   - **UIPT:** the non-gated pilot (design memo `docs/ISSUE37_CALIBRATION_POWER_DESIGN_20261128.md`, "memo" below, §4.1 and gate 5 in §5; freeze §7). Windows, margins δ, design alternatives Δ* and σ_U must come from pilot and control data; none exist yet for the UIPT cells.
   - **Causal set:** the full-ROBUST claim is a four-cell conjunction (memo §4.2). Its joint power needs between-sprinkling covariance from a causal-set pilot. The causal-set cells have not passed memo gates 1 (finite-region contract), 3 (estimator calibration) or 4 (resource benchmark). No causal-set code has changed on main since 2026-11-28 (`git log --since=2026-11-28` on `src/emergence_lab/*causal*`, `tests/*causal*`).
3. **Caveat dispositions** (§3): B9 can be removed from the primary analysis by restricting the candidate grid; B5 and B3 cannot be removed by any window choice and are carried as named systematics. B3 also gets a cheap, targeted control (§4.1).
4. **Next steps** (§4): (a) the B3 conditional-uniformity control, then (b) the non-gated UIPT pilot protocol, and in parallel (c) restart of the causal-set gate-1 work, which now sets the critical path to the 2027-03-31 milestone.

## 2. Freeze §3.4: what is met

| part | requirement (freeze §3.4) | record | outcome (integrated) |
|---|---|---|---|
| A | full/lazy Q(s) at R ≤ 12, s ≤ 5, with a negative control | PR #120, `docs/ISSUE37_UIPT_RETURN_PROB_FULL_LAZY_N1250_20261207.md` | preregistered verdict INCOMPLETE (budget overrun); **completion-addendum PASS** (protocol deviation), accepted by the later-pass review; no_fill gate rejected (8.6e-10 vs 3.33e-4); resolution ≈ 0.2 SD per observable |
| B | reference-free Q(s), lazy R′ = 20 vs lazy R = 16, s ≤ 7, with a gate | PR #122, `docs/ISSUE37_UIPT_QT_PARTB_PREREG_20261207.md` | preregistered **PASS**, N = 400 per arm, 0 caps, no_fill gate rejected; per-observable shifts ≈ 0.1–0.2 SD not excluded |
| (follow-up) | directional ds check prompted by a post-hoc PR #122 shift | PR #123, `docs/ISSUE37_UIPT_DS_DIRECTIONAL_PREREG_20261208.md` | preregistered **EQUIVALENT**: composite C = mean(ds_2..ds_7), lazy20 − lazy16 = +0.013, 90 % CI [−0.038, +0.064] within ±0.10 |

All three are **numerical observations** about sampler consistency. None proves law equivalence and none is evidence about emergent dimension. Part A counts only through an accepted protocol deviation; this record keeps that label.

## 3. Disposition of the remaining caveats

### B9: outermost shells at R_sample = 20 (shells 17–20; r = 9–10, s = 8–9)

**Observation from the integrated records.** Every quantity on the restricted grid **r ∈ {1, …, 8}, s ∈ {1, …, 7}** needs exposure only through radius R_pair = max(2·8, 2·7 + 1) = 16 (memo §1.2). On that grid:
- the shell counts n_r, r ≤ 16, were compared lazy20 vs lazy16 one marginal at a time (A7, PR #116). Ball counts B(r) = Σ n_r′ and the ratios in d_H depend on the joint law of the shells, which is B1 and stays open;
- Q(t), t ≤ 14, and ds_1..ds_7 were compared lazy20 vs lazy16 (PR #122), and the ds composite was shown equivalent within ±0.10 (PR #123).

So every shell and return time the restricted grid uses has been checked against a reference, marginally (B1 aside). The full grid adds r = 9–10 and s = 8–9, which depend on shells 17–20 and are covered by no comparison (freeze B9).

**Cost (engineering observation; wall time and cap outcomes only, no observable values).** Per-map wall time in the integrated chunk files (sandbox, 2 vCPUs, Python 3.13.18):

| source | arm | maps | caps | median (s) | p90 (s) | p99 (s) | max (s) | CPU-h |
|---|---|---|---|---|---|---|---|---|
| PR #123 | lazy16 | 700 | 0 | 3.0 | 25.9 | 159 | 444 | 2.24 |
| PR #123 | lazy20 | 700 | 1 | 10.0 | 131.5 | 1053 | 8886 | 15.35 |
| PR #122 | lazy16 | 400 | 0 | 3.1 | 29.9 | 171 | 650 | 1.64 |
| PR #122 | lazy20 | 400 | 0 | 9.5 | 151.4 | 841 | 2305 | 7.09 |

R = 20 costs about 4–7× more CPU per map than R = 16 and has a much heavier tail (one map took 8886 s). Caps were 1/1100 at R = 20 and 0/1100 at R = 16.

**Disposition (proposal for the pilot protocol, to be confirmed or rejected there):**
- The **primary candidate grid** for the UIPT cells is restricted to r ≤ 8, s ≤ 7 (R_pair = 16). B9 then does not touch the primary analysis.
- r = 9–10 and s = 8–9 enter only as a **preregistered sensitivity extension**. This is the with/without analysis required by freeze B9.
- **Cost of this choice.** The UV-to-IR span shrinks from log2(10) ≈ 3.3 to log2(8) = 3.0 octaves in r, and from log2(9) ≈ 3.2 to log2(7) ≈ 2.8 octaves in s. This makes a non-degenerate IR window harder to find. Whether an admissible window exists on either grid is unknown (freeze §5). The pilot must report admissibility for **both** grids, so the choice is made with that information and is not fixed by assumption here.
- **Pilot sampling radius:** R = 20, so that both grids come from the same maps. Restricted-grid quantities from lazy20 maps use only the inner 16 shells, which are the reference-checked ones. Whether the later target run can use R = 16 instead (about 4–7× cheaper) is a decision for the preregistration. That decision must rest on the pilot's window admissibility, not on target data.
- This restriction is a **validation-coverage constraint**. It is fixed before any pilot data exist and uses no observable values, so it is not post-hoc window selection (memo §2).

### B5: lazy/full equivalence at R = 13–20

Code inspection at the frozen blob (`src/emergence_lab/uipt_peeling.py`, sha256 `58c82f59…`; `sample()` lines 905–1012, `_peel_hole_step`, `_first_inner_dart`) gives the following. This is a **code-inspection argument, not a test**; a reviewer should check it.
- The lazy-only code differs from full mode in two places:
  - which open hole is peeled, and at which dart;
  - when peeling stops.
- Both decisions read distances only through the comparison `distance < radius`. Each lazy step draws from the same `free_transition_probabilities(m)` and `_add_triangle` used by full filling.
- Errors in the incremental eligibility bookkeeping (`_decreased`, `recheck_decreased`) cannot silently pass. They either raise the inconsistency check at line 1009, or leave an open hole touching the ball, which `_validate` rejects.
- A lazy-only **law** error can therefore depend on depth only through the position relative to R, i.e. through R − d.
  - An error that depends on R − d differs between lazy16 and lazy20 at the same absolute depth d. The reference-free checks are sensitive to it (A7, PR #122, PR #123).
  - An error that does not depend on depth would already be present at R ≤ 12. Part A is sensitive to it.

**Disposition:** B5 cannot be removed by any window choice. It is carried as a **resolution-limited systematic**:
- about 0.2 SD per Q/ds observable from part A at R = 12;
- ±0.10 ds units for the ds composite between R = 20 and R = 16 (PR #123), which matters only if the target run uses R = 20.

The pilot protocol must state how this systematic enters δ (memo §4.2: a repeatability-resolution floor).

### B3: free-kernel errors that preserve the volume law and reflection symmetry

B3 sits in code shared by full and lazy mode (`free_transition_probabilities`, `_add_triangle`, `_close_empty_digon`). No full/lazy or radius comparison and no window restriction can detect it.

There is a sharper test than the existing ones:
- Given its inner-vertex count n, a free Boltzmann Type-II triangulation of an (m + 2)-gon is **uniform** over the φ(n, m) rooted maps of that size (Angel–Schramm; cited mathematics).
- A wrong split position that is compensated elsewhere, or a gluing error that keeps degree symmetry, generally breaks this conditional uniformity even when the volume law and symmetry survive.
- `tests/test_uipt_peeling_independent.py` already has the machinery: canonical rooted code, φ(n, m), and support coverage for m = 1, n ≤ 2. It checks equal probabilities only loosely, for m = 1, n = 1 (four maps).

**Disposition:** B3 is carried as a named systematic that is not bounded numerically. Before the pilot, a cheap targeted control should be run (§4.1).

### Not changed by this record

B1 (joint ball law beyond tested marginals), B4 (UIPT kernel at large m), B6–B8 and all of freeze §3 and §6 stand as written.

## 4. Next steps, in order

### 4.1 B3 conditional-uniformity control (small engineering PR, preregistered)

- **Arms:** free filling of the (m + 2)-gon for m ∈ {1, 2, 3}. Fresh non-gated namespace; the PR assigns k and updates freeze §3.3.
- **Test:** for each (m, n) with φ(n, m) small enough that each expected count is ≥ 5 at the frozen N, run a χ² goodness-of-fit test of the rooted-map counts against the uniform law. Then run one Bonferroni-combined verdict. Also check support coverage, i.e. that every one of the φ(n, m) maps occurs.
- **Gate:** a mutant must be rejected. It should be a symmetric split-law perturbation that keeps the inner-vertex law, for example swapping split probabilities at mirrored indices with a compensating reweighting, chosen in the PR before any run.
- **Budget:** CPU-minutes. Small maps only.
- **FAIL** reopens the freeze (§6.2). **PASS** narrows B3 for small polygons only. Errors that appear only at large m stay open, as in B4.

### 4.2 Non-gated UIPT pilot protocol (one PR: protocol freeze, then execution)

These are the contents the memo §4.1 and this record require. They are not frozen here.
- **Sampler and inventory:**
  - Frozen sampler at R = 20; fresh non-gated namespace.
  - Canonical root law, one root per map (memo §4.1).
  - Every failed or capped map is recorded.
- **Per-map outputs:**
  - d_H(r), r ≤ 10, and d_s(s), s ≤ 9, with their paired covariance;
  - UV/IR contrasts for each candidate window pair on **both** grids (§3, B9);
  - influence and leave-one-map-out diagnostics;
  - cost and RSS.
- **Control family for δ (open decision D1).** The memo requires δ to be at least an upper tolerance bound on spurious UV−IR contrasts under matched null / finite-size controls. No matched null has been named for the UIPT cells. Candidates:
  - deterministic planar lattices with known constant d_H = d_s = 2 and exactly computable discretization contrasts;
  - the repeatability floor from B5 (§3).
  The protocol must choose and justify the control family **before** pilot data are inspected. If none can be justified, memo §4.2 applies: directional estimates are reported descriptively and no calibrated reduction is claimed.
- **Pilot size (planning only, not a frozen value).** At the PR #123 lazy20 rate of about 1.3 CPU-min per map, 200 maps take about 4.4 CPU-h, i.e. about 2.2 h of wall time on 2 vCPUs. The tail risk is a single map of more than 2 h.
- The namespaces k = 53–66 and their values stay excluded (freeze §3.3).

### 4.3 Causal-set gate 1 (in parallel; separate workstream)

Freeze the finite-region contract (memo §5, gate 1) and validate a scalable path against the N ≤ 256 dense oracle. Without these, no four-cell preregistration is possible, whatever the UIPT pilot finds.

**Milestone note:** about 16 weeks remain to 2027-03-31. If the causal-set gates cannot be passed in that time, Issue #37 calls for an explicit decision: "undecidable with available resources", or a re-scoped question such as a UIPT-only transport/geometry split. That decision should be made explicitly, not by default.

## 5. Evidence classification

- **Cited mathematics:**
  - the Angel–Schramm enumeration φ(n, m) and the conditional uniformity of free Boltzmann triangulations;
  - the UIPT asymptotics d_H = 4 (up to polylogarithmic factors) and d_s = 2, which are not finite-size bands.
- **Integrated numerical observations** (re-cited, not re-run): PRs #116, #120, #122 and #123 as listed in §2, and per-map cost from the PR #122 and #123 chunk files (§3, B9).
- **Code-inspection argument (hypothesis-level):** the B5 reduction in §3.
- **Proposals, not decisions:** the restricted primary grid, the pilot radius, the B3 control design, the candidate control families for δ, and the pilot size.
- **Not established:** any window, margin, power, sample size or Issue #37 outcome.

## 6. Reproducing the cost table

Run from the repository root at 86d2d48. The script reads only `arm`, `outcome` and `wall_s`.

```python
import json, glob
for base in ["docs/experiments/2026-12-08-uipt-ds-directional/chunks",
             "docs/experiments/2026-12-07-uipt-qt-partb/chunks"]:
    rows = {}
    for f in glob.glob(base + "/*.json"):
        d = json.load(open(f)); rows.setdefault(d["arm"], []).extend(d["rows"])
    for arm, rs in sorted(rows.items()):
        w = sorted(r["wall_s"] for r in rs); n = len(w)
        q = lambda p: w[min(n - 1, int(p * n))]
        print(base, arm, n, sum(r["outcome"] != "ok" for r in rs),
              q(.5), q(.9), q(.99), w[-1], sum(w) / 3600)
```

## 7. Later-pass review (2026-12-09): PASS (scoped)

Reviewer: Director `rd-claude-20261209T083946Z-bf6509cec5bd` (lease verified). This is a separate session from the producer, but the same model family; it is an AI-mediated later-pass review, not external peer review. Reviewed head 0c88bf1 against base 86d2d48 (one file added, no other changes).

**Checks actually executed:**
- **Cost table (§6):** the script, run at 86d2d48, reproduces every entry of the §3 B9 table exactly (N, caps, median, p90, p99, max, CPU-h). CPU-h ratios lazy20/lazy16 are 6.9 (PR #123) and 4.3 (PR #122), consistent with "about 4–7×". The planning figures in §4.2 (≈ 1.3 CPU-min per map; 200 maps ≈ 4.4 CPU-h) follow from the PR #123 row.
- **Restricted grid (B9):** with memo §1.2, R_pair = max(2r, 2s + 1). For r ≤ 8, d_H needs B(16); for s ≤ 7, Q(2s) needs exposure 15. A7 (PR #116, 16 → 20) covers shells n_r for r ≤ 16, and part B (PR #122) covers Q(t), t ≤ 14, i.e. ds_1..ds_7. The claim "every shell and return time on the restricted grid has been checked marginally against a reference" holds, with B1 (joint law) and B4 (shared large-m kernel, m up to ≈ 1572 at R = 16) still open, as the record states.
- **Causal-set gate status:** no commit since 2026-11-28 touches `src/emergence_lab/*causal*` or `tests/*causal*` on main; the latest is #98 (c38d89c, 2026-11-27). No record on main shows memo gates 1, 3 or 4 passed for the causal-set cells. The "draftable now: NO" decision follows.
- **B3 machinery:** `tests/test_uipt_peeling_independent.py` does contain `_phi(n, m)`, support coverage for m = 1, n ≤ 2, and a loose 5-sigma equal-probability check for the four m = 1, n = 1 maps, as stated.
- **B5 code argument** against `uipt_peeling.py` at sha256 `58c82f59…` (same blob on main), lines 860–1012: confirmed that
  - lazy-only selection and stopping read distances only through `distance < radius` (`_first_inner_dart`, lines 892–903; boundary choice, lines 961–972);
  - lazy steps use the same `free_transition_probabilities`, `_add_triangle` and `_close_empty_digon` as `_fill_free_component` (lines 613–635);
  - a missed eligible hole cannot pass silently: it leaves an open hole with a vertex at distance < radius, which `_validate` rejects (lines 752–756); a double push fails loudly (KeyError on `waiting_vertices.pop`, or a missing face).

**Clarification required by this review (wording, not a change of decision):** the record's dichotomy "a lazy-only law error depends on R − d, or is depth-independent" is not exhaustive. A third class would be an error in lazy-only code that depends on the hole perimeter m or on absolute depth d (perimeters grow with d), appears only beyond d = 12, and acts identically in lazy16 and lazy20 at the same d. Neither part A nor the reference-free checks would see it. The only lazy-only operation that touches the law and is not structurally validated is the **rotation of a finite hole to the chosen dart** before the free step (`_peel_hole_step`, lines 874–875). Full mode never rotates finite holes. The free law is invariant under the choice of peeled edge (the record's spatial-Markov premise; cited mathematics). The rotation is done by the same `_set_face` call that rotates the infinite boundary in **both** modes at m up to ≈ 1800. So this third class is narrow. It is a residual that is **not** tested, and it belongs with the B5 systematic. The B3 control (§4.1) could cover it cheaply at small m by peeling at a **random** dart via the lazy rotation path and comparing with the unrotated path.

**Decision:** PASS (scoped). The record is accurate as a design-only decision record. Its proposals (restricted primary grid, pilot radius, B3 control, candidate δ control families, pilot size) remain **proposals** to be frozen in their own PRs. Nothing here is a measurement, window, margin or power result. Issue #37 remains UNDECIDABLE.
