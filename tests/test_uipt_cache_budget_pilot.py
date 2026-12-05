"""Smoke and invariance tests for the exact-table cache-budget pilot script."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "uipt_cache_budget_pilot.py"
STRUCT = ("n_vertices", "n_edges", "n_triangles", "peel_steps", "free_fill_steps",
          "total_peel_steps", "boundary_length", "open_holes")


def test_cache_budget_pilot_is_structure_invariant_and_counts_builds(tmp_path):
    subprocess.run([sys.executable, str(SCRIPT), "--out", str(tmp_path), "--radius", "4",
                    "--indices", "0,1", "--budgets-mib", "0,64", "--passes", "2",
                    "--timeout", "60"], check=True)
    manifest = json.loads((tmp_path / "manifest.json").read_text())
    assert manifest["budgets_mib"] == [0, 64] and manifest["fill"] == "lazy"
    for i in (0, 1):
        runs = [json.loads((tmp_path / f"r04_i{i:03d}_b{b}.json").read_text()) for b in (0, 64)]
        assert all(r["seed"] == 10**12 + 4 * 10**6 + i for r in runs)
        rows = [p for r in runs for p in r["passes"]]
        assert len(rows) == 4 and all(p["outcome"] == "ok" for p in rows)
        # Caching changes cost only: identical structure across budgets and passes.
        assert len({tuple(p[f] for f in STRUCT) for p in rows}) == 1
        zero, big = runs[0]["passes"], runs[1]["passes"]
        # Budget 0 caches nothing: every lookup is a build, also when warm.
        assert zero[1]["builds"] == zero[0]["builds"] == zero[0]["cache_misses"] > 0
        assert zero[0]["builds"] > zero[0]["distinct_keys_built"]
        # Ample budget: each key is built once cold, nothing is built warm.
        assert big[0]["builds"] == big[0]["distinct_keys_built"]
        assert big[1]["builds"] == 0 and big[1]["cache_hits"] > 0
