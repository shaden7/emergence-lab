"""Independent later-pass re-analysis of PR #122 part-B chunks (review 2026-12-08).

NOT preregistered; descriptive only; never changes the frozen verdict.
Usage: python -I review_independent.py <chunk_dir> <out_json>

Deliberately does NOT import the frozen script. Re-implements: provenance checks,
average ranks (pandas), rank-Hotelling T^2 via lstsq-based pseudo-inverse on the
eigen-decomposition, permutation calibration with a *different* RNG stream
(B = 4000, seed 777), plus two methodologically different multivariate tests:
an energy-distance permutation test on standardized ranks and a cross-validated
logistic-regression classifier AUC (label-permutation calibrated).
"""
import hashlib, json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd

d = Path(sys.argv[1])
ARMS = {"lazy16": (61e12, 16), "lazy20": (62e12, 20), "no_fill": (63e12, 16), "stop_Rm1": (64e12, 16)}
OBS = [f"q_{t}" for t in range(1, 15)] + [f"ds_{s}" for s in range(1, 8)]
EXP = {"script_sha256": "96df7ea3", "base_script_sha256": "e20160b0", "sampler_sha256": "58c82f59"}

rows, prov = {a: [] for a in ARMS}, set()
ds_err = 0.0
for a, (base, R) in ARMS.items():
    for c in range(40):
        rec = json.loads((d / f"chunk_{a}_{c:02d}.json").read_text())
        assert rec["arm"] == a and rec["chunk"] == c
        for k, v in EXP.items():
            assert rec[k].startswith(v), (a, c, k)
        prov.add((rec["git_head"][:7], rec["python"], rec["numpy"], rec["script_sha256"], rec["sampler_sha256"]))
        assert [r["i"] for r in rec["rows"]] == list(range(10 * c, 10 * c + 10))
        for r in rec["rows"]:
            assert r["seed"] == int(base) + R * 10**6 + r["i"]
            assert r["outcome"] == "ok", (a, c, r)
            for s in range(1, 8):
                ds_err = max(ds_err, abs(r[f"ds_{s}"] + 2 * math.log2(r[f"q_{2*s}"] / r[f"q_{s}"])))
            # q_t of a return probability must lie in (0, 1]
            assert all(0 < r[f"q_{t}"] <= 1 for t in range(1, 15))
            rows[a].append(r)
seeds = [r["seed"] for a in ARMS for r in rows[a]]
print("provenance tuples:", prov)
print("n per arm:", {a: len(v) for a, v in rows.items()}, "unique seeds:", len(set(seeds)), "max ds recompute err:", ds_err)
M = {a: np.array([[r[o] for o in OBS] for r in v]) for a, v in rows.items()}


def avg_ranks(z):
    return pd.DataFrame(z).rank(method="average").to_numpy()


def t2_stat(r, lab):
    a, b = r[lab], r[~lab]
    n1, n2 = len(a), len(b)
    ca, cb = a - a.mean(0), b - b.mean(0)
    S = (ca.T @ ca + cb.T @ cb) / (n1 + n2 - 2)
    w, V = np.linalg.eigh(S)
    keep = w > w.max() * 1e-10
    proj = V[:, keep].T @ (a.mean(0) - b.mean(0))
    return n1 * n2 / (n1 + n2) * float(np.sum(proj**2 / w[keep]))


def energy(z, lab):
    a, b = z[lab], z[~lab]
    def md(u, v):
        return np.sqrt(((u[:, None, :] - v[None, :, :]) ** 2).sum(-1)).mean()
    return 2 * md(a, b) - md(a, a) - md(b, b)


def perm(stat, z, n1, B, seed):
    lab = np.r_[np.ones(n1, bool), np.zeros(len(z) - n1, bool)]
    obs = stat(z, lab)
    rng = np.random.Generator(np.random.PCG64DXSM(seed))
    hits = sum(stat(z, rng.permutation(lab)) >= obs for _ in range(B))
    return obs, (1 + hits) / (B + 1)


def cv_auc(z, lab, seed=0, folds=5):
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import roc_auc_score
    from sklearn.model_selection import StratifiedKFold
    sc = np.zeros(len(z))
    for tr, te in StratifiedKFold(folds, shuffle=True, random_state=seed).split(z, lab):
        m = LogisticRegression(C=1.0, max_iter=2000).fit(z[tr], lab[tr])
        sc[te] = m.decision_function(z[te])
    return roc_auc_score(lab, sc)


comps = [("primary", "lazy20", "lazy16"), ("gate", "no_fill", "lazy20"),
         ("reported", "stop_Rm1", "lazy20"), ("reported", "no_fill", "lazy16")]
out = {}
for role, a, b in comps:
    z = np.vstack([M[a], M[b]])
    r = avg_ranks(z)
    t2, p = perm(t2_stat, r, len(M[a]), 4000, 777)
    rs = (r - r.mean(0)) / r.std(0)
    e, pe = perm(energy, rs, len(M[a]), 500, 778)
    lab = np.r_[np.ones(len(M[a]), int), np.zeros(len(M[b]), int)]
    auc = cv_auc(rs, lab)
    rng = np.random.default_rng(779)
    null = [cv_auc(rs, rng.permutation(lab)) for _ in range(100)]
    pa = (1 + sum(x >= auc for x in null)) / 101
    out[f"{a}_vs_{b}"] = dict(role=role, t2=t2, p_t2=p, energy=e, p_energy=pe, cv_auc=auc, p_auc=pa)
    print(f"{role:9s} {a:8s} vs {b:7s} T2={t2:8.3f} p={p:.4g} | energy={e:.4f} p={pe:.4g} | AUC={auc:.3f} p={pa:.3g}", flush=True)
# POST-HOC (chosen after seeing the frozen SMD table; hypothesis-generating only):
# per-map mean of ds_2..ds_7, two-sided Mann-Whitney, for each arm pair.
from scipy.stats import mannwhitneyu
import scipy, sklearn
post = {}
for a, b in [("lazy20", "lazy16"), ("lazy20", "stop_Rm1"), ("stop_Rm1", "lazy16"), ("no_fill", "lazy16")]:
    x, y = M[a][:, 15:21].mean(1), M[b][:, 15:21].mean(1)
    sd = math.sqrt((x.var(ddof=1) + y.var(ddof=1)) / 2)
    post[f"{a}_vs_{b}"] = {"smd_mean_ds2_7": float((x.mean() - y.mean()) / sd),
                           "mw_p": float(mannwhitneyu(x, y, alternative="two-sided").pvalue)}
    print("posthoc", a, b, post[f"{a}_vs_{b}"])
out = {"tests": out, "posthoc_mean_ds2_7": post,
       "versions": {"python": sys.version.split()[0], "numpy": np.__version__, "pandas": pd.__version__,
                    "scipy": scipy.__version__, "sklearn": sklearn.__version__},
       "n_per_arm": {a: len(v) for a, v in rows.items()}, "caps": 0, "max_ds_recompute_err": ds_err}
Path(sys.argv[2]).write_text(json.dumps(out, indent=1, sort_keys=True))
