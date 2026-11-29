# Example — a read-only research conversation

## Brief

| Field | Value |
| --- | --- |
| Role | `researcher` |
| Mission | `provider-landscape` |
| Outcome | A source catalogue with terms, limits, auth model, and a recommendation |
| Non-goals | No code changes; no pricing negotiation; no account creation |
| Workspace | Read-only repository and public docs |
| Write scope | `reports/provider-landscape/` only |
| Lease | None |
| Verification | Two independent sources per material claim |
| Deadline | 2 business days |

## What the researcher does

1. Reads the plan's questions and the existing source catalogue.
2. Collects public documentation for each candidate provider.
3. Records, for each provider: purpose, input/output shape, auth model, rate limit,
   terms, failure behavior, and evidence URL.
4. Marks each claim `strong`, `partial`, `absent`, `negative`, or `unmeasurable`.
5. Writes `source-eval.json` and a one-page recommendation.
6. Stops at the deadline and reports what is still unknown.

## Evidence

```text
reports/provider-landscape/
├── 00-README.md
├── source-eval.json
├── notes/
│   ├── provider-a.md
│   └── provider-b.md
└── links.md
```

## Handoff

The planner receives the catalogue and the evidence states. It does not receive a
claim that a provider is "best" without the unit and the sample behind it.

## Why this is safe

The role is read-only. It cannot change the product or the live environment. It can
run beside an implementer without a write lease. Its output is evidence, not an
approval.
