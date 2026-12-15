"""Issue #37 E6 post-hoc look (NOT a test): does the d/s curve scale with x = s/ell or with s?

Reads the extracted E6 release tarball (`batch_results.tar.gz` of run 49339920641, directory
containing `chunks/`), recomputes band medians from the stored per-replicate histograms with code
that does not import the frozen analysis, and compares two descriptive forms on the same data:

  scale-free  d/s = mu + c * (ell / s)     (prereg H_SF; the correction scales with the cutoff)
  absolute    d/s = mu + a / s             (the correction is fixed in density units, rho = 1)

plus their quadratic extensions, the class-matched contrasts (boundary classes of prereg §3) and
the cross-ell contrast difference. Everything here was chosen after seeing the E6 data. It can only
inform the E7 design note; it gives no verdict. Output: one JSON document on stdout.

Usage: python scripts/causal_set_e6_posthoc_forms.py <extracted>/batch/chunks > posthoc.json
"""
from __future__ import annotations

import glob
import json
import math
import sys

import numpy as np

ARMS = {"fit": 24.0, "heldout": 24.0, "transport": 32.0}
R_LO, R_W = 0.5, 1e-4          # histogram: bin 0 underflow, bins 1..10000 on [0.5, 1.5), last overflow
XW = 0.05                      # fine x bins
NEAR, FAR = (1.0, 2.0), (3.0, 4.0)
BINS = [(0.5 + 0.25 * i, 0.75 + 0.25 * i) for i in range(14)]   # [0.5, 4) in 0.25 steps
CLASSES = ["[0.5,0.75)", "[0.75,1)", "[1,1.5)", ">=1.5"]


def fine(x: float) -> int:
    return int(math.floor(x / XW + 0.5))


def lower_median(counts: np.ndarray, unreachable: int = 0) -> float:
    """Centre of the histogram bin holding order statistic ceil(n/2); +-inf in under/overflow."""
    n = int(counts.sum()) + int(unreachable)
    if n == 0:
        return float("nan")
    k = -(-n // 2)
    run = 0
    for j in np.nonzero(counts)[0]:
        run += int(counts[j])
        if run >= k:
            if j == 0:
                return -math.inf
            if j == len(counts) - 1:
                return math.inf
            return R_LO + (j - 0.5) * R_W
    return math.inf


def band(z: dict, lo: float, hi: float, cls: int | None = None) -> tuple[float, float]:
    a, b = fine(lo), fine(hi)
    if cls is None:
        n = z["vertex_n"][a:b].sum()
        return (lower_median(z["vertex_hist"][a:b].sum(0), z["vertex_unreachable"][a:b].sum()),
                float(z["vertex_sum_inv_x"][a:b].sum() / n))
    return lower_median(z["vertex_bclass_hist"][a:b, cls].sum(0)), float("nan")


def os29(v) -> tuple[float, float]:
    s = sorted(v)
    if len(s) != 10:
        raise ValueError("expects 10 replicates")
    return float(s[1]), float(s[8])


def load(root: str) -> dict:
    data: dict = {a: [] for a in ARMS}
    for f in sorted(glob.glob(f"{root}/**/row_*.json", recursive=True)):
        row = json.load(open(f))
        if row.get("status") != "ok" or row.get("arm") not in ARMS:
            continue
        z = np.load(f.replace("row_", "hist_").replace(".json", ".npz"))
        data[row["arm"]].append((row["rep"], {k: z[k] for k in z.files}))
    for a in data:
        data[a].sort(key=lambda t: t[0])
    return data


def lsq(cols: list, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    A = np.stack(cols, axis=1)
    p, *_ = np.linalg.lstsq(A, y, rcond=None)
    return p, y - A @ p


def analyse(data: dict) -> dict:
    out: dict = {"label": "post hoc on seen E6 data; descriptive only; no verdict", "arms": {}}
    arm_col, ell_col, M_col, U_col = [], [], [], []
    deltas = {}
    for arm, ell in ARMS.items():
        reps = data[arm]
        pr = np.array([[band(z, lo, hi) for lo, hi in BINS] for _, z in reps])
        M, U = np.median(pr[:, :, 0], 0), np.median(pr[:, :, 1], 0)
        d = [band(z, *FAR)[0] - band(z, *NEAR)[0] for _, z in reps]
        deltas[arm] = d
        cm = {}
        for k in range(3):     # far pairs essentially never reach class >= 1.5 ell
            dk = [band(z, *FAR, k)[0] - band(z, *NEAR, k)[0] for _, z in reps]
            cm[CLASSES[k]] = {"median": float(np.median(dk)), "ci": os29(dk)}
        out["arms"][arm] = {"ell": ell, "M": M.tolist(), "U": U.tolist(),
                            "delta_median": float(np.median(d)), "delta_ci": os29(d),
                            "class_matched_delta": cm}
        arm_col += [arm] * len(BINS)
        ell_col += [ell] * len(BINS)
        M_col += M.tolist()
        U_col += U.tolist()
    arm_a, ell_a, M, U = np.array(arm_col), np.array(ell_col), np.array(M_col), np.array(U_col)
    one = np.ones_like(M)
    forms = {"scale_free": [one, U], "absolute": [one, U / ell_a],
             "scale_free_quad": [one, U, U * U], "absolute_quad": [one, U / ell_a, (U / ell_a) ** 2],
             "mixed": [one, U, U / ell_a]}
    out["joint_fits"] = {}
    for name, cols in forms.items():
        p, r = lsq(cols, M)
        out["joint_fits"][name] = {"params": p.tolist(), "rms": float(np.sqrt(np.mean(r ** 2))),
                                   "max_abs_resid": float(np.max(np.abs(r))),
                                   "per_arm_max": {a: float(np.max(np.abs(r[arm_a == a]))) for a in ARMS}}
    cross = {}
    for a, b in (("heldout", "transport"), ("fit", "transport"), ("fit", "heldout")):
        x2, x9 = os29(deltas[a])
        y2, y9 = os29(deltas[b])
        cross[f"{a}-{b}"] = {"diff_of_medians": float(np.median(deltas[a]) - np.median(deltas[b])),
                             "conservative_ci": (x2 - y9, x9 - y2)}
    out["cross_ell_delta"] = cross
    return out


if __name__ == "__main__":
    print(json.dumps(analyse(load(sys.argv[1])), indent=1, sort_keys=True))
