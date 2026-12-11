# Research Director lease

One lease on the `coordination/research-lock` branch keeps two Director sessions (scheduled or interactive, on the same account or not) from doing side-effecting work at the same time. It is cooperative: it protects only sessions that use it. The previous 76-line connector protocol is in Git history (before PR #134); [`scripts/lease.py`](../scripts/lease.py) replaces it.

## Commands

```bash
python scripts/lease.py acquire --task "short description"   # before any write, PR, merge, run or deploy
python scripts/lease.py renew                                # every 30 min of work, and before writes after a long job
python scripts/lease.py release                              # on exit, also after failure
python scripts/lease.py status                               # read-only
```

Each write is a compare-and-swap push against the branch head just read, followed by a read-back of the remote head. The lease expires 2 h after the last acquire or renew. The checkout remembers its own lease in `.git/research-lease.json`, which is never committed.

Exit codes: **0** ok; **2** held by another live session; **3** not owned, lost or expired; **1** any other error.

## Rules

1. **Fail closed.** Any non-zero exit from `acquire` or `renew` means: no research-side writes, PR comments, merges, experiment dispatches or deployments. Read-only work may continue. Do not retry in a loop; a later session tries again.
2. If unsure whether a write landed (e.g. a network error), run `status` before doing anything else.
3. A live lease belongs to its owner only. An expired one may be taken over by `acquire`, which records the previous owner. A session whose lease expired or was taken over stops mutating, even if nobody else has written yet.
4. Write to the lock branch only through the script. The branch holds only `lease.json` and is never merged, rebased or used for work. A full repository tree there would trigger CI on every lease commit.
5. The lease does not stop jobs that are already running (Actions batch jobs, the Lightsail cron). Once-only runs keep their own guards, such as release tags.

## Start-of-session check

After acquiring, look at open PRs and their head CI, in-progress Actions runs, and the latest `RESEARCH_STATE.md` handoff. If the previous session left something half-done (an unpushed claim, a running or failed job, an unreviewed PR it says it merged), record it in the existing PR or handoff, and fix or finish it before starting new work. Never rerun a once-only job because its status is unclear; check its run and artifacts first.
