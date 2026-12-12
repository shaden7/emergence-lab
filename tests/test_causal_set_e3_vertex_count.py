"""Tests for scripts/causal_set_e3_vertex_count.py (Issue #37 E3 vertex-count test).

The fused one-pass minima are checked against the merged library oracle
(minimum_common_future_witnesses_packed, side_safe_elements) on small slabs, for the
full slab and for an explicit truncation to t < T_a.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

from emergence_lab.causal_set_scalable import (
    minimal_antichain_packed,
    minimum_common_future_witnesses_packed,
    minkowski_slab_relation_packed,
    poisson_sprinkle_minkowski_slab_scalable,
    side_safe_elements,
    suspended_volumes_packed,
)

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e3", ROOT / "scripts/causal_set_e3_vertex_count.py")
e2 = importlib.util.module_from_spec(spec)
sys.modules["e3"] = e2
spec.loader.exec_module(e2)

T, T_A, L = 4.0, 3.0, 14.0


def _points(seed=3):
    return poisson_sprinkle_minkowski_slab_scalable(
        np.random.default_rng(seed), density=1.0, time_extent=T, x_extent=L, y_extent=L)


def _oracle(points, a_ref_sorted_positions=None):
    rel = minkowski_slab_relation_packed(points)
    a = minimal_antichain_packed(rel)
    vol = suspended_volumes_packed(rel, a)
    safe = side_safe_elements(points, time_extent=T, x_extent=L, y_extent=L)
    wit = minimum_common_future_witnesses_packed(rel, a, volumes=vol)
    below = np.zeros(rel.n, dtype=np.int64)
    for ai in a:
        below += rel.unpack_rows(np.array([ai]))[0]
    return rel, a, vol, safe, wit, below


def test_fused_minima_match_oracle_full_and_truncated():
    pts0 = _points()
    safe0 = side_safe_elements(pts0, time_extent=T, x_extent=L, y_extent=L)
    perm, bounds = e2.group_order(pts0, safe0, T_A)
    pts = pts0[perm]
    rel, a, vol, safe, wit, below = _oracle(pts)
    assert np.array_equal(safe, safe0[perm])
    vol_v = vol + 1
    vol_c = vol + 1 + e2.antichain_below_counts(rel, a)
    assert np.array_equal(vol_c, vol + 1 + below)
    ii, jj, mins = e2.fused_pair_minima(rel, a, [vol, vol_v, vol_c], bounds)
    assert ii.size == a.size * (a.size - 1) // 2
    # full slab, exclusive convention: V and class equal the oracle
    V, kept = e2.edges_from_minima(mins[:, 0, :], truncated=False)
    for k in range(ii.size):
        w = wit[(int(a[ii[k]]), int(a[jj[k]]))]
        if not w:
            assert V[k] == e2.BIG and not kept[k]
        else:
            assert V[k] == vol[w[0]]
            assert kept[k] == bool(np.any(safe[list(w)]))
    # vertex and closed conventions: brute-force minimum over common futures
    for c, vc, floor in ((1, vol_v, 1), (2, vol_c, 3)):
        Vc, kept_c = e2.edges_from_minima(mins[:, c, :], truncated=False)
        for k in range(0, ii.size, 7):
            p, q = int(a[ii[k]]), int(a[jj[k]])
            common = np.flatnonzero(rel.unpack_rows(np.array([p]))[0] & rel.unpack_rows(np.array([q]))[0])
            if common.size == 0:
                assert Vc[k] == e2.BIG
                continue
            vmin = vc[common].min()
            assert Vc[k] == vmin and vmin >= floor
            assert kept_c[k] == bool(np.any(safe[common[vc[common] == vmin]]))
    # vertex minimum is exactly exclusive minimum + 1, with the same kept class
    Vx, kx = e2.edges_from_minima(mins[:, 0, :], truncated=False)
    Vv, kv = e2.edges_from_minima(mins[:, 1, :], truncated=False)
    has = Vx < e2.BIG
    assert np.array_equal(Vv[has], Vx[has] + 1) and np.all(Vv[~has] == e2.BIG)
    assert np.array_equal(kx, kv)
    # truncation t < T_a equals an independent analysis of the truncated point set
    low = np.flatnonzero(pts[:, 0] < T_A)
    assert np.array_equal(low, np.arange(bounds[2]))      # group order puts t < T_a first
    rel_t, a_t, vol_t, safe_t, wit_t, _ = _oracle(pts[low])
    assert np.array_equal(a_t, a)
    Vt, kept_t = e2.edges_from_minima(mins[:, 0, :], truncated=True)
    for k in range(ii.size):
        w = wit_t[(int(a[ii[k]]), int(a[jj[k]]))]
        if not w:
            assert Vt[k] == e2.BIG and not kept_t[k]
        else:
            assert Vt[k] == vol_t[w[0]]
            assert kept_t[k] == bool(np.any(safe_t[list(w)]))
    assert np.all(V <= Vt)


def test_dtilde_cutoff_and_bins():
    assert e2.dtilde(0) == 0
    assert e2.dtilde(1809) < e2.ELL < e2.dtilde(1810)
    assert e2.dtilde(3) == pytest.approx(2 * (9 / np.pi) ** (1 / 3))
    assert list(e2.sbin_index(np.array([0.0, 1.99, 2.0, 35.9, 36.0, 80.0]))) == [0, 0, 1, 17, 18, 18]


def test_cli_timing_small_geometry_and_summary(tmp_path):
    args = ["--timing", "--reps", "2", "--T", str(T), "--T-a", str(T_A), "--L", "40"]
    for i in range(2):
        assert e2.main(args + ["--chunk-index", str(i), "--chunk-count", "2",
                               "--out", str(tmp_path / f"c{i}")]) == 0
    rows = [json.loads(p.read_text()) for p in sorted(tmp_path.rglob("rep_*.json"))]
    assert [r["rep"] for r in rows] == [0, 1]
    for r in rows:
        assert r["seed"] == e2.NAMESPACE + [e2.TIMING_TAG, r["rep"]]
        ex, vx, cl = r["conv"]["exclusive"], r["conv"]["vertex"], r["conv"]["closed"]
        # vertex and closed counts have no zero-weight edges
        assert cl["zero_weight_edges"] == 0 and vx["zero_weight_edges"] == 0
        assert vx["edges"] <= ex["edges"] and cl["edges"] <= vx["edges"]
        assert sum(b["n"] for b in ex["per_bin"]) == r["pairs"]
    assert e2.main(args + ["--summarize", str(tmp_path / "c0"), str(tmp_path / "c1"),
                           "--out", str(tmp_path / "s")]) == 0
    summ = json.loads((tmp_path / "s" / "summary.json").read_text())
    assert summ["n_ok"] == 2 and "verdict" in summ


def test_frozen_namespace_requires_frozen_geometry(tmp_path):
    assert e2.main(["--T", "4", "--chunk-index", "0", "--chunk-count", "1", "--out", str(tmp_path)]) == 2


def test_summary_rules():
    def row(rep, mx, mv, mc, n=72000, ns=3000):
        bins = [{"core_n": 10, "core_edges": 5, "core_edge_changed_trunc": 0}] * e2.N_SBINS
        conv = {c: {"per_bin": bins, "ds": {"band": {"median": m}}} for c, m in
                (("exclusive", mx), ("vertex", mv), ("closed", mc))}
        return {"rep": rep, "status": "ok", "N": n + (rep % 3) - 1, "n_safe_minimal": ns + (50 if rep % 2 else -50),
                "conv": conv}
    exp = int(round(e2.expected_safe_minimal(e2.T_FROZEN, e2.L_FROZEN)))
    S = lambda rows, n=10: e2.summarize(rows, e2.T_FROZEN, e2.L_FROZEN, n)
    rows = [row(k, 0.1, 1.0 + 0.001 * k, 1.09 + 0.001 * k, ns=exp) for k in range(10)]
    s = S(rows)
    assert s["controls"]["pass"] and s["verdict"] == "VERTEX-EUCLIDEAN"
    assert s["primary"]["ci_x2_x9"] == pytest.approx((1.001, 1.008))
    assert s["secondary_area"]["sign_test_p"] == pytest.approx(2 / 1024)
    assert s["secondary_area"]["median"] == pytest.approx(0.09) and s["secondary_area"]["prediction_met"]
    assert s["descriptive_D1b"] == {"exclusive": False, "vertex": True, "closed": False}
    # interval endpoints on the band edge count as inside
    assert S([row(k, 0.1, 0.95 if k < 5 else 1.05, 1.1, ns=exp) for k in range(10)])["verdict"] == "VERTEX-EUCLIDEAN"
    assert S([row(k, 0.1, 1.06 + 0.001 * k, 1.1, ns=exp) for k in range(10)])["verdict"] == "VERTEX-ABOVE"
    assert S([row(k, 0.1, 0.80 + 0.01 * k, 1.1, ns=exp) for k in range(10)])["verdict"] == "VERTEX-BELOW"
    # one replicate outside on each side -> interval still inside (x(2), x(9))
    mixed = [row(k, 0.1, {0: 0.90, 9: 1.10}.get(k, 1.0), 1.1, ns=exp) for k in range(10)]
    assert S(mixed)["verdict"] == "VERTEX-EUCLIDEAN"
    wide = [row(k, 0.1, 0.94 if k < 5 else 1.06, 1.1, ns=exp) for k in range(10)]
    assert S(wide)["verdict"] == "INCONCLUSIVE"
    # equal closed and vertex -> secondary has no nonzero differences, prediction not met
    flat = S([row(k, 0.1, 1.0, 1.0, ns=exp) for k in range(10)])
    assert flat["secondary_area"]["n_nonzero"] == 0 and not flat["secondary_area"]["prediction_met"]
    assert S(rows[:9])["verdict"] == "INCOMPLETE"
    bad = [dict(r, N=60000 + r["rep"]) for r in rows]
    assert S(bad)["verdict"] == "CONTROL-FAIL"
    top = [dict(r) for r in rows]
    tb = [{"core_n": 10, "core_edges": 5, "core_edge_changed_trunc": 2}] * e2.N_SBINS
    top[0] = dict(top[0], conv=dict(top[0]["conv"], vertex={"per_bin": tb, "ds": {"band": {"median": 1.0}}}))
    assert S(top)["verdict"] == "TOP-LIMITED"


def test_namespace_differs_from_e2():
    assert e2.NAMESPACE == [20261212, 37, 7]
    assert e2.CONVENTIONS == ("exclusive", "vertex", "closed")
