"""Independent re-derivation for the PR #123 later-pass review (does not import the frozen script).
ds_s is recomputed from the stored q_t (not read from ds_* fields); Welch/TOST use hand-written
formulas with the Student-t CDF from scipy.special.stdtr; plus an exact-label permutation test."""
import json,glob,sys,math
import numpy as np
from scipy.special import stdtr, stdtrit
D=sys.argv[1]
C={"lazy16":[],"lazy20":[]}; maxdev=0.0
for f in sorted(glob.glob(D+"/chunk_*.json")):
    c=json.load(open(f))
    for r in c["rows"]:
        if r["outcome"]!="ok": continue
        ds=[-2*math.log2(r[f"q_{2*s}"]/r[f"q_{s}"]) for s in range(1,8)]
        maxdev=max(maxdev,max(abs(ds[s-1]-r[f"ds_{s}"]) for s in range(1,8)))
        C[c["arm"]].append(sum(ds[1:7])/6)
a=np.array(C["lazy20"]); b=np.array(C["lazy16"])
print("max |ds recomputed - stored|", maxdev); print("N", len(a), len(b))
va,vb=a.var(ddof=1)/len(a), b.var(ddof=1)/len(b); se=math.sqrt(va+vb)
df=(va+vb)**2/(va**2/(len(a)-1)+vb**2/(len(b)-1)); d=a.mean()-b.mean(); t=d/se
p2=2*stdtr(df,-abs(t)); D_=0.10
pl=1-stdtr(df,(d+D_)/se); pu=stdtr(df,(d-D_)/se)
q95=stdtrit(df,0.95); q995=stdtrit(df,0.995)
print(f"d={d:.6f} se={se:.6f} t={t:.4f} df={df:.1f} p={p2:.4f}")
print(f"90% CI [{d-q95*se:.4f},{d+q95*se:.4f}]  99% CI [{d-q995*se:.4f},{d+q995*se:.4f}]")
print(f"TOST p_lower={pl:.3e} p_upper={pu:.3e}")
verdict="BIAS_DETECTED" if p2<0.01 else ("EQUIVALENT" if max(pl,pu)<0.05 else "INCONCLUSIVE")
print("verdict (independent):",verdict)
rng=np.random.default_rng(909); z=np.concatenate([a,b]); n=len(a); B=20000; cnt=0
for _ in range(B):
    p=rng.permutation(z); cnt+= abs(p[:n].mean()-p[n:].mean())>=abs(d)
print("permutation p (B=20000):",(cnt+1)/(B+1))
# robustness: trimmed means and median difference, descriptive
from scipy.stats import trim_mean
print("10% trimmed-mean diff:", trim_mean(a,0.1)-trim_mean(b,0.1), " median diff:", np.median(a)-np.median(b))
# sensitivity: treat the 1 capped lazy20 row as worst-case extreme (min or max of pooled C)
for fill in (z.min(), z.max()):
    a2=np.append(a,fill); va2=a2.var(ddof=1)/len(a2); se2=math.sqrt(va2+vb); d2=a2.mean()-b.mean()
    print(f"cap imputed {fill:.3f}: d={d2:.4f}, 90% CI [{d2-q95*se2:.4f},{d2+q95*se2:.4f}]")
