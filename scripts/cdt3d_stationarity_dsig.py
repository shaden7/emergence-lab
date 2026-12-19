# Provenance copy (2026-12-19 live run, docs/experiments/2026-12-19-3d-cdt-stationarity). Run from the directory that holds run/N<N>/ written by scripts/cdt3d_stationarity_drive.sh.
import sys, json, glob, numpy as np
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1] / "src"))
from emergence_lab.cdt3d_spectral import read_cdt3d_geometry, averaged_return_probability, spectral_dimension_curve
N=sys.argv[1]; files=sorted(glob.glob(f"run/N{N}/geoms/c*.cdt"))
res=[]
for f in files:
    g=read_cdt3d_geometry(f)
    try:
        p,_=averaged_return_probability(g,n_starts=10,sigma_max=61,seed=7,stem_rule="bh",boundary="stay")
        d=spectral_dimension_curve(p,[20,60]); res.append([f[-10:-4],g.n3,d[20],d[60]]); print(len(res),flush=True)
    except ValueError as e: res.append([f[-10:-4],g.n3,None,None])
json.dump(res,open(f"run/ds-N{N}.json","w"))
print(N,len(res))
