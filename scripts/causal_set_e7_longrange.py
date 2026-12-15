"""Issue #37 causal-set arm: E7 measurement script (does the E6 d/s curve extrapolate in s at another cutoff?).

Prereg: docs/ISSUE37_CAUSAL_SET_E7_LONGRANGE_PREREG_20261215.md. Frozen with
PR #149 after later-pass review; science namespace [20261212, 37, 15, rep] is for the once-only run.

The measurement pipeline is E6's, unchanged: a private instance of scripts/causal_set_e6_scalefree.py is
loaded and only its geometry table and bin range are replaced (longer x range, core margin, boundary
classes). Sprinkling, lean witness path, edge rule, Dijkstra and histograms are the E6 functions.

Arm `long`: ell = 16, T = 16, T_a = 12, L = 220, core margin 16 (core side 188), ns 15, 20 replicates.
Timing rows (--timing, tag 999) are redacted to engineering fields (E6 rule).

Usage: python scripts/causal_set_e7_longrange.py --timing --reps 1 --chunk-index 0 --chunk-count 1 --out DIR
       python scripts/causal_set_e7_longrange.py --summarize RESULT_DIR --out DIR
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

from emergence_lab.batch_spec import chunk_slice

_ROOT = Path(__file__).resolve().parents[1]


def _load_private(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, _ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


e6 = _load_private("_e6_private_for_e7", "scripts/causal_set_e6_scalefree.py")

PREREGISTERED = True            # PR #149; frozen at merge after later-pass review PASS
REPS_FROZEN = 20
ARM = "long"
GEOS = {
    "long": {"ns": 15, "ell": 16.0, "T": 16.0, "T_a": 12.0, "L": 220.0, "margin": 16.0},
    "toy": {"ns": 0, "ell": 16.0, "T": 4.0, "T_a": 3.0, "L": 40.0, "margin": 8.0},    # tests only
}


def arm_geometry(arm: str) -> dict:
    g = dict(GEOS[arm])
    g["core_half"] = g["L"] / 2.0 - g.pop("margin")
    g["n_sbins"] = int(2.0 * g["T"] / e6.SBIN_W) + 1
    mean = e6.RHO * g["T"] * g["L"] ** 2
    g["max_elements"] = int(mean + 10.0 * mean ** 0.5) + 1
    assert g["max_elements"] <= e6.LEAN_HARD_MAX_ELEMENTS
    return g


# Private-instance configuration (the module object other code imports is not touched).
e6.ARMS = GEOS
e6.arm_geometry = arm_geometry
e6.X_HI = 11.0                                   # s < 176 resolved at ell = 16, plus one overflow bin
e6.NX = int(round(e6.X_HI / e6.XW)) + 1
e6.BCLASS_EDGES = (1.5, 2.0, 3.0)                # pair boundary distance: 24, 32, 48 (core pairs have b >= 16)
# Hop counts are descriptive only. E4's cap of 64 is too small here: the longest source-to-element distance is
# about 288 and the mean hop is about 4.5, so paths reach 65 hops and more. Probe run 49466615600 stopped on it.
# e6.e4 belongs to this private E6 instance (it is executed anew on every load), so E4-E6 keep their cap.
e6.e4.MAX_HOPS = 256
BCLASS_LABELS = ("[16,24)", "[24,32)", "[32,48)", ">=48")

# ------------------------------------------------------------------ frozen analysis (prereg sections 3-4)
SW = 4.8                                         # window width in s (6 fine bins at ell = 16)
WBINS = 6
K_LEVEL = range(5, 13)                           # s in [24, 62.4): overlap with E6
K_NEAR, K_FAR = range(8, 13), range(24, 34)      # s in [38.4, 62.4) and [115.2, 163.2)
# d/s = mu + a s^-q, least squares on the E6 window medians (30 replicates, s in [24, 96)); source
# docs/experiments/2026-12-14-causal-set-e6-scalefree/posthoc_collapse.json, forms["s>=24.0"].
FORMS = {"POW": (0.780130, 0.853832, 0.732928),
         "ABS": (0.793164, 1.738128, 1.0),
         "KPZ": (0.775276, 0.727293, 2.0 / 3.0)}
TOL_D = 0.0015
TOL_L = 0.005
TOL = 1e-9


def g(form: str, s: np.ndarray) -> np.ndarray:
    mu, a, q = FORMS[form]
    return mu + a * np.asarray(s, dtype=float) ** -q


def window(z: dict, k: int, cls: int | None = None, w: str = "vertex") -> float:
    """Lower median of d/s over core pairs with s in [4.8 k, 4.8 (k+1)); optionally one boundary class."""
    sl = slice(k * WBINS, (k + 1) * WBINS)
    if cls is None:
        return e6.hist_median(z[f"{w}_hist"][sl].sum(axis=0), int(z[f"{w}_n"][sl].sum()))
    return e6.hist_median(z["vertex_bclass_hist"][sl, cls].sum(axis=0), int(z["vertex_bclass_n"][sl, cls].sum()))


def s_eff(zs: list, k: int) -> float:
    """1 / mean(1/s) of the window, pairs pooled over replicates."""
    sl = slice(k * WBINS, (k + 1) * WBINS)
    n = sum(int(z["vertex_n"][sl].sum()) for z in zs)
    return 16.0 * n / sum(float(z["vertex_sum_inv_x"][sl].sum()) for z in zs)


def ci20(v: list):
    """[x(6), x(15)] of exactly 20 finite values: coverage of the population median 0.9586."""
    if len(v) != 20 or not np.all(np.isfinite(v)):
        return None
    o = sorted(v)
    return float(o[5]), float(o[14])


def band_verdict(ci, centre: float, tol: float) -> str:
    if ci is None:
        return "INCONCLUSIVE"
    if centre - tol - TOL <= ci[0] and ci[1] <= centre + tol + TOL:
        return "PASS"
    if ci[1] < centre - tol - TOL or ci[0] > centre + tol + TOL:
        return "FAIL"
    return "INCONCLUSIVE"


def summarize_rows(data: list) -> dict:
    """data = list of (row, npz-dict) of the status-ok replicates of arm `long`."""
    out: dict = {"n_ok": len(data)}
    zs = [z for _, z in data]
    if not data:
        out["verdict"] = "INVALID"
        return out
    geo = arm_geometry(ARM)
    mex = [max(window(z, k, w="exact") for k in (*K_LEVEL, *K_FAR)) for z in zs]
    frac = []
    for b in range(geo["n_sbins"]):
        cn = sum(r["per_bin"][b]["core_n"] for r, _ in data)
        frac.append(sum(r["per_bin"][b]["core_edge_changed_trunc"] for r, _ in data) / cn if cn else 0.0)
    out["checks"] = {"reps_ok": sorted(r["rep"] for r, _ in data) == list(range(REPS_FROZEN)), "max_exact_median": max(mex),
                     "exact_ok": max(mex) <= e6.EXACT_MAX, "top_gate_max_frac": max(frac),
                     "top_gate_ok": max(frac) <= e6.TOP_GATE_MAX,
                     "z_N": e6.e4._z([r["N"] for r, _ in data], e6.RHO * geo["T"] * geo["L"] ** 2)}
    se = {k: s_eff(zs, k) for k in {*K_LEVEL, *K_FAR}}

    def mean_over(ks, f):
        return float(np.mean([f(k) for k in ks]))

    def contrast(z, cls=None):
        return mean_over(K_FAR, lambda k: window(z, k, cls)) - mean_over(K_NEAR, lambda k: window(z, k, cls))

    d = [contrast(z) for z in zs]
    lev = [mean_over(K_LEVEL, lambda k: window(z, k)) for z in zs]
    pred = {f: mean_over(K_FAR, lambda k: float(g(f, se[k]))) - mean_over(K_NEAR, lambda k: float(g(f, se[k])))
            for f in FORMS}
    dci, lci = ci20(d), ci20(lev)
    lev_pred = mean_over(K_LEVEL, lambda k: float(g("POW", se[k])))
    out["contrast"] = {"median": float(np.median(d)), "ci": dci, "pred": pred,
                       "verdicts": {f: band_verdict(dci, p, TOL_D) for f, p in pred.items()}}
    out["level"] = {"median": float(np.median(lev)), "ci": lci, "pred": lev_pred,
                    "verdict": band_verdict(lci, lev_pred, TOL_L)}
    # Boundary sensitivity: the same contrast inside the class nearest the sides, where far pairs abound.
    d0 = [contrast(z, 0) for z in zs]
    c0 = ci20(d0)
    v0 = {f: band_verdict(c0, p, TOL_D) for f, p in pred.items()}
    out["class0_contrast"] = {"class": BCLASS_LABELS[0], "median": float(np.median(d0)), "ci": c0, "verdicts": v0}
    limited = {f: {out["contrast"]["verdicts"][f], v0[f]} == {"PASS", "FAIL"} for f in FORMS}
    out["boundary_limited"] = limited
    final = {f: ("INCONCLUSIVE" if limited[f] else out["contrast"]["verdicts"][f]) for f in FORMS}
    out["final_contrast_verdicts"] = final
    out["windows_descriptive"] = [{"k": k, "s_eff": se[k], "median": float(np.median([window(z, k) for z in zs])),
                                   **{f: float(g(f, se[k])) for f in FORMS}} for k in sorted(se)]
    c = out["checks"]
    if not (c["reps_ok"] and c["exact_ok"] and c["top_gate_ok"]):
        out["verdict"] = "INVALID"
    elif out["level"]["verdict"] == "FAIL":
        out["verdict"] = "CUTOFF-DEPENDENT"
    elif final["POW"] == "FAIL":
        out["verdict"] = "EXTRAPOLATION-REFUTED"
    elif final["POW"] == "PASS" and out["level"]["verdict"] == "PASS":
        out["verdict"] = "CURVE-TRANSPORTS"
    else:
        out["verdict"] = "INCONCLUSIVE"
    return out


def load_dirs(dirs: list[Path]) -> list:
    data = []
    for root in dirs:
        for f in sorted(Path(root).rglob(f"row_{ARM}_*.json")):
            row = json.loads(f.read_text())
            if row.get("status") == "ok":
                with np.load(f.with_name(f"hist_{ARM}_{row['rep']:03d}.npz")) as z:
                    data.append((row, {k: z[k] for k in z.files if "hop" not in k}))
    return sorted(data, key=lambda t: t[0]["rep"])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--arm", default=ARM, choices=sorted(GEOS))
    ap.add_argument("--reps", type=int, default=REPS_FROZEN)
    ap.add_argument("--timing", action="store_true")
    ap.add_argument("--chunk-index", type=int, default=0)
    ap.add_argument("--chunk-count", type=int, default=1)
    ap.add_argument("--out", required=True)
    ap.add_argument("--summarize", nargs="+", type=Path)
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.summarize:
        summ = summarize_rows(load_dirs(a.summarize))
        (out / "summary.json").write_text(json.dumps(summ, indent=1, sort_keys=True, default=float) + "\n")
        print(summ["verdict"])
        return 0
    if not a.timing and not PREREGISTERED and a.arm != "toy":
        raise SystemExit("namespace 15 is locked until the E7 preregistration is frozen")
    e6.PREREGISTERED = PREREGISTERED              # the E6 guard then follows the E7 flag
    items = e6.work_items([a.arm], a.reps)
    rows = e6.run_items([items[k] for k in chunk_slice(len(items), a.chunk_index, a.chunk_count)], a.timing, out)
    return 0 if all(r["status"] == "ok" for r in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
