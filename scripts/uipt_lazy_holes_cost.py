"""Indicative cost comparison, fill='full' vs fill='lazy' (Issue #37 engineering; not gated).

Seeds: the merged 2026-11-30 pilot namespace 10**12 + R*10**6 + i (cost only;
these seeds remain excluded from gated inventories). R in (8, 10, 12), i < 16.
Each (R, mode) runs sequentially in this process with a 120 s budget; a
sample started inside the budget runs to completion or to the default caps.
Records outcome, wall time, n_vertices and free_fill_steps only.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

from emergence_lab import uipt_peeling as U

RADII = (8, 10, 12)
MAX_I = 16
BUDGET_S = 120.0


def main(out_path: str) -> None:
    rows = []
    for radius in RADII:
        for mode in ("full", "lazy"):
            t_mode = time.perf_counter()
            for i in range(MAX_I):
                if time.perf_counter() - t_mode > BUDGET_S:
                    break
                seed = 10**12 + radius * 10**6 + i
                t = time.perf_counter()
                try:
                    s = U.sample_uipt_neighborhood(radius, seed, fill=mode)
                    row = {"outcome": "ok", "n_vertices": s.n_vertices,
                           "free_fill_steps": s.free_fill_steps, "open_holes": len(s.open_hole_face_indices)}
                except U.UIPTSamplingLimitError as exc:
                    row = {"outcome": "cap", "error": str(exc)}
                row.update({"radius": radius, "mode": mode, "i": i, "seed": seed,
                            "wall_s": round(time.perf_counter() - t, 4)})
                rows.append(row)
    Path(out_path).write_text(json.dumps({"budget_s": BUDGET_S, "rows": rows}, indent=1))
    for radius in RADII:
        for mode in ("full", "lazy"):
            rr = [r for r in rows if r["radius"] == radius and r["mode"] == mode]
            ok = [r for r in rr if r["outcome"] == "ok"]
            walls = sorted(r["wall_s"] for r in rr)
            print(radius, mode, f"attempted={len(rr)} ok={len(ok)} caps={len(rr) - len(ok)}",
                  f"median_wall={walls[len(walls) // 2]:.2f}s total={sum(walls):.1f}s",
                  f"median_V={sorted(r['n_vertices'] for r in ok)[len(ok) // 2] if ok else None}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "docs/experiments/2026-12-02-uipt-lazy-holes/cost_pilot.json")
