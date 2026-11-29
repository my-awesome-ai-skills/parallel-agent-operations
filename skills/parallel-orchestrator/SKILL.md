---
name: parallel-orchestrator
description: Plan and run a safe wave of parallel agent conversations with roles, leases, briefs, evidence, and a close-out gate.
version: 1.0.0
---

# Parallel Orchestrator

Use this skill when one outcome needs several agent roles — for example research,
planning, implementation, review, and verification — and the work must not collide.

Do not use it to justify parallelism for a small, tightly coupled change. One
conversation and a plan is cheaper.

## Inputs

| Input | Required | Source |
| --- | --- | --- |
| Outcome and non-goals | Yes | Operator |
| Deadline and budget | Yes | Operator |
| Repository/workspace | Yes | Operator |
| Verification command and public probe | Yes | Repository rules |
| Available roles | Yes | Role catalogue |
| Write lease mechanism | Yes | Repository rules |
| Secret and permission policy | Yes | Organization rules |

## Procedure

1. **State the outcome.** Write one paragraph: what must exist, for whom, and why
   now. Write the non-goals and the deadline.
2. **Choose the smallest wave.** Start with one writer. Add read-only researchers
   or planners only if their work can run beside it without a lease.
3. **Run admission control.** Record CPU, memory, disk, ports, quotas, and the
   named reviewer. If any is unknown, do not open a write role.
4. **Write a brief per role.** Use the conversation-brief template. Include role,
   mission, outcome, non-goals, workspace, write scope, lease, plan path, evidence
   path, verification, public URL, deadline, stop conditions, and handoff.
5. **Create the registry record.** Record id, role, mission, status, workspace,
   lease, port, plan, evidence, and blocker.
6. **Approve the plan before execution.** Require a versioned plan with acceptance
   tests, rollback, and kill criteria. Do not grant a write lease before approval.
7. **Grant one write lease.** One writer per tree. Grant port/resource leases in
   the same order. Record the owner and expiry.
8. **Monitor with backoff.** Check evidence paths, not status prose. One nudge at
   10 minutes quiet; mark stalled at 20. Stop after the same failure twice.
9. **Require a handoff.** Report, execution log, changed-files manifest,
   verification manifest, captures, public-surface scan, rollback, next slice.
10. **Integrate one patch at a time.** Order by risk. Re-run full gates after each
    rebase. Record the merge and update the plan index.
11. **Close and clean up.** Release leases, stop temporary apps by PID, preserve
    evidence, and record the final status.

## Output

```text
registry: <path>
briefs: <paths>
plan index: <path>
integration report: <path>
final status: PASS | PARTIAL | BLOCKED
open follow-ups: <list>
```

## Evidence

- registry file;
- one brief per conversation;
- approved plan and index row;
- handoff reports and manifests;
- integration report;
- cleanup record.

## Stop conditions

Stop and report `BLOCKED` when:

- two writers hold the same tree;
- a secret is exposed or suspected;
- a public leak is detected;
- the same failure occurs twice;
- the plan's core assumption is contradicted;
- the budget or deadline is exhausted;
- the operator says stop.

## Anti-patterns

- Orchestrator implements product code — control and work blur.
- Worker creates another worker — unbounded fan-out.
- Two writers on one tree — lost updates.
- Plan approved after code starts — post-hoc justification.
- Status by chat message — no durable record.
- Merge without a public probe — internal leak ships.

## Portability

No absolute paths, project names, vendor endpoints, or embedded secrets. Use the
repository's own templates and commands. If the runtime has no conversation API,
use a registry file and a human coordinator.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).
