"""Tests for scripts/causal_set_e5_transport.py (Issue #37 E5 engineering script).

Checks: arm geometries follow the margin rule; on the E4-compatible toy geometry the E5
measurement reproduces the frozen E4 measurement exactly; timing rows are redacted
(engineering fields only); non-timing runs are refused until a preregistration exists.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

from emergence_lab.causal_set_scalable import poisson_sprinkle_minkowski_slab_scalable

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e5", ROOT / "scripts/causal_set_e5_transport.py")
e5 = importlib.util.module_from_spec(spec)
sys.modules["e5"] = e5
spec.loader.exec_module(e5)
e4 = e5.e4

VALUE_KEYS = {"w", "per_bin", "edge_level", "edges", "edges_trunc", "max_edge_s"}


def test_arm_geometries_margin_rule():
    fit, tr, hp = (e5.arm_geometry(k) for k in ("fit", "transport", "hops"))
    assert (fit["T"], fit["T_a"], fit["L"], fit["band"], fit["core_half"]) == (20, 16, 60, (12, 36), 18)
    assert (fit["T"], fit["T_a"], fit["L"]) == (e4.T_FROZEN, e4.T_A_FROZEN, e4.L_FROZEN)
    assert (tr["ell"], tr["T"], tr["T_a"], tr["L"], tr["band"], tr["core_half"]) == (32, 24, 20, 80, (16, 48), 24)
    assert (hp["ell"], hp["T"], hp["L"], hp["band"], hp["core_half"]) == (24, 20, 84, (12, 60), 30)
    # the core must host the whole band (diagonal of the core square >= band_hi)
    for g in (fit, tr, hp):
        assert 2 * g["core_half"] * np.sqrt(2) >= g["band"][1]
        assert g["max_elements"] > 1.2 * g["T"] * g["L"] ** 2
    assert len({e5.ARMS[k]["ns"] for k in ("fit", "transport", "hops")}) == 3
    assert not {e5.ARMS[k]["ns"] for k in ("fit", "transport", "hops")} & {6, 7, 8}   # E2-E4 namespaces


def test_toy_measurement_reproduces_frozen_e4():
    geo = e5.arm_geometry("toy")
    pts = poisson_sprinkle_minkowski_slab_scalable(
        np.random.default_rng(11), density=1.0, time_extent=geo["T"], x_extent=geo["L"], y_extent=geo["L"])
    r5 = e5.measure(pts, geo)
    r4 = e4.measure(pts, geo["T"], geo["T_a"], geo["L"], [1, 2, 3])
    for key in ("N", "n_A", "n_core", "pairs", "edges", "edges_trunc"):
        assert r5[key] == r4[key]
    for w in ("vertex", "exact"):
        for lab in ("band", "12-24", "24-36"):
            assert r5["w"][w][lab] == r4["w"][w][lab]
    assert r5["w"]["vertex"]["hops_band"] == r4["w"]["vertex"]["hops_band"]
    assert [b["core_edges"] for b in r5["per_bin"]] == [b["core_edges"] for b in r4["per_bin"]]
    assert r5["edge_level"]["median"] == r4["edge_level"]["median"]
    byh = r5["w"]["vertex"]["ratio_by_hops"]
    assert sum(v["n"] for v in byh.values()) == sum(r5["w"]["vertex"]["hops_band"]["hist"])
    assert r5["w"]["exact"]["band"]["below_one"] == 0


def test_timing_rows_are_redacted_and_deterministic(tmp_path):
    args = ["--timing", "--arms", "toy", "--reps", "2"]
    for i in range(2):
        assert e5.main(args + ["--chunk-index", str(i), "--chunk-count", "2", "--out", str(tmp_path / f"c{i}")]) == 0
    rows = [json.loads(p.read_text()) for p in sorted(tmp_path.rglob("row_*.json"))]
    assert [r["rep"] for r in rows] == [0, 1]
    for r in rows:
        assert set(r) <= set(e5.REDACTED_KEYS) and not set(r) & VALUE_KEYS
        assert r["seed"] == e5.BASE + [0, e5.TIMING_TAG, r["rep"]]
        assert r["status"] == "ok" and r["peak_rss_mb"] >= r["rss_after_witness_mb"] > 0
    man = json.loads((tmp_path / "c0" / "manifest_chunk_000.json").read_text())
    assert man["redacted"] and not man["preregistered"] and man["items"] == [["toy", 0]]
    assert e5.main(args + ["--chunk-index", "0", "--chunk-count", "2", "--out", str(tmp_path / "again")]) == 0
    a = json.loads((tmp_path / "c0" / "row_toy_000.json").read_text())
    b = json.loads((tmp_path / "again" / "row_toy_000.json").read_text())
    assert (a["N"], a["n_A"], a["pairs"]) == (b["N"], b["n_A"], b["pairs"])


def test_work_items_chunking_covers_all():
    items = e5.work_items(["transport", "hops"], 1)
    assert items == [("transport", 0), ("hops", 0)]
    got = []
    for i in range(2):
        sl = e5.chunk_slice(len(items), i, 2)
        got += items[sl.start:sl.stop]
    assert got == items


@pytest.mark.parametrize("arms", [["transport"], ["toy"]])
def test_non_timing_runs_refused(tmp_path, arms):
    assert e5.main(["--arms", *arms, "--chunk-index", "0", "--chunk-count", "1", "--out", str(tmp_path)]) == 2
