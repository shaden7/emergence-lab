"""Tests for scripts/causal_set_e4_path_selection.py (Issue #37 E4 path-selection test).

The one-convention fused minima are checked against the merged library oracle
(minimum_common_future_witnesses_packed, side_safe_elements); the residual-permutation null, hop
counts, positive control and frozen verdict rules are checked on constructed inputs.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

from emergence_lab.causal_set_scalable import (
    minimal_antichain_packed,
    minimum_common_future_witnesses_packed,
    minkowski_slab_relation_packed,
    poisson_sprinkle_minkowski_slab_scalable,
    side_safe_elements,
    suspended_volumes_packed,
)

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e4", ROOT / "scripts/causal_set_e4_path_selection.py")
e4 = importlib.util.module_from_spec(spec)
sys.modules["e4"] = e4
spec.loader.exec_module(e4)

T, T_A, L = 4.0, 3.0, 14.0


def test_namespace_and_frozen_constants():
    assert e4.NAMESPACE == [20261212, 37, 8]        # fresh: E2 used 6, E3 used 7
    assert (e4.T_FROZEN, e4.T_A_FROZEN, e4.L_FROZEN, e4.REPS_FROZEN, e4.ELL) == (20.0, 16.0, 60.0, 10, 24.0)
    assert (e4.TOL_P, e4.EXACT_MAX, e4.HP_PRED, e4.N_PERM, e4.PBIN_W) == (0.03, 1.02, 0.95, 3, 1.0)


def test_one_convention_minima_match_oracle():
    pts0 = poisson_sprinkle_minkowski_slab_scalable(
        np.random.default_rng(3), density=1.0, time_extent=T, x_extent=L, y_extent=L)
    safe0 = side_safe_elements(pts0, time_extent=T, x_extent=L, y_extent=L)
    perm, bounds = e4.group_order(pts0, safe0, T_A)
    pts = pts0[perm]
    rel = minkowski_slab_relation_packed(pts)
    a = minimal_antichain_packed(rel)
    vol = suspended_volumes_packed(rel, a)
    safe = side_safe_elements(pts, time_extent=T, x_extent=L, y_extent=L)
    wit = minimum_common_future_witnesses_packed(rel, a, volumes=vol)
    ii, jj, mins = e4.fused_pair_minima(rel, a, [vol], bounds)
    assert mins.shape == (a.size * (a.size - 1) // 2, 1, 4)
    V, kept = e4.edges_from_minima(mins[:, 0, :], truncated=False)
    for k in range(ii.size):
        w = wit[(int(a[ii[k]]), int(a[jj[k]]))]
        if not w:
            assert V[k] == e4.BIG and not kept[k]
        else:
            assert V[k] == vol[w[0]]
            assert kept[k] == bool(np.any(safe[list(w)]))


def test_permuted_residuals_stay_in_bin_and_are_deterministic():
    rng = np.random.default_rng(0)
    s = rng.uniform(0.05, 30.0, 5000)
    r = rng.uniform(-3.0, 3.0, 5000)
    p1 = e4.permuted_residuals(s, r, np.random.default_rng(7))
    p2 = e4.permuted_residuals(s, r, np.random.default_rng(7))
    assert np.array_equal(p1, p2)
    assert not np.array_equal(p1, r)
    pb = np.floor(s).astype(int)
    for k in np.unique(pb):
        m = pb == k
        assert np.array_equal(np.sort(p1[m]), np.sort(r[m]))     # same multiset within each bin


def test_hop_counts_match_path_reconstruction():
    rng = np.random.default_rng(1)
    n = 60
    w = rng.uniform(1.0, 2.0, (n, n))
    mask = rng.random((n, n)) < 0.08
    w = np.triu(np.where(mask, w, 0.0), 1)
    g = csr_matrix(w + w.T)
    src = np.array([0, 5, 17])
    _, pred = dijkstra(g, indices=src, return_predecessors=True)
    h = e4.hop_counts(pred, src)
    for r, s0 in enumerate(src):
        for t in range(n):
            if t == s0:
                assert h[r, t] == 0
            elif pred[r, t] < 0:
                assert h[r, t] == -1
            else:
                k, cur = 0, t
                while cur != s0:
                    cur = pred[r, cur]
                    k += 1
                assert h[r, t] == k


def test_cli_timing_small_geometry_and_summary(tmp_path):
    args = ["--timing", "--reps", "2", "--T", str(T), "--T-a", str(T_A), "--L", "40"]
    for i in range(2):
        assert e4.main(args + ["--chunk-index", str(i), "--chunk-count", "2",
                               "--out", str(tmp_path / f"c{i}")]) == 0
    rows = [json.loads(p.read_text()) for p in sorted(tmp_path.rglob("rep_*.json"))]
    assert [r["rep"] for r in rows] == [0, 1]
    for r in rows:
        assert r["seed"] == e4.NAMESPACE + [e4.TIMING_TAG, r["rep"]]
        assert sum(b["n"] for b in r["per_bin"]) == r["pairs"]
        ex = r["w"]["exact"]["band"]
        assert ex["below_one"] == 0 and ex["median"] >= 1.0       # triangle inequality
        assert len(r["w"]["perm"]) == e4.N_PERM
        assert r["M_perm"] == pytest.approx(np.mean([q["band"]["median"] for q in r["w"]["perm"]]))
        hb = r["w"]["vertex"]["hops_band"]
        assert sum(hb["hist"]) == r["w"]["vertex"]["band"]["n"] - r["w"]["vertex"]["band"]["unreachable"]
    # re-running a chunk reproduces its row exactly (seeded permutations)
    assert e4.main(args + ["--chunk-index", "0", "--chunk-count", "2", "--out", str(tmp_path / "again")]) == 0
    a0 = json.loads((tmp_path / "c0" / "rep_000.json").read_text())
    b0 = json.loads((tmp_path / "again" / "rep_000.json").read_text())
    assert a0["w"] == b0["w"] and a0["M_perm"] == b0["M_perm"]
    assert e4.main(args + ["--summarize", str(tmp_path / "c0"), str(tmp_path / "c1"),
                           "--out", str(tmp_path / "s")]) == 0
    summ = json.loads((tmp_path / "s" / "summary.json").read_text())
    assert summ["n_ok"] == 2 and "verdict" in summ


def test_frozen_namespace_requires_frozen_geometry(tmp_path):
    assert e4.main(["--T", "4", "--chunk-index", "0", "--chunk-count", "1", "--out", str(tmp_path)]) == 2


def test_summary_rules():
    exp = int(round(e4.expected_safe_minimal(e4.T_FROZEN, e4.L_FROZEN)))

    def row(rep, mv, mp, mx=1.003, changed=0):
        bins = [{"core_n": 10, "core_edges": 5, "core_edge_changed_trunc": changed}] * e4.N_SBINS
        w = {"vertex": {"band": {"median": mv}, "hops_band": {"median": 2.0}}, "exact": {"band": {"median": mx}}}
        return {"rep": rep, "status": "ok", "N": 72000 + (rep % 3) - 1,
                "n_safe_minimal": exp + (50 if rep % 2 else -50), "per_bin": bins, "w": w, "M_perm": mp,
                "edge_level": {"median": 1.01}}

    S = lambda rows, n=10: e4.summarize(rows, e4.T_FROZEN, e4.L_FROZEN, n)
    base = [row(k, 0.87 + 0.001 * k, 0.88 + 0.001 * k) for k in range(10)]
    s = S(base)
    assert s["controls"]["pass"] and s["positive_control"]["pass"]
    assert s["verdict"] == "MARGINAL-SUFFICIENT"
    assert s["primary"]["ci_x2_x9"] == pytest.approx((0.01, 0.01))
    assert s["secondary"]["hp_prediction_met"]
    # band edges count as inside
    edge = [row(k, 0.87, 0.87 - 0.03 if k < 5 else 0.87 + 0.03) for k in range(10)]
    assert S(edge)["verdict"] == "MARGINAL-SUFFICIENT"
    assert S([row(k, 0.87, 0.95 + 0.001 * k) for k in range(10)])["verdict"] == "CORRELATION-COMPRESSES"
    rel = S([row(k, 0.87, 0.80 + 0.001 * k) for k in range(10)])
    assert rel["verdict"] == "CORRELATION-RELIEVES" and rel["secondary"]["hp_prediction_met"]
    wide = [row(k, 0.87, 0.83 if k < 5 else 0.91) for k in range(10)]
    assert S(wide)["verdict"] == "INCONCLUSIVE"
    # one replicate outside on each side -> interval x(2), x(9) still inside
    mixed = [row(k, 0.87, {0: 0.80, 9: 0.95}.get(k, 0.87)) for k in range(10)]
    assert S(mixed)["verdict"] == "MARGINAL-SUFFICIENT"
    assert not S([row(k, 0.87, 0.97) for k in range(10)])["secondary"]["hp_prediction_met"]
    # gates, in order
    assert S(base[:9])["verdict"] == "INCOMPLETE"
    assert S([dict(r, N=60000 + r["rep"]) for r in base])["verdict"] == "CONTROL-FAIL"
    top = list(base)
    top[0] = row(0, 0.87, 0.88, changed=2)
    assert S(top)["verdict"] == "TOP-LIMITED"
    det = list(base)
    det[3] = row(3, 0.873, 0.883, mx=1.021)
    assert S(det)["verdict"] == "DETOUR-LIMITED"
