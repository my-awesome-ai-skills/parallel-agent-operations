# 02 — Roles, responsibilities, and concurrency

## 1. The role catalogue

Roles are context boundaries, not job titles. A small project may combine roles; a
large one may split them. The important property is that each conversation knows
what it may and may not do.

| Role | May read | May write | Default output | Must not |
| --- | --- | --- | --- | --- |
| **Orchestrator** | Everything needed to coordinate | Governance, plan index, registry, briefs | Registry, briefs, status report | Implement product code; run the build; start the live app |
| **Researcher** | Product, public APIs, docs, data | Its own research note/evidence | Source catalogue, comparison, risk note | Edit the product tree |
| **Planner** | Product, prior plans, evidence | Its own plan | Versioned plan with acceptance tests | Implement before approval |
| **Implementer** | Assigned tree, plan, tests | One leased tree | Patch, tests, execution log | Touch another tree; merge its own change |
| **Reviewer** | Diff, plan, evidence | Review note | Findings by severity | Edit the change under review |
| **QA / verifier** | Built artifact, test environment | QA report, screenshots | Independent pass/fail evidence | Fix the code it is verifying |
| **Integrator** | Merge queue, patches, evidence | Integration branch / merge commit | Merge, integration report | Change product behavior beyond conflict resolution |
| **Security reviewer** | Code, config, secrets policy, public surface | Security report | Findings and required fixes | Print or copy secret values |
| **Docs owner** | Product and plans | Docs tree | Guides, references, changelog | Change runtime behavior silently |

## 2. Responsibility matrix

Use this as a starting point, not a bureaucracy.

| Activity | Orchestrator | Researcher | Planner | Implementer | Reviewer | Integrator |
| --- | --- | --- | --- | --- | --- | --- |
| Define outcome and non-goals | A | C | C | I | I | I |
| Gather external evidence | C | A/R | C | I | C | I |
| Write plan and acceptance tests | C | C | A/R | C | C | I |
| Approve plan | A | I | C | I | C | I |
| Acquire write lease | A | — | — | R | — | C |
| Implement slice | I | — | C | A/R | I | I |
| Run targeted tests | I | — | — | A/R | C | I |
| Independent verification | C | — | — | I | A/R | C |
| Public-surface leak check | C | C | C | R | A/R | C |
| Integrate patch | A | — | — | C | C | A/R |
| Close and clean up | A/R | C | C | R | C | C |

`A` = accountable, `R` = responsible, `C` = consulted, `I` = informed.

## 3. Concurrency limits

Start conservative. Raise a limit only after the previous wave produced no
collisions and the evidence was complete.

| Resource | Default | Hard limit | Rule |
| --- | --- | --- | --- |
| Active conversations | 1–2 | 4 | Operator-approved roles only |
| Active code writers | 1 | 1 per repo/worktree | One write lease |
| Read-only researchers/planners | 1 | 3 | May run beside one writer |
| Heavy builds/installs | 1 | 1 | No parallel full test matrices or container builds |
| App instances | 1 live + 1 verification | 2 per project | Verification uses an isolated port |
| Browser sessions | 1 per conversation | 2 total | Close when the evidence is captured |
| Deployments | 1 | 1 per environment | No two writers to one environment |

### Admission check

Before opening a wave, record:

```text
CPU:        available cores / current load
Memory:     free memory and swap
Disk:       free space on the workspace volume
Ports:      live port, verification ports, conflicts
Network:    API quotas and rate limits
Human:      who will review the evidence, and when
```

If any of these is unknown, the wave is not ready. A read-only planner may still
run; a writer may not.

## 4. Role transitions

A conversation may change role only with an explicit transition record:

```text
from: researcher
to:   planner
reason: source catalogue accepted; plan requested
effective: 2026-01-01T10:00:00Z
orchestrator: <id>
```

Rules:

- one primary role at a time;
- the new role's permissions are applied before work continues;
- write access is not inherited from a previous role;
- the transition is recorded in the registry and the conversation log;
- a reviewer never transitions into the author of the same change.

## 5. Creating a conversation

The orchestrator creates a conversation only when:

1. the outcome and non-goals are written;
2. the role and permissions are known;
3. the workspace or read-only scope is known;
4. the plan path and evidence path are known;
5. a lease or read-only slot is available;
6. the operator has approved the wave.

The brief is a file, not a chat message. Use
[../templates/conversation-brief.md](../templates/conversation-brief.md).

## 6. Monitoring

A conversation is a state machine, not a fire-and-forget job.

| State | Meaning | Orchestrator action |
| --- | --- | --- |
| `created` | Record exists; no work started | Confirm brief and permissions |
| `planning` | Reading and writing the plan | Check plan progress; no code yet |
| `approved` | Plan accepted | Grant lease and start signal |
| `executing` | Writing the slice | Watch for blockers and collisions |
| `verifying` | Running tests/probes | Check evidence paths |
| `reported` | Report written | Read the report; do not trust the title |
| `integrated` | Merged | Record merge and update index |
| `blocked` | Cannot proceed | Resolve or close; do not loop |
| `closed` | Done or abandoned | Release leases; preserve evidence |

Heartbeat guidance:

- poll every 30–60 seconds with backoff;
- a conversation with no new event for 20 minutes is **stalled**;
- a stalled conversation gets one nudge, then a stop-and-report decision;
- never poll in a tight loop; never let monitoring become the work.

## 7. Anti-patterns

| Anti-pattern | Why it fails | Correct move |
| --- | --- | --- |
| Orchestrator implements | Control and work blur; no independent check | Keep orchestrator read-only for product code |
| Worker creates another worker | Unbounded fan-out; ownership disappears | Orchestrator creates all conversations |
| Two writers on one tree | Lost updates and unreviewable merges | Lease one tree; use worktrees for disjoint work |
| Reviewer reviews own work | Confirmation bias | Separate reviewer or independent verifier |
| Planner writes code "to save time" | Plan becomes post-hoc justification | Freeze the plan before implementation |
| Every role gets write access | Blast radius grows | Read-only by default; lease only what is needed |
| Status by chat message | No durable record | Report file + registry update |
| "Done" without a gate | Unverified claims | Evidence contract and acceptance tests |
| Parallel heavy builds | OOM, throttling, flaky failures | One heavy job at a time |
| Silent role change | Permissions and evidence no longer match | Explicit transition record |

## 8. A safe wave

A typical wave for one product area:

```text
Wave: checkout-flow
  orchestrator   read-only coordination
  researcher     read-only: payment provider constraints
  planner        read-only: plan + five adversarial cycles
  implementer    lease: checkout subtree, port 4101
  reviewer       read-only: diff + evidence
  qa             read-only: browser checks, port 4101
  integrator     merge queue after all gates
```

The researcher and planner may run together. The implementer waits for the
approved plan. The reviewer and QA wait for the implementer's report. The
integrator waits for the reviewer and QA. No role starts another role.

## 9. Staffing a small project

If there is only one human and two agent slots:

- slot A: orchestrator + planner (read-only);
- slot B: implementer (leased tree);
- after the report: switch slot A to reviewer/QA.

If there is only one slot, do not parallelize. Use one conversation and the same
plan/evidence discipline. The discipline is the value; the concurrency is optional.
