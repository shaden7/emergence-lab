"""Exact-table cache-budget pilot for the Type-II UIPT sampler (Issue #37 engineering).

Question (docs/ISSUE37_UIPT_CACHE_BUDGET_PILOT_20261205.md): is the heavy
wall-time tail at large exposure radius caused by LRU eviction of exact
transition tables under the 64 MiB default cache budget (tables re-built on
every revisit), rather than by first-time construction?

For each (radius, seed index, cache budget) a fresh child process sets the
in-process table-cache budget, clears the cache, and samples the same seed
``passes`` times in that process (pass 1 cold, later passes warm). Per pass it
records wall/CPU time, time inside the exact table *builders* (cache misses
only), the number of builds, the number of distinct (kind, m) keys built,
cache statistics and the structural fields. Caching changes cost only, so the
structural fields must be identical across budgets and passes (validity
control). It records no ball-growth or return-probability values.

Seeds follow the excluded pilot namespace 10**12 + R*10**6 + i.

Usage: python scripts/uipt_cache_budget_pilot.py --out DIR --radius R
       --indices 1,22 --budgets-mib 64,4096 [--passes 2] [--timeout 400]
       [--max-vertices N] [--max-total-peel-steps N] [--rlimit-as-mib N]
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


def run_child(args) -> None:
    if args.rlimit_as_mib:
        lim = args.rlimit_as_mib * 2**20
        resource.setrlimit(resource.RLIMIT_AS, (lim, lim))
    from emergence_lab import uipt_peeling as U

    U._TABLE_CACHE.max_bytes = args.child_budget_mib * 2**20
    U.clear_transition_table_cache()
    stats = {"build_s": 0.0, "builds": 0}
    keys: set = set()
    orig = {"uipt": U._build_uipt_transition_probabilities,
            "free": U._build_free_transition_probabilities}

    def wrap(kind):
        def builder(m):
            t = time.perf_counter()
            try:
                return orig[kind](m)
            finally:
                stats["build_s"] += time.perf_counter() - t
                stats["builds"] += 1
                keys.add((kind, m))
        return builder

    U._build_uipt_transition_probabilities = wrap("uipt")
    U._build_free_transition_probabilities = wrap("free")
    signal.signal(signal.SIGALRM, _on_alarm)
    seed = PILOT_SEED_BASE + args.radius * 10**6 + args.child_index
    passes = []
    for p in range(1, args.passes + 1):
        stats["build_s"], stats["builds"] = 0.0, 0
        keys.clear()
        before = U.transition_table_cache_info()
        row = {"pass": p}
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
        after = U.transition_table_cache_info()
        row.update(build_s=stats["build_s"], builds=stats["builds"],
                   distinct_keys_built=len(keys),
                   max_m_built=max((m for _, m in keys), default=-1),
                   cache_hits=after["hits"] - before["hits"],
                   cache_misses=after["misses"] - before["misses"],
                   cache_entries_end=after["entries"], cache_bytes_end=after["bytes"])
        if s is not None:
            row.update({f: getattr(s, f) for f in STRUCT})
            row["boundary_length"] = len(s.boundary_vertices)
            row["open_holes"] = len(s.open_hole_face_indices)
        passes.append(row)
        if row["outcome"] != "ok":
            break
    out = {"radius": args.radius, "index": args.child_index, "seed": seed,
           "budget_mib": args.child_budget_mib, "passes": passes,
           "peak_rss_mib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024}
    name = f"r{args.radius:02d}_i{args.child_index:03d}_b{args.child_budget_mib}.json"
    with open(os.path.join(args.out, name), "w") as fh:
        json.dump(out, fh, indent=1)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--radius", type=int, required=True)
    ap.add_argument("--indices", default="1")
    ap.add_argument("--budgets-mib", default="64,4096")
    ap.add_argument("--passes", type=int, default=2)
    ap.add_argument("--timeout", type=float, default=400.0)
    ap.add_argument("--max-vertices", type=int)
    ap.add_argument("--max-total-peel-steps", type=int)
    ap.add_argument("--rlimit-as-mib", type=int, default=0)
    ap.add_argument("--child-index", type=int)
    ap.add_argument("--child-budget-mib", type=int)
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    if args.child_index is not None:
        run_child(args)
        return
    indices = [int(x) for x in args.indices.split(",")]
    budgets = [int(x) for x in args.budgets_mib.split(",")]
    try:
        rev = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        dirty = bool(subprocess.run(["git", "status", "--porcelain"], capture_output=True,
                                    text=True).stdout.strip())
    except OSError:  # pragma: no cover
        rev, dirty = "unknown", None
    import numpy
    manifest = {"script": "scripts/uipt_cache_budget_pilot.py",
                "classification": "non-gated engineering cache-budget pilot; not an Issue #37 measurement",
                "code_revision": rev, "worktree_dirty": dirty, "python": platform.python_version(),
                "numpy": numpy.__version__, "platform": platform.platform(),
                "cpu_count": os.cpu_count(), "radius": args.radius, "indices": indices,
                "budgets_mib": budgets, "passes": args.passes, "timeout_s": args.timeout,
                "caps": _caps(args), "rlimit_as_mib": args.rlimit_as_mib, "fill": "lazy",
                "seed_rule": "10**12 + R*10**6 + i",
                "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    with open(os.path.join(args.out, "manifest.json"), "w") as fh:
        json.dump(manifest, fh, indent=1)
    base = [sys.executable, __file__, "--out", args.out, "--radius", str(args.radius),
            "--passes", str(args.passes), "--timeout", str(args.timeout),
            "--rlimit-as-mib", str(args.rlimit_as_mib)]
    for flag in ("max_vertices", "max_total_peel_steps"):
        if getattr(args, flag) is not None:
            base += ["--" + flag.replace("_", "-"), str(getattr(args, flag))]
    for i in indices:
        for b in budgets:
            proc = subprocess.run(base + ["--child-index", str(i), "--child-budget-mib", str(b)])
            print(f"index {i} budget {b} MiB exit {proc.returncode}", flush=True)


if __name__ == "__main__":
    main()
