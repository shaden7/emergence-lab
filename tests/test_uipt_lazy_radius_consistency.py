"""Mechanics tests for scripts/uipt_lazy_radius_consistency.py (no experiment is run)."""
import importlib.util
import json
from pathlib import Path

from emergence_lab import uipt_peeling as U

_PATH = Path(__file__).resolve().parents[1] / "scripts" / "uipt_lazy_radius_consistency.py"


def _load():
    spec = importlib.util.spec_from_file_location("_consistency", _PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _small(mod, monkeypatch, n=10, budget=300.0):
    monkeypatch.setattr(mod, "R_OBS", 2)
    monkeypatch.setattr(mod, "N", n)
    monkeypatch.setattr(mod, "WALL_BUDGET_S", budget)
    monkeypatch.setattr(mod, "ARMS", {
        "full12": (36 * 10**12, 2, "full"),
        "lazy12": (37 * 10**12, 2, "lazy"),
        "lazy16": (38 * 10**12, 3, "lazy"),
        "stop_Rm1": (39 * 10**12, 2, "lazy"),
    })
    monkeypatch.setattr(mod, "PARTS", {
        "A": [("full12", 0, n), ("lazy12", 0, n), ("stop_Rm1", 0, n)],
        "B1": [("lazy16", 0, n // 2)],
        "B2": [("lazy16", n // 2, n)],
    })


def test_namespaces_fresh_and_disjoint():
    mod = _load()
    bases = [v[0] for v in mod.ARMS.values()]
    assert len(set(bases)) == 4 and min(bases) == 36 * 10**12 and max(bases) == 39 * 10**12
    assert mod.ARMS["lazy16"][1] == 16 and mod.ARMS["lazy12"][1] == 12 == mod.R_OBS
    assert mod.seed_for("lazy16", 0) == 38 * 10**12 + 16 * 10**6


def test_restricted_observables_from_larger_radius():
    mod = _load()
    s = U.sample_uipt_neighborhood(4, 40 * 10**12 + 11, fill="lazy")
    obs = mod.observables(s, 2)
    assert set(k for k in obs if k.startswith("n_")) == {"n_1", "n_2"}
    assert obs["ball_R"] == 1 + obs["n_1"] + obs["n_2"]


def test_small_run_and_analyze(tmp_path, monkeypatch):
    mod = _load()
    _small(mod, monkeypatch)
    for part in ("A", "B1", "B2"):
        mod.run_part(part, str(tmp_path))
    res = mod.analyze(str(tmp_path))
    assert res["complete"] is True
    assert res["n_rows"] == {"full12": 10, "lazy12": 10, "lazy16": 10, "stop_Rm1": 10}
    assert res["n_primary_tests"] == 3 * 2 * (2 + 4)
    assert res["verdict"] in {"PASS", "FAIL", "UNINFORMATIVE"}
    assert U._CombinatorialMap._first_inner_dart.__name__ == "_first_inner_dart"


def test_budget_exhaustion_is_incomplete(tmp_path, monkeypatch):
    mod = _load()
    _small(mod, monkeypatch, n=4)
    mod.run_part("A", str(tmp_path))
    mod.run_part("B1", str(tmp_path))
    monkeypatch.setattr(mod, "WALL_BUDGET_S", -1.0)
    mod.run_part("B2", str(tmp_path))
    assert json.loads((tmp_path / "meta_B2.json").read_text())["complete"] is False
    assert mod.analyze(str(tmp_path))["verdict"] == "INCOMPLETE"
