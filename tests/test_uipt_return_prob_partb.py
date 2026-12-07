import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

_PATH = Path(__file__).resolve().parents[1] / "scripts" / "uipt_return_prob_partb.py"
_spec = importlib.util.spec_from_file_location("_qtpartb_prereg", _PATH)
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)

# Namespaces listed as used in the freeze record section 3.3 or by later records (PRs #119/#120: 53-60).
USED = {1, 7, 8, 9, 11, 12, 15, 16, 17, 19, 20, 21, 22, *range(30, 43), 44, *range(46, 61), 97, 98, 99}


def test_frozen_design_constants():
    assert P.N == 400 and P.CHUNK == 10 and len(P.ORDER) == 160
    assert len(set(P.ORDER)) == 160
    assert P.OBS[:14] == [f"q_{t}" for t in range(1, 15)] and P.OBS[14:] == [f"ds_{s}" for s in range(1, 8)]
    ks = {base // 10**12 for base, _, _, _ in P.ARMS.values()}
    assert ks == {61, 62, 63, 64} and not ks & USED
    assert {P.ARMS[a][1] for a in ("lazy16", "no_fill", "stop_Rm1")} == {16} and P.ARMS["lazy20"][1] == 20
    # even_returns(t) needs t < radius in every arm
    assert all(P.T_MAX < radius for _, radius, _, _ in P.ARMS.values())
    assert 2 * P.S_MAX == P.T_MAX
    seeds = {P.seed_for(a, i) for a in P.ARMS for i in range(P.N)}
    assert len(seeds) == 4 * P.N
    assert P.PRIMARY == ("lazy20", "lazy16") and P.GATE == ("no_fill", "lazy20")
    assert P.ALPHA == 0.01 and P.B_PERM == 2000


def _synthetic(rng, n, shift=0.0, shape=0.0):
    level = rng.standard_normal((n, 1))
    noise = rng.standard_normal((n, len(P.OBS))) * 0.05
    tilt = np.linspace(-1, 1, len(P.OBS)) * shape
    return np.exp(0.5 * level + noise + tilt) + shift


def test_perm_test_detects_shape_change_and_is_deterministic():
    rng = np.random.default_rng(5)
    x, y = _synthetic(rng, 200), _synthetic(rng, 200, shape=0.03)
    r1 = P.perm_test(x, y, b=199, seed=3)
    r2 = P.perm_test(x, y, b=199, seed=3)
    assert r1 == r2
    assert r1["p"] == pytest.approx(1 / 200)


def test_perm_test_null_is_not_rejected_often():
    rng = np.random.default_rng(6)
    rej = 0
    for k in range(40):
        x, y = _synthetic(rng, 80), _synthetic(rng, 80)
        rej += P.perm_test(x, y, b=99, seed=k)["p"] < 0.05
    assert rej <= 6  # nominal 2 of 40


def test_spectral_share_and_blocks_run():
    rng = np.random.default_rng(7)
    x, y = _synthetic(rng, 150), _synthetic(rng, 150, shape=0.03)
    sp = P.spectral_share(x, y)
    assert sp["condition_number"] > 1 and 0.0 <= sp["share_low_eig"] <= 1.0
    assert P.perm_test(x, y, cols=P.DS_COLS, b=49)["n"] == [150, 150]


def _write_chunks(d: Path, gen):
    ref = P.frozen_hashes()
    for arm, c in P.ORDER:
        rows = []
        for i in range(c * P.CHUNK, (c + 1) * P.CHUNK):
            vals = gen(arm, i)
            rows.append({"i": i, "seed": P.seed_for(arm, i), "outcome": "ok", "wall_s": 0.0,
                         **dict(zip(P.OBS, map(float, vals)))})
        P.chunk_path(d, arm, c).write_text(json.dumps({"arm": arm, "chunk": c, "rows": rows, **ref}))


def test_analyze_incomplete_then_verdict_logic(tmp_path, monkeypatch):
    assert P.analyze(str(tmp_path))["verdict"] == "INCOMPLETE"
    monkeypatch.setattr(P, "B_PERM", 99)
    rng = np.random.default_rng(8)
    base = {a: _synthetic(rng, P.N) for a in P.ARMS}
    base["no_fill"] = _synthetic(rng, P.N, shape=0.05)
    _write_chunks(tmp_path, lambda a, i: base[a][i])
    res = P.analyze(str(tmp_path))
    assert res["gate_rejected"] and res["verdict"] in {"PASS", "FAIL"}
    assert res["primary"]["p"] > 0.01 and res["verdict"] == "PASS"
    # a shape change in the design arm must FAIL
    shifted = dict(base, lazy20=_synthetic(rng, P.N, shape=-0.05))
    _write_chunks(tmp_path, lambda a, i: shifted[a][i])
    assert P.analyze(str(tmp_path))["verdict"] == "FAIL"
    # gate arm equal in law -> UNINFORMATIVE
    nogate = dict(base, no_fill=_synthetic(rng, P.N))
    _write_chunks(tmp_path, lambda a, i: nogate[a][i])
    assert P.analyze(str(tmp_path))["verdict"] == "UNINFORMATIVE"


def test_load_rows_rejects_tampered_chunk(tmp_path):
    rng = np.random.default_rng(9)
    _write_chunks(tmp_path, lambda a, i: rng.random(len(P.OBS)))
    p = P.chunk_path(tmp_path, "lazy16", 3)
    rec = json.loads(p.read_text())
    rec["rows"][0]["seed"] += 1
    p.write_text(json.dumps(rec))
    with pytest.raises(ValueError):
        P.load_rows(str(tmp_path))


def test_mutant_context_restores_sampler():
    U = P.U
    orig = (U._CombinatorialMap._first_inner_dart, U._CombinatorialMap._validate)
    for v in ("no_fill", "1"):
        restore = P.mutant_context(v)
        assert U._CombinatorialMap._first_inner_dart is not orig[0]
        restore()
        assert (U._CombinatorialMap._first_inner_dart, U._CombinatorialMap._validate) == orig


def test_real_radius16_observables_smoke():
    # Reserved test namespace 99e12 (never part of any Issue #37 inventory).
    s = P.U.sample_uipt_neighborhood(16, 99 * 10**12 + 778 * 10**6, fill="lazy", **P.CAPS)
    obs = P.transport_observables(s)
    assert list(obs) == P.OBS
    q = [obs[f"q_{t}"] for t in range(1, 15)]
    assert all(0 < v < 1 for v in q)
