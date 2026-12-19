# Question A, 3D option: feasibility probe of the public CDT code (feasibility-only)

**Owner decision (2026-12-18, in a live session):** follow the Director's recommendation, i.e. the 3D option with the public code, starting with a cost test only. Running the downloaded MIT code (JorenB/3d-cdt) in the sandbox, and later in Actions, was approved as part of that choice.

**Label:** feasibility-only (WORKFLOW_POLICY §3a). No verdict on Question A. The d_s numbers below come from one unthermalised configuration and must not be read as a measurement.

## 1. Setup

- Code: [JorenB/3d-cdt](https://github.com/JorenB/3d-cdt) at `5720c0b98d809b35974d5c6fe067a828fe6b1267`, unmodified, `make` with g++ 13.3 (`-O3`). Initial geometry from its `3dcdt_gen_init.py 0 96` (sphere slices, T = 96, 1728 tetrahedra).
- Host: sandbox, 2 vCPU, 7.8 GiB RAM; one job at a time on one core. Python 3, NumPy 2.5.3, SciPy 1.18.1.
- Couplings: κ₀ = 5, start k3 = 1.703 (tuned by the code during thermalisation), ε = 4·10⁻⁵ (code default), seed 1. One sweep = `ksteps`·1000 move attempts.
- Target scale (Benedetti & Henson, [0911.0401](https://arxiv.org/pdf/0911.0401); *checked in review, quotes read by a fetch agent from the arXiv PDF, 2026-12-18*): §4 "Values of N up to a maximum of 200k (meaning 2 × 10^5) were studied"; "The total number of time-steps was set to T = 96"; "All simulations were carried out with coupling constant κ0 = 5, in the "extended phase""; topology S² × S¹. Diffusion on tetrahedra, eq. (4.1), χ = 0.8 (stay weight 0.2), "of the order of 20 000 steps", start tetrahedron uniform outside the "stem" (slices < 20 simplices). §5.3 "The fit is taken between σ = 20 and σ = 300"; D_s(0, 200k) = 2.04 ± 0.10 (eq. 5.8), D_s(0, 70k) = 2.12 ± 0.04. **Not stated in the paper:** configuration counts, sweeps, thermalisation protocol; whether the fit σ is raw or rescaled. Sizes in the figures: 50k, 70k, 100k, 140k, 200k.

## 2. Numerical observations

| run | target | sweeps (attempts) | observed |
| --- | --- | --- | --- |
| A | N3 = 50 000 (`volfixswitch 1`) | 300 × 10⁵ + 10 × 10⁵ | growth to 50k in 35 s; ≈ 0.1–0.2 s per 10⁵ attempts at 50k |
| B | N3 = 200 000 (`volfixswitch 1`) | 1000 × 2·10⁵ thermal, then measurement | thermal 465 s (0.46 s/sweep). During measurement the mean slice size drifted 937 → 782 over 500 sweeps at fixed N3; sweep time rose from ≈ 0.5 s to ≈ 5 s; sweep 501 did not finish in > 4 min (killed) |
| C | N31 = 100 000 (`volfixswitch 0`, the example's setting) | 1000 × 2·10⁵ thermal, then measurement | thermal 517 s; k3 still falling (1.682 → 1.642). During measurement total N3 drifted 213 651 → 235 546 over 326 sweeps at fixed N31; sweep time rose to ≈ 2 s; sweep 327 did not finish in > 6 min (killed) |

- **Move cost:** about 2–2.5 µs per attempted move at N3 ≈ 200k while the code runs normally.
- **d_s cost** (our probe, exact heat kernel of the lazy walk on tetrahedra, χ = 0.8, 20 start tetrahedra, σ ≤ 300, sparse matrix–vector products): 0.9 s per configuration at N3 ≈ 50k, i.e. 0.045 s per start. This is negligible next to generation. The probe is not in the repository; it was a scratch script.
- **Not stationary:** in both 200k-scale runs, a geometric quantity at fixed volume still drifted steadily after 1000 thermal sweeps (2·10⁸ attempts, about 1 000 per tetrahedron at the final size). Neither run reached a state from which an autocorrelation time could be estimated.
- **Stall:** both runs stopped making progress inside one measurement sweep. Not diagnosed. A candidate is the exact-volume loop in `Simulation::start` (`do attemptMove() while (volume != target)`), which has no limit; the slow-down before the stall points to the geometry, not only to that loop. Unverified. *Added in review (code read at 5720c0b, `simulation.cpp` l. 105–113):* a second unbounded loop repeats moves until **some slice has exactly `target2volume` triangles**, then measures the 2D Ricci observable. The record does not state the `target2volume` used; the shipped example sets 1000. If that value was kept, slice sizes drifting away from 1000 (mean 937 → 782 in run B) would make this loop ever longer, which fits the slow-down and the stall. Also unverified. The next run should set `target2volume 0` (skips that loop and the 2D observable) and put a wall-clock limit per sweep.

## 3. What this means for cost (interpretation)

- Generation is cheap per move; the cost of the 3D option is set by thermalisation and decorrelation at κ₀ = 5, and neither is known yet. A cost estimate needs a run that reaches stationarity first.
- The published κ₀ = 5 may not map one-to-one onto this code's action and normalisation (Benedetti & Henson used their own code). This is unchecked.
- Not yet tried: smaller sizes (20k–50k) to measure thermalisation and autocorrelation scaling; the example's smaller κ₀ range; a cap on the exact-volume loop.

## 4. Next step (one run, bounded)

A stationarity and autocorrelation test at N3 ≈ 30k and 60k (κ₀ = 5, T = 96), with a time-out per sweep, long enough to see whether N3/N31 and the mean slice size settle; then the integrated autocorrelation time of D(σ = 20, 60). If 60k settles within about 1 CPU-h, project to 200k from the scaling; if not, record the 3D option as blocked by thermalisation with this code. That is the next feasibility step, not a design run.

**Execution blocker (2026-12-18, 20:40 UTC, scheduled run):** in the unattended session the auto-mode guard again refused executing the downloaded generator script (`3dcdt_gen_init.py`), which produces the T = 96 start geometry; the run did not work around it (no own re-implementation of the generator). Building the code was not refused. The owner's approval from the live session does not carry over to scheduled runs. This step therefore needs either a live session, a permission for running this code in scheduled sessions, or a GitHub Actions job that runs the code on a hosted runner.

## 5. Provenance

Logs, configs and the probe script were kept in the session scratch directory only (not archived); the run is cheap to repeat from the settings above.

**d_s observable now in the repository (2026-12-19, scheduled run, PR pending later-pass review):** `src/emergence_lab/cdt3d_spectral.py` and `scripts/cdt3d_ds.py` replace the scratch probe. An independent parser reads 3d-cdt `exportGeometry` files (no 3d-cdt code is executed) and checks them (trailers, symmetric face neighbours, two consecutive times per tetrahedron, connected dual graph); exact P(σ) of the χ = 0.8 lazy walk on tetrahedra; D(σ) by a central difference in ln σ (*our convention*); start tetrahedra outside the stem (*our operationalisation*: both bounding slices ≥ 20 triangles). Tests: the shipped T = 3 example geometry (MIT, vendored as test data), Euler check per slice, relabelling invariance, P(1), P(2) and the stationary limit analytically, an exact 2D-torus Fourier control (≤ 1e-13), a D = 3 power-law check, seeded determinism. Cost (observed, sandbox, one core): ≈ 0.4 s per start for σ ≤ 300 on a 200k-node 4-regular graph. This removes the d_s part of the §4 step; generating geometries is still blocked.

**Later-pass review of the observable (2026-12-19, PR #169, PASS with edits):** checked against the arXiv PDF of 0911.0401 §4 (fetch agent, quotes): eq. (4.1) is the lazy walk with χ/4 per glued simplex and χ = 0.8 — matches; d_s uses a finite difference "in the obvious way" with no formula given, so the central difference stays *our convention*; one start tetrahedron per configuration, "selected uniformly at random from all tetrahedra not in the stem"; the number of configurations is not stated. **Differences that must be settled before a design run:** the paper's stem also includes ranges between two small slices that do not contain the maximal slice; it counts "simplices" (< 20) per slice, our rule counts triangles; and "the diffusion process was carried out with the stem excluded", while our walk runs on the full dual graph (only the starts are restricted). Added in review: a validator check that the four neighbours sit on four distinct faces (the old code accepted a duplicated face), and an exact 3D, 4-regular control (periodic diamond lattice, Fourier, relative error ≤ 1e-12; D within 0.005 of 3 at σ = 300 for L = 60).
