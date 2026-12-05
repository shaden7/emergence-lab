"""Mechanics tests for scripts/uipt_lazy_full_equivalence_midr.py (no experiment is run)."""
import importlib.util
import json
from pathlib import Path

import numpy as np

from emergence_lab import uipt_peeling as U

_PATH = Path(__file__).resolve().parents[1] / "scripts" / "uipt_lazy_full_equivalence_midr.py"


def _load():
    spec = importlib.util.spec_from_file_location("_midr", _PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_observables_consistent_between_definitions():
    mod = _load()
    for fill in ("full", "lazy"):
        s = U.sample_uipt_neighborhood(3, 40 * 10**12 + 7, fill=fill)
        obs = mod.observables(s, 3)
        d = np.asarray(s.distances)
        assert obs["ball_R"] == int((d <= 3).sum())
        assert obs["ball_R"] == 1 + sum(obs[f"n_{r}"] for r in (1, 2, 3))
        assert obs["maxdeg_in"] >= obs["deg_root"] >= 1
        assert obs["E_in"] >= obs["deg_root"]


def test_seed_namespaces_disjoint_and_fresh():
    mod = _load()
    bases = sorted(mod.NAMESPACE.values())
    assert len(set(bases)) == 4
    assert all(b >= 30 * 10**12 for b in bases)
    assert mod.seed_for("lazy", 10, 499) < mod.seed_for("no_fill", 8, 0)


def test_small_run_and_analyze(tmp_path, monkeypatch):
    mod = _load()
    monkeypatch.setattr(mod, "PARTS", {
        "R8": {"radius": 2, "n": 12, "arms": ("full", "lazy", "no_fill", "stop_Rm1"), "wall_budget_s": 300.0},
        "R10": {"radius": 3, "n": 12, "arms": ("full", "lazy"), "wall_budget_s": 300.0},
    })
    for part in ("R8", "R10"):
        mod.run_part(part, str(tmp_path))
    res = mod.analyze(str(tmp_path))
    assert res["verdict"] in {"PASS", "FAIL", "UNINFORMATIVE"}
    assert res["complete"] == {"R8": True, "R10": True}
    assert res["n_primary_tests"] == 2 * (2 + 4) + 2 * (3 + 4)
    # The negative control must leave the sampler unpatched afterwards.
    assert U._CombinatorialMap._first_inner_dart.__name__ == "_first_inner_dart"


def test_budget_exhaustion_is_incomplete(tmp_path, monkeypatch):
    mod = _load()
    monkeypatch.setattr(mod, "PARTS", {
        "R8": {"radius": 2, "n": 5, "arms": ("full", "lazy", "no_fill", "stop_Rm1"), "wall_budget_s": 300.0},
        "R10": {"radius": 2, "n": 5, "arms": ("full", "lazy"), "wall_budget_s": -1.0},
    })
    mod.run_part("R8", str(tmp_path))
    mod.run_part("R10", str(tmp_path))
    assert json.loads((tmp_path / "meta_R10.json").read_text())["complete"] is False
    assert mod.analyze(str(tmp_path))["verdict"] == "INCOMPLETE"
