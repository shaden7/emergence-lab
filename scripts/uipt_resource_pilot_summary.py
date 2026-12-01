"""Summarise output of scripts/uipt_resource_pilot.py (cost/failure only).

Usage: python scripts/uipt_resource_pilot_summary.py DIR
Timeouts are right-censored: their wall time is reported as a lower bound and
quantiles over all attempts are therefore lower bounds when timeouts occur.
"""
from __future__ import annotations

import glob
import json
import os
import sys

import numpy as np
from scipy.stats import beta


def _cp_upper(k: int, n: int, level: float = 0.95) -> float:
    if n == 0:
        return float("nan")
    if k == n:
        return 1.0
    return float(beta.ppf(1 - (1 - level) / 2, k + 1, n - k))


def summarise(directory: str) -> list[dict]:
    out = []
    for path in sorted(glob.glob(os.path.join(directory, "radius_*.json"))):
        data = json.load(open(path))
        rows, summ = data["rows"], data["summary"]
        ok = [r for r in rows if r["outcome"] == "ok"]
        n = len(rows)
        caps = sum(r["outcome"].startswith("cap:") for r in rows)
        timeouts = sum(r["outcome"] == "timeout" for r in rows)
        wall = np.array([r["sample_wall_s"] for r in rows]) if rows else np.array([np.nan])
        ok_wall = sum(r["sample_wall_s"] for r in ok)
        exact = sum(r["uipt_table_s"] + r["free_table_s"] + r["draw_exact_s"] for r in ok)
        nv = np.array([r["n_vertices"] for r in ok]) if ok else np.array([np.nan])
        steps = np.array([r["total_peel_steps"] for r in ok]) if ok else np.array([np.nan])
        out.append({
            "R": summ["radius"],
            "attempted": n,
            "stop": summ["stop_reason"],
            "ok": len(ok),
            "cap_fail": caps,
            "timeout": timeouts,
            "fail_rate_cp95_upper": _cp_upper(caps + timeouts, n),
            "wall_med_s": float(np.median(wall)),
            "wall_p90_s": float(np.quantile(wall, 0.9)),
            "wall_max_s": float(wall.max()),
            "exact_table_frac_ok": exact / ok_wall if ok_wall else float("nan"),
            "nv_med": float(np.median(nv)),
            "nv_p90": float(np.quantile(nv, 0.9)),
            "nv_max": float(nv.max()),
            "peel_steps_max": float(steps.max()),
            "max_m_uipt": max((r["max_m_uipt"] for r in rows), default=-1),
            "max_m_free": max((r["max_m_free"] for r in rows), default=-1),
            "peak_rss_mib": summ["peak_rss_mib"],
            "returns_wall_max_s": max((r.get("returns_wall_s", 0.0) for r in ok), default=float("nan")),
            "returns_ops_upper_max": max((r.get("returns_ops_upper", 0) for r in ok), default=0),
            "radius_wall_s": summ["radius_wall_s"],
        })
    return out


if __name__ == "__main__":
    table = summarise(sys.argv[1])
    print(json.dumps(table, indent=1))
