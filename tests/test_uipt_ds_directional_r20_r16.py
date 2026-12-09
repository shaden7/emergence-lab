import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest
from scipy import stats

_PATH = Path(__file__).resolve().parents[1] / "scripts" / "uipt_ds_directional_r20_r16.py"
_spec = importlib.util.spec_from_file_location("_ds_directional_prereg", _PATH)
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)

# Namespaces used in scripts, tests or records up to PR #122 (freeze record section 3.3).
USED = {1, 7, 8, 9, 11, 12, 15, 16, 17, 19, 20, 21, 22, *range(30, 43), 44, *range(46, 65), 97, 98, 99}


def test_frozen_design_constants():
    assert P.N == 700 and P.CHUNK == 10 and len(P.ORDER) == 140 and len(set(P.ORDER)) == 140
    ks = {base // 10**12 for base, _, _ in P.ARMS.values()}
    assert ks == {65, 66} and not ks & USED
    assert P.ARMS["lazy16"][1:] == (16, "lazy") and P.ARMS["lazy20"][1:] == (20, "lazy")
    assert P.COMPOSITE == [f"ds_{s}" for s in range(2, 8)]
    assert P.ALPHA_DIFF == 0.01 and P.ALPHA_TOST == 0.05 and P.DELTA == 0.10
    assert P.CAPS == {"max_vertices": 200_000, "max_total_peel_steps": 1_000_000}
    assert len({P.seed_for(a, i) for a in P.ARMS for i in range(P.N)}) == 2 * P.N
    # composite needs q_14, i.e. even_returns(14), valid for radius > 14 in both arms
    assert all(14 < r for _, r, _ in P.ARMS.values())


def test_welch_matches_scipy():
    rng = np.random.default_rng(1)
    x, y = rng.normal(0.1, 1.0, 300), rng.normal(0.0, 1.3, 250)
    r = P.difference_test(x, y)
    ref = stats.ttest_ind(x, y, equal_var=False)
    assert r["t"] == pytest.approx(ref.statistic) and r["p_two_sided"] == pytest.approx(ref.pvalue)


def test_tost_matches_two_one_sided_welch():
    rng = np.random.default_rng(2)
    x, y = rng.normal(0.02, 0.55, 700), rng.normal(0.0, 0.55, 700)
    r = P.tost(x, y)
    lo = stats.ttest_ind(x + P.DELTA, y, equal_var=False, alternative="greater").pvalue
    hi = stats.ttest_ind(x - P.DELTA, y, equal_var=False, alternative="less").pvalue
    assert r["p_lower"] == pytest.approx(lo) and r["p_upper"] == pytest.approx(hi)
    assert r["equivalent"] == (r["ci90"][0] > -P.DELTA and r["ci90"][1] < P.DELTA)


def test_tost_size_at_margin_and_power_at_zero():
    # Operating characteristics at the design sigma (0.566 = upper bound from PR #122 data).
    rng = np.random.default_rng(3)
    n, sig, reps = P.N, 0.566, 400
    at_margin = sum(P.tost(rng.normal(P.DELTA, sig, n), rng.normal(0, sig, n))["equivalent"]
                    for _ in range(reps)) / reps
    at_zero = sum(P.tost(rng.normal(0, sig, n), rng.normal(0, sig, n))["equivalent"]
                  for _ in range(reps)) / reps
    assert at_margin <= 0.09  # nominal 0.05
    assert at_zero >= 0.85  # design power 0.90


def _write_chunks(d: Path, gen):
    ref = P.frozen_hashes()
    for arm, c in P.ORDER:
        rows = []
        for i in range(c * P.CHUNK, (c + 1) * P.CHUNK):
            rows.append({"i": i, "seed": P.seed_for(arm, i), "outcome": "ok", "wall_s": 0.0,
                         **dict(zip(P.OBS, map(float, gen(arm, i))))})
        P.chunk_path(d, arm, c).write_text(json.dumps({"arm": arm, "chunk": c, "rows": rows, **ref}))


def _synthetic(rng, n, shift):
    level = rng.normal(1.85, 0.55, (n, 1))
    q = np.full((n, 14), 0.1)
    ds = level + rng.normal(0, 0.05, (n, 7)) + shift
    return np.hstack([q, ds])


def test_analyze_incomplete_then_verdict_logic(tmp_path):
    assert P.analyze(str(tmp_path))["verdict"] == "INCOMPLETE"
    rng = np.random.default_rng(4)
    ref = _synthetic(rng, P.N, 0.0)
    for shift, expected in ((0.0, "EQUIVALENT"), (-0.25, "BIAS_DETECTED")):
        other = ref.copy()
        other[:, 14:] += shift  # identical spread, deterministic shift only
        data = {"lazy16": ref, "lazy20": other}
        _write_chunks(tmp_path, lambda a, i: data[a][i])
        res = P.analyze(str(tmp_path))
        assert res["verdict"] == expected and res["caps"] == {"lazy16": 0, "lazy20": 0}
        assert not res["size_selected"]
    # a shift inside the margin with noise too large to certify it -> INCONCLUSIVE
    noisy = {"lazy16": _synthetic(rng, P.N, 0.0), "lazy20": _synthetic(rng, P.N, 0.0)}
    noisy["lazy20"][:, 14:] = noisy["lazy16"][:, 14:][::-1] * 3 - 2 * 1.85 + 0.06
    _write_chunks(tmp_path, lambda a, i: noisy[a][i])
    res = P.analyze(str(tmp_path))
    assert res["verdict"] == "INCONCLUSIVE", res["difference"]


def test_caps_are_excluded_and_counted(tmp_path):
    rng = np.random.default_rng(5)
    data = {a: _synthetic(rng, P.N, 0.0) for a in P.ARMS}
    _write_chunks(tmp_path, lambda a, i: data[a][i])
    p = P.chunk_path(tmp_path, "lazy20", 0)
    rec = json.loads(p.read_text())
    for r in rec["rows"]:
        for o in P.OBS:
            r.pop(o)
        r["outcome"] = "cap"
    p.write_text(json.dumps(rec))
    res = P.analyze(str(tmp_path))
    assert res["caps"]["lazy20"] == 10 and res["n_ok"]["lazy20"] == P.N - 10 and not res["size_selected"]


def test_load_rows_rejects_tampered_chunk(tmp_path):
    rng = np.random.default_rng(6)
    _write_chunks(tmp_path, lambda a, i: rng.random(len(P.OBS)))
    p = P.chunk_path(tmp_path, "lazy16", 3)
    rec = json.loads(p.read_text())
    rec["rows"][0]["seed"] += 1
    p.write_text(json.dumps(rec))
    with pytest.raises(ValueError):
        P.load_rows(str(tmp_path))


def test_real_radius16_observables_smoke():
    # Reserved test namespace 99e12 (never part of any Issue #37 inventory).
    s = P.U.sample_uipt_neighborhood(16, 99 * 10**12 + 778 * 10**6, fill="lazy", **P.CAPS)
    obs = P.transport_observables(s)
    assert list(obs) == P.OBS
    c = P.composite([{"outcome": "ok", **obs}])
    assert c.shape == (1,) and np.isfinite(c[0])
