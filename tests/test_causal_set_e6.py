"""Tests for the E6 measurement script (engineering; Issue #37 causal-set arm)."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.sparse.csgraph import dijkstra

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("e6_scalefree", ROOT / "scripts/causal_set_e6_scalefree.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules.setdefault("e6_scalefree", mod)
    spec.loader.exec_module(mod)
    return mod


e6 = _load()
e4 = e6.e4


def _toy_points(rep: int = 0):
    geo = e6.arm_geometry("toy")
    rng = np.random.default_rng(np.random.SeedSequence(e6.BASE + [0, 555, rep]))
    pts = e6.poisson_sprinkle_lean(rng, density=1.0, time_extent=geo["T"], x_extent=geo["L"],
                                   y_extent=geo["L"], max_elements=geo["max_elements"])
    return geo, pts


def _dense_edges(pts, geo):
    from emergence_lab.causal_set_scalable import (
        minimal_antichain_packed,
        minkowski_slab_relation_packed,
        side_safe_elements,
        suspended_volumes_packed,
    )
    T, T_a, L, ell = geo["T"], geo["T_a"], geo["L"], geo["ell"]
    safe = side_safe_elements(pts, time_extent=T, x_extent=L, y_extent=L, max_elements=geo["max_elements"])
    perm, bounds = e4.group_order(pts, safe, T_a)
    p = pts[perm]
    rel = minkowski_slab_relation_packed(p, max_elements=geo["max_elements"])
    a = minimal_antichain_packed(rel)
    vol = suspended_volumes_packed(rel, a)
    ii, jj, mins = e4.fused_pair_minima(rel, a, [vol], bounds)
    Vx, kept = e4.edges_from_minima(mins[:, 0, :], truncated=False)
    dt = np.where(Vx < e4.BIG, e4.dtilde(Vx.astype(np.int64) + 1), np.inf)
    edge = kept & (dt < ell)
    return a.size, ii[edge].astype(np.int64), jj[edge].astype(np.int64), dt[edge]


def test_geometry_rule():
    for arm in ("fit", "heldout", "transport"):
        g = e6.arm_geometry(arm)
        h = g["ell"] / 2
        assert (g["T"], g["T_a"], g["L"]) == (h + 8, h + 4, 5.5 * g["ell"])
        assert 2 * g["core_half"] == 4.5 * g["ell"]
        assert g["max_elements"] <= e6.LEAN_HARD_MAX_ELEMENTS
    assert e6.arm_geometry("fit")["L"] / 24 == e6.arm_geometry("transport")["L"] / 32
    assert len({e6.ARMS[a]["ns"] for a in e6.ARMS}) == len(e6.ARMS)
    assert min(e6.ARMS[a]["ns"] for a in ("fit", "heldout", "transport")) >= 12


def test_lean_edge_set_equals_dense():
    geo, pts = _toy_points()
    row = {}
    es = e6.edge_set(pts.copy(), geo, row)
    na, ie, je, de = _dense_edges(pts, geo)
    assert es["na"] == na
    assert np.array_equal(es["ie"], ie) and np.array_equal(es["je"], je)
    assert np.array_equal(es["de"], de)
    assert row["pairs_computed"] + row["pairs_skipped"] == row["pairs_total"]
    assert sum(b["edges"] for b in row["per_bin"]) == ie.size


def _brute(g, core_ids, xy, ell):
    D = dijkstra(g, indices=core_ids)[:, core_ids]
    cx = xy[core_ids]
    iu = np.triu_indices(core_ids.size, k=1)
    s = np.hypot(cx[:, None, 0] - cx[None, :, 0], cx[:, None, 1] - cx[None, :, 1])[iu]
    d = D[iu]
    return s, d


def test_path_hists_chunking_and_bruteforce():
    geo, pts = _toy_points(1)
    es = e6.edge_set(pts, geo, {})
    assert es["core_ids"].size > 20
    g = e6.graph_from_edges(es["na"], es["ie"], es["je"], es["de"])
    bdist = geo["L"] / 2 - np.max(np.abs(es["xy"]), axis=1)
    full = e6.path_hists(g, es["core_ids"], es["xy"], geo["ell"], hops=True, chunk=10 ** 6, bdist=bdist)
    small = e6.path_hists(g, es["core_ids"], es["xy"], geo["ell"], hops=True, chunk=7, bdist=bdist)
    for k in ("n", "unreachable", "hist", "hop_hist", "bclass_n", "bclass_hist"):
        assert np.array_equal(full[k], small[k]), k
    assert np.allclose(full["sum_inv_x"], small["sum_inv_x"], rtol=1e-12, atol=0)
    s, d = _brute(g, es["core_ids"], es["xy"], geo["ell"])
    x = s / geo["ell"]
    xb = e6.x_bin(x)
    assert np.array_equal(full["n"], np.bincount(xb, minlength=e6.NX))
    fin = np.isfinite(d)
    assert full["unreachable"].sum() == np.sum(~fin)
    r = d[fin] / s[fin]
    ref = np.zeros((e6.NX, e6.NR), dtype=np.int64)
    np.add.at(ref, (xb[fin], e6.r_bin(r)), 1)
    assert np.array_equal(full["hist"], ref)
    assert full["hop_hist"].sum() == fin.sum()
    # boundary classes against a direct computation (min endpoint distance to the slab side)
    cb = bdist[es["core_ids"]]
    iu = np.triu_indices(es["core_ids"].size, k=1)
    bmin = np.minimum(cb[iu[0]], cb[iu[1]])
    assert np.all(bmin >= geo["ell"] / 2 - 1e-9)                  # core pairs: b >= h
    kref = np.zeros(bmin.size, dtype=np.int64)
    for edge in e6.BCLASS_EDGES:
        kref += bmin >= edge * geo["ell"]
    assert np.array_equal(full["bclass_n"], np.bincount(xb * e6.NBC + kref, minlength=e6.NX * e6.NBC)
                          .reshape(e6.NX, e6.NBC))
    assert np.array_equal(full["bclass_n"].sum(axis=1), full["n"])
    assert np.array_equal(full["bclass_hist"].sum(axis=1), full["hist"])


def test_r_bin_edges():
    r = np.array([0.0, e6.R_LO - 1e-12, e6.R_LO, e6.R_LO + 1.5 * e6.R_W, 1.0, e6.R_HI - 1e-9, e6.R_HI, 7.0])
    k = e6.r_bin(r)
    assert k[0] == 0 and k[1] == 0 and k[2] == 1 and k[3] == 2
    assert k[5] == e6.NR - 2 and k[6] == e6.NR - 1 and k[7] == e6.NR - 1


def test_timing_rows_are_redacted(tmp_path, capsys):
    rows = e6.run_items([("toy", 0)], timing=True, out=tmp_path)
    assert rows[0]["status"] == "ok"
    assert set(rows[0]) <= set(e6.REDACTED_KEYS)
    for banned in ("per_bin", "edge_level", "edges", "max_edge_s", "vertex_below_one"):
        assert banned not in rows[0]
    assert not list(tmp_path.glob("*.npz"))
    written = json.loads((tmp_path / "row_toy_000.json").read_text())
    assert set(written) <= set(e6.REDACTED_KEYS)
    assert rows[0]["seed"][-2:] == [e6.TIMING_TAG, 0]


def test_science_namespaces_locked(tmp_path, monkeypatch):
    assert e6.PREREGISTERED is True          # frozen by the PR #147 later-pass review (PASS)
    monkeypatch.setattr(e6, "PREREGISTERED", False)
    with pytest.raises(SystemExit):           # the guard itself still refuses science arms when unfrozen
        e6.run_items([("fit", 0)], timing=False, out=tmp_path)


def test_toy_science_row_and_arrays(tmp_path):
    rows = e6.run_items([("toy", 0)], timing=False, out=tmp_path)
    assert rows[0]["status"] == "ok" and rows[0]["exact_below_one"] == 0
    z = np.load(tmp_path / "hist_toy_000.npz")
    assert z["vertex_hist"].shape == (e6.NX, e6.NR)
    assert z["vertex_bclass_hist"].shape == (e6.NX, e6.NBC, e6.NR)
    assert np.array_equal(z["vertex_bclass_n"].sum(axis=1), z["vertex_n"])
    assert "exact_bclass_n" not in z
    assert int(z["vertex_n"].sum()) == rows[0]["vertex_core_pairs"]


_EXACT_CACHE: dict = {}


class _LazyClassHist:
    """Test-only stand-in for vertex_bclass_hist (NX, NBC, NR): built on demand from per-pair codes,
    so 30 synthetic replicates do not hold 30 dense class histograms in the pytest process."""

    def __init__(self, xb, k, rb):
        self.code = ((xb * e6.NBC + k) * e6.NR + rb).astype(np.int64)

    def __getitem__(self, key):
        sl, k = key
        lo, hi = sl.start, sl.stop
        xs = self.code // (e6.NBC * e6.NR)
        sel = (xs >= lo) & (xs < hi) & ((self.code // e6.NR) % e6.NBC == k)
        rows = xs[sel] - lo
        return np.bincount(rows * e6.NR + self.code[sel] % e6.NR, minlength=(hi - lo) * e6.NR).reshape(hi - lo, e6.NR)


_NEAR_MIX = np.array([0.25, 0.25, 0.3, 0.2])     # boundary-class composition for x < 2.5 (synthetic)
_FAR_MIX = np.array([0.55, 0.3, 0.15, 0.0])      # and for x >= 2.5: far pairs hug the slab sides


def _fake(arm, rep, mu=0.80, c=0.06, flat_after=None, seed=0, edge_shift=0.0):
    """Synthetic replicate. Histograms are int16 and the exact-weight arrays are shared, so the
    whole synthetic data set stays well below 100 MB (the pytest process RSS is inherited by the
    subprocess budget checks of later test modules)."""
    geo = e6.arm_geometry(arm)
    rng = np.random.default_rng([seed, rep, len(arm)])
    x = rng.uniform(0.3, 4.6, 120000)
    xe = x if flat_after is None else np.minimum(x, flat_after)
    r = mu + c / xe + rng.normal(0.0, 0.0015) + rng.normal(0.0, 0.01, x.size)
    u = rng.random(x.size)
    k = np.where(x < 2.5, np.searchsorted(np.cumsum(_NEAR_MIX), u, side="right"),
                 np.searchsorted(np.cumsum(_FAR_MIX), u, side="right")).clip(0, e6.NBC - 1)
    r = r + edge_shift * (k == 0)          # planted boundary effect on class-0 pairs
    xb = e6.x_bin(x)
    z = {"vertex_bclass_n": np.bincount(xb * e6.NBC + k, minlength=e6.NX * e6.NBC).reshape(e6.NX, e6.NBC),
         "vertex_bclass_hist": _LazyClassHist(xb, k, e6.r_bin(r)),
         "vertex_n": np.bincount(xb, minlength=e6.NX),
         "vertex_sum_inv_x": np.bincount(xb, weights=1.0 / x, minlength=e6.NX),
         "vertex_hist": np.bincount(xb * e6.NR + e6.r_bin(r), minlength=e6.NX * e6.NR)
         .astype(np.int16).reshape(e6.NX, e6.NR)}
    if "ex" not in _EXACT_CACHE:
        n = np.full(e6.NX, 1000, dtype=np.int64)
        h = np.zeros((e6.NX, e6.NR), dtype=np.int16)
        h[:, e6.r_bin(np.array([1.01]))[0]] = 1000
        _EXACT_CACHE["ex"] = (n, np.ones(e6.NX), h)
    z["exact_n"], z["exact_sum_inv_x"], z["exact_hist"] = _EXACT_CACHE["ex"]
    row = {"status": "ok", "arm": arm, "rep": rep, "N": int(geo["T"] * geo["L"] ** 2) + rep - 5,
           "per_bin": [{"core_n": 100, "core_edge_changed_trunc": 0}] * geo["n_sbins"]}
    return row, z


def test_hist_median():
    h = np.zeros(e6.NR, dtype=np.int64)
    h[e6.r_bin(np.array([0.85]))[0]] = 3
    assert abs(e6.hist_median(h, 3) - 0.85) <= e6.R_W
    assert e6.hist_median(h, 7) == float("inf")      # 4 unreachable pairs: median is unreachable
    h2 = np.zeros(e6.NR, dtype=np.int64)
    h2[0] = 5
    assert e6.hist_median(h2, 5) == float("-inf")


def test_summarize_recovers_form_and_supports():
    data = {a: [_fake(a, k) for k in range(10)] for a in e6.SCIENCE_ARMS}
    s = e6.summarize_arms(data)
    assert abs(s["fit"]["mu"] - 0.80) < 0.003 and abs(s["fit"]["c"] - 0.06) < 0.004
    assert s["P1_heldout_contrast"]["verdict"] == "PASS"
    assert s["P2_transport_contrast"]["verdict"] == "PASS"
    assert s["P3_transport_level"]["verdict"] == "TRANSPORTS"
    assert s["verdict"] == "SCALE-FREE-SUPPORTED"
    for p in ("P1_heldout_contrast", "P2_transport_contrast"):
        b = s[p]["boundary"]
        assert b["ok"] and not s[p]["boundary_limited"] and abs(b["tv"] - 0.35) < 0.02


def test_boundary_effect_caps_contrast_verdict():
    """A planted class-0 shift of +0.03 in the held-out arm moves the contrast by about
    0.03 x (0.55 - 0.25) = 0.009: an uncapped FAIL, capped to INCONCLUSIVE by the boundary bound."""
    data = {a: [_fake(a, k, edge_shift=(0.03 if a == "heldout" else 0.0)) for k in range(10)]
            for a in e6.SCIENCE_ARMS}
    s = e6.summarize_arms(data)
    p1 = s["P1_heldout_contrast"]
    assert p1["verdict_before_boundary_cap"] == "FAIL"
    assert p1["boundary_limited"] and p1["verdict"] == "INCONCLUSIVE"
    assert abs(p1["boundary"]["B"] - 0.03) < 0.003 and p1["boundary"]["bias_bound"] > e6.BOUNDARY_BIAS_MAX
    assert s["P2_transport_contrast"]["verdict"] == "PASS"
    assert s["verdict"] == "INCONCLUSIVE"


def test_boundary_class_edges():
    ell = 24.0
    b = np.array([12.0, 17.999, 18.0, 23.999, 24.0, 35.999, 36.0, 66.0])
    assert e6.boundary_class(b, ell).tolist() == [0, 0, 1, 1, 2, 2, 3, 3]


def test_summarize_flat_beyond_fit_range_fails():
    data = {a: [_fake(a, k, flat_after=(2.0 if a == "heldout" else None)) for k in range(10)]
            for a in e6.SCIENCE_ARMS}
    s = e6.summarize_arms(data)
    assert s["P1_heldout_contrast"]["verdict"] == "FAIL"
    assert s["verdict"] == "FORM-REFUTED"


def test_summarize_level_drift_and_controls():
    data = {a: [_fake(a, k, mu=(0.86 if a == "transport" else 0.80)) for k in range(10)] for a in e6.SCIENCE_ARMS}
    s = e6.summarize_arms(data)
    assert s["P3_transport_level"]["verdict"] == "DRIFTS-UP"
    data["fit"] = data["fit"][:9]
    assert e6.summarize_arms(data)["verdict"] == "INVALID"


def test_once_only_spec_matches_script():
    from emergence_lab.batch_spec import load_spec
    spec, _ = load_spec("configs/batch/issue37-e6-scalefree-v1.json", root=ROOT)
    assert spec["once"] and spec["script"] == "scripts/causal_set_e6_scalefree.py"
    assert spec["args"] == ["--arms", *e6.SCIENCE_ARMS, "--reps", str(e6.REPS_FROZEN)]
    assert spec["chunks"] == len(e6.work_items(list(e6.SCIENCE_ARMS), e6.REPS_FROZEN)) == 30
    assert spec["timeout_minutes"] <= 350
