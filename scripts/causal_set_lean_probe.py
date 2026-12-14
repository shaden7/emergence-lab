"""Value-blind engineering probe for the memory-lean witness path (Issue #37, E6 option A).

Draws one Poisson slab from an engineering seed namespace (never an Issue-37 science
namespace), then runs the lean pipeline (minimal antichain, rows of A, suspended
volumes, per-pair group minima restricted to s < 2T) and records only engineering
fields: N, n_A, pair counts, wall times, peak RSS, host. No volume, distance, edge or
ratio statistic is written. With --compare-dense, the dense packed path is also run
and every lean output is asserted byte-identical (feasible only where the dense
relation fits in memory).

Usage: python scripts/causal_set_lean_probe.py --T 20 --L 120 --seeds 1,2 --out DIR [--compare-dense]
       [--chunk-index i --chunk-count n]   (batch chunk contract, docs/BATCH_RUNS.md)
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import platform
import resource
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

from emergence_lab.batch_spec import chunk_items
from emergence_lab.causal_set_lean import BIG, fused_pair_minima_lean, lean_relation_inputs
from emergence_lab.causal_set_scalable import (
    SCALABLE_HARD_MAX_ELEMENTS,
    poisson_sprinkle_minkowski_slab_scalable,
    side_safe_elements,
)

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("e4", ROOT / "scripts/causal_set_e4_path_selection.py")
e4 = importlib.util.module_from_spec(_spec)
sys.modules.setdefault("e4", e4)
_spec.loader.exec_module(e4)

PROBE_NAMESPACE = 77001  # engineering only; disjoint from every Issue-37 science namespace


def peak_rss_mb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def host() -> dict:
    mem = None
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemTotal:"):
                mem = int(line.split()[1])
    except OSError:
        pass
    try:
        rev = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        rev = None
    return {"nproc": os.cpu_count(), "mem_total_kib": mem, "platform": platform.platform(),
            "python": platform.python_version(), "numpy": np.__version__, "commit": rev}


def probe_one(T: float, L: float, seed: int, compare_dense: bool) -> dict:
    T_a = T - 4.0
    mean = T * L * L
    max_el = int(mean + 8 * mean ** 0.5) + 1
    row = {"probe": "causal_set_lean", "namespace": [PROBE_NAMESPACE, seed], "T": T, "L": L,
           "max_elements": max_el, "host": host()}
    rng = np.random.default_rng([PROBE_NAMESPACE, seed])
    pts = poisson_sprinkle_minkowski_slab_scalable(rng, density=1.0, time_extent=T, x_extent=L, y_extent=L,
                                                   max_elements=max_el)
    safe = side_safe_elements(pts, time_extent=T, x_extent=L, y_extent=L, max_elements=max_el)
    perm, bounds = e4.group_order(pts, safe, T_a)
    pts = pts[perm]
    row["N"] = int(pts.shape[0])
    t0 = time.time()
    lean = lean_relation_inputs(pts, max_elements=max_el)
    row["wall_inputs_s"] = time.time() - t0
    row["rss_after_inputs_mb"] = peak_rss_mb()
    row["n_A"] = int(lean.a.size)
    row["rows_a_mb"] = lean.rows_a.nbytes / 2 ** 20
    xy = pts[lean.a][:, 1:3]
    t0 = time.time()
    ii, jj, mins, skipped = fused_pair_minima_lean(lean, [lean.volumes], bounds, xy=xy, max_separation=2 * T)
    row["wall_witness_s"] = time.time() - t0
    row["rss_after_witness_mb"] = peak_rss_mb()
    row["pairs_total"] = int(lean.a.size * (lean.a.size - 1) // 2)
    row["pairs_computed"] = int(ii.size)
    row["pairs_skipped"] = int(skipped)
    if compare_dense:
        from emergence_lab.causal_set_scalable import (
            minimal_antichain_packed,
            minkowski_slab_relation_packed,
            suspended_volumes_packed,
        )
        if max_el > SCALABLE_HARD_MAX_ELEMENTS:
            raise SystemExit("dense comparison above the dense library ceiling")
        t0 = time.time()
        rel = minkowski_slab_relation_packed(pts, max_elements=max_el)
        a = minimal_antichain_packed(rel)
        vol = suspended_volumes_packed(rel, a)
        di, dj, dm = e4.fused_pair_minima(rel, a, [vol], bounds)
        row["wall_dense_s"] = time.time() - t0
        ok = (np.array_equal(a, lean.a) and np.array_equal(vol, lean.volumes)
              and np.array_equal(rel.rows[a], lean.rows_a))
        key = di.astype(np.int64) * a.size + dj
        rkey = ii.astype(np.int64) * a.size + jj
        pos = np.searchsorted(key, rkey)
        dropped = np.ones(key.size, dtype=bool)
        dropped[pos] = False
        ok = ok and np.array_equal(key[pos], rkey) and np.array_equal(dm[pos], mins)
        ok = ok and bool(np.all(dm[dropped] == BIG)) and int(dropped.sum()) == skipped
        row["dense_byte_identical"] = bool(ok)
        row["rss_after_dense_mb"] = peak_rss_mb()
    return row


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--T", type=float, required=True)
    ap.add_argument("--L", type=float, required=True)
    ap.add_argument("--seeds", required=True, help="comma-separated engineering seeds")
    ap.add_argument("--out", required=True, help="output directory")
    ap.add_argument("--compare-dense", action="store_true")
    ap.add_argument("--chunk-index", type=int, default=0)
    ap.add_argument("--chunk-count", type=int, default=1)
    args = ap.parse_args(argv)
    seeds = [int(v) for v in args.seeds.split(",")]
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    ok = True
    for seed in chunk_items(seeds, args.chunk_index, args.chunk_count):
        row = probe_one(args.T, args.L, seed, args.compare_dense)
        (out / f"probe_T{args.T:g}_L{args.L:g}_s{seed}.json").write_text(json.dumps(row, indent=1, sort_keys=True) + "\n")
        print(json.dumps({k: row[k] for k in row if k != "host"}, sort_keys=True), flush=True)
        ok = ok and row.get("dense_byte_identical", True)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
