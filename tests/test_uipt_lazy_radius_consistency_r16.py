"""Mechanics tests for scripts/uipt_lazy_radius_consistency_r16.py (no experiment is run)."""
import importlib.util
import json
from pathlib import Path

import pytest

from emergence_lab import uipt_peeling as U

_PATH = Path(__file__).resolve().parents[1] / "scripts" / "uipt_lazy_radius_consistency_r16.py"


def _load():
    spec = importlib.util.spec_from_file_location("_consistency_r16", _PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _small(mod, monkeypatch, n=8, chunk=2):
    monkeypatch.setattr(mod, "R_OBS", 2)
    monkeypatch.setattr(mod, "N", n)
    monkeypatch.setattr(mod, "CHUNK", chunk)
    monkeypatch.setattr(mod, "ARMS", {
        "lazy16": (46 * 10**12, 2, "lazy"),
        "lazy20": (47 * 10**12, 3, "lazy"),
        "stop_Rm1": (48 * 10**12, 2, "lazy"),
    })
    monkeypatch.setattr(mod, "ORDER", [(a, c) for c in range(n // chunk)
                                       for a in ("lazy20", "lazy16", "stop_Rm1")])


def test_frozen_design_constants():
    mod = _load()
    assert mod.ARMS == {"lazy16": (46 * 10**12, 16, "lazy"), "lazy20": (47 * 10**12, 20, "lazy"),
                        "stop_Rm1": (48 * 10**12, 16, "lazy")}
    assert mod.R_OBS == 16 and mod.N == 240 and mod.CHUNK == 10 and len(mod.ORDER) == 72
    assert len(set(mod.ORDER)) == 72
    assert mod.seed_for("lazy20", 5) == 47 * 10**12 + 20 * 10**6 + 5
    assert mod.CAPS == {"max_vertices": 200_000, "max_total_peel_steps": 1_000_000}


def test_restartable_run_matches_uninterrupted(tmp_path, monkeypatch):
    mod = _load()
    _small(mod, monkeypatch)
    a, b = tmp_path / "a", tmp_path / "b"
    # a: two workers in one go; b: interrupted (budget 0 after first chunk) then resumed
    mod.run(str(a), 0, 2, 1e9)
    mod.run(str(a), 1, 2, 1e9)
    mod.run(str(b), 0, 1, 0.0)  # budget exhausted before any chunk: nothing written
    assert mod.status(str(b))["done"] == 0
    mod.run(str(b), 0, 3, 1e9)
    assert mod.analyze(str(b))["verdict"] == "INCOMPLETE"
    mod.run(str(b), 1, 3, 1e9)
    mod.run(str(b), 2, 3, 1e9)
    ra, rb = mod.load_rows(str(a)), mod.load_rows(str(b))
    strip = lambda rows: {k: [{x: y for x, y in r.items() if x != "wall_s"} for r in v] for k, v in rows.items()}
    assert strip(ra) == strip(rb)
    res = mod.analyze(str(a))
    assert res["n_rows"] == {"lazy16": 8, "lazy20": 8, "stop_Rm1": 8}
    assert res["n_primary_tests"] == 2 * (2 + 4)
    assert res["verdict"] in {"PASS", "FAIL", "UNINFORMATIVE"}
    assert U._CombinatorialMap._first_inner_dart.__name__ == "_first_inner_dart"


def test_tampered_chunk_rejected(tmp_path, monkeypatch):
    mod = _load()
    _small(mod, monkeypatch, n=2, chunk=2)
    mod.run(str(tmp_path), 0, 1, 1e9)
    p = mod.chunk_path(tmp_path, "lazy16", 0)
    rec = json.loads(p.read_text())
    rec["sampler_sha256"] = "0" * 64
    p.write_text(json.dumps(rec))
    with pytest.raises(ValueError):
        mod.load_rows(str(tmp_path))
