"""Same-seed cached vs uncached benchmark of the exact UIPT transition-table cache.

Engineering only (Issue #37): reuses seeds from the frozen 2026-11-30 resource
pilot namespace (R=8 i<16, R=10 i<10, R=12 i<6), records total wall time,
peak RSS, cache statistics and a SHA-256 fingerprint of every sample so the
two modes can be compared for byte-identity. No ball or return values.

Usage (one fresh process per mode):
  python scripts/uipt_table_cache_benchmark.py cached OUT.json
  python scripts/uipt_table_cache_benchmark.py uncached OUT.json
"""
from __future__ import annotations

import json
import resource
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))

from emergence_lab import uipt_peeling as U  # noqa: E402
from test_uipt_table_cache import _fingerprint  # noqa: E402

CASES = ((8, 16), (10, 10), (12, 6))


def main() -> None:
    mode, out_path = sys.argv[1], sys.argv[2]
    if mode == "uncached":
        U.uipt_transition_probabilities = U._build_uipt_transition_probabilities
        U.free_transition_probabilities = U._build_free_transition_probabilities
    elif mode != "cached":
        raise SystemExit("mode must be cached or uncached")
    out = {}
    for radius, count in CASES:
        total, fps = 0.0, []
        for i in range(count):
            t = time.perf_counter()
            try:
                fps.append(_fingerprint(U.sample_uipt_neighborhood(radius, 10**12 + radius * 10**6 + i)))
            except U.UIPTSamplingLimitError:
                fps.append("cap")
            total += time.perf_counter() - t
        out[str(radius)] = {"total_s": round(total, 2), "fps": fps}
    out["rss_mib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    out["cache"] = U.transition_table_cache_info()
    Path(out_path).write_text(json.dumps(out))


if __name__ == "__main__":
    main()
