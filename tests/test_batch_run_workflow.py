"""Structural and executable guards for .github/workflows/batch-run.yml (no YAML dependency).

These do not run the workflow on GitHub. They pin its fail-closed properties
(docs/BATCH_RUNS.md) and execute selected shell steps locally against fake
``git``/``gh`` binaries, so a later edit cannot silently weaken them.
"""
import json
import os
import re
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
TEXT = (REPO / ".github/workflows/batch-run.yml").read_text()
JOBS_TEXT = TEXT[TEXT.index("\njobs:\n"):]
JOB_NAMES = re.findall(r"^  ([a-z_]+):$", JOBS_TEXT, flags=re.M)


def job(name: str) -> str:
    start = JOBS_TEXT.index(f"\n  {name}:\n")
    nxt = [JOBS_TEXT.index(f"\n  {n}:\n") for n in JOB_NAMES if JOBS_TEXT.index(f"\n  {n}:\n") > start]
    return JOBS_TEXT[start:min(nxt) if nxt else len(JOBS_TEXT)]


def run_blocks(text: str):
    """Yield the shell text of every ``run:`` key (block or inline)."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"^(\s*)(?:- )?run: ?(.*)$", line)
        if not m:
            continue
        if m.group(2) not in ("|", ""):
            yield m.group(2)
            continue
        indent = len(m.group(1))
        body = []
        for nxt in lines[i + 1:]:
            if nxt.strip() and len(nxt) - len(nxt.lstrip()) <= indent:
                break
            body.append(nxt)
        yield "\n".join(body)


def step_script(job_text: str, step_name: str) -> str:
    start = job_text.index(f"- name: {step_name}")
    block = next(run_blocks(job_text[start:]))
    lines = [line for line in block.splitlines()]
    pad = min(len(x) - len(x.lstrip()) for x in lines if x.strip())
    return "\n".join(x[pad:] for x in lines) + "\n"


def test_jobs_and_dispatch_only_trigger():
    assert JOB_NAMES == ["plan", "tests", "marker", "chunk", "collect"]
    on_block = TEXT[TEXT.index("\non:"):TEXT.index("\npermissions:")]
    assert "workflow_dispatch:" in on_block and "spec:" in on_block and "confirm:" in on_block
    for trigger in ("push", "pull_request", "schedule", "workflow_run", "workflow_call", "repository_dispatch"):
        assert f"{trigger}:" not in on_block, trigger
    assert "cancel-in-progress: false" in TEXT and "group: batch-run-${{ inputs.spec }}" in TEXT


def test_inputs_never_interpolated_into_shell():
    for block in run_blocks(TEXT):
        assert "${{" not in block, block[:200]
    assert "github.event.inputs" not in TEXT
    for line in TEXT.splitlines():
        if "${{ inputs." in line:
            assert re.fullmatch(r"\s+(SPEC|CONFIRM): \$\{\{ inputs\.(spec|confirm) \}\}|"
                                r"  group: batch-run-\$\{\{ inputs\.spec \}\}", line), line


def test_minimal_permissions():
    top = TEXT[TEXT.index("\npermissions:"):TEXT.index("\nconcurrency:")]
    assert "contents: read" in top and "write" not in top
    for name in JOB_NAMES:
        assert "    permissions:\n" in job(name), name
    for name in ("plan", "tests", "chunk"):
        assert "write" not in job(name).split("    steps:")[0], name
    assert "contents: write" in job("marker") and "contents: write" in job("collect")


def test_hosted_runner_no_secrets_no_lightsail():
    assert TEXT.count("runs-on: ubuntu-latest") == len(JOB_NAMES)
    lowered = TEXT.lower()
    for forbidden in ("lightsail_ssh", "secrets.", "ssh ", "18.158.243.28", "self-hosted"):
        assert forbidden not in lowered, forbidden
    for name in ("plan", "chunk"):
        assert 'test "$RUNNER_ENVIRONMENT" = github-hosted' in job(name)
        assert 'test "$(git rev-parse HEAD)" = "$GIT_SHA"' in job(name)
        assert 'test -z "$(git status --porcelain)"' in job(name)


def test_plan_guards_spec_path_confirmation_and_once_only():
    plan = job("plan")
    assert "^configs/batch/[A-Za-z0-9_.-]+\\.json$" in plan
    assert "git ls-files --error-unmatch" in plan
    assert 'test "$CONFIRM" = "$name"' in plan
    assert "test \"$GITHUB_REF\" = refs/heads/main" in plan
    assert 'gh release view "$tag"' in plan and "git ls-remote --exit-code --tags" in plan
    assert "matrix: ${{ steps.spec.outputs.matrix }}" in plan


def test_tests_gate_marker_and_marker_gates_chunks():
    assert "needs: plan" in job("tests") and "run: pytest -q" in job("tests")
    assert "needs: [plan, tests]" in job("marker")
    chunk = job("chunk")
    assert "needs: [plan, tests, marker]" in chunk
    assert "\n    if:" not in chunk  # default success(): no chunk runs unless tests and marker succeeded
    assert 'gh release create "$TAG"' in job("marker")
    assert "gh release create" not in chunk and "gh release create" not in job("collect")
    assert TEXT.index('gh release create "$TAG"') < TEXT.index("emergence_lab.batch_run run-chunk")
    assert 'test "$MARKER_CREATED" = true' in chunk and 'test "$GITHUB_RUN_ATTEMPT" = 1' in chunk


def test_chunk_matrix_timeouts_and_always_upload():
    chunk = job("chunk")
    assert "fail-fast: false" in chunk
    assert "max-parallel: ${{ fromJSON(needs.plan.outputs.max_parallel) }}" in chunk
    assert "matrix: ${{ fromJSON(needs.plan.outputs.matrix) }}" in chunk
    assert "timeout-minutes: ${{ fromJSON(needs.plan.outputs.job_timeout) }}" in chunk
    assert "timeout-minutes: ${{ fromJSON(needs.plan.outputs.step_timeout) }}" in chunk
    upload = chunk[chunk.index("Upload chunk directory"):]
    assert "if: always()" in upload[:200] and "name: batch-chunk-${{ matrix.chunk }}" in upload
    for literal in re.findall(r"timeout-minutes: (\d+)", TEXT):
        assert int(literal) <= 360


def test_collect_always_runs_and_never_overwrites_release_assets():
    collect = job("collect")
    assert "needs: [plan, tests, marker, chunk]" in collect
    assert "if: ${{ always() && needs.plan.result == 'success' }}" in collect
    assert "pattern: batch-chunk-*" in collect
    for name in ("Write combined manifest", "upload-artifact", "Archive to the once-only release",
                 "Fail unless COMPLETE"):
        assert "if: always()" in collect[collect.index(name):][:300], name
    assert "Digest conflict" in collect and "sha256sum --check" in collect
    assert "--clobber" not in TEXT and "gh release delete" not in TEXT and "gh release edit" not in TEXT
    assert 'test "$STATUS" = COMPLETE' in collect


# ------------------------------------------------------------ executed shell steps

def fake_bin(tmp_path):
    bindir = tmp_path / "bin"
    bindir.mkdir()
    (bindir / "git").write_text(
        '#!/bin/sh\necho "git $*" >> "$CALLS"\n'
        'case "$1" in ls-remote) exit "$LS_REMOTE_RC";; status) exit 0;; esac\nexit 0\n')
    (bindir / "gh").write_text(
        '#!/bin/sh\necho "gh $*" >> "$CALLS"\n'
        'if [ "$1 $2" = "release view" ]; then\n'
        '  if [ -n "$RELEASE_BODY" ]; then printf "%s\\n" "$RELEASE_BODY"; exit 0; fi\n'
        '  exit "$GH_VIEW_RC"\nfi\nexit 0\n')
    for f in bindir.iterdir():
        f.chmod(0o755)
    return bindir


def base_env(tmp_path, **extra):
    env = dict(os.environ)
    env.update(PATH=f"{fake_bin(tmp_path)}{os.pathsep}{env['PATH']}", CALLS=str(tmp_path / "calls"),
               GITHUB_OUTPUT=str(tmp_path / "gh_out"), GITHUB_STEP_SUMMARY=str(tmp_path / "summary"),
               RUNNER_TEMP=str(tmp_path), GITHUB_REPOSITORY="example/repo",
               GITHUB_SERVER_URL="https://github.com", GITHUB_REF="refs/heads/main", GITHUB_RUN_ATTEMPT="1",
               RUN_URL="https://github.com/example/repo/actions/runs/100", GIT_SHA="abc123",
               LS_REMOTE_RC="2", GH_VIEW_RC="1", RELEASE_BODY="")
    env.update(extra)
    return env


def calls(tmp_path):
    p = tmp_path / "calls"
    return p.read_text() if p.exists() else ""


def outputs(tmp_path):
    p = tmp_path / "gh_out"
    return dict(x.split("=", 1) for x in p.read_text().splitlines()) if p.exists() else {}


@pytest.fixture
def once_root(tmp_path):
    root = tmp_path / "root"
    (root / "scripts").mkdir(parents=True)
    (root / "configs" / "batch").mkdir(parents=True)
    (root / "scripts" / "x.py").write_text("")
    (root / "configs/batch/exp-a.json").write_text(json.dumps(
        {"name": "exp-a", "script": "scripts/x.py", "args": [], "chunks": 5, "max_parallel": 20,
         "timeout_minutes": 350, "once": True, "seed_namespace": ["exp-a-graphs"]}))
    return root


def run_plan(cwd, env):
    script = "set -e\n" + step_script(job("plan"), "Validate spec, confirmation and once-only status")
    return subprocess.run(["bash", "-c", script], cwd=cwd, env=env, capture_output=True, text=True)


def test_plan_step_emits_matrix_for_committed_smoke_spec(tmp_path):
    env = base_env(tmp_path, SPEC="configs/batch/smoke.json", CONFIRM="smoke", GITHUB_REF="refs/heads/feature")
    r = run_plan(REPO, env)
    assert r.returncode == 0, r.stderr
    out = outputs(tmp_path)
    assert out["matrix"] == '{"chunk":[0,1,2]}' and out["once"] == "false" and out["started_at"]
    assert "ls-remote" not in calls(tmp_path) and "gh release" not in calls(tmp_path)
    bad = run_plan(REPO, dict(env, CONFIRM="smoke "))
    assert bad.returncode != 0 and "confirmation text mismatch" in bad.stdout


def test_plan_step_once_only_fails_closed(once_root, tmp_path):
    env = base_env(tmp_path, SPEC="configs/batch/exp-a.json", CONFIRM="exp-a")
    ok = run_plan(once_root, env)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    out = outputs(once_root.parent)
    assert out["tag"] == "batch-exp-a" and out["job_timeout"] == "360" and out["max_parallel"] == "5"
    for extra, label in [({"LS_REMOTE_RC": "0"}, "tag exists"), ({"LS_REMOTE_RC": "128"}, "unverifiable"),
                         ({"GH_VIEW_RC": "0"}, "release exists"), ({"GITHUB_REF": "refs/heads/x"}, "not main"),
                         ({"GITHUB_RUN_ATTEMPT": "2"}, "re-run")]:
        r = run_plan(once_root, dict(env, **extra))
        assert r.returncode != 0, label


def run_marker(tmp_path, **extra):
    env = base_env(tmp_path, SPEC="configs/batch/exp-a.json", TAG="batch-exp-a", SPEC_SHA256="f" * 64, **extra)
    script = "set -e\n" + step_script(job("marker"), "Consume seeds")
    return subprocess.run(["bash", "-c", script], cwd=tmp_path, env=env, capture_output=True, text=True)


def test_marker_step_creates_release_only_for_once_specs_with_absent_tag(tmp_path):
    for sub, extra, rc, created, create_called in [
        ("repeatable", {"ONCE": "false"}, 0, "false", False),
        ("fresh", {"ONCE": "true"}, 0, "true", True),
        ("exists", {"ONCE": "true", "LS_REMOTE_RC": "0"}, 1, None, False),
        ("network", {"ONCE": "true", "LS_REMOTE_RC": "128"}, 1, None, False),
    ]:
        d = tmp_path / sub
        d.mkdir()
        r = run_marker(d, **extra)
        assert (r.returncode == 0) == (rc == 0), (sub, r.stdout, r.stderr)
        assert outputs(d).get("created") == created, sub
        assert ("gh release create batch-exp-a" in calls(d)) == create_called, sub
    notes = (tmp_path / "fresh" / "started.txt").read_text()
    assert notes.startswith("Batch once-only marker. STARTED by https://github.com/example/repo/actions/runs/100 "
                            "at commit abc123,")


def test_release_archive_only_by_the_invocation_that_created_the_marker(tmp_path):
    script = step_script(job("collect"), "Archive to the once-only release")
    guard = "set -e\n" + script.split('cd "$RUNNER_TEMP/release"', 1)[0]
    cases = [
        ({"ONCE": "false", "MARKER_CREATED": "false"}, True, False),
        ({"ONCE": "true", "MARKER_CREATED": ""}, True, False),
        ({"ONCE": "true", "MARKER_CREATED": "true",
          "RELEASE_BODY": "STARTED by https://github.com/example/repo/actions/runs/OLD at commit abc123,"}, False, True),
        ({"ONCE": "true", "MARKER_CREATED": "true",
          "RELEASE_BODY": "Batch once-only marker. STARTED by https://github.com/example/repo/actions/runs/100 "
                          "at commit abc123, spec x."}, True, True),
    ]
    for i, (extra, ok, gh_called) in enumerate(cases):
        d = tmp_path / str(i)
        d.mkdir()
        env = base_env(d, TAG="batch-exp-a", **extra)
        r = subprocess.run(["bash", "-c", guard], cwd=d, env=env, capture_output=True, text=True)
        assert (r.returncode == 0) == ok, (i, r.stdout, r.stderr)
        assert ("gh release view" in calls(d)) == gh_called, i


def test_yaml_parses_if_pyyaml_available():
    yaml = pytest.importorskip("yaml")
    data = yaml.safe_load(TEXT)
    assert set(data[True]) == {"workflow_dispatch"}  # YAML 1.1 reads the key 'on' as True
    assert list(data["jobs"]) == JOB_NAMES
    assert data["jobs"]["chunk"]["strategy"]["fail-fast"] is False
