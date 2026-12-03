"""Byte-identity check: incremental hole-eligibility index vs the PR #105 full rescan.

Cost-only change (Issue #37 engineering). The reference is uipt_peeling.py at
main 79b3e9136cc3b4ae37a361ba4b535f3b845aa1aa (PR #105 merge), extracted with
git show into a temporary directory. Fresh seeds 19e12 + R*1e6 + i.
Every lazy sample (or cap failure message) must be byte-identical.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from emergence_lab import uipt_peeling as N

REFERENCE = "79b3e9136cc3b4ae37a361ba4b535f3b845aa1aa"
PLAN = ((1, 40), (2, 40), (3, 40), (4, 30), (5, 20), (6, 16), (8, 12), (10, 8), (12, 6))


def fingerprint(s) -> str:
    payload = (s.distances.tolist(), s.dart_origin.tolist(), s.dart_target.tolist(), s.dart_twin.tolist(),
               s.face_cycles, s.face_kinds, s.open_hole_face_indices, s.stats, s.total_peel_steps, s.free_fill_steps)
    return hashlib.sha256(repr(payload).encode()).hexdigest()


def run(module, radius: int, seed: int) -> str:
    try:
        return fingerprint(module.sample_uipt_neighborhood(radius, seed, fill="lazy"))
    except module.UIPTSamplingLimitError as exc:
        return "cap:" + str(exc)


def main(out_path: str) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        source = subprocess.run(["git", "show", f"{REFERENCE}:src/emergence_lab/uipt_peeling.py"],
                                capture_output=True, text=True, check=True).stdout
        Path(tmp, "uipt_peeling_reference.py").write_text(source)
        sys.path.insert(0, tmp)
        import uipt_peeling_reference as O
    rows, t_old, t_new = [], 0.0, 0.0
    for radius, n in PLAN:
        for i in range(n):
            seed = 19 * 10**12 + radius * 10**6 + i
            t = time.perf_counter(); a = run(O, radius, seed); dt_old = time.perf_counter() - t
            t = time.perf_counter(); b = run(N, radius, seed); dt_new = time.perf_counter() - t
            t_old += dt_old; t_new += dt_new
            rows.append({"radius": radius, "i": i, "seed": seed, "identical": a == b, "reference": a,
                         "wall_reference_s": round(dt_old, 4), "wall_index_s": round(dt_new, 4)})
    head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    result = {"reference": REFERENCE, "git_head": head, "cases": len(rows),
              "mismatches": sum(not r["identical"] for r in rows),
              "wall_reference_s": round(t_old, 1), "wall_index_s": round(t_new, 1), "rows": rows}
    Path(out_path).write_text(json.dumps(result, indent=1))
    print({k: result[k] for k in ("cases", "mismatches", "wall_reference_s", "wall_index_s", "git_head")})


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "docs/experiments/2026-12-03-uipt-lazy-eligibility/identity.json")
