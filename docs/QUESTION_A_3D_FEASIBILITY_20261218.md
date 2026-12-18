# Question A, 3D option: feasibility probe of the public CDT code (feasibility-only)

**Owner decision (2026-12-18, in a live session):** follow the Director's recommendation, i.e. the 3D option with the public code, starting with a cost test only. Running the downloaded MIT code (JorenB/3d-cdt) in the sandbox, and later in Actions, was approved as part of that choice.

**Label:** feasibility-only (WORKFLOW_POLICY §3a). No verdict on Question A. The d_s numbers below come from one unthermalised configuration and must not be read as a measurement.

## 1. Setup

- Code: [JorenB/3d-cdt](https://github.com/JorenB/3d-cdt) at `5720c0b98d809b35974d5c6fe067a828fe6b1267`, unmodified, `make` with g++ 13.3 (`-O3`). Initial geometry from its `3dcdt_gen_init.py 0 96` (sphere slices, T = 96, 1728 tetrahedra).
- Host: sandbox, 2 vCPU, 7.8 GiB RAM; one job at a time on one core. Python 3, NumPy 2.5.3, SciPy 1.18.1.
- Couplings: κ₀ = 5, start k3 = 1.703 (tuned by the code during thermalisation), ε = 4·10⁻⁵ (code default), seed 1. One sweep = `ksteps`·1000 move attempts.
- Target scale (from a fetch-agent summary of Benedetti & Henson, [0911.0401](https://arxiv.org/pdf/0911.0401), **not yet checked word for word**): N = 50k–200k tetrahedra, T = 96, κ₀ = 5, short-scale fits over σ = 20–300.

## 2. Numerical observations

| run | target | sweeps (attempts) | observed |
| --- | --- | --- | --- |
| A | N3 = 50 000 (`volfixswitch 1`) | 300 × 10⁵ + 10 × 10⁵ | growth to 50k in 35 s; ≈ 0.1–0.2 s per 10⁵ attempts at 50k |
| B | N3 = 200 000 (`volfixswitch 1`) | 1000 × 2·10⁵ thermal, then measurement | thermal 465 s (0.46 s/sweep). During measurement the mean slice size drifted 937 → 782 over 500 sweeps at fixed N3; sweep time rose from ≈ 0.5 s to ≈ 5 s; sweep 501 did not finish in > 4 min (killed) |
| C | N31 = 100 000 (`volfixswitch 0`, the example's setting) | 1000 × 2·10⁵ thermal, then measurement | thermal 517 s; k3 still falling (1.682 → 1.642). During measurement total N3 drifted 213 651 → 235 546 over 326 sweeps at fixed N31; sweep time rose to ≈ 2 s; sweep 327 did not finish in > 6 min (killed) |

- **Move cost:** about 2–2.5 µs per attempted move at N3 ≈ 200k while the code runs normally.
- **d_s cost** (our probe, exact heat kernel of the lazy walk on tetrahedra, χ = 0.8, 20 start tetrahedra, σ ≤ 300, sparse matrix–vector products): 0.9 s per configuration at N3 ≈ 50k, i.e. 0.045 s per start. This is negligible next to generation. The probe is not in the repository; it was a scratch script.
- **Not stationary:** in both 200k-scale runs, a geometric quantity at fixed volume still drifted steadily after 1000 thermal sweeps (2·10⁸ attempts, about 1 000 per tetrahedron at the final size). Neither run reached a state from which an autocorrelation time could be estimated.
- **Stall:** both runs stopped making progress inside one measurement sweep. Not diagnosed. A candidate is the exact-volume loop in `Simulation::start` (`do attemptMove() while (volume != target)`), which has no limit; the slow-down before the stall points to the geometry, not only to that loop. Unverified.

## 3. What this means for cost (interpretation)

- Generation is cheap per move; the cost of the 3D option is set by thermalisation and decorrelation at κ₀ = 5, and neither is known yet. A cost estimate needs a run that reaches stationarity first.
- The published κ₀ = 5 may not map one-to-one onto this code's action and normalisation (Benedetti & Henson used their own code). This is unchecked.
- Not yet tried: smaller sizes (20k–50k) to measure thermalisation and autocorrelation scaling; the example's smaller κ₀ range; a cap on the exact-volume loop.

## 4. Next step (one run, bounded)

A stationarity and autocorrelation test at N3 ≈ 30k and 60k (κ₀ = 5, T = 96), with a time-out per sweep, long enough to see whether N3/N31 and the mean slice size settle; then the integrated autocorrelation time of D(σ = 20, 60). If 60k settles within about 1 CPU-h, project to 200k from the scaling; if not, record the 3D option as blocked by thermalisation with this code. That is the next feasibility step, not a design run.

## 5. Provenance

Logs, configs and the probe script were kept in the session scratch directory only (not archived); the run is cheap to repeat from the settings above.
