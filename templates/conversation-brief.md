# Conversation brief — `<mission>`

> Copy this file into the mission workspace. Replace every `<...>` placeholder.
> If a field is unknown, write `UNKNOWN` and resolve it before execution.

## Identity

| Field | Value |
| --- | --- |
| Conversation id | `<id>` |
| Role | `<role>` |
| Mission | `<mission-slug>` |
| Owner | `<orchestrator-id>` |
| Created | `<ISO-8601 UTC>` |
| Deadline | `<ISO-8601 UTC>` |

## Outcome

`<One paragraph: what must exist at the end, for whom, and why.>`

## Non-goals

- `<What must not be changed or claimed.>`
- `<What is explicitly deferred.>`

## Scope

| Field | Value |
| --- | --- |
| Workspace | `<repo-or-subtree>` |
| Read scope | `<paths or "entire repo">` |
| Write scope | `<exact paths, or "none — read-only">` |
| Write lease | `<lease-name, or "none">` |
| Port/resource lease | `<port or resource, or "none">` |

## Plan and evidence

| Field | Value |
| --- | --- |
| Plan path | `<plans/vN-slug.md>` |
| Plan status | `<draft / approved>` |
| Evidence path | `<reports/<mission>/>` |
| Report template | `templates/worker-report.md` |

## Verification

- Targeted tests: `<command>`
- Full gate: `<command>`
- Public probe: `<URL and expected result>`
- Leak scan: `<command or checklist>`
- Environment: `<commit, branch, port, build id>`

## Stop conditions

Stop and report `BLOCKED` if:

- a secret is exposed or suspected;
- another writer holds the lease;
- the same failure occurs twice;
- a public leak is detected;
- the plan's core assumption is contradicted;
- the deadline or budget is exhausted.

## Handoff

- Receiver: `<role or person>`
- Required output: `<report + evidence + patch>`
- Next slice: `<id or "none">`

## First action

`<Read the plan, confirm the scope, and reply ACK or BLOCKED. Do not edit before the lease.>`
