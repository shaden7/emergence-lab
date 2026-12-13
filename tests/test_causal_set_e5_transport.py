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

from emergence_lab.causal_set_scalable import poisson_sprinkle_minkowski_slab_scalable  # noqa: F401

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
        mean = g["T"] * g["L"] ** 2
        assert mean + 8 * mean ** 0.5 < g["max_elements"] <= e5.SCALABLE_HARD_MAX_ELEMENTS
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
    assert man["redacted"] and man["preregistered"] == e5.PREREGISTERED and man["items"] == [["toy", 0]]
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


@pytest.mark.parametrize("args", [["--arms", "transport", "--reps", "10"], ["--arms", "toy", "--reps", "10"],
                                  ["--arms", "fit", "transport", "hops", "--reps", "2"]])
def test_non_frozen_non_timing_runs_refused(tmp_path, args):
    assert e5.main([*args, "--chunk-index", "0", "--chunk-count", "1", "--out", str(tmp_path)]) == 2


def test_frozen_spec_matches_script():
    spec = json.loads((ROOT / "configs/batch/issue37-e5-transport-v1.json").read_text())
    assert spec["once"] and spec["script"] == "scripts/causal_set_e5_transport.py"
    assert spec["args"] == ["--arms", *e5.FROZEN_ARMS, "--reps", str(e5.REPS_FROZEN)]
    assert spec["chunks"] == len(e5.work_items(list(e5.FROZEN_ARMS), e5.REPS_FROZEN)) == 30
    assert e5.PREREGISTERED and e5.TOL_T == 0.03 and e5.HOP_FAR == "36-60"


def _fake_rows(m_fit=0.87, m_tr=0.87, m_far=0.87, exact=1.0, changed=0):
    rng = np.random.default_rng(5)
    rows = []
    for arm, m in (("fit", m_fit), ("transport", m_tr), ("hops", None)):
        g = e5.arm_geometry(arm)
        nexp = g["T"] * g["L"] ** 2
        sexp = e4.expected_safe_minimal(g["T"], g["L"])
        for rep in range(10):
            jit = 0.002 * (rep - 4.5)
            labs = ["band"] + [f"{lo:g}-{hi:g}" for lo, hi in g["subs"]]
            base = m if m is not None else m_fit
            v = {lab: {"median": base + jit} for lab in labs}
            if arm == "hops":
                v["36-60"] = {"median": m_far + jit}
            v["hops_band"] = {"median": 5.0}
            v["ratio_by_hops"] = {"3": {"n": 10, "median": 0.9}, "5": {"n": 10, "median": 0.85}}
            rows.append({
                "arm": arm, "rep": rep, "status": "ok", "seed": [20261212, 37, g["ns"], rep],
                "N": int(nexp + rng.normal(0, nexp ** 0.5)),
                "n_safe_minimal": int(sexp + rng.normal(0, sexp ** 0.5)),
                "per_bin": [{"core_edges": 5, "core_n": 100, "core_edge_changed_trunc": changed}] * g["n_sbins"],
                "w": {"vertex": v, "exact": {lab: {"median": exact} for lab in labs}},
                "edge_level": {"median": 1.0, "iqr_over_median": 0.2},
            })
    return rows


def test_summary_verdict_rules():
    s = e5.summarize(_fake_rows())
    assert s["transport"]["verdict"] == "TRANSPORTS" and s["hops"]["verdict"] == "TRANSPORTS"
    assert s["kappa_admissible_for_gate1"] and s["kappa_24"] == pytest.approx(1 / 0.87)
    lo, hi = s["transport"]["ci"]
    assert lo == pytest.approx((0.87 - 0.007) / (0.87 + 0.007)) and hi == pytest.approx((0.87 + 0.007) / (0.87 - 0.007))
    s = e5.summarize(_fake_rows(m_tr=0.92, m_far=0.80))
    assert (s["transport"]["verdict"], s["hops"]["verdict"]) == ("DRIFTS-UP", "DRIFTS-DOWN")
    assert not s["kappa_admissible_for_gate1"]
    s = e5.summarize(_fake_rows(m_tr=0.895))
    assert s["transport"]["verdict"] == "INCONCLUSIVE"          # point 1.029, interval straddles 1.03
    assert e5.summarize(_fake_rows(exact=1.03))["transport"]["verdict"] == "DETOUR-LIMITED"
    assert e5.summarize(_fake_rows(changed=2))["hops"]["verdict"] == "TOP-LIMITED"
    assert e5.summarize(_fake_rows()[:-1])["verdict"] == "INCOMPLETE"
    assert e5.ratio_verdict((0.97, 1.03)) == "TRANSPORTS"


def test_summarize_refuses_timing_rows(tmp_path):
    args = ["--timing", "--arms", "toy", "--reps", "1", "--chunk-index", "0", "--chunk-count", "1"]
    assert e5.main(args + ["--out", str(tmp_path / "c")]) == 0
    assert e5.main(["--summarize", str(tmp_path / "c"), "--out", str(tmp_path / "s")]) == 2
