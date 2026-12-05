"""Smoke and invariance tests for the per-miss cost decomposition pilot script."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "uipt_miss_cost_pilot.py"
STRUCT = ("n_vertices", "n_edges", "n_triangles", "peel_steps", "free_fill_steps",
          "total_peel_steps", "boundary_length", "open_holes")


def test_miss_cost_pilot_is_invariant_and_decomposes_time(tmp_path):
    subprocess.run([sys.executable, str(SCRIPT), "--out", str(tmp_path), "--radius", "4",
                    "--indices", "0,1", "--budgets-mib", "0,64", "--gc-modes", "on,off",
                    "--timeout", "60", "--micro-ms", "5,20", "--micro-repeats", "1"],
                   check=True)
    manifest = json.loads((tmp_path / "manifest.json").read_text())
    assert manifest["gc_modes"] == ["on", "off"] and manifest["fill"] == "lazy"
    micro = json.loads((tmp_path / "micro.json").read_text())["rows"]
    assert {(r["kind"], r["m"]) for r in micro} == {(k, m) for k in ("uipt", "free")
                                                     for m in (5, 20)}
    assert all(r["build_s"] >= 0 and r["cumulative_s"] >= 0 and r["est_bytes"] > 0
               for r in micro)
    for i in (0, 1):
        rows = [json.loads((tmp_path / f"r04_i{i:03d}_b{b}_gc{g}.json").read_text())
                for b in (0, 64) for g in ("on", "off")]
        assert all(r["seed"] == 10**12 + 4 * 10**6 + i and r["outcome"] == "ok" for r in rows)
        # Caching and GC change cost only: identical structure across arms.
        assert len({tuple(r[f] for f in STRUCT) for r in rows}) == 1
        for r in rows:
            # Every miss calls the builder and the cumulative boundaries exactly once.
            assert r["builds"] == r["cache_misses"] == r["cumulative_calls"] > 0
            assert r["cached_calls"] == r["cache_hits"] + r["cache_misses"]
            assert r["cached_net_s"] >= r["builder_net_s"] >= 0
            assert abs(r["outside_net_s"] + r["cached_net_s"] + r["gc_s"] - r["wall_s"]) < 1e-6
        off = [r for r in rows if r["gc_mode"] == "off"]
        assert all(sum(r["gc_collections"]) == 0 and r["gc_s"] == 0 for r in off)
        zero = [r for r in rows if r["budget_mib"] == 0]
        assert zero[0]["builds"] == zero[1]["builds"] > zero[0]["cache_entries_end"] == 0
