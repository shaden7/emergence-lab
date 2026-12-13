"""Chunk runner, collector and smoke script (src/emergence_lab/batch_run.py); local, no network."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

from emergence_lab import batch_run as br
from emergence_lab.batch_spec import SpecError

REPO = Path(__file__).resolve().parents[1]
SMOKE = REPO / "scripts" / "batch_smoke.py"


def smoke(out, index, count, items=7, *extra):
    return subprocess.run([sys.executable, str(SMOKE), "--seed-namespace", "batch-smoke-v1", "--items", str(items),
                           "--chunk-index", str(index), "--chunk-count", str(count), "--out", str(out), *extra],
                          capture_output=True, text=True, cwd=REPO)


def rows(out_dirs):
    result = []
    for d in out_dirs:
        for p in sorted(Path(d).glob("chunk_*.json")):
            result.extend(json.loads(p.read_text())["rows"])
    return result


def test_smoke_script_two_chunks_matches_one_chunk_and_is_deterministic(tmp_path):
    for i in range(2):
        r = smoke(tmp_path / "two", i, 2)
        assert r.returncode == 0, r.stderr
    r = smoke(tmp_path / "one", 0, 1)
    assert r.returncode == 0, r.stderr
    two = rows([tmp_path / "two"])
    assert [x["item"] for x in two] == list(range(7))
    assert two == rows([tmp_path / "one"])  # per-item seeds: chunking does not change results
    first = json.loads((tmp_path / "two" / "chunk_000.json").read_text())
    assert first["items"] == [0, 4]
    assert smoke(tmp_path / "again", 0, 2).returncode == 0
    assert (tmp_path / "again" / "chunk_000.json").read_text() == (tmp_path / "two" / "chunk_000.json").read_text()


def test_smoke_script_refuses_foreign_namespace_and_fails_on_request(tmp_path):
    r = subprocess.run([sys.executable, str(SMOKE), "--seed-namespace", "2036101701", "--items", "3",
                        "--chunk-index", "0", "--chunk-count", "1", "--out", str(tmp_path / "x")],
                       capture_output=True, text=True, cwd=REPO)
    assert r.returncode == 2 and not (tmp_path / "x").exists()
    assert smoke(tmp_path / "f", 1, 2, 7, "--fail-chunk", "1").returncode == 1


def test_committed_smoke_spec_runs_end_to_end_and_collects_complete(tmp_path):
    chunks = tmp_path / "chunks"
    for i in range(3):
        assert br.run_chunk("configs/batch/smoke.json", i, chunks / f"batch-chunk-{i}", root=REPO) == 0
    st = json.loads((chunks / "batch-chunk-1" / "chunk_status.json").read_text())
    assert st["status"] == "succeeded" and st["exit_code"] == 0 and st["wall_seconds"] >= 0
    assert st["runner"]["nproc"] >= 1 and "python" in st["runner"]
    assert st["argv"][-4:] == ["--chunk-count", "3", "--out", "<out>"]
    m = br.collect("configs/batch/smoke.json", chunks, tmp_path / "batch", root=REPO, commit="abc",
                   meta={"run_url": "u"})
    assert m["status"] == "COMPLETE" and m["chunks_not_succeeded"] == [] and m["commit"] == "abc"
    assert m["run"] == {"run_url": "u"} and m["once"] is False and m["release_tag"] is None
    assert len(m["spec_sha256"]) == 64 and m["software"]["python"]
    outs = [f["path"] for c in m["chunks"] for f in c["files"] if "/out/" in f["path"]]
    assert outs == [f"chunks/batch-chunk-{i}/out/chunk_00{i}.json" for i in range(3)]
    assert [x["item"] for x in rows(sorted((tmp_path / "batch" / "chunks").glob("*/out")))] == list(range(10))
    assert json.loads((tmp_path / "batch" / "manifest.json").read_text())["status"] == "COMPLETE"


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "repo"
    (root / "scripts").mkdir(parents=True)
    (root / "configs" / "batch").mkdir(parents=True)
    (root / "scripts" / "job.py").write_text(
        "import argparse, pathlib, sys, time\n"
        "p = argparse.ArgumentParser(); p.add_argument('--mode')\n"
        "p.add_argument('--chunk-index', type=int); p.add_argument('--chunk-count', type=int)\n"
        "p.add_argument('--out', type=pathlib.Path); a = p.parse_args()\n"
        "(a.out / f'r{a.chunk_index}.txt').write_text('partial')\n"
        "if a.mode == 'fail' and a.chunk_index == 1: sys.exit(3)\n"
        "if a.mode == 'sleep': time.sleep(30)\n")

    def spec(mode, chunks=3):
        (root / "configs/batch/job.json").write_text(json.dumps(
            {"name": "job", "script": "scripts/job.py", "args": ["--mode", mode], "chunks": chunks,
             "max_parallel": 2, "timeout_minutes": 1, "once": True, "seed_namespace": "test"}))
        return "configs/batch/job.json"
    return root, spec


def test_failed_and_missing_chunks_make_run_incomplete_but_are_retained(repo, tmp_path):
    root, spec = repo
    rel = spec("fail")
    chunks = tmp_path / "chunks"
    assert br.run_chunk(rel, 0, chunks / "batch-chunk-0", root=root) == 0
    assert br.run_chunk(rel, 1, chunks / "batch-chunk-1", root=root) == 1
    # chunk 2 never uploaded (e.g. job cancelled)
    m = br.collect(rel, chunks, tmp_path / "batch", root=root, commit="abc")
    assert m["status"] == "INCOMPLETE" and m["chunks_not_succeeded"] == [1, 2]
    by = {c["index"]: c for c in m["chunks"]}
    assert by[1]["status"] == "failed" and by[1]["exit_code"] == 3
    assert by[2]["status"] == "missing"
    assert any(f["path"].endswith("out/r1.txt") for f in by[1]["files"])  # failed output kept
    assert m["release_tag"] == "batch-job" and m["seed_namespace"] == "test"


def test_timeout_is_recorded_and_killed_runner_is_not_success(repo, tmp_path):
    root, spec = repo
    rel = spec("sleep", chunks=2)
    chunks = tmp_path / "chunks"
    assert br.run_chunk(rel, 0, chunks / "batch-chunk-0", root=root, timeout_s=0.5) == 1
    st = json.loads((chunks / "batch-chunk-0" / "chunk_status.json").read_text())
    assert st["status"] == "timeout" and st["wall_seconds"] < 20
    # Simulate a runner killed mid-chunk: only the initial 'running' status exists.
    d = chunks / "batch-chunk-1"
    d.mkdir()
    (d / "chunk_status.json").write_text(json.dumps({"status": "running", "chunk_index": 1}))
    m = br.collect(rel, chunks, tmp_path / "batch", root=root, commit="abc")
    assert m["status"] == "INCOMPLETE"
    assert [c["status"] for c in m["chunks"]] == ["timeout", "killed"]


def test_forged_or_foreign_status_is_not_success(repo, tmp_path):
    root, spec = repo
    rel = spec("ok", chunks=2)
    chunks = tmp_path / "chunks"
    assert br.run_chunk(rel, 0, chunks / "batch-chunk-0", root=root) == 0
    d = chunks / "batch-chunk-1"
    d.mkdir()
    (d / "chunk_status.json").write_text(json.dumps(
        {"status": "succeeded", "chunk_index": 0, "spec_sha256": "x", "exit_code": 0}))
    (chunks / "batch-chunk-7").mkdir()
    m = br.collect(rel, chunks, tmp_path / "batch", root=root, commit="abc")
    assert m["status"] == "INCOMPLETE" and m["chunks"][1]["status"] == "inconsistent"
    assert m["unexpected_artifacts"] == ["batch-chunk-7"]


def test_runner_refuses_bad_index_and_non_empty_destination(repo, tmp_path):
    root, spec = repo
    rel = spec("ok", chunks=2)
    with pytest.raises(SpecError):
        br.run_chunk(rel, 2, tmp_path / "c", root=root)
    (tmp_path / "full").mkdir()
    (tmp_path / "full" / "x").write_text("")
    with pytest.raises(SpecError):
        br.run_chunk(rel, 0, tmp_path / "full", root=root)


def test_cli_collect_writes_status_output(repo, tmp_path):
    root, spec = repo
    rel = spec("ok", chunks=1)
    r = subprocess.run([sys.executable, "-m", "emergence_lab.batch_run", "run-chunk", "--spec", rel,
                        "--chunk-index", "0", "--dest", str(tmp_path / "chunks" / "batch-chunk-0")],
                       cwd=root, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    gh = tmp_path / "gh_out"
    r = subprocess.run([sys.executable, "-m", "emergence_lab.batch_run", "collect", "--spec", rel,
                        "--chunks", str(tmp_path / "chunks"), "--out", str(tmp_path / "batch"),
                        "--commit", "abc", "--meta", "run_url=u", "--github-output", str(gh)],
                       cwd=root, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert gh.read_text() == "status=COMPLETE\n"
    assert json.loads((tmp_path / "batch" / "manifest.json").read_text())["run"]["run_url"] == "u"


def test_runner_echoes_bounded_output_tails_to_the_log(repo, tmp_path, capsys):
    root, spec = repo
    rel = spec("fail")
    assert br.run_chunk(rel, 1, tmp_path / "c1", root=root) == 1
    log = capsys.readouterr().out
    assert "--- stdout.txt" in log and "--- stderr.txt" in log
    big = tmp_path / "big.txt"
    big.write_text("".join(f"line {i}\n" for i in range(5000)))
    t = br._tail(big)
    assert t.splitlines()[-1] == "line 4999" and len(t.splitlines()) == br.TAIL_LINES
    assert len(t.encode()) <= br.TAIL_BYTES
