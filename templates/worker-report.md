# Worker report — `<mission>`

## Identity

| Field | Value |
| --- | --- |
| Conversation id | `<id>` |
| Role | `<role>` |
| Mission | `<mission>` |
| Plan | `<path>` |
| Workspace | `<path>` |
| Lease | `<name or "none">` |
| Started / ended | `<ISO-8601 UTC>` |

## Outcome

`<One paragraph: what shipped, and what did not.>`

## What changed

| Path | Change | Why |
| --- | --- | --- |
| `<path>` | `<added/modified/deleted>` | `<reason>` |

## Verification

| ID | Check | Command/probe | Status | Evidence |
| --- | --- | --- | --- | --- |
| V01 | `<check>` | `<command>` | `PASS/FAIL/SKIP/BLOCKED` | `<path>` |
| V02 | Public surface | `<URL>` | `<status>` | `<path>` |
| V03 | Leak scan | `<command>` | `<status>` | `<path>` |

## Public surface

- Public URL: `<URL or "not applicable">`
- Forbidden keys/strings checked: `<list>`
- Result: `<PASS/FAIL/BLOCKED>`

## What did not ship

- `<item>` — `<reason>` — `<next step or owner>`

## Blockers

`<None, or the exact gate, attempted fix, and decision needed.>`

## Rollback

`<How to undo this slice; data impact; tested or not.>`

## Evidence

```text
reports/<mission>/
├── 00-README.md
├── execution-log.jsonl
├── changed-files.json
├── verification.json
├── screenshots/
└── public/
```

## Next slice

`<ID and one-line scope, or "none".>`
