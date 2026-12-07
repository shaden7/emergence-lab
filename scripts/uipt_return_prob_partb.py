"""Preregistered part B of freeze record section 3.4: reference-free Q(t) check, lazy20 vs lazy16.

FROZEN before execution (see docs/ISSUE37_UIPT_QT_PARTB_PREREG_20261207.md). Issue #37
engineering; no new verdict on Issue #37. Successor design of the sizing record
docs/ISSUE37_UIPT_QT_PARTB_SIZING_20261207.md (PR #121, merged as 32a88c9).

Idea: if fill="lazy" is correct, the return probabilities Q_t = P^(2t)(root, root) for
t <= 14 of a lazy sample at radius 20 have the same law as those of a lazy sample at
radius 16 (even_returns(t) needs complete endpoint degrees within distance t, which
both samples guarantee for t < 16). Full mode is not affordable at R >= 16 (PR #107).

Arms (fresh namespaces 61e12-64e12, never used before), caps max_vertices = 200000,
max_total_peel_steps = 1000000 in every arm, N = 400 per arm, seed = base + radius*10**6 + i:
  lazy16    namespace 61e12   fill="lazy", radius 16                  reference
  lazy20    namespace 62e12   fill="lazy", radius 20                  design sampler
  no_fill   namespace 63e12   radius 16, holes never peeled          -> GATE
  stop_Rm1  namespace 64e12   radius 16, holes peeled only while      -> REPORTED
                              touching distance < 15                     (not gating)
  Mutants use the frozen `mutant_context` of scripts/uipt_return_prob_full_lazy_n1250.py
  (validation disabled; not valid samplers).
Observables (21): q_1..q_14 and ds_1..ds_7, ds_s = -2 log2(q_2s / q_s).
Statistic (single test per comparison): rank-Hotelling T^2 on pooled ranks of the 21
  observables (pooled within-group covariance, Moore-Penrose inverse), two-sided,
  permutation-calibrated with B = 2000 label permutations, p = (1 + #{T*>=T}) / (B + 1).
Primary: lazy20 vs lazy16, alpha = 0.01.
Gate: no_fill vs lazy20 MUST have p < 0.01, otherwise UNINFORMATIVE.
Reported (not gating): stop_Rm1 vs lazy20, no_fill vs lazy16.
Descriptive only (never change the verdict): the 42-test marginal family (MW + KS,
  Bonferroni), q-block and ds-block T^2, a ridge variant (S + 0.1 tr(S)/p I), the share
  of T^2 in eigen-directions with eigenvalue < 1 % of the largest, SMDs and medians.
Verdict: INCOMPLETE if any chunk is missing; UNINFORMATIVE if the gate is not rejected;
  PASS if primary p >= 0.01; FAIL otherwise. Capped rows are recorded and excluded from
  every test; > 5 % caps in a primary arm labels the verdict size-selected.
Seeds in namespaces 61e12-64e12 are excluded from any Issue #37 gated inventory.

RESTARTABLE EXECUTION (PR #116 style). Each arm is split into 40 chunks of 10 consecutive
seeds. Every row is a deterministic function of (seed, radius, fill, variant, caps); caps
never consume randomness. A chunk file is written atomically only when complete; an
interrupted chunk is discarded and re-run in full. `run` prints only chunk ids, wall
time and cap counts, never observable values; `analyze` refuses to compute any test
until all 160 chunks exist (no peeking, no optional stopping).

Usage:
  python scripts/uipt_return_prob_partb.py run <chunk_dir> <worker> <n_workers> <budget_s>
  python scripts/uipt_return_prob_partb.py status <chunk_dir>
  python scripts/uipt_return_prob_partb.py analyze <chunk_dir> <out_json>
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from scipy.stats import ks_2samp, mannwhitneyu, rankdata

from emergence_lab import uipt_peeling as U

_HERE = Path(__file__).resolve().parent
_BASE = _HERE / "uipt_return_prob_full_lazy_n1250.py"
_spec = importlib.util.spec_from_file_location("_qt_n1250_frozen", _BASE)
_base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_base)
mutant_context = _base.mutant_context

T_MAX = 14
S_MAX = 7
N = 400
CHUNK = 10
ARMS = {
    "lazy16": (61 * 10**12, 16, "lazy", None),
    "lazy20": (62 * 10**12, 20, "lazy", None),
    "no_fill": (63 * 10**12, 16, "lazy", "no_fill"),
    "stop_Rm1": (64 * 10**12, 16, "lazy", "1"),
}
CAPS = {"max_vertices": 200_000, "max_total_peel_steps": 1_000_000}
ALPHA = 0.01
B_PERM = 2000
PERM_SEED = 20261208
RIDGE = 0.1
LOW_EIG_FRACTION = 0.01
PRIMARY = ("lazy20", "lazy16")
GATE = ("no_fill", "lazy20")
REPORTED = (("stop_Rm1", "lazy20"), ("no_fill", "lazy16"))
SIZE_SELECTED_FRACTION = 0.05
OBS = [f"q_{t}" for t in range(1, T_MAX + 1)] + [f"ds_{s}" for s in range(1, S_MAX + 1)]
Q_COLS = list(range(T_MAX))
DS_COLS = list(range(T_MAX, T_MAX + S_MAX))
# Frozen chunk order: arms interleaved, chunk index ascending (expensive arm first).
ORDER = [(arm, c) for c in range(N // CHUNK) for arm in ("lazy20", "lazy16", "no_fill", "stop_Rm1")]


def seed_for(arm: str, i: int) -> int:
    base, radius, _, _ = ARMS[arm]
    return base + radius * 10**6 + i


def chunk_path(chunk_dir: Path, arm: str, c: int) -> Path:
    return chunk_dir / f"chunk_{arm}_{c:02d}.json"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def frozen_hashes() -> dict:
    return {"script_sha256": _sha(Path(__file__).resolve()), "base_script_sha256": _sha(_BASE),
            "sampler_sha256": _sha(Path(U.__file__))}


def transport_observables(sample) -> dict:
    q = sample.even_returns(range(1, T_MAX + 1))
    out = {f"q_{t}": float(q[t]) for t in range(1, T_MAX + 1)}
    for s in range(1, S_MAX + 1):
        out[f"ds_{s}"] = float(-2.0 * math.log2(q[2 * s] / q[s]))
    return out


def run_chunk(arm: str, c: int) -> dict:
    _, radius, fill, variant = ARMS[arm]
    rows = []
    restore = mutant_context(variant) if variant is not None else None
    try:
        for i in range(c * CHUNK, (c + 1) * CHUNK):
            seed = seed_for(arm, i)
            t = time.time()
            try:
                s = U.sample_uipt_neighborhood(radius, seed, fill=fill, **CAPS)
                rows.append({"i": i, "seed": seed, "outcome": "ok", "wall_s": round(time.time() - t, 3),
                             "n_vertices": int(len(s.distances)), **transport_observables(s)})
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
        tmp = chunk_path(d, arm, c).with_suffix(f".tmp{os.getpid()}")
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
    for arm, c in sorted(ORDER):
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


# ---------------------------------------------------------------- statistics (frozen)

def matrix(rows: list[dict]) -> np.ndarray:
    return np.array([[r[o] for o in OBS] for r in rows if r["outcome"] == "ok"], dtype=float)


def pooled_ranks(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    z = np.vstack([x, y])
    return np.column_stack([rankdata(z[:, j]) for j in range(z.shape[1])])


def _t2(r: np.ndarray, lab: np.ndarray, ridge: float = 0.0) -> float:
    rx, ry = r[lab], r[~lab]
    n1, n2 = len(rx), len(ry)
    d = rx.mean(0) - ry.mean(0)
    s = ((n1 - 1) * np.cov(rx.T, ddof=1) + (n2 - 1) * np.cov(ry.T, ddof=1)) / (n1 + n2 - 2)
    s = np.atleast_2d(s)
    if ridge:
        s = s + ridge * np.trace(s) / len(s) * np.eye(len(s))
    return float(n1 * n2 / (n1 + n2) * d @ np.linalg.pinv(s) @ d)


def perm_test(x: np.ndarray, y: np.ndarray, cols=None, ridge: float = 0.0, seed: int = PERM_SEED,
              b: int = B_PERM) -> dict:
    """Permutation-calibrated rank-Hotelling T^2 (two-sided by construction)."""
    r = pooled_ranks(x, y)
    if cols is not None:
        r = r[:, cols]
    lab = np.r_[np.ones(len(x), bool), np.zeros(len(y), bool)]
    obs = _t2(r, lab, ridge)
    rng = np.random.default_rng(seed)
    hits = sum(_t2(r, rng.permutation(lab), ridge) >= obs for _ in range(b))
    return {"t2": obs, "p": (1 + hits) / (b + 1), "n": [len(x), len(y)], "b": b}


def spectral_share(x: np.ndarray, y: np.ndarray) -> dict:
    r = pooled_ranks(x, y)
    lab = np.r_[np.ones(len(x), bool), np.zeros(len(y), bool)]
    rx, ry = r[lab], r[~lab]
    n1, n2 = len(rx), len(ry)
    s = ((n1 - 1) * np.cov(rx.T) + (n2 - 1) * np.cov(ry.T)) / (n1 + n2 - 2)
    w, v = np.linalg.eigh(s)
    keep = w > w[-1] * 1e-12
    c = n1 * n2 / (n1 + n2) * (v.T @ (rx.mean(0) - ry.mean(0))) ** 2
    c = np.where(keep, c / np.where(keep, w, 1.0), 0.0)
    low = w < LOW_EIG_FRACTION * w[-1]
    return {"condition_number": float(w[-1] / w[keep][0]), "t2": float(c.sum()),
            "share_low_eig": float(c[low].sum() / c.sum()) if c.sum() > 0 else 0.0}


def marginal_family(x: np.ndarray, y: np.ndarray) -> dict:
    ps = {}
    for j, name in enumerate(OBS):
        ps[f"{name}:mwu"] = float(mannwhitneyu(x[:, j], y[:, j], alternative="two-sided").pvalue)
        ps[f"{name}:ks"] = float(ks_2samp(x[:, j], y[:, j]).pvalue)
    pmin = min(ps.values())
    return {"min_p": pmin, "argmin": min(ps, key=ps.get), "bonferroni_threshold": ALPHA / len(ps),
            "rejected": pmin < ALPHA / len(ps)}


def smd(x: np.ndarray, y: np.ndarray) -> dict:
    sd = np.sqrt((x.var(0, ddof=1) + y.var(0, ddof=1)) / 2)
    return {o: float(v) for o, v in zip(OBS, np.where(sd > 0, (x.mean(0) - y.mean(0)) / sd, 0.0))}


def evaluate(m: dict) -> dict:
    """Frozen verdict logic on per-arm observable matrices (capped rows already removed)."""
    k = 0

    def nxt() -> int:
        nonlocal k
        k += 1
        return PERM_SEED + k

    res = {"alpha": ALPHA, "b_perm": B_PERM}
    res["primary"] = perm_test(m[PRIMARY[0]], m[PRIMARY[1]], seed=nxt())
    res["gate"] = perm_test(m[GATE[0]], m[GATE[1]], seed=nxt())
    res["reported"] = {f"{a}_vs_{b}": perm_test(m[a], m[b], seed=nxt()) for a, b in REPORTED}
    x, y = m[PRIMARY[0]], m[PRIMARY[1]]
    res["descriptive_primary"] = {
        "q_block": perm_test(x, y, cols=Q_COLS, seed=nxt()),
        "ds_block": perm_test(x, y, cols=DS_COLS, seed=nxt()),
        "ridge": perm_test(x, y, ridge=RIDGE, seed=nxt()),
        "spectral": spectral_share(x, y),
        "marginal_family": marginal_family(x, y),
        "smd": smd(x, y),
    }
    res["descriptive_gate"] = {"spectral": spectral_share(m[GATE[0]], m[GATE[1]]),
                               "ridge": perm_test(m[GATE[0]], m[GATE[1]], ridge=RIDGE, seed=nxt()),
                               "marginal_family": marginal_family(m[GATE[0]], m[GATE[1]])}
    res["descriptive_median"] = {a: dict(zip(OBS, np.median(v, 0).tolist())) for a, v in m.items()}
    res["gate_rejected"] = res["gate"]["p"] < ALPHA
    res["primary_rejected"] = res["primary"]["p"] < ALPHA
    res["verdict"] = ("UNINFORMATIVE" if not res["gate_rejected"] else
                      "FAIL" if res["primary_rejected"] else "PASS")
    return res


def analyze(chunk_dir: str) -> dict:
    st = status(chunk_dir)
    if st["done"] != st["total"]:
        return {"verdict": "INCOMPLETE", "status": st}
    rows = load_rows(chunk_dir)
    caps = {a: sum(r["outcome"] != "ok" for r in v) for a, v in rows.items()}
    m = {a: matrix(v) for a, v in rows.items()}
    res = evaluate(m)
    res.update({"status": st, "caps": caps, "n_ok": {a: len(v) for a, v in m.items()},
                "size_selected": any(caps[a] > SIZE_SELECTED_FRACTION * N for a in PRIMARY),
                "wall_s_total": {a: round(sum(r["wall_s"] for r in v), 1) for a, v in rows.items()},
                **frozen_hashes()})
    return res


if __name__ == "__main__":
    if len(sys.argv) >= 6 and sys.argv[1] == "run":
        run(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]))
    elif len(sys.argv) >= 3 and sys.argv[1] == "status":
        print(json.dumps(status(sys.argv[2])))
    elif len(sys.argv) >= 4 and sys.argv[1] == "analyze":
        out = analyze(sys.argv[2])
        Path(sys.argv[3]).write_text(json.dumps(out, indent=1, sort_keys=True))
        print(json.dumps({k: out.get(k) for k in ("verdict", "gate_rejected", "primary_rejected",
                                                  "caps", "size_selected", "status")}, indent=1))
        if "primary" in out:
            print("primary p", out["primary"]["p"], "gate p", out["gate"]["p"])
    else:
        raise SystemExit(__doc__)
