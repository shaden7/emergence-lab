"""Chunk runner and collector for ``.github/workflows/batch-run.yml`` (stdlib only).

``run-chunk`` executes one chunk of a validated spec without a shell::

    python <script> <args...> --chunk-index i --chunk-count n --out <dest>/out

and records wall time, exit status, runner information and the Python environment
in ``<dest>/chunk_status.json``. A ``running`` status is written before the script
starts, so a chunk killed by the hosted-job timeout is never mistaken for success.

``collect`` combines downloaded chunk directories into one ``manifest.json``. The
run is ``COMPLETE`` only if every expected chunk reports ``succeeded``; otherwise it
is ``INCOMPLETE`` and the failed, killed or missing chunks are listed. Nothing is
dropped: every chunk directory is kept with its outputs.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import platform
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path
from typing import Sequence

from emergence_lab.batch_spec import SpecError, load_spec, release_tag

SCHEMA = 1
CHUNK_ARTIFACT_PREFIX = "batch-chunk-"
STATUS_FILE = "chunk_status.json"
RUNNER_ENV_KEYS = ("RUNNER_OS", "RUNNER_ARCH", "RUNNER_NAME", "RUNNER_ENVIRONMENT",
                   "ImageOS", "ImageVersion", "GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT", "GITHUB_JOB")


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _write_json(path: Path, data: dict) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def runner_info() -> dict:
    """Host facts required by WORKFLOW_POLICY.md §3a item 2 (nproc, RAM, host class)."""
    info: dict = {"nproc": os.cpu_count(), "platform": platform.platform(),
                  "machine": platform.machine(), "python": sys.version.split()[0]}
    try:
        info["nproc_affinity"] = len(os.sched_getaffinity(0))
    except (AttributeError, OSError):
        pass
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemTotal:"):
                info["mem_total_kib"] = int(line.split()[1])
                break
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                info["cpu_model"] = line.split(":", 1)[1].strip()
                break
    except OSError:
        pass
    info["env"] = {k: os.environ[k] for k in RUNNER_ENV_KEYS if k in os.environ}
    return info


def pip_freeze() -> list[str]:
    try:
        r = subprocess.run([sys.executable, "-m", "pip", "freeze", "--all"],
                           capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired):
        return []
    return sorted(line for line in r.stdout.splitlines() if line.strip())


def run_chunk(spec_path: str, chunk_index: int, dest: Path, *, root: Path = Path("."),
              timeout_s: float | None = None) -> int:
    """Run one chunk; return 0 only if the script exited 0 within its time limit."""
    spec, digest = load_spec(spec_path, root=root)
    n = spec["chunks"]
    if not 0 <= chunk_index < n:
        raise SpecError(f"chunk index {chunk_index} outside [0, {n})")
    dest = Path(dest).resolve()
    if dest.exists() and any(dest.iterdir()):
        raise SpecError(f"chunk destination {dest} is not empty")
    out = dest / "out"
    out.mkdir(parents=True)
    limit = float(timeout_s if timeout_s is not None else spec["timeout_minutes"] * 60)
    cmd = [sys.executable, spec["script"], *spec["args"], "--chunk-index", str(chunk_index),
           "--chunk-count", str(n), "--out", str(out)]
    freeze = pip_freeze()
    (dest / "pip_freeze.txt").write_text("\n".join(freeze) + "\n", encoding="utf-8")
    status = {"schema": SCHEMA, "spec_path": spec_path, "spec_sha256": digest, "name": spec["name"],
              "chunk_index": chunk_index, "chunk_count": n,
              "argv": [Path(cmd[0]).name, *cmd[1:-1], "<out>"], "timeout_s": limit,
              "status": "running", "exit_code": None, "started_at": _now(), "finished_at": None,
              "wall_seconds": None, "runner": runner_info(),
              "pip_freeze_sha256": hashlib.sha256("\n".join(freeze).encode()).hexdigest()}
    status_path = dest / STATUS_FILE
    _write_json(status_path, status)

    t0 = time.monotonic()
    with (dest / "stdout.txt").open("wb") as so, (dest / "stderr.txt").open("wb") as se:
        proc = subprocess.Popen(cmd, cwd=Path(root).resolve(), stdout=so, stderr=se,
                                stdin=subprocess.DEVNULL, start_new_session=True)
        try:
            code = proc.wait(timeout=limit)
            state = "succeeded" if code == 0 else "failed"
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            code = proc.wait()
            state = "timeout"
    status.update(status=state, exit_code=code, finished_at=_now(),
                  wall_seconds=round(time.monotonic() - t0, 3))
    _write_json(status_path, status)
    print(f"chunk {chunk_index}/{n}: {state} (exit {code}, {status['wall_seconds']} s)")
    # Echo bounded tails into the job log: workflow artifacts are not always downloadable by the
    # reviewing session, and a failure must be diagnosable from the log alone.
    for name in ("stdout.txt", "stderr.txt"):
        print(f"--- {name} (last {TAIL_LINES} lines, at most {TAIL_BYTES} bytes) ---")
        print(_tail(dest / name))
    return 0 if state == "succeeded" else 1


TAIL_LINES = 20
TAIL_BYTES = 4000


def _tail(path: Path) -> str:
    """Last TAIL_LINES lines of a file, at most TAIL_BYTES bytes, decoded leniently."""
    with path.open("rb") as fh:
        fh.seek(0, os.SEEK_END)
        size = fh.tell()
        fh.seek(max(0, size - TAIL_BYTES))
        data = fh.read()
    return "\n".join(data.decode("utf-8", errors="replace").splitlines()[-TAIL_LINES:])


def collect(spec_path: str, chunks_dir: Path, out_dir: Path, *, root: Path = Path("."),
            commit: str, meta: dict | None = None) -> dict:
    """Combine downloaded ``batch-chunk-<i>`` directories into ``out_dir/manifest.json``."""
    spec, digest = load_spec(spec_path, root=root)
    out_dir = Path(out_dir)
    if out_dir.exists() and any(out_dir.iterdir()):
        raise SpecError(f"collect destination {out_dir} is not empty")
    dest_chunks = out_dir / "chunks"
    dest_chunks.mkdir(parents=True)
    chunks_dir = Path(chunks_dir)
    expected = {f"{CHUNK_ARTIFACT_PREFIX}{i}" for i in range(spec["chunks"])}
    unexpected = sorted(p.name for p in chunks_dir.iterdir()) if chunks_dir.is_dir() else []
    unexpected = [x for x in unexpected if x not in expected]

    records = []
    for i in range(spec["chunks"]):
        src = chunks_dir / f"{CHUNK_ARTIFACT_PREFIX}{i}"
        rec: dict = {"index": i}
        if not src.is_dir():
            rec.update(status="missing", reason="no chunk artifact (job skipped, cancelled or upload failed)")
            records.append(rec)
            continue
        dst = dest_chunks / src.name
        shutil.copytree(src, dst, symlinks=True)
        try:
            st = json.loads((dst / STATUS_FILE).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            st = {"status": "missing", "reason": f"unreadable {STATUS_FILE}: {exc}"}
        if st.get("status") == "succeeded" and (
                st.get("chunk_index") != i or st.get("spec_sha256") != digest or st.get("exit_code") != 0):
            st = dict(st, status="inconsistent", reason="status file does not match this chunk/spec")
        if st.get("status") == "running":
            st = dict(st, status="killed", reason="no final status: runner killed or timed out")
        rec.update({k: st.get(k) for k in ("status", "exit_code", "started_at", "finished_at",
                                           "wall_seconds", "timeout_s", "runner", "pip_freeze_sha256", "reason")
                    if k in st})
        rec["files"] = [{"path": p.relative_to(out_dir).as_posix(), "bytes": p.stat().st_size,
                         "sha256": _sha256(p)}
                        for p in sorted(dst.rglob("*")) if p.is_file() and not p.is_symlink()]
        records.append(rec)

    bad = [r["index"] for r in records if r.get("status") != "succeeded"]
    status = "COMPLETE" if not bad and not unexpected else "INCOMPLETE"
    freeze = pip_freeze()
    manifest = {
        "schema": SCHEMA, "status": status,
        "spec_path": spec_path, "spec_sha256": digest, "spec": spec,
        "once": spec["once"], "release_tag": release_tag(spec) if spec["once"] else None,
        "seed_namespace": spec.get("seed_namespace"),
        "commit": commit, "collected_at": _now(), "run": dict(meta or {}),
        "software": {"python": sys.version.split()[0], "implementation": platform.python_implementation(),
                     "pip_freeze": freeze},
        "collector": runner_info(),
        "chunk_count": spec["chunks"],
        "chunks_not_succeeded": bad, "unexpected_artifacts": unexpected,
        "chunks": records,
    }
    _write_json(out_dir / "manifest.json", manifest)
    print(f"batch {spec['name']}: {status}; chunks not succeeded: {bad or 'none'}")
    return manifest


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m emergence_lab.batch_run")
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run-chunk", help="run one chunk of a spec")
    r.add_argument("--spec", required=True)
    r.add_argument("--chunk-index", type=int, required=True)
    r.add_argument("--dest", type=Path, required=True)
    r.add_argument("--root", type=Path, default=Path("."))
    c = sub.add_parser("collect", help="combine chunk directories into manifest.json")
    c.add_argument("--spec", required=True)
    c.add_argument("--chunks", type=Path, required=True, help="directory of downloaded batch-chunk-<i> dirs")
    c.add_argument("--out", type=Path, required=True)
    c.add_argument("--root", type=Path, default=Path("."))
    c.add_argument("--commit", required=True)
    c.add_argument("--meta", action="append", default=[], metavar="KEY=VALUE")
    c.add_argument("--github-output", type=Path)
    a = parser.parse_args(argv)
    try:
        if a.command == "run-chunk":
            return run_chunk(a.spec, a.chunk_index, a.dest, root=a.root)
        meta = {}
        for item in a.meta:
            key, sep, value = item.partition("=")
            if not sep or not key:
                parser.error(f"--meta expects KEY=VALUE, got {item!r}")
            meta[key] = value
        m = collect(a.spec, a.chunks, a.out, root=a.root, commit=a.commit, meta=meta)
        if a.github_output is not None:
            with a.github_output.open("a", encoding="utf-8") as fh:
                fh.write(f"status={m['status']}\n")
        return 0
    except SpecError as exc:
        print(f"batch error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
