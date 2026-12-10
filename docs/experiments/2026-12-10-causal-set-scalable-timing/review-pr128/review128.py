"""Later-pass review checks for PR #128 (independent of the PR's test file).

Namespace: SeedSequence([20261210, 37, 2, 7000 + k, rep]) - reviewer engineering seeds,
disjoint from the PR's [.., case, rep] (case<5) and timing [.., 999, ..] namespaces.
"""
import json
import sys
import time
from fractions import Fraction

import numpy as np

from emergence_lab.causal_set_scalable import (
    minimal_antichain_packed, minimum_common_future_witnesses_packed,
    minkowski_slab_relation_packed, poisson_sprinkle_minkowski_slab_scalable,
    side_boundary_censor_mask_packed, suspended_volumes_packed,
)
from emergence_lab.causal_set_slab import (
    minkowski_slab_causal_relation, poisson_sprinkle_minkowski_slab, side_boundary_censor_mask,
)
from emergence_lab.causal_set_spatial import (
    minimal_antichain, minimum_common_future_witnesses, suspended_volumes,
)

out = {}


def rng(k, rep):
    return np.random.default_rng(np.random.SeedSequence([20261210, 37, 2, 7000 + k, rep]))


# --- independent reference implementation (reviewer code, does not import the module) ---
def ref_relation(p, loose=1e-6):
    """Float relation; pairs with |q| <= loose*S recomputed exactly (looser, different filter)."""
    t, x, y = p[:, 0], p[:, 1], p[:, 2]
    dt = t[None, :] - t[:, None]
    dx = x[None, :] - x[:, None]
    dy = y[None, :] - y[:, None]
    q = dt * dt - dx * dx - dy * dy
    S = dt * dt + dx * dx + dy * dy
    R = (dt > 0) & (q > 0)
    unc = (dt > 0) & (np.abs(q) <= loose * S)
    nexact = 0
    for i, j in zip(*np.nonzero(unc)):
        a = [Fraction(float(v)) for v in p[i]]
        b = [Fraction(float(v)) for v in p[j]]
        DT, DX, DY = b[0] - a[0], b[1] - a[1], b[2] - a[2]
        R[i, j] = DT > 0 and DT * DT > DX * DX + DY * DY
        nexact += 1
    return R, nexact


def ref_objects(p, T, Lx, Ly):
    R, nexact = ref_relation(p)
    n = len(p)
    minimal = ~R.any(axis=0)
    A = np.flatnonzero(minimal)
    futA = R[A].any(axis=0)
    vol = (R[futA].astype(np.int64)).sum(axis=0)
    # exact side safety
    hx, hy = Fraction(Lx) / 2, Fraction(Ly) / 2
    safe = np.array([
        min(Fraction(float(r[1])) + hx, hx - Fraction(float(r[1])),
            Fraction(float(r[2])) + hy, hy - Fraction(float(r[2]))) >= Fraction(float(r[0]))
        for r in p])
    return R, A, vol, safe, nexact


def ref_witness(R, vol, p_, q_):
    common = R[p_] & R[q_]
    if not common.any():
        return ()
    m = vol[common].min()
    return tuple(int(c) for c in np.flatnonzero(common & (vol == m)))


# 1) Oracle equality on fresh seeds at N<=256, including NON-SQUARE slabs (untested in PR)
cases = [(2.0, 9.5, 9.5), (3.0, 7.75, 7.75), (4.5, 6.25, 6.25), (2.5, 12.0, 6.0), (3.5, 5.0, 11.0), (1.5, 16.0, 8.0)]
n_eq = 0
for k, (T, Lx, Ly) in enumerate(cases):
    for rep in range(8):
        p1 = poisson_sprinkle_minkowski_slab(rng(k, rep), density=1.0, time_extent=T, x_extent=Lx, y_extent=Ly)
        p2 = poisson_sprinkle_minkowski_slab_scalable(rng(k, rep), density=1.0, time_extent=T, x_extent=Lx, y_extent=Ly)
        assert np.array_equal(p1, p2)
        d = minkowski_slab_causal_relation(p1)
        pk = minkowski_slab_relation_packed(p1)
        assert np.array_equal(pk.to_dense(), d)
        a = minimal_antichain(d); ap = minimal_antichain_packed(pk)
        assert np.array_equal(a, ap)
        assert np.array_equal(suspended_volumes(d, a), suspended_volumes_packed(pk, ap))
        w = minimum_common_future_witnesses(d, a); wp = minimum_common_future_witnesses_packed(pk, ap)
        assert w == wp
        m = side_boundary_censor_mask(p1, d, a, time_extent=T, x_extent=Lx, y_extent=Ly)
        mp = side_boundary_censor_mask_packed(p1, pk, ap, time_extent=T, x_extent=Lx, y_extent=Ly)
        assert np.array_equal(m, mp)
        n_eq += 1
out["oracle_equality_fresh_seeds"] = {"sprinklings": n_eq, "cases": cases, "reps": 8, "result": "all equal"}
print("oracle equality:", n_eq, flush=True)

# 2) Independent reimplementation above the oracle cap (N ~ 1e3 all pairs; N ~ 3e3 sampled pairs)
big = []
for k, (T, Lx, Ly, npairs) in enumerate([(3.5, 17.0, 17.0, None), (3.5, 24.0, 12.0, None), (3.5, 29.25, 29.25, 4000)]):
    for rep in range(2):
        p = poisson_sprinkle_minkowski_slab_scalable(rng(10 + k, rep), density=1.0, time_extent=T, x_extent=Lx, y_extent=Ly)
        t0 = time.perf_counter()
        R, A, vol, safe, nexact = ref_objects(p, T, Lx, Ly)
        pk = minkowski_slab_relation_packed(p)
        assert np.array_equal(pk.to_dense(), R)
        ap = minimal_antichain_packed(pk)
        assert np.array_equal(ap, A)
        vp = suspended_volumes_packed(pk, ap)
        assert np.array_equal(vp, vol)
        if npairs is None:
            pairs = [(int(A[i]), int(A[j])) for i in range(len(A)) for j in range(i + 1, len(A))]
            wp = minimum_common_future_witnesses_packed(pk, ap, volumes=vp)
        else:
            g = rng(90 + k, rep)
            ii = g.integers(0, len(A), size=(npairs, 2))
            ii = ii[ii[:, 0] != ii[:, 1]]
            pairs = sorted({(int(min(A[i], A[j])), int(max(A[i], A[j]))) for i, j in ii})
            # pass pairs in reversed order to exercise normalization
            wp = minimum_common_future_witnesses_packed(pk, ap, pairs=[(q, p_) for p_, q in pairs], volumes=vp)
        assert set(wp) == set(pairs)
        nties = 0; nempty = 0
        for pr in pairs:
            ref = ref_witness(R, vol, *pr)
            assert wp[pr] == ref, pr
            nties += len(ref) > 1; nempty += len(ref) == 0
        mp = side_boundary_censor_mask_packed(p, pk, ap, time_extent=T, x_extent=Lx, y_extent=Ly, witnesses=wp)
        pos = {int(v): i for i, v in enumerate(A)}
        mref = np.eye(len(A), dtype=bool)
        for pr in pairs:
            w = ref_witness(R, vol, *pr)
            if w and safe[list(w)].any():
                mref[pos[pr[0]], pos[pr[1]]] = mref[pos[pr[1]], pos[pr[0]]] = True
        assert np.array_equal(mp, mref)
        row = {"T": T, "Lx": Lx, "Ly": Ly, "rep": rep, "N": len(p), "n_A": len(A), "pairs_checked": len(pairs),
               "pairs_with_ties": nties, "pairs_no_common_future": nempty,
               "ref_exact_rechecks": nexact, "packed_exact_fallbacks": pk.exact_fallback_pairs,
               "wall_s": round(time.perf_counter() - t0, 1)}
        big.append(row); print(row, flush=True)
out["independent_reimplementation_above_cap"] = big

# 3) Reproduce timing.json counts (N, n_A, pairs, fallbacks) - counts only
T = 3.5
SIZES = [(1000, 17.0), (3000, 29.25), (10000, 53.5)]
timing = json.load(open(sys.argv[1]))
repro = []
for si, (nominal, L) in enumerate(SIZES):
    for rep in range(2):
        g = np.random.default_rng(np.random.SeedSequence([20261210, 37, 2, 999, si, rep]))
        p = poisson_sprinkle_minkowski_slab_scalable(g, density=1.0, time_extent=T, x_extent=L, y_extent=L)
        pk = minkowski_slab_relation_packed(p)
        a = minimal_antichain_packed(pk)
        row = {"nominal_N": nominal, "rep": rep, "N": len(p), "n_A": int(a.size),
               "pairs": int(a.size * (a.size - 1) // 2), "exact_fallback_pairs": pk.exact_fallback_pairs}
        rec = [r for r in timing if r["nominal_N"] == nominal and r["rep"] == rep][0]
        row["match"] = all(rec[k] == row[k] for k in ("N", "n_A", "pairs", "exact_fallback_pairs"))
        repro.append(row); print(row, flush=True)
out["timing_counts_reproduction"] = repro
json.dump(out, open(sys.argv[2], "w"), indent=1)
