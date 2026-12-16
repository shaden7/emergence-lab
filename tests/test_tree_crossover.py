import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components, shortest_path

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location("_" + name, ROOT / f"scripts/{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m = load("tree_crossover")
c = load("scale_separation_controls")


def dense(table):
    adj = np.zeros((len(table),) * 2)
    for v, row in enumerate(table):
        for u in row[row >= 0]:
            adj[v, u] += 1
    return adj


@pytest.mark.parametrize("eps", [0.0, 0.2, 1.0])
def test_graph_balls_and_returns_against_dense_oracles(eps):
    side = 8
    table, extra = m.build(side, eps, np.random.default_rng(5))
    adj = dense(table)
    n = side * side
    assert np.array_equal(adj, adj.T) and adj.max() == 1
    assert connected_components(csr_matrix(adj))[0] == 1
    assert adj.sum() / 2 == n - 1 + extra
    assert extra == {0.0: 0, 1.0: n + 1}.get(eps, extra)
    dist = shortest_path(csr_matrix(adj), unweighted=True)
    assert m.mean_balls(table, np.arange(n), 12) == pytest.approx([(dist <= r).sum() / n for r in range(13)])
    times = np.array([1, 3, 16, 200])
    p = adj / adj.sum(1, keepdims=True)
    exact = [np.trace(np.linalg.matrix_power(p, 2 * s)) / n for s in times]
    est = np.array([m.return_probabilities(table, times, np.random.default_rng(i), 64) for i in range(60)])
    se = est.std(0, ddof=1) / np.sqrt(len(est))
    assert np.all(np.abs(est.mean(0) - exact) < 4.5 * se + 1e-12)


def test_chebyshev_weights_reproduce_powers():
    x = np.linspace(-1, 1, 41)
    for power in (2, 10, 4000):
        k_max = m.k_needed(power)
        w = m.chebyshev_weights(power, k_max)
        assert w.sum() == pytest.approx(1, abs=1e-10)
        values = np.cos(np.arange(0, k_max + 1, 2)[:, None] * np.arccos(x)[None])
        assert w @ values == pytest.approx(x ** power, abs=1e-10)


def test_grids_are_closed_under_doubling():
    t = m.time_grid(12)
    assert t[-1] == 4096 and all(2 * v in set(t) for v in t if 16 <= v <= 2048)
    r = m.radius_grid(256)
    assert all(2 * v in set(r) for v in r if v <= 128)


def test_crossover_takes_the_last_upward_crossing():
    x = 2.0 ** np.arange(6)
    assert m.crossover(x, np.array([1, 2, 1, 1.5, 2, 2.1]), 1.75) == pytest.approx(3.5)
    assert np.isnan(m.crossover(x, np.ones(6), 1.5)) and np.isnan(m.crossover(x, np.full(6, 2.0), 1.5))


def test_crossover_ignores_the_finite_size_drop_beyond_the_maximum():
    """Regression: on a finite torus d_s falls to 0 once the walk has mixed. The first draft returned nan for that curve."""
    x = 2.0 ** np.arange(7)
    assert m.crossover(x, np.array([1, 1.5, 2, 2.1, 1.9, 1.0, 0.2]), 1.75) == pytest.approx(1.5)
    assert m.crossover(x, np.array([1, 1.5, 2, 2.1, 1.0, 1.8, 0.2]), 1.75) == pytest.approx(1.5)


def test_work_items_cover_the_design_once():
    assert sorted(m.ITEMS) == [(a, i) for a in m.ARMS for i in range(m.REPS[a])]
    assert len(m.ITEMS) == 3 * 96
    small, large = m.FINITE_SIZE_PAIR
    assert m.ARMS[small][0] == m.ARMS[large][0]
    ratio = {a: side / lam ** 0.8 for a, (lam, side, *_) in m.ARMS.items()}
    assert ratio[small] <= min(ratio[a] for a in m.PRIMARY) + 0.01


def test_verdict_rules():
    assert m.verdict(0.95, 1.05, 1, 0.1) == "PASS"
    assert m.verdict(0.85, 1.05, 1, 0.1) == "INCONCLUSIVE"
    assert m.verdict(0.6, 0.7, 1, 0.1) == "FAIL"
    assert m.verdict(float("nan"), 1, 1, 0.1) == "INCONCLUSIVE"


def test_science_seeds_are_refused_before_freeze(tmp_path, monkeypatch):
    monkeypatch.setattr(m, "PREREGISTERED", False)
    monkeypatch.setattr("sys.argv", ["x", "--chunk-index", "0", "--chunk-count", "64", "--out", str(tmp_path)])
    with pytest.raises(SystemExit, match="refused"):
        m.main()


def test_summarize_end_to_end_on_synthetic_curves(tmp_path):
    """Smooth synthetic curves with r_x ~ Lam^p and s_x ~ r_x^z: the estimator must return p and z."""
    def write(p, z):
        rng = np.random.default_rng(1)
        for a, (lam, side, r_max, log2_s) in m.ARMS.items():
            rx = lam ** p
            r = np.arange(1, r_max + 1)
            t = m.time_grid(log2_s)
            b0 = r ** 1.6 * (1 + (r / rx) ** 4) ** 0.1
            q0 = t ** (-8 / 13) * (1 + (t / (0.1 * rx ** z)) ** 2) ** (-(5 / 13) / 2)
            for i in range(m.REPS[a]):
                f = np.exp(0.002 * rng.normal(size=2))
                doc = {"meta": {"arm": a, "rep": i, "timing": False},
                       "data": {"balls": [1, *(b0 ** f[0])], "times": t.tolist(), "q": (q0 ** f[1]).tolist()}}
                (tmp_path / f"instance_{a}_{i:03d}.json").write_text(json.dumps(doc))
        return m.summarize([str(tmp_path)])

    good = write(1.0, 2.6)
    assert good["estimates"]["p_r"][0] == pytest.approx(1, abs=0.05)
    assert good["estimates"]["p_s"][0] == pytest.approx(2.6, abs=0.1) and good["overall"] == "ONE-LENGTH-CROSSOVER"
    bad = write(0.625, 2.0 / 0.625)
    assert bad["verdicts"] == {"p_r": "FAIL", "p_s": "FAIL"}
    assert bad["overall"] == "NOT-AS-PREDICTED"
    (tmp_path / "instance_0_000.json").unlink()
    assert m.summarize([str(tmp_path)])["overall"] == "INCOMPLETE"


def test_estimator_on_the_exact_gasket_control():
    """Second length 8 ... 32 with known p_r = 1 and p_s = log 5/log 2, through the same crossover code."""
    out = []
    level = {"H": (np.log2(3) + 2) / 2, "s": (2 * np.log(3) / np.log(5) + 2) / 2}
    for n in (3, 4, 5):
        z, w, _ = c.gasket_spectrum(64, n)
        base = np.log(np.abs(1 - z))
        t = m.time_grid(16)
        q = np.array([np.sum(w * np.exp(2 * s * base)) for s in t])
        out.append(m.arm_scales(c.balls_gasket(n), t, q, level))
    d = np.diff(np.array(out), axis=0)
    assert d[-1, 0] == pytest.approx(1, abs=0.1)
    assert d[-1, 1] == pytest.approx(np.log2(5), abs=0.05)


def test_projection_check_recovers_the_exponent_without_lattice_corrections():
    p = load("tree_crossover_projection_check")
    x = 2.0 ** np.arange(0, 9, 0.25)
    curve = [x, 1.6 + 0.6 * x / (x + 20)]
    for name in p.ANSATZ:
        for true in (0.625, 1.0):
            assert p.projected(curve, x, np.full(len(x), 1.6), 1.8, 1.6, true, name) == pytest.approx(true, abs=0.01)
