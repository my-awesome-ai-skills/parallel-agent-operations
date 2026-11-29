---
name: integration-gate
description: Verify a patch against its plan, tests, public surface, secrets, and rollback, then merge one patch at a time.
version: 1.0.0
---

# Integration Gate

Use this skill when a worker has handed off a patch and the next step is to decide
whether it can reach the shared branch.

Do not use it to fix the patch. The integrator may resolve conflicts, but behavior
changes go back to the author or a new slice.

## Inputs

| Input | Required | Source |
| --- | --- | --- |
| Approved plan | Yes | Plan index |
| Worker report | Yes | Evidence path |
| Changed-files manifest | Yes | Evidence path |
| Verification manifest | Yes | Evidence path |
| Public probe | Yes, if the public surface changed | Worker/reviewer |
| Rollback path | Yes | Plan/report |
| Reviewer approval | Yes, or operator risk acceptance | Review record |

## Procedure

1. **Check preconditions.** The writer has released the lease; the branch is
   rebased on current main; the patch is one logical change.
2. **Reconcile the diff.** Compare the actual diff to the changed-files manifest.
   An unrecorded file is a stop condition.
3. **Read the evidence.** Map each acceptance test to an artifact. A claim with no
   artifact is unverified.
4. **Run the full gate.** Run the repository's full test/check command. Do not rely
   only on the worker's targeted tests.
5. **Probe the public surface.** Check status, content type, forbidden keys,
   internal names, endpoints, loopback URLs, key names, and stack traces.
6. **Scan for secrets.** Check the diff, logs, reports, and public captures. A hit
   stops the merge and triggers rotation.
7. **Check the rollback.** Confirm the revert/flag/restore path is written and
   plausible. For high-risk data changes, require a tested restore.
8. **Resolve conflicts with a test.** Do not choose "ours" or "theirs" blindly.
   Re-run the full gate after resolution.
9. **Merge one patch at a time.** Record base commit, merge commit, tests, probes,
   conflicts, deviations, rollback, and follow-ups.
10. **Close.** Update the plan index and registry; delete the branch; stop
    temporary environments.

## Output

```text
result: PASS | FAIL | BLOCKED
patch: <branch/commit>
gates: <test/public/secret/rollback>
merge commit: <sha or "none">
report: <path>
follow-ups: <list>
```

## Evidence

- integration report;
- full gate log;
- public probe capture;
- secret scan result;
- rollback note;
- merge commit.

## Stop conditions

Stop and report `BLOCKED` when:

- the writer still holds the lease;
- the diff and manifest disagree;
- a test fails and the failure is not accepted;
- a secret or public leak is found;
- the rollback is missing or untested for a high-risk change;
- the patch contains unrelated changes.

## Anti-patterns

- Merge all patches at once — failure is unattributable.
- Trust the worker's green test — public surface may still leak.
- Resolve a semantic conflict by deleting tests — false green.
- Merge while a writer holds the lease — race.
- Skip rollback for a data change — slow recovery.

## Portability

No absolute paths, project names, vendor endpoints, or embedded secrets. Use the
repository's own gate commands and templates.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).
