# Parallel Agent Operations

**A portable operating model for running multiple AI agent sessions against real
projects without collisions, unverifiable claims, or secret leaks.**

Most teams use one agent conversation at a time. That is safe but slow. Running
several conversations at once is faster, but it creates a new class of failures:
two writers touch the same file, a planner drifts from the code, a worker reports
"done" without evidence, or a secret ends up in a prompt. Parallel Agent
Operations is a small set of roles, leases, plans, protocols, and evidence rules
that make parallel work safe and reviewable.

The model is deliberately **agent-neutral** and **project-neutral**. It does not
depend on a particular vendor API, model, IDE, or repository host. A conversation
may be an OpenHands conversation, a Claude Code subagent, a Cursor session, a
Codex task, a custom orchestration loop, or a human pair. The same contract
applies.

## The one-screen model

```text
                     ┌──────────────────────────────┐
                     │        ORCHESTRATOR          │
                     │  intake · approve · observe  │
                     │  create · monitor · report   │
                     └──────────────┬───────────────┘
                                    │ one brief per role
          ┌─────────────────────────┼─────────────────────────┐
          │                         │                         │
   ┌──────▼──────┐           ┌──────▼──────┐           ┌──────▼──────┐
   │ RESEARCHER  │           │  IMPLEMENTER│           │  REVIEWER   │
   │ read-only   │           │ one lease   │           │ read-only   │
   │ evidence    │           │ one tree    │           │ independent │
   └──────┬──────┘           └──────┬──────┘           └──────┬──────┘
          │                         │                         │
          └─────────────┬───────────┴─────────────┬───────────┘
                        │                         │
                 ┌──────▼──────┐           ┌──────▼──────┐
                 │   EVIDENCE  │           │ INTEGRATION │
                 │ reports/log │           │ gate + PR   │
                 └─────────────┘           └─────────────┘
```

The orchestrator does not implement. Workers do not create workers. A writer holds
a lease. A reviewer is independent. Every claim points to an artifact. Integration
is a separate, gated step.

## What is in this package

| Document | What it answers |
| --- | --- |
| [docs/00-overview.md](docs/00-overview.md) | Why parallel conversations work, and when they do not |
| [docs/01-principles.md](docs/01-principles.md) | The invariants that prevent collisions and false claims |
| [docs/02-roles-and-concurrency.md](docs/02-roles-and-concurrency.md) | Roles, responsibilities, and safe concurrency limits |
| [docs/03-conversation-protocol.md](docs/03-conversation-protocol.md) | Briefs, state machine, tags, leases, handoffs, monitoring |
| [docs/04-planning-and-adversarial-review.md](docs/04-planning-and-adversarial-review.md) | Plan-before-code and five-cycle adversarial review |
| [docs/05-skills-and-context.md](docs/05-skills-and-context.md) | Portable skills, context layers, memory, and prompt hygiene |
| [docs/06-isolation-and-integration.md](docs/06-isolation-and-integration.md) | Worktrees, copies, merge queues, branching, rollback |
| [docs/07-evidence-and-observability.md](docs/07-evidence-and-observability.md) | Reports, logs, manifests, status vocabulary, metrics |
| [docs/08-security-and-secrets.md](docs/08-security-and-secrets.md) | Threat model, secret handling, permissions, supply chain |
| [docs/09-failure-modes.md](docs/09-failure-modes.md) | The failure catalogue and recovery playbook |
| [docs/10-adoption-guide.md](docs/10-adoption-guide.md) | A 30/60/90-day adoption path and maturity model |
| [docs/11-case-study.md](docs/11-case-study.md) | An anonymized three-stream wave, its conflicts, and its lessons |
| [templates/](templates/) | Brief, plan, report, registry, and skill skeletons |
| [checklists/](checklists/) | Orchestrator, worker, and integration gates |
| [examples/](examples/) | Research, code-worktree, and parallel-wave examples |
| [skills/](skills/) | Two portable skills: wave orchestration and integration gate |
| [tools/check_docs.py](tools/check_docs.py) | Repository self-check for portability and secrets |

## Quick start

1. **Write the rules.** Put the non-negotiables in one short document: one writer
   per tree, plan before code, evidence or it did not happen, no secrets in
   prompts, cleanup is part of done.
2. **Name the roles.** Start with orchestrator, researcher, implementer, reviewer,
   and integrator. Add specialists only when the work genuinely needs different
   context.
3. **Create a registry.** Record every conversation: id, role, mission, plan,
   workspace, lease, status, evidence path, blocker.
4. **Write a brief for each conversation.** Use
   [templates/conversation-brief.md](templates/conversation-brief.md). A brief
   that cannot be understood without the chat history is not a brief.
5. **Plan before code.** Run the five adversarial cycles and save a versioned
   plan. Use [templates/plan.md](templates/plan.md).
6. **Lease the write surface.** One writer per repository or worktree. Read-only
   researchers may run alongside.
7. **Execute in small slices.** Run targeted tests, append to the execution log,
   and verify on an isolated port or environment.
8. **Report with evidence.** Use
   [templates/worker-report.md](templates/worker-report.md). Every claim links to a
   file, command output, test result, screenshot, or public URL.
9. **Integrate one patch at a time.** Run the integration checklist, re-run the
   full gates, and record the merge.
10. **Close and clean up.** Release leases, stop temporary apps, preserve evidence,
    and update the plan index.

## Compatibility

| Agent runtime | How to map the model |
| --- | --- |
| OpenHands | One conversation per role; tags for role/mission/status; skills in `.agents/skills/` |
| Claude Code | One subagent or worktree session per role; skills in `.claude/skills/` or project rules |
| Cursor | One chat/workspace per role; rules and skill files in the project |
| Codex or CLI agents | One process or task per role; brief passed as a file, not pasted prose |
| Custom orchestrator | Registry, lease store, event log, and a worker launcher |
| Human team | The same roles and leases; "conversation" becomes a person or pair |

The protocol does not require an API. If the runtime cannot tag conversations,
keep the registry in a file. If it cannot lease, use a lock file or a single-writer
queue. The invariant matters more than the mechanism.

## Design rules

- **Portable.** Markdown and plain data. Relative links. No project names, absolute
  paths, vendor endpoints, or environment-specific metrics in the reusable text.
- **Agent-neutral.** A capable agent reads a brief, a plan, and a skill. No hidden
  framework call is required.
- **Evidence-first.** A status is not a result. A report must let a stranger
  reconstruct what happened.
- **Least privilege.** Read-only by default; write access is leased and scoped.
- **Small slices.** One mission, one writer, one verifiable change at a time.
- **Append-only history.** Plans, decisions, and execution logs are versioned, not
  silently rewritten.
- **Human authority.** The operator can stop, narrow, or reverse any wave. The
  protocol is a tool for judgment, not a substitute for it.

## What this is not

- It is not a claim that more agents always produce more value. Coordination has a
  cost; the model includes admission control for that reason.
- It is not a specific product, SDK, or hosted service.
- It is not a replacement for tests, code review, threat modeling, or product
  judgment.
- It is not permission to give an agent broad credentials and hope for the best.

## Related work

The adversarial planning method used here is packaged separately as
[`challenge-everything`](https://github.com/my-awesome-ai-skills/challenge-everything).
That repository contains the `devils-advocate` skill. This package describes how
to use such a skill inside a multi-conversation operating model; it does not
require that specific skill.

## Versioning

The package follows semantic versioning for the methodology:

- **major** — a change to an invariant or a breaking protocol change;
- **minor** — a new role, template, skill, or optional practice;
- **patch** — clarification, typo, or example.

See [CHANGELOG.md](CHANGELOG.md) and [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
