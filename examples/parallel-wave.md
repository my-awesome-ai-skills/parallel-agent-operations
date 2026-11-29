# Example — a three-role parallel wave

## Wave

```text
Wave: onboarding
  orchestrator   read-only coordination
  researcher     read-only: user questions and support themes
  planner        read-only: five-cycle plan
  implementer    lease: onboarding subtree
  reviewer       read-only: independent review
  integrator     merge queue
```

## Timeline

| Time | Event |
| --- | --- |
| 09:00 | Orchestrator writes briefs for researcher and planner |
| 09:05 | Researcher and planner start; both read-only |
| 10:30 | Researcher hands off themes and evidence |
| 11:00 | Planner incorporates evidence and writes v1 plan |
| 11:15 | Operator approves the plan |
| 11:20 | Implementer acquires the lease and starts the smallest slice |
| 13:00 | Implementer reports; reviewer starts |
| 13:40 | Reviewer finds a missing empty-state test |
| 14:00 | Implementer fixes the test under the lease |
| 14:30 | Reviewer passes; QA probes the public surface |
| 15:00 | Integrator merges one patch and records the result |

## What made it safe

- The researcher and planner were read-only; they could run together.
- The implementer was the only writer and held a lease.
- The reviewer did not write the change.
- The integrator merged only after evidence existed.
- The public surface was probed after the merge.

## What would have made it fail

- Starting the implementer before the plan was approved.
- Letting the reviewer fix the code it was reviewing.
- Merging all three patches at once.
- Treating a green unit test as a public-surface pass.
- Leaving the verification app running after the report.
