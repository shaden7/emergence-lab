"""Preregistered reference-free lazy radius-consistency check at R = 16 vs R' = 20 (Issue #37 engineering).

FROZEN before execution (see docs/ISSUE37_UIPT_LAZY_RADIUS_CONSISTENCY_R16_20261206.md).

Idea (calibrated at R = 12 vs R' = 16 in PR #115, merged as 4cf3e7c): if fill="lazy"
is correct, a lazy sample at radius R' = 20 restricted to radius R = 16 has the same
law of the radius-16 observables as a lazy sample at radius 16. Full mode is not
affordable at R >= 16 (PR #107), so no full reference arm exists here.

Arms (fresh namespaces, never used before), caps max_vertices = 200000,
max_total_peel_steps = 1000000 in every arm, N = 240 per arm:
  lazy16    namespace 46e12   fill="lazy", radius 16
  lazy20    namespace 47e12   fill="lazy", radius 20, observables at radius 16
  stop_Rm1  namespace 48e12   radius 16, lazy with holes peeled only while
                              touching distance < 15 (frozen helper; validation
                              disabled; not a valid sampler)
Observables at radius 16 (definitions of PR #114): n_r, r = 1..16, ball_R,
  deg_root, E_in, maxdeg_in (20 observables).
Tests (frozen `compare` of PR #115): chi-square homogeneity + two-sided
  Mann-Whitney U per observable -> 40 tests per comparison.
Primary: lazy20 vs lazy16 (40 tests), Bonferroni family alpha 0.01 -> 2.5e-4.
Gate: stop_Rm1 vs lazy20 MUST be rejected at the same threshold, else UNINFORMATIVE.
Reported (not gated): stop_Rm1 vs lazy16.

RESTARTABLE EXECUTION. Each arm is split into 24 chunks of 10 consecutive seeds.
Every row is a deterministic function of (seed, radius, fill, caps); caps never
consume randomness. A chunk is written atomically only when complete; an
interrupted chunk is discarded and later re-run in full (identical rows), so
scheduling and interruption cannot select the sample. `run` prints progress
counts and wall time only, never observable values; `analyze` refuses to compute
any test until all 72 chunks exist (no peeking, no optional stopping).

Usage:
  python scripts/uipt_lazy_radius_consistency_r16.py run <chunk_dir> <worker> <n_workers> <budget_s>
      runs this worker's missing chunks in the frozen order; starts a new chunk
      only while elapsed < budget_s.
  python scripts/uipt_lazy_radius_consistency_r16.py status <chunk_dir>
  python scripts/uipt_lazy_radius_consistency_r16.py analyze <chunk_dir> <out_json>
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

from emergence_lab import uipt_peeling as U

_HERE = Path(__file__).resolve().parent
_BASE = _HERE / "uipt_lazy_radius_consistency.py"
_spec = importlib.util.spec_from_file_location("_r12_consistency", _BASE)
_base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_base)
compare = _base.compare
observables = _base.observables
wrong_lazy_context = _base.wrong_lazy_context

R_OBS = 16
N = 240
CHUNK = 10
ARMS = {
    "lazy16": (46 * 10**12, 16, "lazy"),
    "lazy20": (47 * 10**12, 20, "lazy"),
    "stop_Rm1": (48 * 10**12, 16, "lazy"),
}
CAPS = {"max_vertices": 200_000, "max_total_peel_steps": 1_000_000}
FAMILY_ALPHA = 0.01
PRIMARY = (("lazy20", "lazy16"),)
GATE = ("stop_Rm1", "lazy20")
REPORTED = (("stop_Rm1", "lazy16"),)
# Frozen chunk order: arms interleaved, chunk index ascending.
ORDER = [(arm, c) for c in range(N // CHUNK) for arm in ("lazy20", "lazy16", "stop_Rm1")]


def seed_for(arm: str, i: int) -> int:
    base, radius, _ = ARMS[arm]
    return base + radius * 10**6 + i


def chunk_path(chunk_dir: Path, arm: str, c: int) -> Path:
    return chunk_dir / f"chunk_{arm}_{c:02d}.json"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def frozen_hashes() -> dict:
    return {"script_sha256": _sha(Path(__file__).resolve()), "base_script_sha256": _sha(_BASE),
            "sampler_sha256": _sha(Path(U.__file__))}


def run_chunk(arm: str, c: int) -> dict:
    _, radius, fill = ARMS[arm]
    rows = []
    restore = wrong_lazy_context(arm) if arm == "stop_Rm1" else None
    try:
        for i in range(c * CHUNK, (c + 1) * CHUNK):
            seed = seed_for(arm, i)
            t = time.time()
            try:
                s = U.sample_uipt_neighborhood(radius, seed, fill=fill, **CAPS)
                rows.append({"i": i, "seed": seed, "outcome": "ok", "wall_s": round(time.time() - t, 3),
                             **observables(s, R_OBS)})
            except U.UIPTSamplingLimitError as exc:
                rows.append({"i": i, "seed": seed, "outcome": "cap", "wall_s": round(time.time() - t, 3),
                             "error": str(exc)})
    finally:
        if restore is not None:
            restore()
    return {
        "arm": arm, "chunk": c, "rows": rows, **frozen_hashes(),
        "git_head": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True,
                                   cwd=_HERE).stdout.strip(),
        "python": sys.version.split()[0], "numpy": np.__version__, "platform": platform.platform(),
        "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }


def run(chunk_dir: str, worker: int, n_workers: int, budget_s: float) -> None:
    d = Path(chunk_dir)
    d.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    for k, (arm, c) in enumerate(ORDER):
        if k % n_workers != worker or chunk_path(d, arm, c).exists():
            continue
        if time.time() - t0 >= budget_s:
            break
        t = time.time()
        rec = run_chunk(arm, c)
        tmp = chunk_path(d, arm, c).with_suffix(".tmp")
        tmp.write_text(json.dumps(rec, sort_keys=True))
        os.replace(tmp, chunk_path(d, arm, c))
        caps = sum(r["outcome"] != "ok" for r in rec["rows"])
        print(json.dumps({"arm": arm, "chunk": c, "wall_s": round(time.time() - t, 1), "caps": caps}),
              flush=True)


def status(chunk_dir: str) -> dict:
    d = Path(chunk_dir)
    done = [(a, c) for a, c in ORDER if chunk_path(d, a, c).exists()]
    return {"done": len(done), "total": len(ORDER),
            "by_arm": {a: sum(x == a for x, _ in done) for a in ARMS}}


def load_rows(chunk_dir: str) -> dict:
    d = Path(chunk_dir)
    ref = frozen_hashes()
    rows = {arm: [] for arm in ARMS}
    for arm, c in sorted(ORDER, key=lambda x: (x[0], x[1])):
        p = chunk_path(d, arm, c)
        if not p.exists():
            raise FileNotFoundError(p)
        rec = json.loads(p.read_text())
        for k, v in ref.items():
            if rec[k] != v:
                raise ValueError(f"{p.name}: {k} differs from the frozen code")
        if rec["arm"] != arm or rec["chunk"] != c:
            raise ValueError(f"{p.name}: label mismatch")
        if [r["i"] for r in rec["rows"]] != list(range(c * CHUNK, (c + 1) * CHUNK)):
            raise ValueError(f"{p.name}: rows incomplete")
        if any(r["seed"] != seed_for(arm, r["i"]) for r in rec["rows"]):
            raise ValueError(f"{p.name}: seed mismatch")
        rows[arm].extend(rec["rows"])
    return rows


def analyze(chunk_dir: str) -> dict:
    st = status(chunk_dir)
    if st["done"] != st["total"]:
        return {"verdict": "INCOMPLETE", "status": st}
    rows = load_rows(chunk_dir)
    result = {"family_alpha": FAMILY_ALPHA, "status": st,
              "caps": {a: sum(r["outcome"] != "ok" for r in v) for a, v in rows.items()},
              "n_rows": {a: len(v) for a, v in rows.items()}}
    result["primary"] = {f"{a}_vs_{b}": compare(rows[a], rows[b]) for a, b in PRIMARY}
    result["gate"] = {f"{GATE[0]}_vs_{GATE[1]}": compare(rows[GATE[0]], rows[GATE[1]])}
    result["reported"] = {f"{a}_vs_{b}": compare(rows[a], rows[b]) for a, b in REPORTED}
    n_tests = sum(len(v) for v in result["primary"].values())
    threshold = FAMILY_ALPHA / n_tests
    result["n_primary_tests"] = n_tests
    result["bonferroni_threshold"] = threshold
    flat = [(f"{c}/{name}", t["p"]) for c, v in result["primary"].items() for name, t in v.items()]
    result["primary_min_p"] = min(p for _, p in flat)
    result["primary_min_test"] = min(flat, key=lambda x: x[1])[0]
    result["primary_rejections"] = [name for name, p in flat if p < threshold]
    result["gate_min_p"] = min(t["p"] for v in result["gate"].values() for t in v.values())
    result["reported_min_p"] = {c: min(t["p"] for t in v.values()) for c, v in result["reported"].items()}
    result["verdict"] = ("UNINFORMATIVE" if result["gate_min_p"] >= threshold else
                         "PASS" if result["primary_min_p"] >= threshold else "FAIL")
    return result


if __name__ == "__main__":
    if len(sys.argv) >= 6 and sys.argv[1] == "run":
        run(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]))
    elif len(sys.argv) >= 3 and sys.argv[1] == "status":
        print(json.dumps(status(sys.argv[2])))
    elif len(sys.argv) >= 4 and sys.argv[1] == "analyze":
        res = analyze(sys.argv[2])
        Path(sys.argv[3]).write_text(json.dumps(res, indent=1, sort_keys=True))
        print(json.dumps({k: res.get(k) for k in ("verdict", "primary_min_p", "primary_min_test",
                                                  "bonferroni_threshold", "gate_min_p", "reported_min_p",
                                                  "caps", "status")}, indent=1))
    else:
        raise SystemExit(__doc__)
