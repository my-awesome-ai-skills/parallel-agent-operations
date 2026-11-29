# Integration gate checklist

## Preconditions

- [ ] Writer has released the lease.
- [ ] Report and evidence are present.
- [ ] Patch is rebased on current `main`.
- [ ] Branch is short-lived and scoped to one logical change.

## Evidence

- [ ] Acceptance tests map to artifacts.
- [ ] Full suite result is recorded.
- [ ] Public-surface probe is recorded.
- [ ] Secret/leak scan is recorded.
- [ ] Changed-files manifest matches the diff.

## Risk

- [ ] Public contract unchanged, or versioned.
- [ ] No destructive data operation without a tested restore.
- [ ] Rollback path is written and plausible.
- [ ] Independent reviewer has approved, or the operator accepted the risk.

## Merge

- [ ] Apply one patch at a time.
- [ ] Resolve conflicts with a test, not a coin flip.
- [ ] Re-run full gates after conflict resolution.
- [ ] Merge commit recorded.
- [ ] Integration report written.
- [ ] Plan index and registry updated.

## Close

- [ ] Temporary environments stopped.
- [ ] Branches deleted after merge.
- [ ] Follow-ups assigned.
