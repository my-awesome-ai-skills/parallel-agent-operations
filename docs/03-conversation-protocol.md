# 03 — Conversation protocol

A conversation is a **role with a lease and a lifecycle**, not a free-for-all
terminal. This document defines the contract between the orchestrator and every
worker.

## 1. Lifecycle

```text
created ──► briefed ──► planning ──► approved ──► executing ──► verifying
   │            │            │            │            │            │
   │            │            │            │            └────► blocked ──► closed
   │            │            │            └──────────────────────► closed
   │            │            └───────────────────────────────────► closed
   │            └────────────────────────────────────────────────► closed
   └─────────────────────────────────────────────────────────────► closed
                                                              reported ──► integrated
```

| State | Entry condition | Exit condition |
| --- | --- | --- |
| `created` | Registry record exists | Brief is attached |
| `briefed` | Brief is complete | Worker acknowledges scope |
| `planning` | Worker starts plan/audit | Plan is written or audit is complete |
| `approved` | Plan accepted by operator/delegate | Lease granted |
| `executing` | Lease held | Slice is implemented |
| `verifying` | Tests/probes run | Evidence is written |
| `reported` | Report exists | Integrator accepts or rejects |
| `integrated` | Merge complete | Registry/index updated |
| `blocked` | A gate cannot pass | Resolved or closed with reason |
| `closed` | Done, abandoned, or superseded | Leases released; evidence preserved |

A worker must not skip `planning` for behavior-changing work. A worker must not
enter `integrated` on its own; integration is a separate gate.

## 2. The brief contract

A brief is self-contained. A new worker must be able to start from the brief plus
the referenced files, without the orchestrator's chat history.

Required fields:

| Field | Question it answers |
| --- | --- |
| `role` | What job is this conversation allowed to do? |
| `mission` | What bounded outcome is it responsible for? |
| `outcome` | What user or system result must exist at the end? |
| `non_goals` | What must not be changed or claimed? |
| `workspace` | Which repository, subtree, or read-only scope? |
| `write_scope` | Exactly which paths may be written, if any? |
| `plan_path` | Where is the approved plan? |
| `evidence_path` | Where must the report and evidence go? |
| `lease` | Which write lease or read-only slot? |
| `verification` | Which tests, probes, ports, or environments? |
| `public_url` | Which public URL must be reported, if any? |
| `deadline` | When is the decision due? |
| `stop_conditions` | What must cause an immediate stop? |
| `handoff` | Who consumes the output, and in what format? |

If a field is unknown, write `UNKNOWN` and resolve it before `executing`. A brief
with missing scope is a blocker, not an invitation to improvise.

Use [../templates/conversation-brief.md](../templates/conversation-brief.md).

## 3. Registry record

Keep one machine-readable record per conversation. A JSON file is enough; a
database or API is optional.

```json
{
  "id": "conv-0001",
  "title": "Checkout flow — implementation",
  "role": "implementer",
  "mission": "checkout-flow-p1",
  "status": "executing",
  "workspace": "<workspace>/checkout",
  "write_scope": ["src/checkout/**", "tests/checkout/**"],
  "write_lease": "checkout-tree",
  "port_lease": 4101,
  "plan": "plans/v3-checkout-flow.md",
  "evidence": "reports/checkout-flow-p1/",
  "started_at": "2026-01-01T09:00:00Z",
  "last_seen": "2026-01-01T09:14:00Z",
  "deadline": "2026-01-01T12:00:00Z",
  "blocker": null
}
```

Recommended fields for the registry as a whole:

```json
{
  "registry_version": 1,
  "updated_at": "2026-01-01T09:14:00Z",
  "write_leases": {
    "checkout-tree": {
      "owner": "conv-0001",
      "acquired_at": "2026-01-01T09:02:00Z",
      "expires_at": "2026-01-01T11:02:00Z"
    }
  },
  "port_leases": {
    "4101": {"owner": "conv-0001", "expires_at": "2026-01-01T11:02:00Z"}
  },
  "workers": []
}
```

Use [../templates/registry.json](../templates/registry.json).

## 4. Tags and labels

If the runtime supports tags, keep them short and stable. If it does not, the
registry is the source of truth.

| Key | Example | Notes |
| --- | --- | --- |
| `role` | `implementer` | One primary role |
| `mission` | `checkout-flow-p1` | Stable slug |
| `plan` | `v3` | Plan version, not a path |
| `status` | `executing` | State machine value |
| `domain` | `payments` | Optional grouping |
| `owner` | `orchestrator` | Who created it |
| `lease` | `checkout-tree` | Write lease name, or `none` |
| `port` | `4101` | Verification port, or `none` |
| `result` | `pass` | Only after verification |

Never put secrets, personal data, full URLs with credentials, or long prose in
tags.

## 5. Messages

Use a small vocabulary. Long explanations belong in files.

| Message | Sender | Content | Required response |
| --- | --- | --- | --- |
| `BRIEF` | Orchestrator | Brief path + mission + scope | `ACK` or `BLOCKED` |
| `ACK` | Worker | Scope accepted; plan/audit starting | None |
| `PLAN_READY` | Worker | Plan path + gate summary | Approval or revision |
| `START` | Orchestrator | Lease granted; begin execution | `STATUS` |
| `STATUS` | Worker | State, current slice, evidence path | None |
| `BLOCKED` | Worker | Exact gate, attempted fix, needed decision | Orchestrator decision |
| `HANDOFF` | Worker | Report path + changed files + verification | Review/integration |
| `STOP` | Orchestrator | Stop now; preserve evidence; release lease | `CLOSED` |
| `CLOSED` | Worker | Final state, lease released, cleanup done | Registry update |

A `STATUS` message must name a file or a gate. "Still working" is not a status.

## 6. Leases

### 6.1 Write lease

A write lease is exclusive. Acquire it before the first edit and release it only
after the slice is verified or blocked.

Generic lock-file pattern:

```text
acquire:
  create locks/<tree>.lock atomically
  write locks/<tree>.owner with conversation id, timestamp, expiry
  fail if the lock exists and is not expired

release:
  verify the owner is this conversation
  remove the owner file
  remove the lock
```

On a Unix-like system, an advisory file lock is usually enough:

```bash
mkdir -p locks
flock -n locks/checkout-tree.lock -c 'echo "owner=<conversation-id>" > locks/checkout-tree.owner'
```

The command is an example, not a requirement. On another platform, use an
equivalent atomic create or a single-writer queue.

### 6.2 Port and resource leases

A verification app, browser profile, database, or deployment slot is also a
resource. Lease it the same way. Record the port, process id, start time, and
owner. Release it on close.

### 6.3 Stale leases

Break a stale lease only when:

1. the expiry has passed or the owner is confirmed closed;
2. the reason is recorded in the registry;
3. the previous owner's evidence is preserved;
4. the new owner is recorded before the next edit.

Never "just edit" around a lease. That is a collision, not a workaround.

## 7. Heartbeats and stall handling

| Signal | Healthy | Warning | Action |
| --- | --- | --- | --- |
| New event | every few minutes | 10 minutes quiet | Send one nudge |
| No progress | — | 20 minutes quiet | Mark stalled; ask for a report |
| Repeated failure | one retry | same failure twice | Stop; escalate with the exact error |
| Resource pressure | below thresholds | memory/disk/load near limit | Pause new writers |
| Lease age | within window | past expiry | Break only with the stale-lease procedure |

Monitoring is read-only. The orchestrator may inspect events, reports, and
processes; it must not implement the mission while monitoring it.

## 8. Handoff

A handoff is complete only when the receiver can continue without asking the
sender. The handoff package contains:

- the human report;
- the execution log;
- the changed-files manifest with hashes;
- the verification manifest with commands and results;
- screenshots or captures for UI changes;
- the public-surface scan;
- the rollback path;
- the next slice or an explicit "none".

Use [../templates/worker-report.md](../templates/worker-report.md).

## 9. Close and cleanup

Close checklist:

- [ ] Acceptance tests pass, or the failure is recorded and accepted.
- [ ] Report and evidence are written.
- [ ] Write lease released.
- [ ] Port/resource leases released.
- [ ] Temporary app/browser/process stopped by specific PID.
- [ ] Worktree/copy removed only after evidence is preserved.
- [ ] Registry status is `closed` or `integrated`.
- [ ] Plan index updated.
- [ ] Blocker or follow-up recorded.

## 10. Runtime-neutral implementation

The protocol can be implemented with:

- an API that creates conversations and exposes events;
- a CLI that launches one process per role;
- an IDE with one chat per role;
- a shared registry file and a human coordinator;
- a workflow engine with a single-writer queue.

The mechanism changes. The contract does not: a self-contained brief, an explicit
state, an exclusive lease, a report with evidence, and a clean close.
