"""Cap-invariance control for scripts/uipt_resource_pilot.py outputs.

Usage: python scripts/uipt_cap_invariance_check.py BASELINE_DIR RAISED_DIR

The sampler's engineering caps only abort a sample; they never consume
randomness. A seed that completed ("ok") under the baseline caps must
therefore reproduce exactly the same structural record under raised caps.
For every radius file present in both directories, this compares the
structural fields of all seeds that are "ok" in the baseline and were
attempted in the raised run, and prints a JSON report. Exit status 1 if any
mismatch is found (the raised-cap run is then invalid).
"""
from __future__ import annotations

import glob
import json
import os
import sys

FIELDS = ("n_vertices", "n_edges", "n_triangles", "peel_steps", "free_fill_steps",
          "total_peel_steps", "boundary_length", "open_holes")


def compare(baseline_dir: str, raised_dir: str) -> dict:
    report = {"radii": {}, "mismatches": []}
    for path in sorted(glob.glob(os.path.join(baseline_dir, "radius_*.json"))):
        other = os.path.join(raised_dir, os.path.basename(path))
        if not os.path.exists(other):
            continue
        base = {r["seed"]: r for r in json.load(open(path))["rows"]}
        raised = {r["seed"]: r for r in json.load(open(other))["rows"]}
        compared = 0
        for seed, row in base.items():
            if row["outcome"] != "ok" or seed not in raised:
                continue
            compared += 1
            new = raised[seed]
            diff = {f: (row.get(f), new.get(f)) for f in FIELDS if row.get(f) != new.get(f)}
            if new["outcome"] != "ok" or diff:
                report["mismatches"].append({"seed": seed, "outcome": new["outcome"], "diff": diff})
        radius = json.load(open(path))["summary"]["radius"]
        report["radii"][str(radius)] = {"baseline_ok_compared": compared}
    return report


def main() -> None:
    report = compare(sys.argv[1], sys.argv[2])
    print(json.dumps(report, indent=1))
    sys.exit(1 if report["mismatches"] else 0)


if __name__ == "__main__":
    main()
