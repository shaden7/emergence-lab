"""Batch spec validator and chunk contract (src/emergence_lab/batch_spec.py); no network."""
import json
from pathlib import Path

import pytest

from emergence_lab import batch_spec as bs

REPO = Path(__file__).resolve().parents[1]


def base(**kw):
    spec = {"name": "demo", "script": "scripts/demo.py", "args": ["--n", "4"], "chunks": 4,
            "max_parallel": 2, "timeout_minutes": 60, "once": False}
    spec.update(kw)
    return spec


@pytest.fixture
def root(tmp_path):
    (tmp_path / "scripts" / "sub").mkdir(parents=True)
    (tmp_path / "scripts" / "demo.py").write_text("print('x')\n")
    (tmp_path / "scripts" / "sub" / "nested.py").write_text("print('x')\n")
    (tmp_path / "scripts" / "notpy.sh").write_text("echo\n")
    (tmp_path / "configs" / "batch").mkdir(parents=True)
    (tmp_path / "outside.py").write_text("print('x')\n")
    return tmp_path


def write_spec(root, spec, name=None):
    rel = f"configs/batch/{name or spec['name']}.json"
    (root / rel).write_text(json.dumps(spec))
    return rel


def test_valid_spec_is_normalized(root):
    rel = write_spec(root, base(description="d", seed_namespace=["a", "b"]))
    spec, digest = bs.load_spec(rel, root=root)
    assert spec["name"] == "demo" and spec["args"] == ["--n", "4"] and spec["seed_namespace"] == ["a", "b"]
    assert len(digest) == 64
    assert bs.validate_spec(base(script="scripts/sub/nested.py"), root=root)["script"] == "scripts/sub/nested.py"
    assert bs.validate_spec(base(chunks=2, max_parallel=20), root=root)["max_parallel"] == 2


@pytest.mark.parametrize("change, message", [
    ({"extra": 1}, "unknown keys"),
    ({"name": "Demo"}, "name"),
    ({"name": "a/b"}, "name"),
    ({"name": "-x"}, "name"),
    ({"name": "x" * 65}, "name"),
    ({"script": "scripts/../outside.py"}, "script"),
    ({"script": "/etc/passwd.py"}, "script"),
    ({"script": "outside.py"}, "script"),
    ({"script": "scripts/missing.py"}, "does not exist"),
    ({"script": "scripts/notpy.sh"}, "script"),
    ({"script": "scripts/sub"}, "script"),
    ({"args": "--n 4"}, "args"),
    ({"args": [4]}, "arg"),
    ({"args": ["a\x00b"]}, "arg"),
    ({"args": ["--out", "x"]}, "reserved"),
    ({"args": ["--chunk-index=3"]}, "reserved"),
    ({"args": ["--chunk-count"]}, "reserved"),
    ({"chunks": 0}, "chunks"),
    ({"chunks": 257}, "chunks"),
    ({"chunks": True}, "chunks"),
    ({"chunks": 2.0}, "chunks"),
    ({"max_parallel": 0}, "max_parallel"),
    ({"max_parallel": 21}, "max_parallel"),
    ({"timeout_minutes": 0}, "timeout_minutes"),
    ({"timeout_minutes": 351}, "timeout_minutes"),
    ({"once": "true"}, "once"),
    ({"once": True}, "seed_namespace is required"),
    ({"seed_namespace": ""}, "seed_namespace"),
    ({"seed_namespace": []}, "seed_namespace"),
    ({"seed_namespace": ["ok", " "]}, "seed_namespace"),
    ({"seed_namespace": 7}, "seed_namespace"),
    ({"description": 3}, "description"),
])
def test_invalid_specs_are_rejected(root, change, message):
    with pytest.raises(bs.SpecError, match=message):
        bs.validate_spec(base(**change), root=root)


def test_missing_key_and_non_object(root):
    spec = base()
    del spec["once"]
    with pytest.raises(bs.SpecError, match="missing keys"):
        bs.validate_spec(spec, root=root)
    with pytest.raises(bs.SpecError, match="object"):
        bs.validate_spec([spec], root=root)


def test_symlinked_script_escaping_scripts_is_rejected(root):
    (root / "scripts" / "link.py").symlink_to(root / "outside.py")
    with pytest.raises(bs.SpecError, match="regular file"):
        bs.validate_spec(base(script="scripts/link.py"), root=root)


@pytest.mark.parametrize("path", [
    "configs/batch/../../etc/x.json", "configs/batch/sub/x.json", "/configs/batch/x.json",
    "configs/batch/x.yaml", "configs/x.json", "./configs/batch/x.json", "configs/batch/x .json",
    "configs/batch/x.json\n", "configs/batch/$(id).json",
])
def test_spec_path_must_be_a_flat_committed_json_under_configs_batch(root, path):
    with pytest.raises(bs.SpecError, match="spec path"):
        bs.load_spec(path, root=root)


def test_name_must_equal_file_stem_and_spec_must_be_json(root):
    rel = write_spec(root, base(), name="other")
    with pytest.raises(bs.SpecError, match="stem"):
        bs.load_spec(rel, root=root)
    (root / "configs/batch/bad.json").write_text("{not json")
    with pytest.raises(bs.SpecError, match="JSON"):
        bs.load_spec("configs/batch/bad.json", root=root)
    with pytest.raises(bs.SpecError, match="regular file"):
        bs.load_spec("configs/batch/absent.json", root=root)


def test_plan_outputs_and_timeouts_stay_under_hosted_limit(root):
    for t in (1, 60, 345, 350):
        tt = bs.timeouts(base(timeout_minutes=t))
        assert t == tt["script"] < tt["step"] < tt["job"] <= 360
    out = bs.plan_outputs(bs.validate_spec(base(once=True, seed_namespace="ns"), root=root), "f" * 64)
    assert out["once"] == "true" and out["tag"] == "batch-demo"
    assert json.loads(out["matrix"]) == {"chunk": [0, 1, 2, 3]}
    assert all("\n" not in v for v in out.values())


def test_cli_validate_field_and_github_output(root, capsys):
    rel = write_spec(root, base())
    gh = root / "gh_out"
    assert bs.main(["validate", "--spec", rel, "--root", str(root), "--github-output", str(gh)]) == 0
    lines = dict(line.split("=", 1) for line in gh.read_text().splitlines())
    assert lines["matrix"] == '{"chunk":[0,1,2,3]}' and lines["max_parallel"] == "2"
    capsys.readouterr()
    assert bs.main(["validate", "--spec", rel, "--root", str(root), "--field", "once"]) == 0
    assert capsys.readouterr().out.strip() == "false"
    assert bs.main(["validate", "--spec", rel, "--root", str(root), "--field", "tag"]) == 0
    assert capsys.readouterr().out.strip() == "batch-demo"
    assert bs.main(["validate", "--spec", "configs/batch/nope.json", "--root", str(root)]) == 2


def test_committed_specs_are_valid():
    specs = sorted((REPO / "configs" / "batch").glob("*.json"))
    assert specs, "expected at least configs/batch/smoke.json"
    for p in specs:
        bs.load_spec(p.relative_to(REPO).as_posix(), root=REPO)


def test_smoke_spec_is_repeatable_and_uses_only_its_own_seed_namespace():
    spec, _ = bs.load_spec("configs/batch/smoke.json", root=REPO)
    assert spec["once"] is False and spec["script"] == "scripts/batch_smoke.py"
    ns = spec["seed_namespace"]
    assert ns == "batch-smoke-v1" and spec["args"][spec["args"].index("--seed-namespace") + 1] == ns


# ---------------------------------------------------------------- chunk contract

@pytest.mark.parametrize("n_items, count", [(0, 1), (0, 3), (1, 1), (1, 4), (10, 3), (10, 10),
                                            (11, 4), (256, 256), (1000, 7), (5, 8)])
def test_chunk_slices_are_disjoint_covering_balanced_and_ordered(n_items, count):
    slices = [bs.chunk_slice(n_items, i, count) for i in range(count)]
    flat = [x for r in slices for x in r]
    assert flat == list(range(n_items))  # covering, disjoint, in order
    sizes = [len(r) for r in slices]
    assert max(sizes) - min(sizes) <= 1 and sizes == sorted(sizes, reverse=True)
    assert slices == [bs.chunk_slice(n_items, i, count) for i in range(count)]  # deterministic


def test_chunk_items_and_uneven_example():
    assert [list(bs.chunk_slice(10, i, 3)) for i in range(3)] == [[0, 1, 2, 3], [4, 5, 6], [7, 8, 9]]
    seeds = [101, 102, 103, 104, 105]
    assert [bs.chunk_items(seeds, i, 2) for i in range(2)] == [[101, 102, 103], [104, 105]]


@pytest.mark.parametrize("args", [(-1, 0, 1), (5, 0, 0), (5, 2, 2), (5, -1, 2), (5, 0, True), (5.0, 0, 1)])
def test_chunk_slice_rejects_bad_arguments(args):
    with pytest.raises(ValueError):
        bs.chunk_slice(*args)
