"""Non-gated Type-II UIPT resource and cap-failure pilot (Issue #37 engineering).

Measures, per exposure radius R, the cost and failure behaviour of the merged
exact local peeling sampler (src/emergence_lab/uipt_peeling.py) at its default
engineering caps. It records only resource and structural quantities
(wall/CPU time, peak RSS, vertices, edges, peel steps, largest boundary
parameter, time inside exact-rational transition tables) plus the cost of the
S0 graph_even_returns kernel for half-times 1..R-1. It does NOT record or
analyse ball-growth or return-probability values and is not an Issue #37
measurement, preregistration or power calculation.

Frozen protocol (docs/ISSUE37_UIPT_RESOURCE_PILOT_20261130.md):
- seeds: PILOT_SEED_BASE + R * 10**6 + i, i = 0, 1, ... in order; this
  namespace [10**12, 10**12 + 10**8) must be excluded from any gated inventory;
- each radius runs in its own fresh child process (clean peak RSS);
- per-sample timeout and per-radius wall budget are stop rules; a sample that
  hits the timeout is recorded as censored (cost >= timeout), never dropped;
- after the wall budget no new seed is started; seeds are consumed in order,
  so stopping does not select samples.

fill (2026-12-04): --fill full (default, unchanged) or --fill lazy selects
the sampler's fill mode; lazy rows additionally record open_holes. Seeds are
the same for both modes, so a full and a lazy run over the same radii are
paired by seed (docs/ISSUE37_UIPT_LAZY_RESOURCE_PILOT_20261204.md).

caps (2026-12-04): --max-vertices / --max-total-peel-steps override the
sampler's engineering caps (default: not passed, so the sampler defaults
apply and behaviour is unchanged). The effective caps are written to the
manifest and to every per-radius summary
(docs/ISSUE37_UIPT_RAISED_CAP_PILOT_20261204.md).

Usage: python scripts/uipt_resource_pilot.py --out DIR [--radii 2,4,...] [--fill lazy]
       [--max-vertices N] [--max-total-peel-steps N]
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import resource
import signal
import subprocess
import sys
import time

PILOT_SEED_BASE = 10**12
DEFAULT_RADII = (2, 4, 6, 8, 10, 12)


class _SampleTimeout(Exception):
    pass


def _on_alarm(signum, frame):  # pragma: no cover - signal path
    raise _SampleTimeout()


def _cap_kwargs(max_vertices: int | None, max_total_peel_steps: int | None) -> dict:
    caps = {}
    if max_vertices is not None:
        caps["max_vertices"] = max_vertices
    if max_total_peel_steps is not None:
        caps["max_total_peel_steps"] = max_total_peel_steps
    return caps


def run_child(
    radius: int,
    n_max: int,
    wall_budget: float,
    timeout: float,
    out: str,
    fill: str = "full",
    max_vertices: int | None = None,
    max_total_peel_steps: int | None = None,
) -> None:
    from emergence_lab import uipt_peeling as U

    caps = _cap_kwargs(max_vertices, max_total_peel_steps)

    timers = {"uipt_table": 0.0, "free_table": 0.0, "draw_exact": 0.0}
    max_m = {"uipt": -1, "free": -1}
    orig_uipt = U.uipt_transition_probabilities
    orig_free = U.free_transition_probabilities
    orig_draw = U._draw_exact

    def uipt_wrapped(m):
        t = time.perf_counter()
        try:
            return orig_uipt(m)
        finally:
            timers["uipt_table"] += time.perf_counter() - t
            max_m["uipt"] = max(max_m["uipt"], m)

    def free_wrapped(m):
        t = time.perf_counter()
        try:
            return orig_free(m)
        finally:
            timers["free_table"] += time.perf_counter() - t
            max_m["free"] = max(max_m["free"], m)

    def draw_wrapped(rng, outcomes):
        t = time.perf_counter()
        try:
            return orig_draw(rng, outcomes)
        finally:
            timers["draw_exact"] += time.perf_counter() - t

    U.uipt_transition_probabilities = uipt_wrapped
    U.free_transition_probabilities = free_wrapped
    U._draw_exact = draw_wrapped
    signal.signal(signal.SIGALRM, _on_alarm)

    rows = []
    start = time.perf_counter()
    stop_reason = "n_max"
    for i in range(n_max):
        if time.perf_counter() - start > wall_budget:
            stop_reason = "wall_budget"
            break
        seed = PILOT_SEED_BASE + radius * 10**6 + i
        for key in timers:
            timers[key] = 0.0
        max_m["uipt"] = max_m["free"] = -1
        row = {"radius": radius, "seed": seed, "index": i, "fill": fill}
        t0 = time.perf_counter()
        c0 = time.process_time()
        signal.setitimer(signal.ITIMER_REAL, timeout)
        try:
            sample = U.sample_uipt_neighborhood(radius, seed, fill=fill, **caps)
            row["outcome"] = "ok"
        except _SampleTimeout:
            sample = None
            row["outcome"] = "timeout"
        except U.UIPTSamplingLimitError as exc:
            sample = None
            row["outcome"] = "cap:" + str(exc)
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
        row["sample_wall_s"] = time.perf_counter() - t0
        row["sample_cpu_s"] = time.process_time() - c0
        row.update({f"{k}_s": v for k, v in timers.items()})
        row["max_m_uipt"] = max_m["uipt"]
        row["max_m_free"] = max_m["free"]
        if sample is not None:
            row.update(
                n_vertices=sample.n_vertices,
                n_edges=sample.n_edges,
                n_triangles=sample.n_triangles,
                peel_steps=sample.peel_steps,
                free_fill_steps=sample.free_fill_steps,
                total_peel_steps=sample.total_peel_steps,
                boundary_length=len(sample.boundary_vertices),
                open_holes=len(sample.open_hole_face_indices),
            )
            if radius >= 2:
                t1 = time.perf_counter()
                try:
                    sample.even_returns(range(1, radius))
                    row["returns_outcome"] = "ok"
                except ValueError as exc:
                    row["returns_outcome"] = "error:" + str(exc)
                row["returns_wall_s"] = time.perf_counter() - t1
                # S0 operation guard is max_t * nnz(A) (spectral_dimension.py);
                # 2 * edges bounds nnz from above (parallel edges merge).
                row["returns_ops_upper"] = (radius - 1) * 2 * sample.n_edges
        rows.append(row)
    usage = resource.getrusage(resource.RUSAGE_SELF)
    summary = {
        "radius": radius,
        "fill": fill,
        "caps": caps,
        "n_attempted": len(rows),
        "stop_reason": stop_reason,
        "radius_wall_s": time.perf_counter() - start,
        "peak_rss_mib": usage.ru_maxrss / 1024.0,
    }
    with open(os.path.join(out, f"radius_{radius:02d}.json"), "w") as fh:
        json.dump({"summary": summary, "rows": rows}, fh, indent=1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    parser.add_argument("--radii", default=",".join(map(str, DEFAULT_RADII)))
    parser.add_argument("--n-max", type=int, default=64)
    parser.add_argument("--wall-budget", type=float, default=180.0)
    parser.add_argument("--timeout", type=float, default=60.0)
    parser.add_argument("--fill", choices=("full", "lazy"), default="full")
    parser.add_argument("--max-vertices", type=int)
    parser.add_argument("--max-total-peel-steps", type=int)
    parser.add_argument("--child-radius", type=int)
    args = parser.parse_args()
    os.makedirs(args.out, exist_ok=True)
    if args.child_radius is not None:
        run_child(
            args.child_radius, args.n_max, args.wall_budget, args.timeout, args.out, args.fill,
            args.max_vertices, args.max_total_peel_steps,
        )
        return
    radii = [int(r) for r in args.radii.split(",")]
    try:
        revision = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
        dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], text=True).strip())
    except Exception:  # pragma: no cover
        revision, dirty = "unknown", None
    import numpy

    manifest = {
        "script": "scripts/uipt_resource_pilot.py",
        "classification": "non-gated engineering resource pilot; not an Issue #37 measurement",
        "code_revision": revision,
        "worktree_dirty": dirty,
        "python": platform.python_version(),
        "numpy": numpy.__version__,
        "platform": platform.platform(),
        "cpu_count": os.cpu_count(),
        "radii": radii,
        "fill": args.fill,
        "caps": _cap_kwargs(args.max_vertices, args.max_total_peel_steps),
        "n_max": args.n_max,
        "wall_budget_s": args.wall_budget,
        "timeout_s": args.timeout,
        "seed_rule": "10**12 + R*10**6 + i",
        # Effective caps: sampler defaults overridden by any --max-* flags.
        # (Before 2026-12-04 this listed only the defaults; runs at code
        # revision 1f86889 therefore show defaults here and overrides in "caps".)
        "sampler_caps": {"max_vertices": 20_000, "max_total_peel_steps": 100_000,
                         "max_boundary_parameter": 5_000,
                         **_cap_kwargs(args.max_vertices, args.max_total_peel_steps)},
        "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    with open(os.path.join(args.out, "manifest.json"), "w") as fh:
        json.dump(manifest, fh, indent=1)
    for radius in radii:
        subprocess.run(
            [sys.executable, __file__, "--out", args.out, "--child-radius", str(radius),
             "--n-max", str(args.n_max), "--wall-budget", str(args.wall_budget),
             "--timeout", str(args.timeout), "--fill", args.fill]
            + (["--max-vertices", str(args.max_vertices)] if args.max_vertices is not None else [])
            + (["--max-total-peel-steps", str(args.max_total_peel_steps)]
               if args.max_total_peel_steps is not None else []),
            check=True,
        )
        print(f"radius {radius} done", flush=True)


if __name__ == "__main__":
    main()
