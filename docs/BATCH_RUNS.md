# Batch runs on GitHub-hosted runners

Workflow: [`.github/workflows/batch-run.yml`](../.github/workflows/batch-run.yml). Code: `src/emergence_lab/batch_spec.py` (spec, validator, chunk contract) and `src/emergence_lab/batch_run.py` (chunk runner, collector). Tests: `tests/test_batch_spec.py`, `tests/test_batch_run.py`, `tests/test_batch_run_workflow.py`.

**Status (2026-12-11):** implemented and unit-tested locally (structure, guards executed against fake `git`/`gh`, chunk runner, collector, smoke script). **Not yet run on GitHub.** A `workflow_dispatch` workflow can be dispatched only once it is on the default branch. The first dispatch after merge should be `configs/batch/smoke.json`.

## When to use

[WORKFLOW_POLICY.md §3a](WORKFLOW_POLICY.md) item 5: a **frozen** run above about 1 CPU-h goes here and is not split across interactive sessions. Freezing, controls, seed namespaces, preregistration and review rules are unchanged. The batch path only executes a committed, reviewed spec.

## Spec format

A committed JSON file `configs/batch/<name>.json`. Unknown keys are rejected.

| key | type | rule |
|---|---|---|
| `name` | string | lowercase slug, at most 64 chars, equal to the file stem |
| `script` | string | `scripts/**/*.py`, regular committed file, no `..`, no symlink |
| `args` | list of strings | passed verbatim without a shell; must not contain `--chunk-index`, `--chunk-count`, `--out` |
| `chunks` | int | 1..256 matrix jobs |
| `max_parallel` | int | 1..20 concurrent jobs |
| `timeout_minutes` | int | 1..350 per chunk (the script is killed at this limit) |
| `once` | bool | `true`: seed-consuming run, never rerun (below) |
| `seed_namespace` | string or list | the seed namespace(s) the run consumes; required when `once` is true |
| `description` | string | optional |

Check a spec locally: `python -m emergence_lab.batch_spec validate --spec configs/batch/<name>.json`.

## Chunk contract

Each matrix job runs, from the repository root on the exact dispatched commit:

```
python <script> <args...> --chunk-index i --chunk-count n --out <dir>
```

- Take work items (seeds, replicas, grid points) only through `emergence_lab.batch_spec.chunk_slice(n_items, i, n)` or `chunk_items(items, i, n)`. Chunks are then contiguous, disjoint, balanced (sizes differ by at most one) and together cover every item, independent of scheduling. `add_chunk_arguments(parser)` adds the three runner flags.
- Derive seeds per work item, not per chunk, so results do not depend on the chunk count.
- Write **every** output under `--out`. Exit non-zero on any failure.
- The runner records `chunk_status.json` (status `succeeded`/`failed`/`timeout`, exit code, wall seconds, `nproc`, RAM, CPU model, runner OS and image), `stdout.txt`, `stderr.txt` and `pip_freeze.txt`. It writes a `running` status before the script starts, so a killed job is never read as success.

## Dispatch

```
gh api -X POST repos/shaden7/emergence-lab/actions/workflows/batch-run.yml/dispatches \
  -f ref=main -f 'inputs[spec]=configs/batch/<name>.json' -f 'inputs[confirm]=<name>'
```

Record the run ID in the handoff. A later session verifies completion and analyses.

Jobs: `plan` (guards, validation, matrix) → `tests` (full `pytest -q` on the exact commit) → `marker` (once-only release, if any) → `chunk` × n → `collect` (always).

Guards in `plan`: GitHub-hosted runner, checkout equals the dispatched commit, spec path matches `^configs/batch/[A-Za-z0-9_.-]+\.json$` and is committed, clean tree, valid spec, `confirm` equals the spec name. Inputs reach shell steps only through `env:`.

## Once-only specs (`once: true`)

- Dispatch from `main` only. `plan` fails closed if the tag `batch-<name>` or its release exists, or if tag absence cannot be verified.
- After the tests pass, `marker` creates the release `batch-<name>` **before any chunk starts**. From that moment the seeds count as consumed. A killed or failed run is archived as INCOMPLETE and is **never rerun**. Re-runs (`run_attempt > 1`) are refused in `plan` and in every chunk.
- To repeat an experiment, write a new spec with a new name and a new seed namespace, and record why.

## Where results land

- Every chunk: workflow artifact `batch-chunk-<i>`, uploaded even on failure.
- `collect`: `manifest.json` with spec contents and sha256, commit, ref, run URL and attempt, timestamps, job results, Python version and `pip freeze`, per-chunk status, wall time and runner info, and every file with its sha256. Status is `COMPLETE` only if every chunk succeeded; otherwise `INCOMPLETE`, with the failed, killed or missing chunks listed. No chunk is dropped. Uploaded as workflow artifact `batch-result` (`batch_results.tar.gz`, `batch_manifest.json`, `batch_results.sha256`). The workflow fails unless COMPLETE.
- Once-only specs: the same three files are attached to the `batch-<name>` release (non-overwriting, digest-checked, re-downloaded and verified). Only the invocation that created the marker may attach assets.

## Limits

- 6 h per hosted job: chunk timeout ≤ 350 min (job timeout ≤ 360 min including setup). Size chunks from a measured per-item cost with margin.
- At most 20 concurrent jobs (free-account limit, shared with CI) and 256 matrix jobs per run.
- Standard hosted Linux runner: 4 vCPU and 16 GB RAM for public repositories (check `runner` in the manifest; GitHub may change this). Set caps from the recorded host (§3a item 2).
- Standard runners are free for public repositories. Paid (larger) runners are out of scope without owner authorization (§3a item 6).
- Workflow artifacts expire after 90 days. Releases are durable. Use a once-only spec, or archive results separately, for evidence that must last.
