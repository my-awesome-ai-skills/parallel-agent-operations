# Example — a code worker in a git worktree

## Setup

```bash
git worktree add ../worktrees/search-banner -b feat/search-banner
cd ../worktrees/search-banner
```

The worker records the branch, base commit, and verification port in its report.

## Brief

| Field | Value |
| --- | --- |
| Role | `implementer` |
| Mission | `search-banner` |
| Outcome | The result page shows a coverage banner with honest counts |
| Non-goals | No provider names, endpoints, or internal ids in public HTML |
| Write scope | `src/search/**`, `tests/search/**` |
| Lease | `search-tree` |
| Verification | Targeted tests, full suite, public probe on port 4101 |
| Deadline | One day |

## Execution

1. Read the approved plan and acceptance tests.
2. Acquire the lease and confirm the base commit.
3. Implement the smallest slice.
4. Run `pytest -q tests/search` and the public probe.
5. Write `execution-log.jsonl`, `changed-files.json`, and `verification.json`.
6. Write the report and release the lease.
7. Do not merge. The integrator owns the merge.

## Public probe

```text
GET /search?q=example
  status: 200
  contains: coverage banner
  does not contain: provider names, endpoints, loopback URLs, key names
```

## Handoff

The integrator applies the branch one patch at a time, re-runs the gates, and
records the merge. If the public probe fails, the patch is rejected even if the
unit tests pass.
