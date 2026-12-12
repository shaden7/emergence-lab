#!/usr/bin/env python3
"""Research Director lease on the ``coordination/research-lock`` branch.

One command per step (see docs/RESEARCH_LOCK.md):

    python scripts/lease.py acquire --task "short description"
    python scripts/lease.py renew
    python scripts/lease.py release
    python scripts/lease.py status

Every write is a compare-and-swap push (``--force-with-lease`` against the
branch head that was read), followed by a read-back of the remote head.
The lease identity of this checkout is kept in ``.git/research-lease.json``
(never committed), so ``renew`` and ``release`` need no arguments.

Exit codes: 0 ok, 2 lease held by someone else, 3 not owned / lost,
1 any other error (treat as not owned: fail closed).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import secrets
import subprocess
import sys
from pathlib import Path

BRANCH = "coordination/research-lock"
TTL = dt.timedelta(hours=2)
FIELDS = ("owner", "leaseId", "acquiredAt", "heartbeatAt", "expiresAt", "task")

OK, ERROR, OCCUPIED, NOT_OWNED = 0, 1, 2, 3


class LeaseError(Exception):
    def __init__(self, code: int, message: str):
        super().__init__(message)
        self.code = code


def _now() -> dt.datetime:
    # LEASE_NOW lets tests pin the clock; production uses the system UTC clock.
    fixed = os.environ.get("LEASE_NOW")
    if fixed:
        return _parse(fixed)
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def _fmt(t: dt.datetime) -> str:
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _parse(s: str) -> dt.datetime:
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)


def _git(repo: Path, *args: str, stdin: str | None = None) -> str:
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "emergence-lab director")
    env.setdefault("GIT_AUTHOR_EMAIL", "director@emergence-lab.invalid")
    env.setdefault("GIT_COMMITTER_NAME", env["GIT_AUTHOR_NAME"])
    env.setdefault("GIT_COMMITTER_EMAIL", env["GIT_AUTHOR_EMAIL"])
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        input=stdin, capture_output=True, text=True, env=env,
    )
    if proc.returncode != 0:
        raise LeaseError(ERROR, f"git {' '.join(args)} failed: {proc.stderr.strip()}")
    return proc.stdout.strip()


def _state_file(repo: Path) -> Path:
    return Path(_git(repo, "rev-parse", "--absolute-git-dir")) / "research-lease.json"


def read_remote(repo: Path, remote: str) -> tuple[str, dict]:
    """Fetch the lock branch; return (head sha, lease record at that same commit)."""
    _git(repo, "fetch", "-q", remote, f"+refs/heads/{BRANCH}:refs/research-lock/head")
    head = _git(repo, "rev-parse", "refs/research-lock/head")
    record = json.loads(_git(repo, "show", f"{head}:lease.json"))
    return head, record


def cas_write(repo: Path, remote: str, expected: str, record: dict, message: str) -> str:
    """Commit ``record`` as the sole lease.json on top of ``expected`` and CAS-push it.

    Returns the new commit sha. Raises LeaseError(NOT_OWNED) if the remote head
    moved (the push is rejected) or the read-back does not show the new commit.
    """
    blob = _git(repo, "hash-object", "-w", "--stdin", stdin=json.dumps(record, indent=2) + "\n")
    tree = _git(repo, "mktree", stdin=f"100644 blob {blob}\tlease.json\n")
    commit = _git(repo, "commit-tree", tree, "-p", expected, "-m", message)
    proc = subprocess.run(
        ["git", "-C", str(repo), "push", "-q", remote, f"{commit}:refs/heads/{BRANCH}",
         f"--force-with-lease=refs/heads/{BRANCH}:{expected}"],
        capture_output=True, text=True,
    )
    head, observed = read_remote(repo, remote)
    if head != commit or observed.get("leaseId") != record.get("leaseId"):
        detail = proc.stderr.strip() or "remote head differs after push"
        raise LeaseError(NOT_OWNED, f"compare-and-swap failed; remote head {head[:12]} ({detail})")
    return commit


def _is_live(record: dict, now: dt.datetime) -> bool:
    return record.get("status") == "running" and bool(record.get("expiresAt")) and _parse(record["expiresAt"]) > now


def acquire(repo: Path, remote: str, task: str, agent: str = "claude") -> dict:
    head, current = read_remote(repo, remote)
    now = _now()
    if _is_live(current, now):
        raise LeaseError(OCCUPIED, f"lease held by {current.get('owner')} until {current.get('expiresAt')}")
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    record = {
        "schema": 1,
        "status": "running",
        "owner": f"rd-{agent}-{stamp}-{secrets.token_hex(6)}",
        "leaseId": secrets.token_hex(16),
        "acquiredAt": _fmt(now),
        "heartbeatAt": _fmt(now),
        "expiresAt": _fmt(now + TTL),
        "task": task,
        # Previous holder: the running owner on an expired takeover, else the last finished owner.
        "previousOwner": current.get("owner") or current.get("previousOwner"),
    }
    expired = current.get("status") == "running"
    commit = cas_write(repo, remote, head, record,
                       f"lease: acquire {record['owner']}" + (" (expired takeover)" if expired else ""))
    _state_file(repo).write_text(json.dumps({"owner": record["owner"], "leaseId": record["leaseId"]}) + "\n")
    return {**record, "commit": commit}


def _mine(repo: Path) -> dict:
    path = _state_file(repo)
    if not path.exists():
        raise LeaseError(NOT_OWNED, "this checkout holds no lease (no .git/research-lease.json)")
    return json.loads(path.read_text())


def _owned(repo: Path, remote: str) -> tuple[str, dict, dict]:
    mine = _mine(repo)
    head, current = read_remote(repo, remote)
    if current.get("leaseId") != mine["leaseId"] or current.get("status") != "running":
        raise LeaseError(NOT_OWNED, f"lease is now {current.get('status')} / {current.get('owner')}; stop mutating work")
    if not _is_live(current, _now()):
        raise LeaseError(NOT_OWNED, f"own lease expired at {current.get('expiresAt')}; stop mutating work")
    return head, current, mine


def renew(repo: Path, remote: str) -> dict:
    head, current, _ = _owned(repo, remote)
    now = _now()
    record = {**current, "heartbeatAt": _fmt(now), "expiresAt": _fmt(now + TTL)}
    commit = cas_write(repo, remote, head, record, f"lease: heartbeat {current['owner']}")
    return {**record, "commit": commit}


def release(repo: Path, remote: str) -> dict:
    mine = _mine(repo)
    head, current = read_remote(repo, remote)
    if current.get("leaseId") != mine["leaseId"]:
        # Someone else holds (or held) it: never overwrite a successor's record.
        raise LeaseError(NOT_OWNED, f"lease belongs to {current.get('owner')}; left untouched")
    record = {"schema": 1, "status": "idle", **{k: None for k in FIELDS}, "previousOwner": current["owner"]}
    commit = cas_write(repo, remote, head, record, f"lease: release {current['owner']}")
    _state_file(repo).unlink(missing_ok=True)
    return {**record, "commit": commit}


def status(repo: Path, remote: str) -> dict:
    head, current = read_remote(repo, remote)
    path = _state_file(repo)
    mine = json.loads(path.read_text()) if path.exists() else None
    return {**current, "commit": head, "live": _is_live(current, _now()),
            "ownedByThisCheckout": bool(mine and mine["leaseId"] == current.get("leaseId"))}


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("command", choices=["acquire", "renew", "release", "status"])
    p.add_argument("--task", default="", help="short description (acquire)")
    p.add_argument("--agent", default="claude", help="owner prefix, e.g. claude or gpt (acquire)")
    p.add_argument("--remote", default="origin")
    p.add_argument("--repo", default=".", type=Path)
    a = p.parse_args(argv)
    try:
        if a.command == "acquire":
            if not a.task:
                p.error("acquire needs --task")
            out = acquire(a.repo, a.remote, a.task, a.agent)
        elif a.command == "renew":
            out = renew(a.repo, a.remote)
        elif a.command == "release":
            out = release(a.repo, a.remote)
        else:
            out = status(a.repo, a.remote)
    except LeaseError as e:
        print(f"lease {a.command}: {e}", file=sys.stderr)
        return e.code
    print(json.dumps(out, indent=2))
    return OK


if __name__ == "__main__":
    sys.exit(main())
