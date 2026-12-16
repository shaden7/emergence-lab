"""Separate recheck of the frozen tree-crossover analysis, plus post-hoc descriptions (prereg sections 10 and 11).

Shares no code with scripts/tree_crossover.py: own file reading, slopes, crossing search and a bootstrap over instances
instead of the jackknife. Everything under "posthoc" was chosen after the result was known and carries no verdict.

Usage: python scripts/tree_crossover_recheck.py DIR > recheck.json       (DIR holds the unpacked release archive)
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

LAM = {0: 32, 1: 64, 2: 128, 3: 256, 4: 512, 5: 128}
MID = (1.8, 21 / 13)
LEVELS = {"H": (1.7, 1.75, 1.8, 1.85, 1.9, 1.95), "s": (1.4, 1.5, 21 / 13, 1.7, 1.8, 1.9)}
BOOT = 2000


def load(root: Path) -> dict:
    """arm -> (balls, times, q), one row per instance."""
    rows = {}
    for path in root.rglob("instance_*.json"):
        doc = json.loads(path.read_text())
        rows.setdefault(doc["meta"]["arm"], {})[doc["meta"]["rep"]] = doc["data"]
    return {a: (np.array([v[k]["balls"] for k in sorted(v)]), np.array(next(iter(v.values()))["times"]),
                np.array([v[k]["q"] for k in sorted(v)])) for a, v in rows.items()}


def channel(data: tuple, name: str) -> tuple[np.ndarray, np.ndarray]:
    """log2 of the base scales and, per instance, the pair of values (f(x), f(2x)); shape (instances, 2, scales)."""
    balls, times, q = data
    if name == "H":
        base = sorted({2 ** i * round(8 * 2 ** (f / 4)) for i in range(8) for f in range(4)} | {1, 2, 4})
        base = [b for b in base if 2 * b < balls.shape[1]]
        return np.log2(base), np.stack([balls[:, base], balls[:, [2 * b for b in base]]], 1)
    pos = {int(t): i for i, t in enumerate(times)}
    base = [t for t in pos if 2 * t in pos]
    return np.log2(base), np.stack([q[:, [pos[t] for t in base]], q[:, [pos[2 * t] for t in base]]], 1)


def slope(pair: np.ndarray, name: str) -> np.ndarray:
    return np.log2(pair[1] / pair[0]) * (1 if name == "H" else -2)


def crossing(x: np.ndarray, y: np.ndarray, level: float) -> float:
    """Walk down from the maximum to the first point below the level."""
    top = int(np.argmax(y))
    if y[top] < level:
        return math.nan
    for i in range(top - 1, -1, -1):
        if y[i] < level:
            return float(x[i] + (x[i + 1] - x[i]) * (level - y[i]) / (y[i + 1] - y[i]))
    return math.nan


def interval(point: float, draws: np.ndarray) -> list[float]:
    """Point estimate and the 95 % percentile interval; nan limits if a draw has no crossing."""
    lo, hi = np.quantile(draws, [0.025, 0.975]) if np.all(np.isfinite(draws)) else (math.nan, math.nan)
    return [round(float(v), 4) for v in (point, lo, hi)]


def main() -> None:
    data = load(Path(sys.argv[1]))
    counts = {a: len(d[0]) for a, d in data.items()}
    assert counts == {0: 32, 1: 32, 2: 32, 3: 32, 4: 32, 5: 128}, counts
    rng = np.random.default_rng(20261216)
    picks = {a: rng.integers(0, n, (BOOT, n)) for a, n in sorted(counts.items())}
    scale, boot, window = {}, {}, {}
    for name in "Hs":
        for a in sorted(data):
            x, pair = channel(data[a], name)
            mean, means = slope(pair.mean(0), name), [slope(pair[p].mean(0), name) for p in picks[a]]
            for level in LEVELS[name]:
                scale[name, a, level] = crossing(x, mean, level)
                boot[name, a, level] = np.array([crossing(x, m, level) for m in means])
            unit = math.log2(LAM[a]) * (1 if name == "H" else 13 / 5)
            for k in ((-4, -3, -2, -1, 0) if name == "H" else (-8, -6, -4, -2, 0)):
                if x[0] <= unit + k <= x[-1]:
                    window[name, a, k] = interval(np.interp(unit + k, x, mean), np.array([np.interp(unit + k, x, m) for m in means]))

    def exponent(name, level, a, b):
        octaves = math.log2(LAM[b] / LAM[a])
        return ((scale[name, b, level] - scale[name, a, level]) / octaves,
                (boot[name, b, level] - boot[name, a, level]) / octaves)

    (pr, br), (ps, bs) = exponent("H", MID[0], 2, 4), exponent("s", MID[1], 2, 4)
    out = {"frozen_quantities": {
        "log2_r_x": {a: interval(scale["H", a, MID[0]], boot["H", a, MID[0]]) for a in sorted(data)},
        "log2_s_x": {a: interval(scale["s", a, MID[1]], boot["s", a, MID[1]]) for a in sorted(data)},
        "p_r": interval(pr, br), "p_s": interval(ps, bs),
        "shift_r": interval(scale["H", 5, MID[0]] - scale["H", 2, MID[0]], boot["H", 5, MID[0]] - boot["H", 2, MID[0]]),
        "shift_s": interval(scale["s", 5, MID[1]] - scale["s", 2, MID[1]], boot["s", 5, MID[1]] - boot["s", 2, MID[1]])},
        "posthoc": {
            "z": interval(ps / pr, bs / br),
            "p_r_by_level": {f"{v:.3f}": interval(*exponent("H", v, 2, 4)) for v in LEVELS["H"]},
            "p_s_by_level": {f"{v:.3f}": interval(*exponent("s", v, 2, 4)) for v in LEVELS["s"]},
            "d_H_at_Lam_times_2^k": {k: {LAM[a]: window["H", a, k] for a in range(5) if ("H", a, k) in window} for k in (-4, -3, -2, -1, 0)},
            "d_s_at_Lam^(13/5)_times_2^k": {k: {LAM[a]: window["s", a, k] for a in range(5) if ("s", a, k) in window}
                                            for k in (-8, -6, -4, -2, 0)}}}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
