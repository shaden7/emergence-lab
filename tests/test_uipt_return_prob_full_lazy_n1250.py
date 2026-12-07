"""Tests for the frozen N = 1250 successor Q(t) full/lazy cross-check script (Issue #37 engineering)."""
from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path

import numpy as np
import pytest

from emergence_lab import uipt_peeling as U

_PATH = Path(__file__).resolve().parents[1] / "scripts" / "uipt_return_prob_full_lazy_n1250.py"
_spec = importlib.util.spec_from_file_location("_qfl1250", _PATH)
Q = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(Q)


def test_frozen_design_constants():
    assert Q.R == 12 and Q.T_MAX == 10 and Q.S_MAX == 5 and Q.N == 1250
    assert 2 * Q.S_MAX + 1 <= Q.R and Q.T_MAX < Q.R
    bases = [v[0] // 10**12 for v in Q.ARMS.values()]
    assert bases == [58, 59, 60]
    assert len(Q.OBS) == 15
    assert math.isclose(Q.FAMILY_ALPHA / (2 * len(Q.OBS)), 0.01 / 30)
    assert Q.seed_for("lazy12", 7) == 59 * 10**12 + 12 * 10**6 + 7
    assert sorted(a for p in Q.PARTS.values() for a in p) == sorted(Q.ARMS)
    assert Q.PRIMARY == ("lazy12", "full12") and Q.GATE == ("no_fill", "full12") and Q.REPORTED == ()
    assert Q.WALL_BUDGET_S == 5400.0


def test_identical_analysis_and_sampling_code_to_pr119_script():
    """Only constants and docstring may differ from the frozen PR #119 script."""
    old = (_PATH.parent / "uipt_return_prob_full_lazy.py").read_text()
    new = _PATH.read_text()
    tail = lambda s: s[s.index("def seed_for"):]
    assert tail(old) == tail(new)


def test_namespaces_disjoint_from_pr119():
    old_spec = importlib.util.spec_from_file_location("_qfl_old", _PATH.parent / "uipt_return_prob_full_lazy.py")
    old = importlib.util.module_from_spec(old_spec)
    old_spec.loader.exec_module(old)
    assert not {v[0] for v in old.ARMS.values()} & {v[0] for v in Q.ARMS.values()}


def test_transport_observables_consistent_with_even_returns():
    s = U.sample_uipt_neighborhood(12, 123456789, fill="lazy", **Q.CAPS)
    obs = Q.transport_observables(s)
    q = s.even_returns(range(1, 11))
    for t in range(1, 11):
        assert obs[f"q_{t}"] == pytest.approx(q[t])
        assert 0.0 < obs[f"q_{t}"] <= 1.0
    for k in range(1, 6):
        assert obs[f"ds_{k}"] == pytest.approx(-2 * math.log2(q[2 * k] / q[k]))


def test_mutant_context_restores_and_changes_sample():
    orig = (U._CombinatorialMap._first_inner_dart, U._CombinatorialMap._validate)
    good = U.sample_uipt_neighborhood(4, 31337, fill="lazy", **Q.CAPS)
    restore = Q.mutant_context("no_fill")
    try:
        bad = U.sample_uipt_neighborhood(4, 31337, fill="lazy", **Q.CAPS)
    finally:
        restore()
    assert (U._CombinatorialMap._first_inner_dart, U._CombinatorialMap._validate) == orig
    again = U.sample_uipt_neighborhood(4, 31337, fill="lazy", **Q.CAPS)
    assert np.array_equal(np.asarray(good.distances), np.asarray(again.distances))
    assert len(bad.distances) != len(good.distances) or not np.array_equal(
        np.asarray(bad.distances), np.asarray(good.distances))


def _fake_rows(rng, n, shift=0.0):
    rows = []
    for i in range(n):
        r = {"i": i, "seed": i, "outcome": "ok", "wall_s": 0.0}
        for o in Q.OBS:
            r[o] = float(rng.normal(shift, 1.0))
        rows.append(r)
    return rows


@pytest.mark.parametrize("shift,verdict", [(0.0, "PASS"), (2.0, "FAIL")])
def test_analyze_verdicts(tmp_path, shift, verdict):
    rng = np.random.default_rng(5)
    n = 60
    raw_a = {"full12": _fake_rows(rng, n)}
    raw_b = {"lazy12": _fake_rows(rng, n, shift), "no_fill": _fake_rows(rng, n, 5.0)}
    for part, raw in (("A", raw_a), ("B", raw_b)):
        (tmp_path / f"raw_rows_{part}.json").write_text(json.dumps(raw))
        (tmp_path / f"meta_{part}.json").write_text(json.dumps({"complete": True}))
    res = Q.analyze(str(tmp_path), n=n)
    assert res["verdict"] == verdict
    assert res["gate_rejected"]


def test_analyze_incomplete_and_uninformative(tmp_path):
    rng = np.random.default_rng(6)
    n = 40
    raw_a = {"full12": _fake_rows(rng, n)}
    raw_b = {"lazy12": _fake_rows(rng, n), "no_fill": _fake_rows(rng, n)}
    for part, raw in (("A", raw_a), ("B", raw_b)):
        (tmp_path / f"raw_rows_{part}.json").write_text(json.dumps(raw))
        (tmp_path / f"meta_{part}.json").write_text(json.dumps({"complete": True}))
    assert Q.analyze(str(tmp_path), n=n)["verdict"] == "UNINFORMATIVE"
    assert Q.analyze(str(tmp_path), n=n + 1)["verdict"] == "INCOMPLETE"


def test_completion_addendum_merge(tmp_path):
    cpath = _PATH.parent / "uipt_return_prob_full_lazy_n1250_complete.py"
    spec = importlib.util.spec_from_file_location("_qfl1250c", cpath)
    C = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(C)
    assert C.ARM == "no_fill" and list(C.MISSING) == list(range(1232, 1250))
    assert C.strip({"i": 1, "wall_s": 2.0}) == {"i": 1}
    rng = np.random.default_rng(7)
    rows = _fake_rows(rng, Q.N)
    (tmp_path / "raw_rows_A.json").write_text(json.dumps({"full12": rows}))
    (tmp_path / "raw_rows_B.json").write_text(json.dumps({"lazy12": rows, "no_fill": rows[:1232]}))
    (tmp_path / "raw_rows_B_completion.json").write_text(json.dumps({"no_fill": rows[1232:]}))
    C.merged_dir(str(tmp_path), str(tmp_path / "m"))
    merged = json.loads((tmp_path / "m" / "raw_rows_B.json").read_text())
    assert [r["i"] for r in merged["no_fill"]] == list(range(Q.N))
