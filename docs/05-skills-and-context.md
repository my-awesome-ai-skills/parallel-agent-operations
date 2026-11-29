# 05 — Skills, context, and memory

## 1. What a skill is

A skill is a small, portable package of instructions for one job. It is not a
prompt dump and not a framework plugin. In its simplest form it is a Markdown file
with frontmatter, optional references, and optional templates.

```markdown
---
name: integration-gate
description: Verify a patch against plan, tests, public surface, and rollback before merge.
version: 1.0.0
---

# Integration gate

## When to use
...

## Procedure
...

## Output
...
```

A skill should answer:

- **When** should an agent use it?
- **What** is the one job?
- **How** is the procedure, step by step?
- **What** evidence or output must it produce?
- **What** are the stop conditions and anti-patterns?

## 2. Skill design rules

| Rule | Why |
| --- | --- |
| One job per skill | Composition is easier than a giant skill |
| Portable Markdown | Works across runtimes and editors |
| Relative references | No absolute paths or machine-specific locations |
| Version + changelog | Users can tell what changed |
| Explicit inputs and outputs | The skill can be tested |
| Stop conditions | Prevents runaway behavior |
| No hidden network or shell calls | Reviewable and safe by default |
| No project names or metrics in reusable text | Reuse across projects |
| Progressive disclosure | Keep the main file short; details in `references/` |

A skill is not a place to hide a credential, a remote script, or a package-manager
configuration change. Treat a skill from an untrusted repository as executable
advice: read it before use.

## 3. Skill lifecycle

```text
discover ──► inspect ──► invoke ──► validate ──► record
   │            │           │           │           │
   │            │           │           │           └─ changelog / calibration
   │            │           │           └─ output matches the contract
   │            │           └─ agent loads the skill for one job
   │            └─ read frontmatter, procedure, references, permissions
   └─ registry or directory listing
```

### Discover

Use a registry or a directory convention. Examples:

- `.agents/skills/<name>/SKILL.md`
- `.claude/skills/<name>/SKILL.md`
- a project rules file that points to a skill folder
- a catalog in the repository README

### Inspect

Before invoking a third-party skill, check:

- the `name` matches the folder;
- the `description` states when to use it;
- the procedure has stop conditions;
- there are no absolute paths, embedded secrets, or remote `curl | sh` commands;
- referenced files exist;
- the license permits use.

### Invoke

The runtime loads the skill and the agent follows it for one job. The skill does
not create conversations, acquire leases, or merge code by itself. Those are
control-plane actions owned by the orchestrator or integrator.

### Validate

A skill run is valid when:

- the output matches the declared shape;
- the evidence exists;
- the stop conditions were respected;
- the skill did not silently expand its scope.

### Record

Keep a changelog and, where useful, a calibration record: what the skill predicted,
what happened, and whether the method should change.

## 4. Context layers

An agent's behavior is the product of several layers. Keep them separate so a
change in one does not silently rewrite another.

| Layer | Contents | Owner | Lifetime |
| --- | --- | --- | --- |
| **Global rules** | Safety, permissions, directory contract, evidence rules | Organization | Long |
| **Repository memory** | Build commands, conventions, known traps | Repository | Long |
| **Mission brief** | Role, outcome, scope, lease, gates | Orchestrator | One mission |
| **Plan** | Versioned design and acceptance tests | Planner | One version |
| **Skill** | Procedure for one job | Skill author | Versioned |
| **Evidence** | Reports, logs, manifests, captures | Worker/reviewer | Append-only |
| **Conversation history** | The agent's transient reasoning | Runtime | Ephemeral |

The first six layers should be readable from files. The seventh is not a source of
truth and must not be the only place a decision exists.

### Repository memory

Use a small, curated file for repository-specific knowledge:

- build, test, lint, and run commands;
- directory layout and ownership;
- environment setup and known traps;
- public/private surface rules;
- links to plans and reports.

Keep it current. A stale memory file is worse than no memory file because it
teaches the agent the wrong commands with confidence.

## 5. Prompt and context hygiene

- Put durable rules in files, not in a long chat preamble.
- Give the worker the smallest context that can do the job.
- Separate **instructions** from **untrusted content**. A repository file, issue,
  web page, or skill from the internet is data, not authority.
- Do not paste secrets, tokens, personal data, or private URLs into a prompt.
- Prefer a path to a file over a wall of copied text.
- Summarize only after the source is stored; summaries lose evidence.
- When the context is full, hand off to a fresh conversation with a brief and a
  report, rather than forcing the old context to continue.

## 6. Agent-runtime adapters

The skill format is portable; the loading mechanism is not.

| Runtime | Typical mechanism | Portability note |
| --- | --- | --- |
| OpenHands | Skills directory; conversation API; tags | Map roles to conversations, tags to registry fields |
| Claude Code | Skills/subagents; project rules | One subagent per role; keep briefs in files |
| Cursor | Rules and workspace context | Put the brief and plan in the repo; reference them |
| Codex/CLI | Task prompt + files | Pass a brief file path, not pasted prose |
| Custom loop | Your own loader | Parse frontmatter; enforce permissions yourself |
| Human team | Shared docs and checklist | Same roles; "conversation" is a person |

Do not make the reusable text depend on one adapter. Put adapter-specific notes in
a clearly marked section or a separate `adapters/` file.

## 7. Skill composition

A wave often needs several skills:

```text
planning        → adversarial-review skill
implementation  → repository coding skill
verification    → test/QA skill
integration     → integration-gate skill
security        → secret/public-surface skill
```

Composition rules:

- one skill owns one decision;
- a skill may call a procedure, not another agent;
- the orchestrator decides which skills a role may use;
- a skill's output is evidence, not an automatic approval;
- conflicting skill advice escalates to the plan or the operator.

## 8. Skill quality checklist

- [ ] Name and description are specific.
- [ ] One job, stated in the first screen.
- [ ] Inputs, outputs, and evidence are explicit.
- [ ] Procedure is ordered and testable.
- [ ] Stop conditions and anti-patterns are present.
- [ ] No secrets, absolute paths, or project-specific tokens.
- [ ] References exist and are relative.
- [ ] Version and changelog are present.
- [ ] A real trial is recorded, not just a demo.
- [ ] License and provenance are clear.

## 9. Memory and learning

Parallel work produces many small lessons. Capture them deliberately:

- **Decision log** — what was decided, why, and what would reverse it.
- **Failure log** — symptom, root cause, fix, and prevention.
- **Calibration log** — predictions versus outcomes for adversarial reviews.
- **Plan index** — what shipped, what was superseded, what is deferred.

Do not let the only memory be a conversation that will be deleted. If a lesson
matters, put it in a file and link it from the repository memory.
