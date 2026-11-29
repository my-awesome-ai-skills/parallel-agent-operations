# Worker checklist

## Start

- [ ] Read the brief and the plan.
- [ ] Confirm role, scope, non-goals, and deadline.
- [ ] Reply `ACK` or `BLOCKED`.
- [ ] Acquire the write lease if the role writes.
- [ ] Record the starting commit, branch, and environment.
- [ ] Confirm the verification command and public probe.

## Plan

- [ ] Re-read the acceptance tests.
- [ ] Identify the smallest slice.
- [ ] Write the execution-log entry plan.
- [ ] Check stop conditions before editing.

## Execute

- [ ] Edit only within the leased scope.
- [ ] Make one verifiable change at a time.
- [ ] Run targeted tests after each slice.
- [ ] Append to `execution-log.jsonl`.
- [ ] Never print a secret; check `SET`/`UNSET` only.

## Verify

- [ ] Targeted tests pass.
- [ ] Full gate passes, or the failure is documented.
- [ ] Public surface probed for forbidden fields/leaks.
- [ ] Screenshots captured for visible changes.
- [ ] Evidence tied to a commit/build and timestamp.

## Handoff

- [ ] Human report written.
- [ ] Changed-files manifest written.
- [ ] Verification manifest written.
- [ ] Rollback path written.
- [ ] Lease released.
- [ ] Temporary resources stopped.
- [ ] Registry status updated.
