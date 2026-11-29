# Skills

Two portable skills are included as working examples of the skill format. They are
Markdown only, have no runtime dependency, and use relative references.

| Skill | Job |
| --- | --- |
| [`parallel-orchestrator`](parallel-orchestrator/SKILL.md) | Plan and run a safe wave of parallel agent conversations |
| [`integration-gate`](integration-gate/SKILL.md) | Verify and merge one patch at a time |

## Install

Copy a skill folder into the directory your agent uses for skills, or paste
`SKILL.md` into the system prompt if the runtime has no skill loader.

```text
.agents/skills/<name>/SKILL.md
.claude/skills/<name>/SKILL.md
```

## Rules

- One job per skill.
- Read the skill before invoking a third-party version.
- A skill does not create conversations, acquire leases, or merge code by itself.
- The orchestrator or integrator owns those control-plane actions.
- Keep the version and changelog current.

See [../docs/05-skills-and-context.md](../docs/05-skills-and-context.md).
