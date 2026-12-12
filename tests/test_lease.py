"""Tests for scripts/lease.py against throwaway local git remotes (no network)."""

from __future__ import annotations

import importlib.util
import json
import subprocess
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location("lease", Path(__file__).resolve().parents[1] / "scripts" / "lease.py")
lease = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lease)

IDLE = {"schema": 1, "status": "idle", "owner": None, "leaseId": None, "acquiredAt": None,
        "heartbeatAt": None, "expiresAt": None, "task": None, "previousOwner": "rd-old"}


def git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(cwd), *args], check=True, capture_output=True, text=True,
                          env={"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                               "GIT_COMMITTER_EMAIL": "t@t", "PATH": "/usr/bin:/bin:/usr/local/bin"}).stdout.strip()


@pytest.fixture
def remote(tmp_path: Path) -> Path:
    bare = tmp_path / "remote.git"
    subprocess.run(["git", "init", "-q", "--bare", str(bare)], check=True)
    seed = tmp_path / "seed"
    subprocess.run(["git", "init", "-q", str(seed)], check=True)
    (seed / "lease.json").write_text(json.dumps(IDLE, indent=2) + "\n")
    git(seed, "checkout", "-q", "-b", lease.BRANCH)
    git(seed, "add", "lease.json")
    git(seed, "commit", "-q", "-m", "init")
    git(seed, "push", "-q", str(bare), f"HEAD:refs/heads/{lease.BRANCH}")
    return bare


def clone(remote: Path, path: Path) -> Path:
    subprocess.run(["git", "clone", "-q", "--no-checkout", str(remote), str(path)], check=True)
    return path


def remote_record(remote: Path) -> dict:
    return json.loads(git(remote, "show", f"refs/heads/{lease.BRANCH}:lease.json"))


def test_acquire_renew_release_cycle(remote, tmp_path, monkeypatch):
    a = clone(remote, tmp_path / "a")
    monkeypatch.setenv("LEASE_NOW", "2026-12-11T20:00:00Z")
    got = lease.acquire(a, "origin", "test task")
    rec = remote_record(remote)
    assert rec["status"] == "running" and rec["leaseId"] == got["leaseId"] and len(rec["leaseId"]) == 32
    assert rec["expiresAt"] == "2026-12-11T22:00:00Z" and rec["previousOwner"] == "rd-old"
    assert git(remote, "ls-tree", "--name-only", f"refs/heads/{lease.BRANCH}") == "lease.json"

    monkeypatch.setenv("LEASE_NOW", "2026-12-11T20:30:00Z")
    lease.renew(a, "origin")
    rec = remote_record(remote)
    assert rec["heartbeatAt"] == "2026-12-11T20:30:00Z" and rec["expiresAt"] == "2026-12-11T22:30:00Z"
    assert rec["acquiredAt"] == "2026-12-11T20:00:00Z"

    lease.release(a, "origin")
    rec = remote_record(remote)
    assert rec["status"] == "idle" and rec["leaseId"] is None and rec["previousOwner"] == got["owner"]
    with pytest.raises(lease.LeaseError) as e:
        lease.renew(a, "origin")
    assert e.value.code == lease.NOT_OWNED


def test_live_lease_blocks_second_session(remote, tmp_path, monkeypatch):
    a, b = clone(remote, tmp_path / "a"), clone(remote, tmp_path / "b")
    monkeypatch.setenv("LEASE_NOW", "2026-12-11T20:00:00Z")
    first = lease.acquire(a, "origin", "first")
    monkeypatch.setenv("LEASE_NOW", "2026-12-11T21:59:59Z")
    with pytest.raises(lease.LeaseError) as e:
        lease.acquire(b, "origin", "second")
    assert e.value.code == lease.OCCUPIED
    # b holds no lease, so it cannot release a's.
    with pytest.raises(lease.LeaseError):
        lease.release(b, "origin")
    assert remote_record(remote)["leaseId"] == first["leaseId"]


def test_expired_lease_takeover_and_stale_owner_stops(remote, tmp_path, monkeypatch):
    a, b = clone(remote, tmp_path / "a"), clone(remote, tmp_path / "b")
    monkeypatch.setenv("LEASE_NOW", "2026-12-11T20:00:00Z")
    first = lease.acquire(a, "origin", "first")
    monkeypatch.setenv("LEASE_NOW", "2026-12-11T22:00:00Z")  # expiry is exclusive
    second = lease.acquire(b, "origin", "second")
    assert remote_record(remote)["previousOwner"] == first["owner"]
    for op in (lease.renew, lease.release):
        with pytest.raises(lease.LeaseError) as e:
            op(a, "origin")
        assert e.value.code == lease.NOT_OWNED
    assert remote_record(remote)["leaseId"] == second["leaseId"]


def test_own_expired_lease_cannot_be_renewed(remote, tmp_path, monkeypatch):
    a = clone(remote, tmp_path / "a")
    monkeypatch.setenv("LEASE_NOW", "2026-12-11T20:00:00Z")
    lease.acquire(a, "origin", "first")
    monkeypatch.setenv("LEASE_NOW", "2026-12-11T22:00:01Z")
    with pytest.raises(lease.LeaseError) as e:
        lease.renew(a, "origin")
    assert e.value.code == lease.NOT_OWNED
    lease.release(a, "origin")  # releasing one's own expired, untaken lease is allowed
    assert remote_record(remote)["status"] == "idle"


def test_cas_rejects_stale_expected_head(remote, tmp_path, monkeypatch):
    a, b = clone(remote, tmp_path / "a"), clone(remote, tmp_path / "b")
    monkeypatch.setenv("LEASE_NOW", "2026-12-11T20:00:00Z")
    stale_head, _ = lease.read_remote(a, "origin")
    winner = lease.acquire(b, "origin", "winner")
    with pytest.raises(lease.LeaseError) as e:
        lease.cas_write(a, "origin", stale_head, {**IDLE, "status": "running", "leaseId": "x"}, "loser")
    assert e.value.code == lease.NOT_OWNED
    assert remote_record(remote)["leaseId"] == winner["leaseId"]


def test_cli_exit_codes(remote, tmp_path, monkeypatch, capsys):
    a, b = clone(remote, tmp_path / "a"), clone(remote, tmp_path / "b")
    monkeypatch.setenv("LEASE_NOW", "2026-12-11T20:00:00Z")
    assert lease.main(["acquire", "--task", "t", "--repo", str(a)]) == lease.OK
    assert lease.main(["acquire", "--task", "t", "--repo", str(b)]) == lease.OCCUPIED
    capsys.readouterr()
    assert lease.main(["status", "--repo", str(a)]) == lease.OK
    shown = json.loads(capsys.readouterr().out)
    assert shown["live"] is True and shown["ownedByThisCheckout"] is True
    assert lease.main(["renew", "--repo", str(b)]) == lease.NOT_OWNED
    assert lease.main(["release", "--repo", str(a)]) == lease.OK
