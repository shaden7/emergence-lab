"""Smoke and stop-rule tests for the non-gated Type-II UIPT resource pilot script."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "uipt_resource_pilot.py"


def _run(tmp_path, *extra):
    subprocess.run([sys.executable, str(SCRIPT), "--out", str(tmp_path), *extra], check=True)


def test_pilot_records_cost_rows_and_seed_namespace(tmp_path):
    _run(tmp_path, "--radii", "2,3", "--n-max", "3", "--wall-budget", "30", "--timeout", "20")
    manifest = json.loads((tmp_path / "manifest.json").read_text())
    assert manifest["radii"] == [2, 3]
    for radius in (2, 3):
        data = json.loads((tmp_path / f"radius_{radius:02d}.json").read_text())
        rows = data["rows"]
        assert data["summary"]["n_attempted"] == 3
        assert data["summary"]["stop_reason"] == "n_max"
        assert data["summary"]["peak_rss_mib"] > 0
        assert [r["seed"] for r in rows] == [10**12 + radius * 10**6 + i for i in range(3)]
        for row in rows:
            assert row["outcome"] == "ok"
            assert row["returns_outcome"] == "ok"
            assert row["n_vertices"] >= 3
            assert row["max_m_uipt"] >= 0
            # Only cost/structure is recorded, not ball or return values.
            assert not any(key.startswith(("ball", "Q_", "d_")) for key in row)


def test_pilot_timeout_is_recorded_as_censored_not_dropped(tmp_path):
    _run(tmp_path, "--radii", "8", "--n-max", "2", "--wall-budget", "30", "--timeout", "0.001")
    rows = json.loads((tmp_path / "radius_08.json").read_text())["rows"]
    assert len(rows) == 2
    assert all(row["outcome"] == "timeout" for row in rows)


def test_pilot_wall_budget_stops_before_new_seed(tmp_path):
    _run(tmp_path, "--radii", "2", "--n-max", "50", "--wall-budget", "0", "--timeout", "5")
    data = json.loads((tmp_path / "radius_02.json").read_text())
    assert data["summary"]["stop_reason"] == "wall_budget"
    assert data["summary"]["n_attempted"] <= 1


def test_pilot_fill_lazy_is_opt_in_and_paired_by_seed(tmp_path):
    full_dir, lazy_dir = tmp_path / "full", tmp_path / "lazy"
    _run(full_dir, "--radii", "3", "--n-max", "2", "--wall-budget", "30", "--timeout", "20")
    _run(lazy_dir, "--radii", "3", "--n-max", "2", "--wall-budget", "30", "--timeout", "20",
         "--fill", "lazy")
    assert json.loads((full_dir / "manifest.json").read_text())["fill"] == "full"
    assert json.loads((lazy_dir / "manifest.json").read_text())["fill"] == "lazy"
    full = json.loads((full_dir / "radius_03.json").read_text())
    lazy = json.loads((lazy_dir / "radius_03.json").read_text())
    assert full["summary"]["fill"] == "full" and lazy["summary"]["fill"] == "lazy"
    assert [r["seed"] for r in full["rows"]] == [r["seed"] for r in lazy["rows"]]
    for row in full["rows"]:
        assert row["fill"] == "full" and row["open_holes"] == 0
    for row in lazy["rows"]:
        assert row["fill"] == "lazy" and row["outcome"] == "ok" and row["open_holes"] >= 0
