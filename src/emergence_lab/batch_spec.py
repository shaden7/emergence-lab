"""Batch spec format, validator and chunk contract for ``.github/workflows/batch-run.yml``.

Stdlib only, so the workflow can validate a spec before anything else is installed.
See docs/BATCH_RUNS.md for the full description.

A spec is a committed JSON file ``configs/batch/<name>.json``::

    {
      "name": "smoke",                       # slug; must equal the file stem
      "description": "optional free text",
      "script": "scripts/batch_smoke.py",    # under scripts/, .py, committed
      "args": ["--items", "10"],             # list of strings, passed verbatim (no shell)
      "chunks": 3,                           # 1..256 matrix jobs
      "max_parallel": 3,                     # 1..20 concurrent jobs
      "timeout_minutes": 10,                 # 1..350 per chunk (6 h hosted-job cap)
      "once": false,                         # true: seed-consuming, never rerun
      "seed_namespace": "batch-smoke-v1"     # str or list of str; required if once
    }

Chunk contract: each chunk runs
``python <script> <args...> --chunk-index i --chunk-count n --out <dir>``.
The script must write every output under ``--out``, must take its share of work
items only from :func:`chunk_slice` (so chunks are disjoint and together cover all
items, independent of scheduling), and must exit non-zero on any failure.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Sequence

SPEC_PATH_RE = re.compile(r"^configs/batch/[A-Za-z0-9_.-]+\.json$")
NAME_RE = re.compile(r"^[a-z0-9]+(?:[-_.][a-z0-9]+)*$")
SCRIPT_RE = re.compile(r"^scripts/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+\.py$")

MAX_NAME_LEN = 64
MAX_CHUNKS = 256  # GitHub matrix limit per workflow run
MAX_PARALLEL = 20  # hosted concurrency for a free public-repo account
MAX_TIMEOUT_MINUTES = 350  # leaves margin below the 360 min hosted-job limit
HOSTED_JOB_LIMIT_MINUTES = 360
MAX_ARGS = 200
MAX_ARG_LEN = 1000
RESERVED_ARGS = ("--chunk-index", "--chunk-count", "--out")

REQUIRED_KEYS = ("name", "script", "args", "chunks", "max_parallel", "timeout_minutes", "once")
OPTIONAL_KEYS = ("description", "seed_namespace")


class SpecError(ValueError):
    """The batch spec is invalid; the workflow must not run."""


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _int_in(spec: dict, key: str, low: int, high: int) -> int:
    value = spec[key]
    if not _is_int(value) or not low <= value <= high:
        raise SpecError(f"{key} must be an integer in [{low}, {high}], got {value!r}")
    return value


def validate_spec_path(spec_path: str) -> None:
    if not isinstance(spec_path, str) or not SPEC_PATH_RE.fullmatch(spec_path):
        raise SpecError(f"spec path must match {SPEC_PATH_RE.pattern}, got {spec_path!r}")


def validate_spec(data: Any, *, root: Path, spec_path: str | None = None) -> dict:
    """Return a normalized copy of ``data`` or raise :class:`SpecError`."""
    if not isinstance(data, dict):
        raise SpecError("spec must be a JSON object")
    unknown = sorted(set(data) - set(REQUIRED_KEYS) - set(OPTIONAL_KEYS))
    if unknown:
        raise SpecError(f"unknown keys: {unknown}")
    missing = [k for k in REQUIRED_KEYS if k not in data]
    if missing:
        raise SpecError(f"missing keys: {missing}")

    name = data["name"]
    if not isinstance(name, str) or len(name) > MAX_NAME_LEN or not NAME_RE.fullmatch(name):
        raise SpecError(f"name must be a lowercase slug of at most {MAX_NAME_LEN} chars, got {name!r}")
    if spec_path is not None:
        validate_spec_path(spec_path)
        if Path(spec_path).stem != name:
            raise SpecError(f"name {name!r} must equal the spec file stem {Path(spec_path).stem!r}")

    script = data["script"]
    if not isinstance(script, str) or not SCRIPT_RE.fullmatch(script):
        raise SpecError(f"script must be a relative scripts/**/*.py path without '..', got {script!r}")
    root = Path(root).resolve()
    script_path = root / script
    if script_path.is_symlink() or not script_path.is_file():
        raise SpecError(f"script {script!r} does not exist as a regular file")
    try:
        script_path.resolve().relative_to(root / "scripts")
    except ValueError as exc:
        raise SpecError(f"script {script!r} resolves outside scripts/") from exc

    args = data["args"]
    if not isinstance(args, list) or len(args) > MAX_ARGS:
        raise SpecError(f"args must be a list of at most {MAX_ARGS} strings")
    for arg in args:
        if not isinstance(arg, str) or len(arg) > MAX_ARG_LEN or "\x00" in arg:
            raise SpecError(f"each arg must be a string of at most {MAX_ARG_LEN} chars without NUL, got {arg!r}")
        if arg.split("=", 1)[0] in RESERVED_ARGS:
            raise SpecError(f"args must not contain the reserved flag {arg!r}; the runner adds it")

    chunks = _int_in(data, "chunks", 1, MAX_CHUNKS)
    max_parallel = _int_in(data, "max_parallel", 1, MAX_PARALLEL)
    timeout = _int_in(data, "timeout_minutes", 1, MAX_TIMEOUT_MINUTES)

    once = data["once"]
    if not isinstance(once, bool):
        raise SpecError("once must be true or false")

    namespace = data.get("seed_namespace")
    if namespace is not None:
        ok = (isinstance(namespace, str) and namespace.strip()) or (
            isinstance(namespace, list) and namespace
            and all(isinstance(x, str) and x.strip() for x in namespace))
        if not ok:
            raise SpecError("seed_namespace must be a non-empty string or a non-empty list of non-empty strings")
    if once and namespace is None:
        raise SpecError("seed_namespace is required when once is true")

    description = data.get("description")
    if description is not None and not isinstance(description, str):
        raise SpecError("description must be a string")

    out = {"name": name, "script": script, "args": list(args), "chunks": chunks,
           "max_parallel": min(max_parallel, chunks), "timeout_minutes": timeout, "once": once}
    if namespace is not None:
        out["seed_namespace"] = namespace
    if description is not None:
        out["description"] = description
    return out


def load_spec(spec_path: str, *, root: Path = Path(".")) -> tuple[dict, str]:
    """Validate the committed spec at ``spec_path`` (relative to ``root``); return (spec, sha256)."""
    validate_spec_path(spec_path)
    root = Path(root).resolve()
    path = root / spec_path
    if path.is_symlink() or not path.is_file():
        raise SpecError(f"spec {spec_path!r} does not exist as a regular file")
    raw = path.read_bytes()
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SpecError(f"spec is not valid UTF-8 JSON: {exc}") from exc
    return validate_spec(data, root=root, spec_path=spec_path), hashlib.sha256(raw).hexdigest()


def release_tag(spec: dict) -> str:
    return f"batch-{spec['name']}"


def timeouts(spec: dict) -> dict:
    """Script kill time, step timeout and job timeout (minutes), all under the hosted cap."""
    t = spec["timeout_minutes"]
    return {"script": t, "step": min(t + 5, HOSTED_JOB_LIMIT_MINUTES - 5),
            "job": min(t + 15, HOSTED_JOB_LIMIT_MINUTES)}


def plan_outputs(spec: dict, spec_sha256: str) -> dict:
    """Values the workflow's plan job exposes to later jobs (all single-line strings)."""
    t = timeouts(spec)
    return {
        "name": spec["name"],
        "once": "true" if spec["once"] else "false",
        "tag": release_tag(spec),
        "chunk_count": str(spec["chunks"]),
        "matrix": json.dumps({"chunk": list(range(spec["chunks"]))}, separators=(",", ":")),
        "max_parallel": str(spec["max_parallel"]),
        "step_timeout": str(t["step"]),
        "job_timeout": str(t["job"]),
        "spec_sha256": spec_sha256,
    }


# --------------------------------------------------------------------------- chunk contract

def chunk_slice(n_items: int, chunk_index: int, chunk_count: int) -> range:
    """Deterministic contiguous share of ``range(n_items)`` for one chunk.

    Chunks are disjoint and together cover every item exactly once; the first
    ``n_items % chunk_count`` chunks get one extra item. A chunk may be empty when
    ``chunk_count > n_items``.
    """
    if not _is_int(n_items) or n_items < 0:
        raise ValueError(f"n_items must be a non-negative integer, got {n_items!r}")
    if not _is_int(chunk_count) or chunk_count < 1:
        raise ValueError(f"chunk_count must be a positive integer, got {chunk_count!r}")
    if not _is_int(chunk_index) or not 0 <= chunk_index < chunk_count:
        raise ValueError(f"chunk_index must be in [0, {chunk_count}), got {chunk_index!r}")
    base, extra = divmod(n_items, chunk_count)
    start = chunk_index * base + min(chunk_index, extra)
    return range(start, start + base + (1 if chunk_index < extra else 0))


def chunk_items(items: Sequence, chunk_index: int, chunk_count: int) -> list:
    """The items of ``items`` that belong to this chunk (see :func:`chunk_slice`)."""
    r = chunk_slice(len(items), chunk_index, chunk_count)
    return list(items[r.start:r.stop])


def add_chunk_arguments(parser: argparse.ArgumentParser) -> None:
    """Add the runner-supplied ``--chunk-index``, ``--chunk-count`` and ``--out`` options."""
    parser.add_argument("--chunk-index", type=int, required=True)
    parser.add_argument("--chunk-count", type=int, required=True)
    parser.add_argument("--out", type=Path, required=True,
                        help="directory that receives every output of this chunk")


# --------------------------------------------------------------------------- CLI

def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m emergence_lab.batch_spec",
                                     description="Validate a batch spec (docs/BATCH_RUNS.md).")
    sub = parser.add_subparsers(dest="command", required=True)
    v = sub.add_parser("validate", help="validate a spec; print it, one field, or write GitHub outputs")
    v.add_argument("--spec", required=True, help="configs/batch/<name>.json")
    v.add_argument("--root", type=Path, default=Path("."))
    v.add_argument("--field", choices=sorted(set(REQUIRED_KEYS) | set(OPTIONAL_KEYS) | {"tag"}))
    v.add_argument("--github-output", type=Path, help="append plan outputs to this $GITHUB_OUTPUT file")
    a = parser.parse_args(argv)

    try:
        spec, digest = load_spec(a.spec, root=a.root)
    except SpecError as exc:
        print(f"invalid batch spec: {exc}", file=sys.stderr)
        return 2
    if a.github_output is not None:
        with a.github_output.open("a", encoding="utf-8") as fh:
            for key, value in plan_outputs(spec, digest).items():
                fh.write(f"{key}={value}\n")
    if a.field == "tag":
        print(release_tag(spec))
    elif a.field is not None:
        value = spec.get(a.field)
        print(json.dumps(value) if not isinstance(value, str) else value)
    else:
        print(json.dumps(spec, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
