# Regenerate randomly chosen rows from scratch using the frozen sampler (eff1a83) and compare
# every stored q_t exactly. Row choice: rng seed 20261209, among ok rows with wall_s < 60.
import json,glob,sys,math,random,time
sys.path.insert(0, sys.argv[2]+"/src")
from emergence_lab import uipt_peeling as U
CAPS=dict(max_vertices=200000,max_total_peel_steps=1000000)
rows=[]
for f in sorted(glob.glob(sys.argv[1]+"/chunk_*.json")):
    c=json.load(open(f))
    for r in c["rows"]:
        if r["outcome"]=="ok" and r["wall_s"]<60: rows.append((c["arm"],r))
rng=random.Random(20261209)
pick=[x for x in rows if x[0]=="lazy16"]; pick20=[x for x in rows if x[0]=="lazy20"]
sel=rng.sample(pick,8)+rng.sample(pick20,6)
R={"lazy16":16,"lazy20":20}
for arm,r in sel:
    t=time.time(); s=U.sample_uipt_neighborhood(R[arm], r["seed"], fill="lazy", **CAPS)
    q=s.even_returns(range(1,15))
    okq=all(float(q[t_])==r[f"q_{t_}"] for t_ in range(1,15))
    okn=len(s.distances)==r["n_vertices"]
    print(arm,r["i"],r["seed"],"q exact" if okq else "Q MISMATCH","n ok" if okn else "N MISMATCH",round(time.time()-t,1),flush=True)
