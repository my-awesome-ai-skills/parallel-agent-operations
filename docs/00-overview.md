# 00 — Overview: the parallel agent operating model

## 1. The problem

A single agent conversation is easy to reason about: one context, one task list,
one writer. It is also a bottleneck. Research, planning, implementation, review,
and verification compete for the same context window and the same attention. Long
missions drift; unrelated work waits; independent review is weak because the same
conversation that wrote the code also judges it.

Parallel conversations solve that bottleneck, but only if coordination is explicit.
Without a model, parallelism produces predictable failures:

- two writers edit the same file and one silently overwrites the other;
- a planner writes a plan against a stale copy of the code;
- a worker reports "done" but cannot name the test, route, or artifact that proves it;
- a reviewer sees the author's reasoning and inherits the author's blind spots;
- a temporary app, browser, or process outlives the mission;
- a credential appears in a prompt, log, screenshot, or URL.

Parallel Agent Operations is the coordination layer that prevents those failures.
It is a set of roles, leases, plans, protocols, and evidence rules. It is not a
framework and not a product.

## 2. Three planes

Every mission has three planes. Keep them separate.

| Plane | Question | Owner | Artifacts |
| --- | --- | --- | --- |
| **Work plane** | What is being changed? | Implementer / specialist | Code, content, configuration, tests |
| **Control plane** | Who may act, where, and when? | Orchestrator | Briefs, registry, leases, approvals, plan index |
| **Evidence plane** | How do we know it happened? | Every role; reviewer checks | Reports, logs, manifests, screenshots, probes |

Most agent failures are cross-plane leaks: the work plane writes without a control
lease, or the control plane declares success without evidence. The model keeps the
planes explicit.

## 3. Why parallel conversations help

### 3.1 Context specialization

A researcher needs source catalogues, API limits, and terms. An implementer needs
the code, tests, and build commands. A reviewer needs the diff, the acceptance
criteria, and the evidence. Forcing all of that into one context dilutes attention
and increases the chance that the wrong instruction wins.

### 3.2 Independent judgment

A reviewer who did not write the change is more likely to notice a missing test, a
leaked key, or an unverified claim. Independence is a property of the conversation,
not just of the prompt. Give the reviewer the plan and the evidence, not the
author's private reasoning.

### 3.3 Wall-clock throughput

Research, planning, and read-only audits can run while one writer implements. That
is real parallelism without write collisions. It is the safest way to shorten a
mission.

### 3.4 Smaller blast radius

A worker with one mission, one worktree, and one verification environment is easier
to stop, roll back, and audit than a single conversation that has accumulated a
dozen unrelated changes.

## 4. Why parallelism is not free

Every additional conversation adds:

- **coordination cost** — briefs, status checks, handoffs, merge order;
- **context divergence** — workers may read different revisions or assumptions;
- **resource pressure** — CPU, memory, disk, ports, browser sessions, API quotas;
- **review cost** — more patches to inspect, more evidence to reconcile;
- **security surface** — more places for a secret or an over-broad permission.

The model therefore includes **admission control**: a default cap, one writer per
tree, one heavy job at a time, and a read-only bias for planners and researchers.
Parallelism is a tool for a measured bottleneck, not a default.

## 5. The operating loop

```text
intake
  │  operator states outcome, constraints, and non-goals
  ▼
brief
  │  orchestrator writes a self-contained role brief
  ▼
plan
  │  five adversarial cycles; versioned plan; acceptance tests
  ▼
approve
  │  operator or delegated approver checks scope and gates
  ▼
execute
  │  one writer, one tree, one small slice at a time
  ▼
verify
  │  targeted tests + independent probe on an isolated environment
  ▼
report
  │  human report + execution log + changed files + verification
  ▼
integrate
  │  integration gate: one patch at a time, full gates, rollback ready
  ▼
close
     release leases, stop temporary resources, update index, record decisions
```

The loop is deliberately boring. Boring loops are auditable.

## 6. The role map

| Role | Default access | Primary output |
| --- | --- | --- |
| Orchestrator | Read + governance/plan documents | Registry, briefs, status, plan index |
| Researcher | Read-only | Research note, source catalogue, evidence JSON |
| Planner | Read-only | Versioned plan with acceptance tests |
| Implementer | One leased tree | Patch, tests, execution log |
| Reviewer | Read-only | Findings with severity and file references |
| QA / verifier | Read-only; may run tests | Independent pass/fail evidence |
| Integrator | Merge queue + release branch | Merge commit, integration report |
| Security reviewer | Read-only | Threat findings, secret/permission audit |
| Documentation owner | Docs tree | Guides, references, changelog |

A conversation has one primary role. It may have a secondary role for a bounded
task, but the orchestrator must record the change. Silent role changes are a
control-plane defect.

## 7. What "done" means

A mission is done only when all of the following are true:

1. The acceptance tests in the approved plan pass, or the failure is explicitly
   recorded and accepted.
2. The evidence report lets a stranger reconstruct the change and its verification.
3. The public/private surface has been checked for leaks and forbidden fields.
4. The write lease and any port/resource leases are released.
5. Temporary apps, browsers, and processes are stopped.
6. The plan index and registry reflect the final state.
7. A rollback path exists and is written down.

A status message is not done. A commit is not done. A green local test is not done
if the public surface was not checked.

## 8. Measures of a healthy wave

Track these from files, not from memory:

| Measure | Healthy signal |
| --- | --- |
| Write collisions | zero; any collision is an incident |
| First-pass verification | most slices pass the planned gates without rework |
| Evidence completeness | every claim has a path, command, or URL |
| Handoff completeness | a new operator can resume from the report alone |
| Rework rate | declining over successive waves |
| Lead time | shorter than serial execution for the same scope |
| Resource incidents | no orphan process, port conflict, or OOM |
| Secret incidents | zero; any hit triggers rotation and review |

## 9. When not to parallelize

Do not open a wave when:

- the work is one small, tightly coupled change;
- the interface between roles is not understood yet;
- the repository has no reliable test or verification path;
- the environment cannot support another writer or app instance;
- the operator cannot review the resulting evidence;
- the mission is still searching for its question.

In those cases, use one conversation and a plan. Add parallelism only when the
bottleneck is real and the interfaces are stable.

## 10. Design stance

This model is **conservative about writes** and **generous about reading**. Many
read-only conversations can explore, measure, and challenge. One writer changes
the tree. A separate reviewer checks the result. The integrator merges only after
the evidence is complete.

That stance is the core idea. Everything else in this package is an elaboration.
