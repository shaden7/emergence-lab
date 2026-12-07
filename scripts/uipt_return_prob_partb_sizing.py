"""Issue #37 engineering: sizing analysis for freeze record section 3.4 part B (no new sampling).

Planning analysis only. It re-uses the already analysed, merged engineering artifacts of
PR #119 (N = 240) and PR #120 (N = 1250) at R = 12 to compare the power of candidate test
statistics for a Q(t) sampler comparison, so that the part-B preregistration (lazy20 vs
lazy16, s <= 7) can be sized. It draws no new maps and touches no Issue #37 namespace.

Statistics compared (all two-sided):
  S1 "marginal": MW + KS per observable, Bonferroni family alpha 0.01 (the PR #119/#120 family).
  S2 "hotelling": Hotelling T^2 on pooled ranks of all observables, F approximation, alpha 0.01.
  S3 "composite": MW on the per-map mean pooled rank of q_1..q_T and, separately, of
      ds_1..ds_S; Bonferroni over the 2 tests (alpha 0.005 each).
Power is estimated by subsampling n < N maps per arm WITHOUT replacement (with-replacement
bootstrap inflates multi-df statistics such as T^2 by about p*n/N and was rejected for that
reason). The type-I rate is estimated from random disjoint halves of full12 (a true null).
Power against lazy12 is observed-effect (post-hoc) power: it describes how often a test of
size n would flag a shift like the one observed, not a property of the design.

Usage: python scripts/uipt_return_prob_partb_sizing.py <out.json>
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import f as f_dist
from scipy.stats import ks_2samp, mannwhitneyu, rankdata

ROOT = Path(__file__).resolve().parents[1]
D119 = ROOT / "docs/experiments/2026-12-07-uipt-return-prob-full-lazy"
D120 = ROOT / "docs/experiments/2026-12-07-uipt-return-prob-full-lazy-n1250"
T_MAX, S_MAX = 10, 5
OBS = [f"q_{t}" for t in range(1, T_MAX + 1)] + [f"ds_{s}" for s in range(1, S_MAX + 1)]
ALPHA = 0.01
SEED = 20261207
B = 400
NS = (200, 300, 400, 600, 800, 1000)


def load(path: Path) -> dict:
    return json.loads(path.read_text())


def matrix(rows: list[dict]) -> np.ndarray:
    return np.array([[r[o] for o in OBS] for r in rows if r["outcome"] == "ok"], dtype=float)


def arms() -> dict[str, np.ndarray]:
    a = load(D120 / "raw_rows_A.json")
    b = load(D120 / "raw_rows_B.json")
    c = load(D120 / "raw_rows_B_completion.json")
    a119 = load(D119 / "raw_rows_A.json")
    b119 = load(D119 / "raw_rows_B.json")
    return {
        "full12": matrix(a["full12"]), "lazy12": matrix(b["lazy12"]),
        "no_fill": matrix(b["no_fill"] + c["no_fill"]),
        "p119_full12": matrix(a119["full12"]), "p119_no_fill": matrix(a119["no_fill"]),
        "p119_stop_Rm3": matrix(a119["stop_Rm3"]), "p119_stop_Rm6": matrix(b119["stop_Rm6"]),
    }


def pooled_ranks(x: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    z = np.vstack([x, y])
    r = np.column_stack([rankdata(z[:, j]) for j in range(z.shape[1])])
    return r[: len(x)], r[len(x):]


def p_marginal(x: np.ndarray, y: np.ndarray) -> float:
    ps = []
    for j in range(x.shape[1]):
        ps.append(mannwhitneyu(x[:, j], y[:, j], alternative="two-sided").pvalue)
        ps.append(ks_2samp(x[:, j], y[:, j]).pvalue)
    return float(min(1.0, min(ps) * len(ps)))  # Bonferroni-adjusted min p


def p_hotelling(x: np.ndarray, y: np.ndarray) -> float:
    rx, ry = pooled_ranks(x, y)
    n1, n2, p = len(rx), len(ry), rx.shape[1]
    d = rx.mean(0) - ry.mean(0)
    s = ((n1 - 1) * np.cov(rx.T) + (n2 - 1) * np.cov(ry.T)) / (n1 + n2 - 2)
    t2 = n1 * n2 / (n1 + n2) * float(d @ np.linalg.pinv(s) @ d)
    fstat = (n1 + n2 - p - 1) / (p * (n1 + n2 - 2)) * t2
    return float(f_dist.sf(fstat, p, n1 + n2 - p - 1))


def p_composite(x: np.ndarray, y: np.ndarray) -> float:
    rx, ry = pooled_ranks(x, y)
    ps = []
    for cols in (slice(0, T_MAX), slice(T_MAX, T_MAX + S_MAX)):
        ps.append(mannwhitneyu(rx[:, cols].mean(1), ry[:, cols].mean(1), alternative="two-sided").pvalue)
    return float(min(1.0, min(ps) * 2))


STATS = {"marginal": p_marginal, "hotelling": p_hotelling, "composite": p_composite}


def smd(x: np.ndarray, y: np.ndarray) -> list[float]:
    sd = np.sqrt((x.var(0, ddof=1) + y.var(0, ddof=1)) / 2)
    return [float(v) for v in (x.mean(0) - y.mean(0)) / sd]


def power(x: np.ndarray, y: np.ndarray, n: int, rng: np.random.Generator, b: int = B) -> dict:
    assert n < min(len(x), len(y))
    hits = {k: 0 for k in STATS}
    for _ in range(b):
        xs = x[rng.choice(len(x), n, replace=False)]
        ys = y[rng.choice(len(y), n, replace=False)]
        for k, fn in STATS.items():
            hits[k] += fn(xs, ys) < ALPHA
    return {k: v / b for k, v in hits.items()}


def type_one(x: np.ndarray, n: int, rng: np.random.Generator, b: int = B) -> dict:
    hits = {k: 0 for k in STATS}
    for _ in range(b):
        idx = rng.permutation(len(x))
        xs, ys = x[idx[:n]], x[idx[n: 2 * n]]
        for k, fn in STATS.items():
            hits[k] += fn(xs, ys) < ALPHA
    return {k: v / b for k, v in hits.items()}


def main(out_path: str) -> dict:
    rng = np.random.default_rng(SEED)
    a = arms()
    res = {"alpha": ALPHA, "bootstrap_reps": B, "seed": SEED, "inputs": {}}
    for d in (D119, D120):
        for f in sorted(d.glob("raw_rows_*.json")):
            res["inputs"][str(f.relative_to(ROOT))] = hashlib.sha256(f.read_bytes()).hexdigest()
    res["counts"] = {k: len(v) for k, v in a.items()}
    res["full_sample_p"] = {
        f"{x}_vs_{y}": {k: fn(a[x], a[y]) for k, fn in STATS.items()}
        for x, y in (("lazy12", "full12"), ("no_fill", "full12"), ("p119_no_fill", "p119_full12"),
                     ("p119_stop_Rm3", "p119_full12"), ("p119_stop_Rm6", "p119_full12"))
    }
    res["smd"] = {f"{x}_vs_full12": dict(zip(OBS, smd(a[x], a[y]))) for x, y in
                  (("lazy12", "full12"), ("no_fill", "full12"), ("p119_stop_Rm3", "p119_full12"),
                   ("p119_stop_Rm6", "p119_full12"))}
    res["type_one_full12_halves"] = {n: type_one(a["full12"], n, rng) for n in (200, 300, 600)}
    res["power_no_fill_vs_full12"] = {n: power(a["no_fill"], a["full12"], n, rng) for n in NS}
    res["power_lazy12_vs_full12"] = {n: power(a["lazy12"], a["full12"], n, rng) for n in NS}
    Path(out_path).write_text(json.dumps(res, indent=1, sort_keys=True))
    return res


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    print(json.dumps(main(sys.argv[1]), indent=1))
