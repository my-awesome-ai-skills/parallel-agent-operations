---
name: <skill-name>
description: <One sentence: when to use this skill and what job it does.>
version: 1.0.0
---

# <Skill title>

## When to use

- `<trigger>`
- `<trigger>`

Do not use this skill when `<non-trigger>`.

## Inputs

| Input | Required | Source |
| --- | --- | --- |
| `<input>` | `<yes/no>` | `<file/URL/role>` |

## Procedure

1. `<Step with a concrete action and an output.>`
2. `<Step.>`
3. `<Step.>`

## Output

```text
<exact output shape>
```

## Evidence

- `<artifact 1>`
- `<artifact 2>`

## Stop conditions

Stop and report `BLOCKED` when:

- `<condition>`
- `<condition>`

## Anti-patterns

- `<anti-pattern>` — `<why it fails>`.

## Portability

No absolute paths, no project names, no embedded secrets, no required network
calls. References are relative.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).
