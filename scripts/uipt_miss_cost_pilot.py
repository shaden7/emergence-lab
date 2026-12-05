"""Per-miss cost decomposition pilot for the Type-II UIPT sampler (Issue #37 engineering).

Question (docs/ISSUE37_UIPT_MISS_COST_PILOT_20261205.md): PR #109 found that a
cold R = 20 lazy sample spends ~24-69 s outside the exact-table builders and
outside the warm-pass sampler work. Is that time per-miss bookkeeping in
``_cached_table`` (exact cumulative boundaries, byte estimate), Python's cyclic
garbage collector traversing the growing set of cached objects, or neither?

Part A (``--micro``): for each kind and m, time the builder, the cumulative
boundaries and the byte estimate separately (GC disabled, min over repeats).

Part B (in-sample): for each (seed index, cache budget, gc mode) a fresh child
process samples the seed once with a cleared cache. Wrappers record time in
``_cached_table``, the builders and ``_cumulative_boundaries``, each net of GC
pauses that occur inside it; ``gc.callbacks`` record total GC time and counts.
Caching and GC change cost only, so structural fields must be identical across
arms (validity control). It records no ball-growth or return-probability values.

Seeds follow the excluded pilot namespace 10**12 + R*10**6 + i.

Usage: python scripts/uipt_miss_cost_pilot.py --out DIR --radius R --indices 1,22
       --budgets-mib 64,4096 --gc-modes on,off [--timeout 300]
       [--max-vertices N] [--max-total-peel-steps N] [--rlimit-as-mib N]
       [--micro-ms 200,800,1600 --micro-repeats 3]
"""
from __future__ import annotations

import argparse
import gc
import json
import os
import platform
import resource
import signal
import subprocess
import sys
import time

PILOT_SEED_BASE = 10**12
STRUCT = ("n_vertices", "n_edges", "n_triangles", "peel_steps", "free_fill_steps",
          "total_peel_steps")


class _SampleTimeout(Exception):
    pass


def _on_alarm(signum, frame):  # pragma: no cover - signal path
    raise _SampleTimeout()


def _caps(args) -> dict:
    caps = {}
    if args.max_vertices is not None:
        caps["max_vertices"] = args.max_vertices
    if args.max_total_peel_steps is not None:
        caps["max_total_peel_steps"] = args.max_total_peel_steps
    return caps


def _nbytes(U, outcomes, cumulative) -> int:
    # Same expression as uipt_peeling._cached_table.
    return 256 * len(outcomes) + sum(
        U._fraction_bytes(o.probability) for o in outcomes
    ) + sum(U._fraction_bytes(v) for v in cumulative)


def run_micro(args) -> None:
    from emergence_lab import uipt_peeling as U

    rows = []
    gc.disable()
    try:
        for kind, builder in (("uipt", U._build_uipt_transition_probabilities),
                              ("free", U._build_free_transition_probabilities)):
            for m in [int(x) for x in args.micro_ms.split(",")]:
                best = {"build_s": float("inf"), "cumulative_s": float("inf"),
                        "nbytes_s": float("inf")}
                for _ in range(args.micro_repeats):
                    t = time.perf_counter()
                    outcomes = builder(m)
                    best["build_s"] = min(best["build_s"], time.perf_counter() - t)
                    t = time.perf_counter()
                    cumulative = U._cumulative_boundaries(outcomes)
                    best["cumulative_s"] = min(best["cumulative_s"], time.perf_counter() - t)
                    t = time.perf_counter()
                    nb = _nbytes(U, outcomes, cumulative)
                    best["nbytes_s"] = min(best["nbytes_s"], time.perf_counter() - t)
                rows.append({"kind": kind, "m": m, "n_outcomes": len(outcomes),
                             "est_bytes": nb, **best})
    finally:
        gc.enable()
    with open(os.path.join(args.out, "micro.json"), "w") as fh:
        json.dump({"repeats": args.micro_repeats, "gc": "disabled during timing",
                   "rows": rows}, fh, indent=1)


def run_child(args) -> None:
    if args.rlimit_as_mib:
        lim = args.rlimit_as_mib * 2**20
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    from emergence_lab import uipt_peeling as U

    U._TABLE_CACHE.max_bytes = args.child_budget_mib * 2**20
    U.clear_transition_table_cache()
    acc = {"gc_s": 0.0, "gc_collections": [0, 0, 0]}
    gc_start = [0.0]

    def gc_cb(phase, info):
        if phase == "start":
            gc_start[0] = time.perf_counter()
        else:
            acc["gc_s"] += time.perf_counter() - gc_start[0]
            acc["gc_collections"][info["generation"]] += 1

    timers = {name: {"net_s": 0.0, "calls": 0} for name in ("cached", "builder", "cumulative")}

    def timed(name, fn):
        rec = timers[name]

        def wrapper(*a):
            g0, t0 = acc["gc_s"], time.perf_counter()
            try:
                return fn(*a)
            finally:
                rec["net_s"] += (time.perf_counter() - t0) - (acc["gc_s"] - g0)
                rec["calls"] += 1
        return wrapper

    U._cached_table = timed("cached", U._cached_table)
    U._cumulative_boundaries = timed("cumulative", U._cumulative_boundaries)
    builder_timer = timed("builder", lambda f, m: f(m))
    for attr in ("_build_uipt_transition_probabilities", "_build_free_transition_probabilities"):
        orig = getattr(U, attr)
        setattr(U, attr, (lambda f: (lambda m: builder_timer(f, m)))(orig))

    signal.signal(signal.SIGALRM, _on_alarm)
    seed = PILOT_SEED_BASE + args.radius * 10**6 + args.child_index
    gc.callbacks.append(gc_cb)
    if args.child_gc == "off":
        gc.disable()
    before = U.transition_table_cache_info()
    row = {}
    t0, c0 = time.perf_counter(), time.process_time()
    signal.setitimer(signal.ITIMER_REAL, args.timeout)
    try:
        s = U.sample_uipt_neighborhood(args.radius, seed, fill="lazy", **_caps(args))
        row["outcome"] = "ok"
    except _SampleTimeout:
        s, row["outcome"] = None, "timeout"
    except U.UIPTSamplingLimitError as exc:
        s, row["outcome"] = None, "cap:" + str(exc)
    except MemoryError:
        s, row["outcome"] = None, "memory_error"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    row["wall_s"] = time.perf_counter() - t0
    row["cpu_s"] = time.process_time() - c0
    gc.enable()
    gc.callbacks.remove(gc_cb)
    after = U.transition_table_cache_info()
    row.update(gc_s=acc["gc_s"], gc_collections=acc["gc_collections"],
               cached_net_s=timers["cached"]["net_s"], cached_calls=timers["cached"]["calls"],
               builder_net_s=timers["builder"]["net_s"], builds=timers["builder"]["calls"],
               cumulative_net_s=timers["cumulative"]["net_s"],
               cumulative_calls=timers["cumulative"]["calls"],
               cache_hits=after["hits"] - before["hits"],
               cache_misses=after["misses"] - before["misses"],
               cache_entries_end=after["entries"], cache_bytes_end=after["bytes"],
               gc_tracked_objects_end=len(gc.get_objects()))
    row["other_miss_net_s"] = row["cached_net_s"] - row["builder_net_s"] - row["cumulative_net_s"]
    row["outside_net_s"] = row["wall_s"] - row["cached_net_s"] - row["gc_s"]
    if s is not None:
        row.update({f: getattr(s, f) for f in STRUCT})
        row["boundary_length"] = len(s.boundary_vertices)
        row["open_holes"] = len(s.open_hole_face_indices)
    out = {"radius": args.radius, "index": args.child_index, "seed": seed,
           "budget_mib": args.child_budget_mib, "gc_mode": args.child_gc, **row,
           "peak_rss_mib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024}
    name = (f"r{args.radius:02d}_i{args.child_index:03d}_b{args.child_budget_mib}"
            f"_gc{args.child_gc}.json")
    with open(os.path.join(args.out, name), "w") as fh:
        json.dump(out, fh, indent=1)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--radius", type=int, required=True)
    ap.add_argument("--indices", default="1")
    ap.add_argument("--budgets-mib", default="64,4096")
    ap.add_argument("--gc-modes", default="on,off")
    ap.add_argument("--timeout", type=float, default=300.0)
    ap.add_argument("--max-vertices", type=int)
    ap.add_argument("--max-total-peel-steps", type=int)
    ap.add_argument("--rlimit-as-mib", type=int, default=0)
    ap.add_argument("--micro-ms", default="")
    ap.add_argument("--micro-repeats", type=int, default=3)
    ap.add_argument("--child-index", type=int)
    ap.add_argument("--child-budget-mib", type=int)
    ap.add_argument("--child-gc", choices=("on", "off"))
    ap.add_argument("--micro-only", action="store_true")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    if args.child_index is not None:
        run_child(args)
        return
    if args.micro_only:
        run_micro(args)
        return
    indices = [int(x) for x in args.indices.split(",")]
    budgets = [int(x) for x in args.budgets_mib.split(",")]
    modes = args.gc_modes.split(",")
    try:
        rev = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        dirty = bool(subprocess.run(["git", "status", "--porcelain"], capture_output=True,
                                    text=True).stdout.strip())
    except OSError:  # pragma: no cover
        rev, dirty = "unknown", None
    import numpy
    manifest = {"script": "scripts/uipt_miss_cost_pilot.py",
                "classification": "non-gated engineering miss-cost pilot; not an Issue #37 measurement",
                "code_revision": rev, "worktree_dirty": dirty, "python": platform.python_version(),
                "numpy": numpy.__version__, "platform": platform.platform(),
                "cpu_count": os.cpu_count(), "gc_threshold": list(gc.get_threshold()),
                "radius": args.radius, "indices": indices, "budgets_mib": budgets,
                "gc_modes": modes, "timeout_s": args.timeout, "caps": _caps(args),
                "rlimit_as_mib": args.rlimit_as_mib, "fill": "lazy",
                "micro_ms": args.micro_ms, "micro_repeats": args.micro_repeats,
                "seed_rule": "10**12 + R*10**6 + i",
                "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    with open(os.path.join(args.out, "manifest.json"), "w") as fh:
        json.dump(manifest, fh, indent=1)
    base = [sys.executable, __file__, "--out", args.out, "--radius", str(args.radius),
            "--timeout", str(args.timeout), "--rlimit-as-mib", str(args.rlimit_as_mib)]
    for flag in ("max_vertices", "max_total_peel_steps"):
        if getattr(args, flag) is not None:
            base += ["--" + flag.replace("_", "-"), str(getattr(args, flag))]
    if args.micro_ms:
        proc = subprocess.run(base + ["--micro-only", "--micro-ms", args.micro_ms,
                                      "--micro-repeats", str(args.micro_repeats)])
        print(f"micro exit {proc.returncode}", flush=True)
    for i in indices:
        for b in budgets:
            for g in modes:
                proc = subprocess.run(base + ["--child-index", str(i), "--child-budget-mib",
                                              str(b), "--child-gc", g])
                print(f"index {i} budget {b} MiB gc {g} exit {proc.returncode}", flush=True)


if __name__ == "__main__":
    main()
