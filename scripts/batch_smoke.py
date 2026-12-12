#!/usr/bin/env python3
"""Engineering smoke test for the batch workflow (configs/batch/smoke.json).

Not an experiment. It draws no project experiment seeds: every work item uses a
NumPy generator seeded from sha256("<seed namespace>:<item>"), with the namespace
``batch-smoke-v1`` reserved for this smoke test. Because seeds are per item, the
union of all chunk outputs is identical for any chunk count.

Follows the chunk contract of docs/BATCH_RUNS.md: takes its items from
``chunk_slice``, writes only under ``--out`` and exits non-zero on failure.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys

import numpy as np

from emergence_lab.batch_spec import add_chunk_arguments, chunk_slice

SAMPLES_PER_ITEM = 4096


def item_seed(namespace: str, item: int) -> int:
    return int.from_bytes(hashlib.sha256(f"{namespace}:{item}".encode()).digest()[:8], "big")


def compute_item(namespace: str, item: int) -> dict:
    x = np.random.default_rng(item_seed(namespace, item)).standard_normal(SAMPLES_PER_ITEM)
    return {"item": item, "seed": item_seed(namespace, item), "n": SAMPLES_PER_ITEM,
            "mean": float(x.mean()), "var": float(x.var(ddof=1))}


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--seed-namespace", required=True)
    p.add_argument("--items", type=int, required=True)
    p.add_argument("--fail-chunk", type=int, default=None,
                   help="engineering only: exit 1 in this chunk to exercise the failure path")
    add_chunk_arguments(p)
    a = p.parse_args(argv)
    if not a.seed_namespace.startswith("batch-smoke"):
        print("refusing: smoke seeds must come from a batch-smoke* namespace", file=sys.stderr)
        return 2
    items = chunk_slice(a.items, a.chunk_index, a.chunk_count)
    a.out.mkdir(parents=True, exist_ok=True)
    rows = [compute_item(a.seed_namespace, i) for i in items]
    result = {"seed_namespace": a.seed_namespace, "chunk_index": a.chunk_index,
              "chunk_count": a.chunk_count, "n_items": a.items,
              "items": [items.start, items.stop], "rows": rows, "numpy": np.__version__}
    (a.out / f"chunk_{a.chunk_index:03d}.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    if a.fail_chunk is not None and a.fail_chunk == a.chunk_index:
        print(f"chunk {a.chunk_index}: deliberate engineering failure", file=sys.stderr)
        return 1
    # Gross sanity check, so a broken environment fails the chunk rather than passing silently.
    if any(abs(r["mean"]) > 0.2 or not 0.8 < r["var"] < 1.2 for r in rows):
        print("smoke sanity check failed", file=sys.stderr)
        return 1
    print(f"chunk {a.chunk_index}/{a.chunk_count}: items {items.start}..{items.stop - 1} ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
