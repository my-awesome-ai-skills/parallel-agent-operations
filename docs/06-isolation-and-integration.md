# 06 — Isolation, branching, and integration

## 1. Choose the cheapest safe isolation

Isolation is not one thing. Pick the smallest boundary that prevents the collision
you actually have.

| Model | Use when | Write boundary | Cost |
| --- | --- | --- | --- |
| **Read-only shared tree** | Research, audit, review, planning | None | Lowest |
| **Single writer on shared tree** | One code mission at a time | Lease + branch | Low |
| **Git worktree** | Two code writers need disjoint branches | One worktree per writer | Medium |
| **Subtree copy** | Repo is not git or the app is a small subtree | One copy per worker | Medium |
| **Container/sandbox** | Untrusted dependencies, OS-level isolation | One container per worker | High |
| **Separate environment** | Deployment, database, or destructive tests | One environment per worker | Highest |

Default: **one writer on the shared tree**, with read-only researchers and planners
running beside it. Add worktrees only when the work is genuinely disjoint and the
merge path is understood.

## 2. Git worktrees

A worktree gives each writer its own checkout and branch while sharing one object
store.

```bash
git worktree add ../worktrees/<mission> -b feat/<mission>
cd ../worktrees/<mission>
```

Rules:

- one branch per writer;
- one worktree per branch;
- never check out the same branch in two worktrees;
- run the build and tests inside the worktree;
- remove the worktree only after the report and evidence are preserved;
- do not use a worktree to bypass a write lease on a shared live tree.

Cleanup:

```bash
git worktree remove ../worktrees/<mission>
git branch -d feat/<mission>   # only after merge
```

## 3. Subtree copies

When the repository is not git, or only one app subtree changes, copy the subtree
into a worker directory. Treat the live copy as read-only.

```text
live/app/                 read-only for workers
workers/<role>/app/       writable copy
reports/<mission>/        evidence
```

The worker produces a patch or a reviewed diff. The integrator applies it to the
live tree after the lease is free. Never let two workers edit the same copy.

## 4. Branching strategy

Use trunk-based development with short-lived branches.

| Branch | Purpose | Lifetime |
| --- | --- | --- |
| `main` | Always releasable | Permanent |
| `feat/<mission>` | One feature or mission slice | Hours to days |
| `fix/<issue>` | One defect | Hours |
| `docs/<topic>` | Documentation only | Hours to days |
| `chore/<topic>` | Maintenance, dependencies, tooling | Hours |
| `release/<version>` | Optional release stabilization | Days |

Rules:

1. `main` is protected. No direct pushes except an explicitly authorized emergency.
2. Every change reaches `main` through a pull/merge request.
3. Keep branches short-lived. Rebase or merge from `main` before review.
4. One logical change per branch. Do not mix a refactor, a feature, and a docs
   rewrite.
5. Use conventional commit prefixes (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
6. Tag releases with semantic versions.
7. Delete the branch after merge.

For a documentation package, the same rules apply: `docs/<package>` branch, PR,
review, merge.

## 5. The merge queue

When several patches are ready, integrate one at a time.

```text
queue: [patch-A, patch-B, patch-C]
  │
  ├─ apply A → run full gates → merge A
  ├─ rebase B on new main → run full gates → merge B
  └─ rebase C on new main → run full gates → merge C
```

Why one at a time:

- a failure is attributable to one patch;
- conflicts are resolved against a known base;
- the public surface is verified after each change;
- rollback is a single commit, not an archaeology project.

Do not batch unrelated patches to "save time". Batching hides the cause of a
failure and makes review weaker.

## 6. Integration order

Order by risk, not by arrival:

1. **Documentation and non-runtime changes** — lowest risk.
2. **Tests and tooling** — no product behavior.
3. **Additive backend changes behind a flag** — reversible.
4. **UI/UX changes** — visible, but usually reversible.
5. **Business logic and public contracts** — higher risk.
6. **Data migrations, permissions, billing, destructive operations** — highest
   risk; separate review and rollback plan.

If two patches touch the same file, integrate the one with the smaller blast radius
first, then rebase the other and re-run the gates.

## 7. Conflict resolution

A conflict is a signal, not a nuisance.

- Read both sides and the plan before editing.
- Prefer the change that preserves the public contract.
- If both changes are valid, combine them and add a test that covers the combined
  behavior.
- Do not resolve a semantic conflict by choosing "ours" or "theirs" blindly.
- Record the resolution in the integration report.
- Re-run the full gates after resolution; a clean textual merge is not a semantic
  merge.

## 8. Integration gate

A patch may merge only when:

- [ ] The plan's acceptance tests pass.
- [ ] The full test suite passes, or the known failures are documented and accepted.
- [ ] The public surface has been probed for leaks and forbidden fields.
- [ ] The diff contains no secrets, credentials, or personal data.
- [ ] The changed-files manifest matches the actual diff.
- [ ] The rollback path is written and plausible.
- [ ] The branch is rebased on current `main`.
- [ ] An independent reviewer has approved, or the operator has accepted the risk.
- [ ] The integration report is written.

Use [../checklists/integration.md](../checklists/integration.md).

## 9. Integration report

Record:

```text
Mission:
Patches applied (order):
Base commit:
Merge commit:
Tests:
Public probes:
Conflicts and resolutions:
Deviations from plan:
Rollback:
Follow-ups:
```

Use [../templates/integration-report.md](../templates/integration-report.md).

## 10. Rollback

Every integration needs a rollback story:

| Change type | Rollback |
| --- | --- |
| Code-only, no data | Revert the merge commit; redeploy the previous build |
| Feature flag | Disable the flag; keep the code |
| Schema additive | Stop writing the new field; keep the column |
| Schema destructive | Restore from backup; requires a tested restore path |
| External integration | Disable the adapter; fall back to the previous provider |
| Public contract | Version the endpoint; do not silently change semantics |

A rollback that has never been tested is a hope. For high-risk changes, test the
rollback in a staging environment before the merge.

## 11. Integration anti-patterns

| Anti-pattern | Result | Fix |
| --- | --- | --- |
| Merge all patches at once | Failure is unattributable | One at a time |
| Integrate without re-running gates | Green branch, broken main | Full gates after rebase |
| Resolve conflicts by deleting tests | False green | Preserve tests; add a combined test |
| Merge while a writer holds the lease | Race and lost work | Wait for release |
| Skip public-surface probe | Internal leak ships | Probe public and internal views |
| No rollback plan | Slow recovery | Write and test the rollback |
| Long-lived feature branch | Painful rebase | Short-lived branches, small slices |
