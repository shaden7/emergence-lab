"""Non-gated Type-II UIPT feasibility pilot for Issue #37 (protocol frozen before any seed is drawn).

FROZEN before execution; see docs/ISSUE37_UIPT_NONGATED_PILOT_PROTOCOL_20261209.md ("protocol").
This is a NON-GATED, NON-CONFIRMATORY pilot (design memo docs/ISSUE37_CALIBRATION_POWER_DESIGN_20261128.md
§4.1, gate 5). It estimates nuisance quantities, window admissibility and cost. It gives no verdict on
Issue #37 and its seeds and values must never enter a target inventory.

Sampler: frozen `uipt_peeling.py` (sha256 58c82f59...), fill="lazy", R_sample = 20, caps as PRs #122/#123.
Namespace: k = 70 (seed = 70*10**12 + 20*10**6 + i), N = 200 maps, 20 chunks of 10.
Per map (canonical oriented-root-edge root, one root per map): closed ball sizes B(0..20),
  even returns q_t = P^(2t)(root, root) for t = 1..18 (exact half-kernel identity, no walker noise),
  root degree, vertex count, peel-step counts, wall time. Chunk records carry ru_maxrss.
Derived per map: dH(r) = log2(B(2r)/B(r)), r = 1..10; ds(s) = -2 log2(q_2s/q_s), s = 1..9.
Grids: primary r <= 8, s <= 7 (R_pair = 16, reference-checked shells); extension r <= 10, s <= 9 (B9).
Window pairs: UV = {a..b}, IR = {c..d}, contiguous, each of length >= 2, b < c. Contrast per map
  Delta = mean_UV d - mean_IR d (negative = lower effective dimension in the UV window).
IR admissibility (frozen): drift D_IR = mean(upper half of IR) - mean(lower half of IR) (halves of
  floor(L/2) points; the middle point of an odd window is excluded); the 95 % whole-map percentile
  bootstrap CI of the across-map mean of D_IR must lie inside [-TAU, +TAU], TAU = 0.2.
Control family for delta (open decision D1, settled in the protocol): exact deterministic planar
  lattices (triangular, square, honeycomb), evaluated through the SAME estimator code
  (ball BFS and spectral_dimension.graph_even_returns), giving delta_lat(W) = max(0, max_lattice -Delta);
  plus the sampler-resolution floor RHO = 0.10 (ds units; adopted by convention for dH, see protocol).
Outcome (frozen): per channel, a grid is FEASIBLE if at least one window pair is IR-admissible;
  a channel with no admissible pair on either grid is "UNDECIDABLE under available resources" (memo §2).
  Pilot status INCOMPLETE if any chunk is missing; SIZE_SELECTED if more than 5 % of maps capped.

Usage:
  python scripts/uipt_nongated_pilot.py controls <out_json>
  python scripts/uipt_nongated_pilot.py run <chunk_dir> <worker> <n_workers> <budget_s>
  python scripts/uipt_nongated_pilot.py status <chunk_dir>
  python scripts/uipt_nongated_pilot.py analyze <chunk_dir> <controls_json> <out_json>
`run` prints only chunk ids, wall time and cap counts. `analyze` refuses to compute any statistic
before all 20 chunks exist (no peeking, no optional stopping).
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import platform
import resource
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from scipy import stats

from emergence_lab import uipt_peeling as U
from emergence_lab.dimension_d1 import Graph, _from_edges
from emergence_lab.spectral_dimension import graph_even_returns

_HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------- frozen design
K = 70
BASE = K * 10**12
RADIUS = 20
FILL = "lazy"
N = 200
CHUNK = 10
N_CHUNKS = N // CHUNK
CAPS = {"max_vertices": 200_000, "max_total_peel_steps": 1_000_000}  # as PRs #122 / #123
R_MAX, S_MAX = 10, 9                     # extension grid (R_sample = max(2*10, 2*9+1) = 20)
T_MAX = 2 * S_MAX                        # q_t for t <= 18 (< RADIUS)
GRIDS = {
    "primary": {"H": list(range(1, 9)), "s": list(range(1, 8))},     # R_pair = 16
    "extension": {"H": list(range(1, 11)), "s": list(range(1, 10))},  # R_pair = 20
}
MIN_LEN = 2
TAU = 0.2
TAU_SENSITIVITY = (0.1, 0.4)
RHO = {"H": 0.10, "s": 0.10}
B_BOOT = 2000
BOOT_SEED = 20261209_70
SIZE_SELECTED_FRACTION = 0.05
LATTICES = ("triangular", "square", "honeycomb")
LATTICE_PATCH_RADIUS = RADIUS + 2


def seed_for(i: int) -> int:
    return BASE + RADIUS * 10**6 + i


def chunk_path(chunk_dir: Path, c: int) -> Path:
    return Path(chunk_dir) / f"chunk_{c:02d}.json"


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def frozen_hashes() -> dict:
    return {"script_sha256": _sha(Path(__file__).resolve()), "sampler_sha256": _sha(Path(U.__file__))}


# ---------------------------------------------------------------- per-map observables

def map_observables(sample) -> dict:
    """Raw per-map observables; requires an exposed radius >= 2*R_MAX and > T_MAX."""
    balls = [sample.ball_size(r) for r in range(0, 2 * R_MAX + 1)]
    q = sample.even_returns(range(1, T_MAX + 1))
    return {"B": balls, "q": [float(q[t]) for t in range(1, T_MAX + 1)],
            "deg_root": int(sample.graph.degrees[sample.root])}


def curves(B, q) -> tuple[np.ndarray, np.ndarray]:
    """dH(r), r = 1..R_MAX and ds(s), s = 1..S_MAX from B(0..2R_MAX) and q_1..q_T_MAX."""
    B = np.asarray(B, float)
    q = np.asarray(q, float)
    dh = np.array([math.log2(B[2 * r] / B[r]) for r in range(1, R_MAX + 1)])
    ds = np.array([-2.0 * math.log2(q[2 * s - 1] / q[s - 1]) for s in range(1, S_MAX + 1)])
    return dh, ds


# ---------------------------------------------------------------- deterministic lattice controls

_NEIGHBOURS = {
    "square": [(1, 0), (-1, 0), (0, 1), (0, -1)],
    "triangular": [(1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)],
}


def lattice_patch(kind: str, patch_radius: int = LATTICE_PATCH_RADIUS) -> tuple[Graph, int]:
    """Induced subgraph of the infinite lattice on the graph ball of radius patch_radius about the
    origin. Every vertex at distance < patch_radius has its full lattice degree."""
    L = 2 * patch_radius + 2
    side = 2 * L + 1
    idx = lambda i, j: (i + L) * side + (j + L)  # noqa: E731
    us, vs = [], []
    for i in range(-L, L + 1):
        for j in range(-L, L + 1):
            if kind == "honeycomb":   # brick-wall representation; vertical bond when i + j even
                nb = [(1, 0), (-1, 0)] + ([(0, 1)] if (i + j) % 2 == 0 else [(0, -1)])
            else:
                nb = _NEIGHBOURS[kind]
            for di, dj in nb:
                a, b = i + di, j + dj
                if -L <= a <= L and -L <= b <= L:
                    us.append(idx(i, j))
                    vs.append(idx(a, b))
    big = _from_edges(side * side, np.array(us), np.array(vs))
    dist = _bfs(big, idx(0, 0))
    keep = np.flatnonzero((dist >= 0) & (dist <= patch_radius))
    relabel = -np.ones(big.n, np.int64)
    relabel[keep] = np.arange(keep.size)
    eu, ev = [], []
    for v in keep:
        for w in big.indices[big.indptr[v]:big.indptr[v + 1]]:
            if relabel[w] >= 0 and v < w:
                eu.append(relabel[v])
                ev.append(relabel[w])
    g = _from_edges(keep.size, np.array(eu), np.array(ev))
    return g, int(relabel[idx(0, 0)])


def _bfs(g: Graph, src: int) -> np.ndarray:
    dist = -np.ones(g.n, np.int64)
    dist[src] = 0
    frontier = [src]
    d = 0
    while frontier:
        d += 1
        nxt = []
        for v in frontier:
            for w in g.indices[g.indptr[v]:g.indptr[v + 1]]:
                if dist[w] < 0:
                    dist[w] = d
                    nxt.append(int(w))
        frontier = nxt
    return dist


def lattice_curves(kind: str) -> dict:
    g, o = lattice_patch(kind)
    dist = _bfs(g, o)
    B = [int(np.count_nonzero(dist <= r)) for r in range(0, 2 * R_MAX + 1)]
    q = graph_even_returns(g, o, range(1, T_MAX + 1))
    dh, ds = curves(B, [q[t] for t in range(1, T_MAX + 1)])
    return {"B": B, "q": [float(q[t]) for t in range(1, T_MAX + 1)],
            "dH": dh.tolist(), "ds": ds.tolist(), "n_patch": int(g.n),
            "deg_origin": int(g.degrees[o])}


def controls(out_json: str) -> dict:
    res = {"lattices": {k: lattice_curves(k) for k in LATTICES}, **frozen_hashes(),
           "python": sys.version.split()[0], "numpy": np.__version__}
    Path(out_json).write_text(json.dumps(res, indent=1, sort_keys=True))
    return res


# ---------------------------------------------------------------- execution

def run_chunk(c: int, radius: int = RADIUS, seed_fn=seed_for) -> dict:
    rows = []
    for i in range(c * CHUNK, (c + 1) * CHUNK):
        seed = seed_fn(i)
        t, cpu = time.time(), time.process_time()
        try:
            s = U.sample_uipt_neighborhood(radius, seed, fill=FILL, **CAPS)
            obs = map_observables(s)
            rows.append({"i": i, "seed": seed, "outcome": "ok", "wall_s": round(time.time() - t, 3),
                         "cpu_s": round(time.process_time() - cpu, 3),
                         "n_vertices": int(s.n_vertices), "total_peel_steps": int(s.total_peel_steps),
                         "free_fill_steps": int(s.free_fill_steps), **obs})
        except U.UIPTSamplingLimitError as exc:
            rows.append({"i": i, "seed": seed, "outcome": "cap", "wall_s": round(time.time() - t, 3),
                         "cpu_s": round(time.process_time() - cpu, 3), "error": str(exc)})
    return {
        "chunk": c, "rows": rows, **frozen_hashes(), "radius": radius,
        "ru_maxrss_kib": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),
        "git_head": subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True,
                                   cwd=_HERE).stdout.strip(),
        "python": sys.version.split()[0], "numpy": np.__version__, "platform": platform.platform(),
        "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }


def run(chunk_dir: str, worker: int, n_workers: int, budget_s: float) -> None:
    d = Path(chunk_dir)
    d.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    for c in range(N_CHUNKS):
        if c % n_workers != worker or chunk_path(d, c).exists():
            continue
        if time.time() - t0 >= budget_s:
            break
        t = time.time()
        rec = run_chunk(c)
        tmp = chunk_path(d, c).with_suffix(f".tmp{os.getpid()}")
        tmp.write_text(json.dumps(rec, sort_keys=True))
        os.replace(tmp, chunk_path(d, c))
        caps = sum(r["outcome"] != "ok" for r in rec["rows"])
        print(json.dumps({"chunk": c, "wall_s": round(time.time() - t, 1), "caps": caps}), flush=True)


def status(chunk_dir: str) -> dict:
    done = [c for c in range(N_CHUNKS) if chunk_path(Path(chunk_dir), c).exists()]
    return {"done": len(done), "total": N_CHUNKS, "chunks": done}


def load_chunks(chunk_dir: str) -> list[dict]:
    ref = frozen_hashes()
    out = []
    for c in range(N_CHUNKS):
        p = chunk_path(Path(chunk_dir), c)
        if not p.exists():
            raise FileNotFoundError(p)
        rec = json.loads(p.read_text())
        for k, v in ref.items():
            if rec[k] != v:
                raise ValueError(f"{p.name}: {k} differs from the frozen code")
        if rec["chunk"] != c or rec["radius"] != RADIUS:
            raise ValueError(f"{p.name}: label mismatch")
        if [r["i"] for r in rec["rows"]] != list(range(c * CHUNK, (c + 1) * CHUNK)):
            raise ValueError(f"{p.name}: rows incomplete")
        if any(r["seed"] != seed_for(r["i"]) for r in rec["rows"]):
            raise ValueError(f"{p.name}: seed mismatch")
        out.append(rec)
    return out


# ---------------------------------------------------------------- statistics (frozen)

def window_pairs(grid: list[int]) -> list[tuple[tuple[int, int], tuple[int, int]]]:
    """All (UV, IR) pairs of contiguous windows (inclusive bounds), each of length >= MIN_LEN,
    UV strictly below IR."""
    lo, hi = grid[0], grid[-1]
    pairs = []
    for a in range(lo, hi + 1):
        for b in range(a + MIN_LEN - 1, hi + 1):
            for c in range(b + 1, hi + 1):
                for d in range(c + MIN_LEN - 1, hi + 1):
                    pairs.append(((a, b), (c, d)))
    return pairs


def _win_mean(curve: np.ndarray, w: tuple[int, int]) -> np.ndarray:
    """Mean over scale points w[0]..w[1] (1-based) of curve[..., point-1]."""
    return curve[..., w[0] - 1:w[1]].mean(axis=-1)


def contrast(curve: np.ndarray, uv, ir) -> np.ndarray:
    return _win_mean(curve, uv) - _win_mean(curve, ir)


def ir_drift(curve: np.ndarray, ir) -> np.ndarray:
    c, d = ir
    h = (d - c + 1) // 2
    return _win_mean(curve, (d - h + 1, d)) - _win_mean(curve, (c, c + h - 1))


def boot_indices(n: int) -> np.ndarray:
    return np.random.default_rng(BOOT_SEED).integers(0, n, size=(B_BOOT, n))


def sigma_upper(x: np.ndarray, idx: np.ndarray) -> dict:
    n = len(x)
    sd = float(x.std(ddof=1))
    chi2_u = float(sd * math.sqrt((n - 1) / stats.chi2.ppf(0.05, n - 1)))
    boot_sd = x[idx].std(axis=1, ddof=1)
    boot_u = float(np.quantile(boot_sd, 0.95))
    return {"sd": sd, "sigma_U_chi2_95": chi2_u, "sigma_U_boot_95": boot_u,
            "sigma_U": max(chi2_u, boot_u)}


def window_summary(curve: np.ndarray, uv, ir, idx: np.ndarray, lat: dict, chan: str) -> dict:
    x = contrast(curve, uv, ir)
    n = len(x)
    mean = float(x.mean())
    loo = (x.sum() - x) / (n - 1) - mean
    drift = ir_drift(curve, ir)
    dboot = drift[idx].mean(axis=1)
    dci = [float(np.quantile(dboot, 0.025)), float(np.quantile(dboot, 0.975))]
    lat_delta = {k: float(contrast(np.asarray(v[chan]), uv, ir))
                 for k, v in lat.items()}
    delta_lat = max(0.0, max(-v for v in lat_delta.values()))
    rho = RHO["s" if chan == "ds" else "H"]
    return {
        "uv": list(uv), "ir": list(ir), "n": n, "mean": mean, "se": float(x.std(ddof=1) / math.sqrt(n)),
        "skew": float(stats.skew(x)), **sigma_upper(x, idx),
        "loo_max_abs_shift": float(np.abs(loo).max()), "loo_argmax_i": int(np.abs(loo).argmax()),
        "ir_drift_mean": float(drift.mean()), "ir_drift_ci95": dci,
        "admissible": bool(-TAU <= dci[0] and dci[1] <= TAU),
        "admissible_tau_sensitivity": {str(t): bool(-t <= dci[0] and dci[1] <= t) for t in TAU_SENSITIVITY},
        "lattice_contrast": lat_delta, "delta_lat": delta_lat, "rho": rho,
        "delta_candidate": max(delta_lat, rho),
    }


def analyze_rows(rows: list[dict], lat: dict) -> dict:
    ok = [r for r in rows if r["outcome"] == "ok"]
    dh = np.array([curves(r["B"], r["q"])[0] for r in ok])
    ds = np.array([curves(r["B"], r["q"])[1] for r in ok])
    idx = boot_indices(len(ok))
    out = {"grids": {}}
    for gname, g in GRIDS.items():
        out["grids"][gname] = {}
        for chan, curve, grid in (("dH", dh, g["H"]), ("ds", ds, g["s"])):
            ws = [window_summary(curve, uv, ir, idx, lat, chan) for uv, ir in window_pairs(grid)]
            n_adm = sum(w["admissible"] for w in ws)
            out["grids"][gname][chan] = {
                "n_pairs": len(ws), "n_admissible": n_adm, "feasible": n_adm > 0,
                "n_admissible_tau_sensitivity": {str(t): sum(w["admissible_tau_sensitivity"][str(t)] for w in ws)
                                                 for t in TAU_SENSITIVITY},
                "windows": ws}
    joint = np.hstack([dh, ds])
    out["curves"] = {"dH_mean": dh.mean(0).tolist(), "dH_sd": dh.std(0, ddof=1).tolist(),
                     "ds_mean": ds.mean(0).tolist(), "ds_sd": ds.std(0, ddof=1).tolist(),
                     "labels": [f"dH_{r}" for r in range(1, R_MAX + 1)] + [f"ds_{s}" for s in range(1, S_MAX + 1)],
                     "cov": np.cov(joint, rowvar=False).tolist(),
                     "corr": np.corrcoef(joint, rowvar=False).tolist()}
    out["channel_outcome"] = {
        chan: ("FEASIBLE" if any(out["grids"][gn][chan]["feasible"] for gn in GRIDS)
               else "UNDECIDABLE_UNDER_AVAILABLE_RESOURCES") for chan in ("dH", "ds")}
    return out


def cost_summary(chunks: list[dict]) -> dict:
    rows = [r for c in chunks for r in c["rows"]]
    wall = np.array([r["wall_s"] for r in rows])
    caps = sum(r["outcome"] != "ok" for r in rows)
    n = len(rows)
    cp_upper = float(stats.beta.ppf(0.95, caps + 1, n - caps)) if caps < n else 1.0
    return {"n_maps": n, "caps": caps, "cap_fraction": caps / n, "cap_cp95_upper": cp_upper,
            "size_selected": caps / n > SIZE_SELECTED_FRACTION,
            "wall_median_s": float(np.median(wall)), "wall_p90_s": float(np.quantile(wall, 0.9)),
            "wall_p99_s": float(np.quantile(wall, 0.99)), "wall_max_s": float(wall.max()),
            "cpu_h": float(sum(r["cpu_s"] for r in rows) / 3600),
            "ru_maxrss_max_mib": max(c["ru_maxrss_kib"] for c in chunks) / 1024,
            "n_vertices_max": max((r["n_vertices"] for r in rows if r["outcome"] == "ok"), default=0)}


def analyze(chunk_dir: str, controls_json: str, out_json: str) -> dict:
    chunks = load_chunks(chunk_dir)  # raises unless all chunks exist and match the frozen code
    ctrl = json.loads(Path(controls_json).read_text())
    if ctrl["script_sha256"] != frozen_hashes()["script_sha256"]:
        raise ValueError("controls were computed with a different script")
    rows = [r for c in chunks for r in c["rows"]]
    cost = cost_summary(chunks)
    res = {"status": "SIZE_SELECTED" if cost["size_selected"] else "COMPLETE", "cost": cost,
           **analyze_rows(rows, ctrl["lattices"]), **frozen_hashes(),
           "per_map": [{k: r[k] for k in ("i", "seed", "outcome", "wall_s", "cpu_s")}
                       | ({"B": r["B"], "q": r["q"], "deg_root": r["deg_root"], "n_vertices": r["n_vertices"]}
                          if r["outcome"] == "ok" else {}) for r in rows]}
    Path(out_json).write_text(json.dumps(res, indent=1, sort_keys=True))
    return res


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "controls":
        r = controls(sys.argv[2])
        print(json.dumps({k: {"dH": [round(x, 4) for x in v["dH"]], "ds": [round(x, 4) for x in v["ds"]]}
                          for k, v in r["lattices"].items()}, indent=1))
    elif cmd == "run":
        run(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]))
    elif cmd == "status":
        print(json.dumps(status(sys.argv[2])))
    elif cmd == "analyze":
        r = analyze(sys.argv[2], sys.argv[3], sys.argv[4])
        print(json.dumps({"status": r["status"], "channel_outcome": r["channel_outcome"], "cost": r["cost"]}))
    else:
        raise SystemExit(__doc__)
