"""Later-pass review of PR #165, independent route: exact lazy-step return probabilities via closed-walk counts
from the exponential generating function I0(x)^n, in log space; no code shared with the PR.

    python scripts/ds_cut_sensitivity_review_exact.py docs/experiments/2026-12-17-ds-cut-sensitivity/mixtures.json OUT.json
"""
import json, sys
import numpy as np
from scipy.special import gammaln, logsumexp

J = 7600
j = np.arange(J + 1)
# log of [x^j] I0(x): nonzero for even j, = 1/(4^m (m!)^2), j = 2m
l1 = np.full(J + 1, -np.inf)
m = j[::2] // 2
l1[::2] = -m * np.log(4) - 2 * gammaln(m + 1)

def logconv(a, b):
    out = np.full(J + 1, -np.inf)
    for s in range(J + 1):
        out[s] = logsumexp(a[:s + 1] + b[s::-1])
    return out

LP = {1: l1}
for n in (2, 3, 4):
    LP[n] = logconv(LP[n - 1], l1)
# log P_n(j) = log(j!) + log [x^j] I0^n - j log n
logP = {n: gammaln(j + 1) + LP[n] - j * np.log(n) for n in LP}

def lazy(n, N, q):
    i = np.arange(N + 1)
    lb = gammaln(N + 1) - gammaln(i + 1) - gammaln(N - i + 1) + i * np.log(q) + (N - i) * np.log1p(-q)
    return logsumexp(lb + logP[n][:N + 1])

def logdens(comp, s):
    terms = []
    for n, y, w in comp:
        if n == 0:
            terms.append(np.log(w) - 2 * np.log(s)); continue
        rate = np.exp(y); k = max(1, int(np.ceil(rate / 0.5 - 1e-9))); q = rate / k
        N = k * s
        assert N <= J, (N, n, y)
        terms.append(np.log(w) + (-2 + n / 2) * np.log(s) + n / 2 * np.log(2 * np.pi * rate / n) + lazy(n, N, q))
    return logsumexp(terms)

def D(comp, s):
    h = 1 if s < 4 else 2
    return -2 * (logdens(comp, s + h) - logdens(comp, s - h)) / np.log((s + h) / (s - h))

if __name__ == "__main__":
    rows = json.load(open(sys.argv[1]))
    out = []
    for r in rows:
        if not r.get("components"): continue
        comp = r["components"]
        d = {s: D(comp, s) for s in (2, 3, 10, 20, 40, 60, 100, 200, 400)}
        dev = max(abs(d[s] - r["D"][str(s)]) for s in d)
        out.append(dict(case=r["case"], limit=r["limit"], kind=r["kind"], D=d, maxdev=dev))
        print(r["case"], r["limit"], r["kind"], round(d[2], 4), round(d[3], 4), "maxdev vs PR", f"{dev:.2e}", flush=True)
    json.dump(out, open(sys.argv[2], "w"), indent=1)
