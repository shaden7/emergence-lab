"""Tests for the E7 script and the second E6 post-hoc look (Issue #37 causal-set arm)."""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


e7 = _load("e7_longrange", "scripts/causal_set_e7_longrange.py")
pc = _load("e6_collapse", "scripts/causal_set_e6_posthoc_collapse.py")
e6 = e7.e6
COLLAPSE = ROOT / "docs/experiments/2026-12-14-causal-set-e6-scalefree/posthoc_collapse.json"


def test_geometry_and_private_instance():
    g = e7.arm_geometry("long")
    assert 2 * g["core_half"] == 188 and g["T"] == g["ell"] / 2 + 8 and g["T_a"] == g["ell"] / 2 + 4
    assert abs(e7.SW / (e6.XW * g["ell"]) - e7.WBINS) < 1e-9
    assert (max(e7.K_FAR) + 1) * e7.WBINS <= e6.NX - 1
    assert (max(e7.K_FAR) + 1) * e7.SW < 2 * g["core_half"]
    ref = _load("e6_reference", "scripts/causal_set_e6_scalefree.py")     # frozen E6 config is untouched
    assert ref.NX == 91 and ref.BCLASS_EDGES == (0.75, 1.0, 1.5) and "fit" in ref.ARMS
    assert tuple(pc.K_NEAR) == tuple(e7.K_NEAR) and tuple(pc.K_FAR) == tuple(e7.K_FAR)


def test_frozen_forms_match_committed_posthoc_fit():
    d = json.loads(COLLAPSE.read_text())["forms"]["s>=24.0"]
    for f, (mu, a, q) in e7.FORMS.items():
        assert np.allclose((mu, a, q), (d[f]["mu"], d[f]["a"], d[f]["q"]), rtol=0, atol=2e-6)


def test_toy_matches_reference_pipeline(tmp_path):
    """The private instance gives the same edge set and pair statistics as the frozen E6 module."""
    assert e7.main(["--arm", "toy", "--reps", "1", "--out", str(tmp_path)]) == 0
    z = np.load(tmp_path / "hist_toy_000.npz")
    ref = _load("e6_reference2", "scripts/causal_set_e6_scalefree.py")
    geo = e7.arm_geometry("toy")
    rng = np.random.default_rng(np.random.SeedSequence([20261212, 37, 0, 0]))
    pts = ref.poisson_sprinkle_lean(rng, density=1.0, time_extent=geo["T"], x_extent=geo["L"],
                                    y_extent=geo["L"], max_elements=geo["max_elements"])
    _, arr = ref.measure(pts, geo)
    m = min(ref.NX, e6.NX) - 1
    for k in ("vertex_n", "vertex_hist", "exact_hist", "vertex_hop_hist"):
        w = arr[k].shape[1] if arr[k].ndim == 2 else None         # the hop histogram is wider in E7
        mine = z[k][:m] if w is None else z[k][:m, :w]
        assert z[k].sum() > 0 and np.array_equal(mine, arr[k][:m]) and mine.sum() == z[k][:m].sum()


def test_hop_cap_covers_long_paths_and_leaves_e4_untouched():
    """Probe 49466615600 stopped on E4's cap of 64 hops. A 100-hop chain passes here and still fails in E6."""
    xy = np.column_stack([np.arange(101) * 1.5, np.zeros(101)])
    i = np.arange(100)
    ids = np.arange(101)
    grid = e6.graph_from_edges(101, i, i + 1, np.full(100, 1.6))
    res = e6.path_hists(grid, ids, xy, 16.0, True)
    assert res["hop_hist"].sum() == 101 * 100 // 2 and res["hop_hist"][:, 100].sum() == 1
    ref = _load("e6_reference3", "scripts/causal_set_e6_scalefree.py")
    assert ref.e4.MAX_HOPS == 64
    with pytest.raises(AssertionError, match="MAX_HOPS"):
        ref.path_hists(ref.graph_from_edges(101, i, i + 1, np.full(100, 1.6)), ids, xy, 16.0, True)
    # longest source-to-element distance, at half the observed mean hop length, stays under the cap
    g = e7.arm_geometry("long")
    assert 2 ** 0.5 * (g["core_half"] + g["L"] / 2) / 2.25 < e6.e4.MAX_HOPS


def test_science_namespace_locked_and_timing_redacted(tmp_path, monkeypatch):
    assert e7.PREREGISTERED is True              # frozen by the PR #149 later-pass review (PASS)
    monkeypatch.setattr(e7, "PREREGISTERED", False)
    with pytest.raises(SystemExit):
        e7.main(["--reps", "1", "--out", str(tmp_path)])
    assert e7.main(["--arm", "toy", "--timing", "--reps", "1", "--out", str(tmp_path)]) == 0
    row = json.loads((tmp_path / "row_toy_000.json").read_text())
    assert set(row) <= set(e6.REDACTED_KEYS) and not list(tmp_path.glob("*.npz"))


class _LazyHist:
    """Histogram stand-in built per slice from point masses (bin, class, r-bin, weight). Dense synthetic
    arrays would raise the pytest peak RSS, which the D2-M0 runner subprocess tests count against 512 MiB."""

    def __init__(self, mass, cls=None):
        self.mass, self.cls = mass, cls

    def __getitem__(self, key):
        sl, c = key if isinstance(key, tuple) else (key, self.cls)
        b, k, r, w = self.mass
        m = (b >= sl.start) & (b < sl.stop) & ((k == c) if c is not None else True)
        out = np.zeros((sl.stop - sl.start, e6.NR), dtype=np.int64)
        np.add.at(out, (b[m] - sl.start, r[m]), w[m])
        return out


def _fake(rep, curve, edge_shift=0.0):
    """Synthetic replicate: per fine bin and class a symmetric 3-point d/s histogram around curve(s)."""
    nx, nbc = e6.NX, e6.NBC
    rng = np.random.default_rng([77, rep])
    level = rng.normal(0, 0.002)
    s = (np.arange(nx) + 0.5) * e6.XW * 16.0
    n = np.full(nx, 400, dtype=np.int64)
    bn = np.zeros((nx, nbc), dtype=np.int64)
    parts = []
    for c, w in enumerate((200, 100, 60, 40)):
        bn[:, c] = w
        r = curve(s) + level + rng.normal(0, 0.0004) * (s > 100) + edge_shift * (c == 0) * (s > 100)
        for off, ww in ((-0.01, w // 4), (0.0, w // 2), (0.01, w // 4)):
            parts.append((np.arange(nx), np.full(nx, c), e6.r_bin(r + off), np.full(nx, ww)))
    mass = tuple(np.concatenate(v) for v in zip(*parts))
    ex = (np.arange(nx), np.zeros(nx, dtype=int), np.full(nx, e6.r_bin(np.array([1.005]))[0]), n)
    z = {"vertex_n": n, "vertex_hist": _LazyHist(mass), "vertex_sum_inv_x": n * 16.0 / s,
         "vertex_bclass_n": bn, "vertex_bclass_hist": _LazyHist(mass), "exact_n": n, "exact_hist": _LazyHist(ex)}
    geo = e7.arm_geometry("long")
    return {"rep": rep, "N": int(geo["T"] * geo["L"] ** 2) + rep,
            "per_bin": [{"core_n": 100, "core_edge_changed_trunc": 0}] * geo["n_sbins"]}, z


def _summ(curve, n=20, **kw):
    return e7.summarize_rows([_fake(r, curve, **kw) for r in range(n)])


def test_planted_pow_transports_and_rejects_abs():
    s = _summ(lambda x: e7.g("POW", x))
    assert s["verdict"] == "CURVE-TRANSPORTS"
    assert s["final_contrast_verdicts"]["ABS"] == "FAIL"


def test_planted_abs_refutes_extrapolation():
    s = _summ(lambda x: np.where(x < 70, e7.g("POW", x), e7.g("POW", 62.4) + e7.g("ABS", x) - e7.g("ABS", 62.4) + 0.0025))
    assert s["final_contrast_verdicts"]["POW"] == "FAIL" and s["verdict"] == "EXTRAPOLATION-REFUTED"


def test_level_shift_is_cutoff_dependent_and_missing_rep_invalid():
    assert _summ(lambda x: e7.g("POW", x) + 0.02)["verdict"] == "CUTOFF-DEPENDENT"
    assert _summ(lambda x: e7.g("POW", x), n=19)["verdict"] == "INVALID"
    dup = [_fake(r, lambda x: e7.g("POW", x)) for r in [*range(19), 0]]       # 20 rows, one replicate twice
    assert e7.summarize_rows(dup)["verdict"] == "INVALID"


def test_boundary_disagreement_caps():
    """Class 0 shifted up and the other classes down at large s: pooled PASS, class-0 FAIL, so capped."""
    s = _summ(lambda x: e7.g("POW", x) - 0.0014 * (x > 100), edge_shift=0.0044)
    assert s["contrast"]["verdicts"]["POW"] == "PASS"
    assert s["class0_contrast"]["verdicts"]["POW"] == "FAIL"
    assert s["boundary_limited"]["POW"] and s["verdict"] == "INCONCLUSIVE"


def test_fit_power_recovers_planted_exponent():
    s = np.linspace(26, 94, 15)
    f = pc.fit_power(0.78 + 0.85 * s ** -0.73, s, None)
    assert abs(f["q"] - 0.73) < 1e-3 and abs(f["mu"] - 0.78) < 1e-4
    assert pc.fit_power(0.78 + 0.85 * s ** -0.73, s, 1.0)["rms"] > 10 * f["rms"]


def test_probe_spec():
    from emergence_lab.batch_spec import load_spec
    spec, _ = load_spec("configs/batch/issue37-e7-probe-v1.json", root=ROOT)
    assert not spec["once"] and "--timing" in spec["args"] and spec["script"] == "scripts/causal_set_e7_longrange.py"


def test_once_only_spec():
    from emergence_lab.batch_spec import load_spec
    spec, _ = load_spec("configs/batch/issue37-e7-longrange-v1.json", root=ROOT)
    assert spec["once"] and spec["chunks"] == e7.REPS_FROZEN and spec["timeout_minutes"] == 350
    assert spec["args"] == ["--arm", "long", "--reps", str(e7.REPS_FROZEN)]
    assert spec["script"] == "scripts/causal_set_e7_longrange.py"
