"""Preregistered directional / equivalence check of the ds composite, lazy R=20 vs lazy R=16.

FROZEN before execution (see docs/ISSUE37_UIPT_DS_DIRECTIONAL_PREREG_20261208.md). Issue #37
engineering control of the design sampler; no verdict on Issue #37.

Motivation: the PR #122 later-pass review found, post hoc, that the per-map mean of
ds_2..ds_7 was lower at R = 20 than at R = 16 (SMD -0.156, Mann-Whitney p 0.016). That
observation is hypothesis-generating only. This script tests it on fresh namespaces with a
single preregistered composite, a fixed sample size and no interim looks.

If fill="lazy" is correct, Q_t for t <= 14 has the same law at R = 16 and R = 20
(even_returns(t) needs complete endpoint degrees within distance t < 16), so the composite
C = mean(ds_2, ..., ds_7), ds_s = -2 log2(q_2s / q_s), has the same law in both arms.

Arms (fresh namespaces 65e12, 66e12; caps as in PR #122; seed = base + radius*10**6 + i):
  lazy16   namespace 65e12   fill="lazy", radius 16    reference
  lazy20   namespace 66e12   fill="lazy", radius 20    design sampler
N = 700 per arm, 70 chunks of 10 seeds per arm, 140 chunks in total.

Primary statistics on C (capped rows excluded), in raw ds units, d = mean20 - mean16:
  (1) difference test: Welch t, two-sided, alpha = 0.01;
  (2) equivalence: TOST with Welch, margin DELTA = 0.10 ds units, alpha = 0.05 per side
      (equivalently, the 90 % Welch CI lies inside (-0.10, +0.10)).
Verdict: INCOMPLETE if any chunk is missing; else BIAS_DETECTED if (1) rejects; else
  EQUIVALENT if (2) rejects both sides; else INCONCLUSIVE. More than 5 % caps in either arm
  labels the verdict size-selected.
Descriptive only (never change the verdict): Mann-Whitney p and the Hodges-Lehmann shift on
  C, the SMD of C, a percentile bootstrap 99 % CI of d (B = 2000, fixed seed), per-s Welch
  differences of ds_1..ds_7, and the one-sided Welch p in the direction of the post-hoc
  observation (lazy20 < lazy16).
Seeds in namespaces 65e12 and 66e12 are excluded from any Issue #37 gated inventory.

Usage:
  python scripts/uipt_ds_directional_r20_r16.py run <chunk_dir> <worker> <n_workers> <budget_s>
  python scripts/uipt_ds_directional_r20_r16.py status <chunk_dir>
  python scripts/uipt_ds_directional_r20_r16.py analyze <chunk_dir> <out_json>
`run` prints only chunk ids, wall time and cap counts; `analyze` refuses to compute any
statistic before all 140 chunks exist (no peeking, no optional stopping).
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
from scipy import stats

from emergence_lab import uipt_peeling as U

_HERE = Path(__file__).resolve().parent
_PARTB = _HERE / "uipt_return_prob_partb.py"
_spec = importlib.util.spec_from_file_location("_qt_partb_frozen", _PARTB)
_partb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_partb)
transport_observables = _partb.transport_observables  # frozen in PR #122 (q_1..q_14, ds_1..ds_7)
OBS = list(_partb.OBS)

N = 700
CHUNK = 10
ARMS = {
    "lazy16": (65 * 10**12, 16, "lazy"),
    "lazy20": (66 * 10**12, 20, "lazy"),
}
CAPS = dict(_partb.CAPS)
COMPOSITE = [f"ds_{s}" for s in range(2, 8)]
DS_ALL = [f"ds_{s}" for s in range(1, 8)]
ALPHA_DIFF = 0.01
ALPHA_TOST = 0.05
DELTA = 0.10  # equivalence margin in ds units
B_BOOT = 2000
BOOT_SEED = 20261208_65
SIZE_SELECTED_FRACTION = 0.05
# Frozen chunk order: arms interleaved, chunk index ascending (expensive arm first).
ORDER = [(arm, c) for c in range(N // CHUNK) for arm in ("lazy20", "lazy16")]


def seed_for(arm: str, i: int) -> int:
    base, radius, _ = ARMS[arm]
    return base + radius * 10**6 + i


def chunk_path(chunk_dir: Path, arm: str, c: int) -> Path:
    return chunk_dir / f"chunk_{arm}_{c:02d}.json"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def frozen_hashes() -> dict:
    return {"script_sha256": _sha(Path(__file__).resolve()), "partb_script_sha256": _sha(_PARTB),
            "sampler_sha256": _sha(Path(U.__file__))}


def run_chunk(arm: str, c: int) -> dict:
    _, radius, fill = ARMS[arm]
    rows = []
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

def composite(rows: list[dict]) -> np.ndarray:
    return np.array([np.mean([r[o] for o in COMPOSITE]) for r in rows if r["outcome"] == "ok"], float)


def welch(x: np.ndarray, y: np.ndarray) -> dict:
    """Welch statistics for d = mean(x) - mean(y)."""
    vx, vy = x.var(ddof=1) / len(x), y.var(ddof=1) / len(y)
    se = float(np.sqrt(vx + vy))
    df = float((vx + vy) ** 2 / (vx**2 / (len(x) - 1) + vy**2 / (len(y) - 1)))
    d = float(x.mean() - y.mean())
    return {"d": d, "se": se, "df": df, "t": d / se}


def difference_test(x: np.ndarray, y: np.ndarray) -> dict:
    w = welch(x, y)
    p = float(2 * stats.t.sf(abs(w["t"]), w["df"]))
    half = float(stats.t.ppf(1 - ALPHA_DIFF / 2, w["df"]) * w["se"])
    return {**w, "p_two_sided": p, "ci99": [w["d"] - half, w["d"] + half], "rejected": p < ALPHA_DIFF}


def tost(x: np.ndarray, y: np.ndarray, delta: float = DELTA) -> dict:
    w = welch(x, y)
    p_lower = float(stats.t.sf((w["d"] + delta) / w["se"], w["df"]))  # H0: d <= -delta
    p_upper = float(stats.t.cdf((w["d"] - delta) / w["se"], w["df"]))  # H0: d >= +delta
    half = float(stats.t.ppf(1 - ALPHA_TOST, w["df"]) * w["se"])
    return {**w, "delta": delta, "p_lower": p_lower, "p_upper": p_upper,
            "ci90": [w["d"] - half, w["d"] + half],
            "equivalent": p_lower < ALPHA_TOST and p_upper < ALPHA_TOST}


def descriptive(x: np.ndarray, y: np.ndarray, mx: dict, my: dict) -> dict:
    sd = float(np.sqrt((x.var(ddof=1) + y.var(ddof=1)) / 2))
    w = welch(x, y)
    rng = np.random.default_rng(BOOT_SEED)
    boot = np.array([rng.choice(x, len(x)).mean() - rng.choice(y, len(y)).mean() for _ in range(B_BOOT)])
    hl = float(np.median(np.subtract.outer(x, y)))
    per_s = {}
    for o in DS_ALL:
        a, b = mx[o], my[o]
        ws = welch(a, b)
        per_s[o] = {"d": ws["d"], "se": ws["se"],
                    "smd": ws["d"] / float(np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2))}
    return {
        "mean": [float(x.mean()), float(y.mean())], "sd": [float(x.std(ddof=1)), float(y.std(ddof=1))],
        "smd": w["d"] / sd if sd > 0 else 0.0,
        "mann_whitney_p": float(stats.mannwhitneyu(x, y, alternative="two-sided").pvalue),
        "hodges_lehmann": hl,
        "bootstrap_ci99": [float(np.percentile(boot, 0.5)), float(np.percentile(boot, 99.5))],
        "one_sided_p_lazy20_lower": float(stats.t.cdf(w["t"], w["df"])),
        "per_s": per_s,
    }


def evaluate(rows: dict) -> dict:
    x, y = composite(rows["lazy20"]), composite(rows["lazy16"])
    ok = {a: [r for r in v if r["outcome"] == "ok"] for a, v in rows.items()}
    mx = {o: np.array([r[o] for r in ok["lazy20"]], float) for o in DS_ALL}
    my = {o: np.array([r[o] for r in ok["lazy16"]], float) for o in DS_ALL}
    res = {"alpha_diff": ALPHA_DIFF, "alpha_tost": ALPHA_TOST, "delta": DELTA,
           "difference": difference_test(x, y), "tost": tost(x, y),
           "descriptive": descriptive(x, y, mx, my)}
    res["verdict"] = ("BIAS_DETECTED" if res["difference"]["rejected"] else
                      "EQUIVALENT" if res["tost"]["equivalent"] else "INCONCLUSIVE")
    return res


def analyze(chunk_dir: str) -> dict:
    st = status(chunk_dir)
    if st["done"] != st["total"]:
        return {"verdict": "INCOMPLETE", "status": st}
    rows = load_rows(chunk_dir)
    caps = {a: sum(r["outcome"] != "ok" for r in v) for a, v in rows.items()}
    res = evaluate(rows)
    res.update({"status": st, "caps": caps,
                "n_ok": {a: len(v) - caps[a] for a, v in rows.items()},
                "size_selected": any(caps[a] > SIZE_SELECTED_FRACTION * N for a in ARMS),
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
        print(json.dumps({k: out.get(k) for k in ("verdict", "caps", "size_selected", "status")}, indent=1))
    else:
        raise SystemExit(__doc__)
