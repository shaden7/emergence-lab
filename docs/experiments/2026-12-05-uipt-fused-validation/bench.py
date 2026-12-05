"""Cold-process A/B wall time for the fused-validation change (Issue #37 engineering).

Usage: python bench.py OUT_JSON OLD_SRC NEW_SRC
Runs, alternating old/new, one cold lazy R = 20 sample per fresh child process
for the PR #109/#110 seeds i = 1, 22 (pilot namespace 10**12 + R*10**6 + i)
at the default 64 MiB cache budget with the PR #110 caps. Records wall time,
builds and structural fields. Structure must be identical between old and new.
"""
import json, os, subprocess, sys

CHILD = r'''
import json, sys, time, gc
from emergence_lab import uipt_peeling as U
R, i = 20, int(sys.argv[1])
seed = 10**12 + R * 10**6 + i
U.clear_transition_table_cache()
t = time.perf_counter()
s = U.sample_uipt_neighborhood(R, seed, fill="lazy", max_vertices=200000, max_total_peel_steps=1000000)
wall = time.perf_counter() - t
info = U.transition_table_cache_info()
print(json.dumps({"index": i, "seed": seed, "wall_s": wall, "cache_misses": info["misses"],
    "n_vertices": s.n_vertices, "n_edges": s.n_edges, "n_triangles": s.n_triangles,
    "peel_steps": s.peel_steps, "free_fill_steps": s.free_fill_steps,
    "total_peel_steps": s.total_peel_steps, "boundary_length": len(s.boundary_vertices),
    "open_holes": len(s.open_hole_face_indices), "budget_bytes": info["max_bytes"]}))
'''

def main():
    out, old, new = sys.argv[1:4]
    rows = []
    for i in (1, 22):
        for arm, src in (("old", old), ("new", new)):
            env = dict(os.environ, PYTHONPATH=src)
            res = subprocess.run([sys.executable, "-c", CHILD, str(i)], env=env,
                                 capture_output=True, text=True, timeout=600, check=True)
            row = {"arm": arm, "src": src, **json.loads(res.stdout)}
            rows.append(row)
            print(arm, i, round(row["wall_s"], 1), flush=True)
    with open(out, "w") as fh:
        json.dump({"rows": rows}, fh, indent=1)

if __name__ == "__main__":
    main()
