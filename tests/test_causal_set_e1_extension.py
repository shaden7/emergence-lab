"""Structural checks for the frozen E1 script (small slabs; no Issue-37 seeds)."""
import importlib.util
import math
from pathlib import Path

import numpy as np

_spec = importlib.util.spec_from_file_location(
    "e1", Path(__file__).resolve().parents[1] / "scripts" / "causal_set_e1_extension.py")
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)


def test_dtilde_quantization():
    v = np.array([0, 1, 8])
    d = E.dtilde(v)
    assert d[0] == 0.0
    assert math.isclose(d[1], 2 * (3 / math.pi) ** (1 / 3))
    assert math.isclose(d[2], 4 * (3 / math.pi) ** (1 / 3))
    assert d[1] < 2.0 < E.dtilde(np.array([2]))[0]


def test_zero_weight_edges_kept():
    g = E._graph(3, np.array([0, 1]), np.array([1, 2]), np.array([0.0, 1.0]))
    assert g.nnz == 4
    from scipy.sparse.csgraph import dijkstra
    assert dijkstra(g, indices=[0]).tolist() == [[0.0, 0.0, 1.0]]


def test_expected_roots_positive():
    assert 0 < E.expected_roots(4.5) < math.pi * E.R_ROOT ** 2


def test_top_arm_small_slab_identities():
    cfg = dict(E.ARM_T, T_full=3.0, T=2.0, L=10.0, disc=3.0)
    rng = np.random.default_rng(np.random.SeedSequence([1, 2, 3]))
    pts = E.poisson_sprinkle_minkowski_slab_scalable(rng, density=1.0, time_extent=3.0,
                                                     x_extent=10.0, y_extent=10.0)
    out = E.measure_top(pts, cfg)  # raises on any truncation identity failure
    assert out["N_trunc"] <= out["N_full"]
    assert sum(b["n"] for b in out["per_bin"].values()) == out["pairs"]


def test_main_arm_small_slab_runs():
    cfg = dict(E.ARM_M, T=2.0, L=12.0)
    rng = np.random.default_rng(np.random.SeedSequence([4, 5, 6]))
    pts = E.poisson_sprinkle_minkowski_slab_scalable(rng, density=1.0, time_extent=2.0,
                                                     x_extent=12.0, y_extent=12.0)
    row = E.measure_main(pts, cfg)
    assert set(row["dm"]) == {"2", "2.5", "3", "4"}
    for b in row["per_bin"].values():
        assert sum(b["V_hist_kept"]) == b["kept"]
