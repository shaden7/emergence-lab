"""Completion addendum for the N = 1250 Q(t) full/lazy successor (Issue #37 engineering).

FROZEN before any test statistic of the N = 1250 run was computed (see the
"Completion addendum" section of docs/ISSUE37_UIPT_RETURN_PROB_FULL_LAZY_N1250_20261207.md).

Part B of the frozen run exhausted its 5400 s wall budget with no_fill at 1232/1250
rows, so the preregistered verdict is INCOMPLETE and stays INCOMPLETE. This script
generates only the 18 missing no_fill rows (i = 1232..1249), with the frozen code
path of scripts/uipt_return_prob_full_lazy_n1250.py (same seeds, caps, mutant and
observables). As an identity check, it first re-generates rows i = 1230 and 1231 and
requires them to equal the recorded rows except for wall_s.

Usage:
  python scripts/uipt_return_prob_full_lazy_n1250_complete.py <out_dir>
writes <out_dir>/raw_rows_B_completion.json and <out_dir>/meta_B_completion.json.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import time
from pathlib import Path

_PATH = Path(__file__).resolve().parent / "uipt_return_prob_full_lazy_n1250.py"
_spec = importlib.util.spec_from_file_location("_qfl1250", _PATH)
Q = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(Q)

ARM = "no_fill"
MISSING = range(1232, 1250)
IDENTITY_CHECK = (1230, 1231)


def gen_row(arm: str, i: int) -> dict:
    """Exactly the per-row body of the frozen run_arm (mutant installed by caller)."""
    _, fill, _ = Q.ARMS[arm]
    seed = Q.seed_for(arm, i)
    t = time.time()
    try:
        s = Q.U.sample_uipt_neighborhood(Q.R, seed, fill=fill, **Q.CAPS)
        return {"i": i, "seed": seed, "outcome": "ok", "wall_s": round(time.time() - t, 3),
                "n_vertices": int(len(s.distances)), **Q.transport_observables(s)}
    except Q.U.UIPTSamplingLimitError as exc:
        return {"i": i, "seed": seed, "outcome": "cap", "wall_s": round(time.time() - t, 3),
                "error": str(exc)}


def strip(row: dict) -> dict:
    return {k: v for k, v in row.items() if k != "wall_s"}


def complete(out_dir: str) -> dict:
    out = Path(out_dir)
    recorded = json.loads((out / "raw_rows_B.json").read_text())[ARM]
    assert len(recorded) == MISSING.start and recorded[-1]["i"] == MISSING.start - 1
    restore = Q.mutant_context(Q.ARMS[ARM][2])
    try:
        for i in IDENTITY_CHECK:
            assert strip(gen_row(ARM, i)) == strip(recorded[i]), f"identity check failed at i={i}"
        rows = [gen_row(ARM, i) for i in MISSING]
    finally:
        restore()
    raw_bytes = json.dumps({ARM: rows}, sort_keys=True).encode()
    (out / "raw_rows_B_completion.json").write_bytes(raw_bytes)
    head, dirty = Q._git_head()
    meta = {"arm": ARM, "indices": [MISSING.start, MISSING.stop], "identity_checked": list(IDENTITY_CHECK),
            "raw_sha256": hashlib.sha256(raw_bytes).hexdigest(),
            "sampler_sha256": hashlib.sha256(Path(Q.U.__file__).read_bytes()).hexdigest(),
            "git_head": head, "worktree_dirty": dirty}
    (out / "meta_B_completion.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def merged_dir(out_dir: str, dest: str) -> None:
    """Write a copy of the run with no_fill extended by the completion rows (for analyze)."""
    out, d = Path(out_dir), Path(dest)
    d.mkdir(parents=True, exist_ok=True)
    a = json.loads((out / "raw_rows_A.json").read_text())
    b = json.loads((out / "raw_rows_B.json").read_text())
    c = json.loads((out / "raw_rows_B_completion.json").read_text())
    b[ARM] = b[ARM] + c[ARM]
    assert [r["i"] for r in b[ARM]] == list(range(Q.N))
    (d / "raw_rows_A.json").write_text(json.dumps(a))
    (d / "raw_rows_B.json").write_text(json.dumps(b))
    for part in ("A", "B"):
        (d / f"meta_{part}.json").write_text(json.dumps({"complete": True}))


if __name__ == "__main__":
    print(json.dumps(complete(sys.argv[1]), indent=1))
