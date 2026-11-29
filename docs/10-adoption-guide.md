# 10 — Adoption guide

## 1. Maturity model

| Level | Name | Characteristics | Exit criterion |
| --- | --- | --- | --- |
| 0 | Single conversation | One agent, ad-hoc prompts, no evidence | A repeated failure caused by missing context |
| 1 | Written loop | Rules, brief, plan, report templates | One mission completed with evidence |
| 2 | Leased writers | One writer per tree; read-only roles; registry | A wave with zero collisions |
| 3 | Parallel wave | Researcher/planner/implementer/reviewer/integrator | A wave with independent review and clean integration |
| 4 | Measured system | Metrics, calibration, skill lifecycle, incident reviews | Two consecutive waves with stable evidence and no incidents |

Do not jump to level 3 because it sounds better. Each level earns the next.

## 2. The 30/60/90 path

### First 30 days: make the loop visible

- Write the non-negotiables (one page).
- Create a brief template, a plan template, and a report template.
- Create a registry file.
- Run one small mission with one writer and one reviewer.
- Require evidence for every claim.
- Record one failure and one prevention.

Success: a stranger can read the report and understand what happened.

### Days 31–60: add controlled parallelism

- Add a read-only researcher and a planner beside one writer.
- Add a write lease and a verification port lease.
- Add a public-surface probe.
- Run one wave with two read-only roles and one writer.
- Review the handoff quality.

Success: no collisions; evidence complete; review finds a real issue.

### Days 61–90: add integration and measurement

- Add a merge queue and an integration checklist.
- Add independent QA for the riskiest change.
- Track first-pass yield, rework, collision rate, and evidence completeness.
- Run a post-incident review.
- Version the methodology and publish the changelog.

Success: two waves with stable evidence and a rollback path for every merge.

## 3. Minimal viable protocol

If the full package is too much, start with five rules:

1. One writer per tree.
2. Plan before code.
3. Evidence or it did not happen.
4. No secrets in prompts, logs, or public pages.
5. Cleanup is part of done.

Then add one template and one checklist. The minimum is not a smaller philosophy;
it is the same philosophy with fewer artifacts.

## 4. Setup checklist

- [ ] Rules file exists and is linked from the repository README.
- [ ] Role catalogue is written.
- [ ] Registry path and lease path are chosen.
- [ ] Brief, plan, report, and integration templates exist.
- [ ] Skills directory and skill format are chosen.
- [ ] Verification command and public probe are defined.
- [ ] Secret registry and redaction rules are defined.
- [ ] Branching strategy and protected main are configured.
- [ ] One pilot mission is selected.
- [ ] One reviewer is named.
- [ ] Evidence retention is defined.

## 5. Pilot mission

Choose a mission that is:

- small enough to finish in one or two slices;
- visible enough that a bad result is obvious;
- low enough risk that a mistake is recoverable;
- representative enough to exercise plan, execute, verify, and integrate.

Good pilot: a documentation page, a small UI state, a read-only audit with a
recommendation. Bad pilot: a billing migration, a destructive schema change, a
multi-repo refactor.

## 6. Training exercises

### Exercise A — write a brief

Give two agents the same one-paragraph outcome. Ask each to write a brief with
role, scope, non-goals, lease, evidence, and stop conditions. Compare. A brief that
assumes the chat history fails.

### Exercise B — challenge a plan

Run the five cycles on a small plan. Require a pre-registered verdict and a flip
observation. Then change one assumption and see whether the verdict changes. If it
does not, the review was theater.

### Exercise C — simulate a collision

Two workers edit the same file in copies. Ask the integrator to merge. Observe the
conflict and write the resolution. Then add the lease that would have prevented it.

### Exercise D — evidence audit

Take a report with a confident claim and no artifact. Ask a reviewer to verify it.
Mark every unverifiable claim. Rewrite the report with paths and commands.

### Exercise E — rollback drill

Pick a merged change. Revert it in a branch, run the gates, and record the time to
restore. A rollback plan that has never been exercised is a hope.

## 7. Governance

- **Owner:** one person or role owns the methodology and its changelog.
- **Change control:** major changes need a plan and a review; minor changes need a
  changelog entry.
- **Versioning:** semantic version; shipped versions are immutable.
- **Review cadence:** quarterly, or after any security incident.
- **Metrics:** review signals, not individual performance scores.
- **Exceptions:** time-boxed, written, and approved; an exception is not a new
  default.

## 8. Adoption anti-patterns

| Anti-pattern | Result | Fix |
| --- | --- | --- |
| Copy the full package on day one | Ceremony without understanding | Start with five rules and one pilot |
| Parallelize before the loop works | Collisions and confusion | Earn level 2 first |
| Measure everything | Dashboard theater | Three to five signals |
| No owner | Rules drift | Name an owner and a review cadence |
| Templates without examples | Workers guess | Add one filled example per template |
| Training by reading only | No behavior change | Run the exercises |
| Punish the reporter | Hidden failures | Blameless incident review |

## 9. What success looks like

- A new operator can join a wave from the registry and the briefs.
- A reviewer can verify a claim without asking the author.
- A writer can stop and hand off without losing work.
- An integrator can merge one patch at a time with a known rollback.
- A secret incident is rare, detected fast, and rotated without debate.
- The team can explain why it parallelized, and when it chooses not to.
