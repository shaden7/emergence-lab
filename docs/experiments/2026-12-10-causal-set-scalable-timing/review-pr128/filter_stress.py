import numpy as np
from fractions import Fraction
from emergence_lab.causal_set_scalable import minkowski_slab_relation_packed
g = np.random.default_rng(np.random.SeedSequence([20261210, 37, 2, 7100]))
bad = 0; tot = 0; fb = 0
for scale_exp in [-440, -200, -30, 0, 30, 200, 440]:
    for trial in range(40):
        n = 40
        base = g.uniform(-1, 1, (n, 3)) * 2.0**scale_exp
        # make many pairs near-null relative to point 0..: perturb t along cone of a random anchor
        anchor = base[0].copy()
        for k in range(1, n):
            dx, dy = base[k, 1] - anchor[1], base[k, 2] - anchor[2]
            r = np.hypot(dx, dy)
            t = anchor[0] + r
            for _ in range(g.integers(-4, 5)):
                t = np.nextafter(t, np.inf if _ >= 0 else -np.inf)
            t = t + g.integers(-3, 4) * np.spacing(t)
            base[k, 0] = t
        rel = minkowski_slab_relation_packed(base).to_dense(); fb += minkowski_slab_relation_packed(base).exact_fallback_pairs
        F = [[Fraction(float(v)) for v in row] for row in base]
        for i in range(n):
            for j in range(n):
                DT = F[j][0]-F[i][0]; DX = F[j][1]-F[i][1]; DY = F[j][2]-F[i][2]
                ex = DT > 0 and DT*DT > DX*DX + DY*DY
                tot += 1; bad += (ex != rel[i, j])
print({"pairs": tot, "mismatches": bad, "exact_fallbacks": fb})
