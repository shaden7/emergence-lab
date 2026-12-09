import importlib.util
import json
import math
from math import comb
from pathlib import Path

import numpy as np
import pytest

_PATH = Path(__file__).resolve().parents[1] / "scripts" / "uipt_nongated_pilot.py"
_spec = importlib.util.spec_from_file_location("_uipt_nongated_pilot", _PATH)
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)

# Namespaces used in scripts, tests or records up to PR #125 (freeze record section 3.3).
USED = {1, 7, 8, 9, 11, 12, 15, 16, 17, 19, 20, 21, 22, *range(30, 43), 44, *range(46, 70), 97, 98, 99}


def test_frozen_design_constants():
    assert P.K == 70 and P.K not in USED
    assert P.RADIUS == 20 and P.FILL == "lazy" and P.N == 200 and P.CHUNK == 10 and P.N_CHUNKS == 20
    assert P.CAPS == {"max_vertices": 200_000, "max_total_peel_steps": 1_000_000}
    assert P.TAU == 0.2 and P.MIN_LEN == 2 and P.RHO == {"H": 0.10, "s": 0.10}
    assert len({P.seed_for(i) for i in range(P.N)}) == P.N
    assert all(P.seed_for(i) // 10**12 == 70 for i in range(P.N))
    # paired exposure: R_pair = max(2 r, 2 s + 1) per grid (design memo §1.2)
    for name, bound in (("primary", 16), ("extension", 20)):
        g = P.GRIDS[name]
        assert max(2 * max(g["H"]), 2 * max(g["s"]) + 1) == bound
    assert P.T_MAX < P.RADIUS and 2 * P.R_MAX <= P.RADIUS


def test_frozen_sampler_hash():
    assert P.frozen_hashes()["sampler_sha256"] == (
        "58c82f59073b36b94d221b2baa813992e8fcafe4f3a921f6ca1a93484efd134f")


def test_square_lattice_matches_closed_forms():
    lat = P.lattice_curves("square")
    assert lat["B"] == [2 * r * r + 2 * r + 1 for r in range(0, 21)]
    for t in range(1, 19):
        assert lat["q"][t - 1] == pytest.approx((comb(2 * t, t) / 4**t) ** 2, rel=1e-12)
    assert lat["deg_origin"] == 4


def test_triangular_and_honeycomb_balls():
    tri = P.lattice_curves("triangular")
    assert tri["B"] == [3 * r * r + 3 * r + 1 for r in range(0, 21)] and tri["deg_origin"] == 6
    hc = P.lattice_curves("honeycomb")
    assert hc["deg_origin"] == 3
    # honeycomb shells: 1, 3, 6, 9, 12, ... (3r for r >= 1)
    shells = np.diff(hc["B"])
    assert list(shells) == [3 * r for r in range(1, 21)]
    # triangular-lattice return probabilities: P^2(o,o) = 1/6, P^4(o,o) = 15/216 (exact path count)
    assert tri["q"][0] == pytest.approx(1 / 6)
    assert tri["q"][1] == pytest.approx(90 / 6**4)


def test_window_pairs_enumeration():
    pairs = P.window_pairs([1, 2, 3, 4])
    assert pairs == [((1, 2), (3, 4))]
    pairs5 = P.window_pairs(list(range(1, 6)))
    assert ((1, 2), (4, 5)) in pairs5 and ((1, 3), (4, 5)) in pairs5 and ((2, 3), (4, 5)) in pairs5
    for (a, b), (c, d) in P.window_pairs(list(range(1, 11))):
        assert b - a >= 1 and d - c >= 1 and b < c and 1 <= a and d <= 10


def test_contrast_and_drift():
    curve = np.array([[1.0, 2.0, 3.0, 4.0, 5.0]])
    assert P.contrast(curve, (1, 2), (4, 5))[0] == pytest.approx(1.5 - 4.5)
    # odd IR window: middle point excluded
    assert P.ir_drift(curve, (3, 5))[0] == pytest.approx(5.0 - 3.0)
    assert P.ir_drift(curve, (2, 5))[0] == pytest.approx(4.5 - 2.5)


def test_curves_definition():
    B = [1 + 3 * r * (r + 1) for r in range(0, 21)]
    q = [1.0 / t for t in range(1, 19)]
    dh, ds = P.curves(B, q)
    assert dh[0] == pytest.approx(math.log2(19 / 7))
    assert np.allclose(ds, 2.0)  # q ~ 1/t gives exactly ds = 2


def test_admissibility_and_delta_lat_on_synthetic_rows():
    rng = np.random.default_rng(3)
    lat = {k: P.lattice_curves(k) for k in P.LATTICES}
    rows = []
    for i in range(60):
        # flat curves: dH = 2 exactly up to noise -> IR drift ~ 0 -> admissible
        B = [1] + [int(100 * r * r * (1 + 0.001 * rng.standard_normal())) for r in range(1, 21)]
        q = [float(1.0 / t * (1 + 0.001 * rng.standard_normal())) for t in range(1, 19)]
        rows.append({"outcome": "ok", "B": B, "q": q})
    res = P.analyze_rows(rows, lat)
    assert res["channel_outcome"] == {"dH": "FEASIBLE", "ds": "FEASIBLE"}
    w = res["grids"]["primary"]["dH"]["windows"][0]
    assert w["uv"] == [1, 2] and w["admissible"]
    # lattices show a spurious UV decline in dH (balls include the root): delta_lat > 0
    assert w["delta_lat"] > 0.1 and w["delta_candidate"] == w["delta_lat"]
    assert w["sigma_U"] >= w["sd"]


def test_strong_drift_is_not_admissible():
    lat = {k: P.lattice_curves(k) for k in P.LATTICES}
    rows = []
    for i in range(40):
        B = [1] + [int(r ** (1.0 + 0.3 * r)) + 1 + i for r in range(1, 21)]  # ever-increasing dH
        q = [1.0 / t ** (0.5 + 0.1 * t) for t in range(1, 19)]
        rows.append({"outcome": "ok", "B": B, "q": q})
    res = P.analyze_rows(rows, lat)
    assert res["channel_outcome"] == {"dH": "UNDECIDABLE_UNDER_AVAILABLE_RESOURCES",
                                      "ds": "UNDECIDABLE_UNDER_AVAILABLE_RESOURCES"}


def test_analyze_refuses_incomplete(tmp_path):
    with pytest.raises(FileNotFoundError):
        P.analyze(str(tmp_path), str(tmp_path / "c.json"), str(tmp_path / "o.json"))


def test_smoke_small_radius_chunk_is_deterministic(monkeypatch):
    # Engineering smoke on a disjoint test-only namespace (k = 98, already reserved for tests);
    # radius 20 is too slow for CI, so patch the grid-dependent constants for radius 6.
    monkeypatch.setattr(P, "CHUNK", 2)
    monkeypatch.setattr(P, "R_MAX", 3)
    monkeypatch.setattr(P, "S_MAX", 2)
    monkeypatch.setattr(P, "T_MAX", 4)
    seed_fn = lambda i: 98 * 10**12 + 70 * 10**6 + i  # noqa: E731
    a = P.run_chunk(0, radius=6, seed_fn=seed_fn)
    b = P.run_chunk(0, radius=6, seed_fn=seed_fn)
    strip = lambda rec: [{k: v for k, v in r.items() if k not in ("wall_s", "cpu_s")} for r in rec["rows"]]  # noqa: E731
    assert strip(a) == strip(b)
    for r in a["rows"]:
        assert r["outcome"] == "ok" and len(r["B"]) == 7 and len(r["q"]) == 4
        assert r["B"][0] == 1 and all(x < y for x, y in zip(r["B"], r["B"][1:]))
        assert 0 < r["q"][0] <= 1
    json.dumps(a)
