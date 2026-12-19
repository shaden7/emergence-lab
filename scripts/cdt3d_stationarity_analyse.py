# Provenance copy (2026-12-19 live run, docs/experiments/2026-12-19-3d-cdt-stationarity). Run from the directory that holds run/N<N>/ written by scripts/cdt3d_stationarity_drive.sh.
import sys, json, numpy as np, re, glob
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1] / "src"))
from emergence_lab.stats import autocorrelation_diagnostics as acd
from emergence_lab.cdt3d_spectral import bh_bulk_slabs
def series(N):
    d=f"run/N{N}"
    n3=[];n31=[];k3=[]
    for line in open(f"{d}/sweeps.log"):
        m=re.search(r"size: (\d+)\s+tetras31:\s+(\d+) k3: ([\d.]+)",line)
        n3.append(int(m[1]));n31.append(int(m[2]));k3.append(float(m[3]))
    prof=np.loadtxt(f"{d}/out/volume_profile-N{N}.dat",ndmin=2)
    m=min(len(n3),len(prof))
    prof=prof[:m]
    vmax=prof.max(1); ext=np.array([bh_bulk_slabs(p.astype(int),20).sum() if (p>=20).any() else 0 for p in prof])
    return dict(ratio=np.array(n31[:m])/np.array(n3[:m]), n3=np.array(n3[:m],float), k3=np.array(k3[:m]), vmax=vmax, extent=ext.astype(float))
def test(x):
    h=x[len(x)//2:]; q=len(h)//2; a,b=h[:q],h[q:]
    da,db,dh=acd(a),acd(b),acd(h)
    if None in (da["stderr"],db["stderr"],dh["tau_int"]): return dict(pass_=False,why="undefined")
    z=abs(a.mean()-b.mean())/np.hypot(da["stderr"],db["stderr"])
    ok=z<2 and len(h)>=20*dh["tau_int"]
    return dict(pass_=bool(ok),z=round(float(z),2),tau=round(dh["tau_int"],1),nret=len(h),mQ3=float(a.mean()),mQ4=float(b.mean()))
if __name__=="__main__":
    out={}
    for N in sys.argv[1:]:
        s=series(int(N)); out[N]={"sweeps":len(s["n3"])}
        for k in ("ratio","vmax","extent","k3","n3"): out[N][k]=test(s[k])
    print(json.dumps(out,indent=1))
