# 04 — Planning and adversarial review

## 1. Why plan before code

An agent can produce a plausible implementation of the wrong problem faster than a
human can notice the mismatch. A written plan makes the target, the non-goals, the
evidence, and the rollback reviewable while they are still cheap to change.

The plan is not a formality. It is the contract between the operator, the worker,
and the reviewer. If the plan is vague, the implementation will be vague in a way
that tests cannot catch.

## 2. The five-cycle adversarial review

Use five cycles before implementation for any plan, architecture, public surface,
pricing, or operational change. The cycles are deliberately repetitive: each one
attacks a different layer, and each one must be allowed to change the plan.

The `devils-advocate` skill in
[`challenge-everything`](https://github.com/my-awesome-ai-skills/challenge-everything)
is one implementation. The protocol below is agent-neutral; any rigorous review
method that produces the same fields is acceptable.

### Cycle contract

Every cycle records:

| Field | Requirement |
| --- | --- |
| **Pre-registered verdict** | Keep / revise / stop, written before examining evidence |
| **Flip observation** | The single observation that would change the verdict |
| **Steelman** | The strongest case for the plan |
| **Alternative** | The strongest case for the best competing option |
| **Claims** | Each claim with unit, evidence, confidence, and `n` |
| **Lenses** | Which attack surfaces were examined |
| **Root causes** | At most three causes behind the findings |
| **Revision** | What changed in the plan because of this cycle |
| **What changed** | A one-line delta, not "we considered it" |

### The five cycles

| Cycle | Question | Typical attack surfaces |
| --- | --- | --- |
| **1. Leverage** | Is this the right problem, and is a plan the right response? | Outcome, urgency, opportunity cost, simpler alternatives |
| **2. Evidence** | What do we actually know, and what is assumed? | Baselines, sample size, measurement, missing data, conflicting sources |
| **3. Design** | Will the proposed design survive contact with reality? | Interfaces, failure modes, privacy, security, operations, reversibility |
| **4. Execution** | Can this team and environment deliver it? | Skills, time, dependencies, capacity, review load, rollout |
| **5. Honesty** | What are we likely to fool ourselves about? | Success theater, vanity metrics, hidden costs, kill criteria, post-hoc rationalization |

### Evidence states

Do not use a single confidence score. Use states:

| State | Meaning |
| --- | --- |
| **Strong** | Independent, reproducible evidence with a named unit and adequate `n` |
| **Partial** | Some evidence, but a material gap or a single source |
| **Absent** | No evidence; the claim is an assumption |
| **Negative** | Evidence points against the claim |
| **Unmeasurable** | The claim cannot be tested before the decision deadline |

A plan that relies on **absent** evidence must say so and name the test that would
create evidence. A plan that relies on **unmeasurable** evidence must be framed as
a reversible bet with a review date, not a conclusion.

### No fake precision

Avoid percentages, weighted scores, and confidence decimals unless the unit and
the sample support them. "70% confident" is usually a feeling wearing a number.
Prefer: "three of four providers returned the field in 20 samples; the fourth
omitted it in all 20."

## 3. Plan structure

A plan must contain:

1. **One-screen answer** — what changes, for whom, and why now.
2. **Current state** — measured baseline, not a narrative.
3. **Goals and non-goals** — the non-goals are as important as the goals.
4. **Decision summary** — the choices already made and the alternatives rejected.
5. **Five-cycle ledger** — the output of the adversarial review.
6. **Work breakdown** — numbered items, each with ID, value, risk, dependencies,
   acceptance test, effort, and evidence.
7. **Architecture and boundaries** — data flow, trust boundaries, public/private
   surface, permissions.
8. **Phases and smallest shippable slice** — what ships first and what is deferred.
9. **Verification plan** — exact commands, routes, probes, and pass/fail gates.
10. **Rollback** — how to undo the change and what data is affected.
11. **Kill criteria** — the observations that should stop the work.
12. **Reporting and logging** — where the evidence will live and what it contains.
13. **Open questions and assumptions** — with an owner and a resolution date.

Use [../templates/plan.md](../templates/plan.md).

## 4. Acceptance tests

Every work item needs at least one acceptance test that a reviewer can run without
asking the author what "done" means.

Good acceptance tests are:

- **observable** — a route, response, file, screenshot, metric, or command output;
- **specific** — a value, shape, or threshold, not "works";
- **bounded** — one test per claim;
- **independent** — a reviewer can run it on a clean environment;
- **safe** — no production mutation, no real charge, no secret exposure.

Examples of weak and strong tests:

| Weak | Strong |
| --- | --- |
| "Search works" | `GET /search?q=x` returns 200 and at least one result with a publisher domain |
| "No secrets leak" | Public HTML/JSON contains no `api_key=`, `Authorization:`, loopback URL, or provider id |
| "Performance is good" | p95 latency over 30 runs is below the declared budget |
| "Pricing page exists" | `GET /pricing` returns 200, four tiers, and a visible preview banner |

## 5. Versioning plans

Plans are append-only history.

- Save as `plans/vN-<slug>.md`.
- Add a row to `plans/00-README-vN.md` (the current index).
- A shipped plan is not silently edited. A new plan supersedes it.
- A status change on a shipped plan is allowed only as a dated note or a new
  version.
- The plan index is the map; the plan is the contract; the report is the evidence.

This prevents the common failure where a plan is rewritten after the fact to match
whatever was implemented.

## 6. Kill criteria

Every plan names the observations that should stop the work. Examples:

- a required source returns errors above the declared error budget;
- a security review finds a credential or a public leak;
- the measured cost exceeds the approved budget;
- the smallest slice cannot be verified independently;
- the interface requires a breaking change to a public contract;
- the deadline passes before the decisive test can run.

A kill criterion is not a threat. It is a pre-commitment that protects the operator
from sunk-cost reasoning.

## 7. Deadline-aware decisions

If the decisive test cannot finish before the decision is due:

- state the missing evidence;
- make the smallest reversible bet;
- name the review date and the observation that would reverse it;
- avoid claiming a conclusion.

A reversible bet with a review date is honest. A confident conclusion without
evidence is not.

## 8. Planning anti-patterns

| Anti-pattern | Symptom | Fix |
| --- | --- | --- |
| Plan theater | Plan exists but no decision depends on it | Require a decision summary and acceptance tests |
| Post-hoc plan | Plan is written after code to justify it | Freeze the plan before implementation |
| Infinite scope | Every idea is a work item | Non-goals and a smallest slice |
| Evidence theater | Citations exist but do not support the claim | Evidence state per claim, with `n` |
| Metric worship | One number replaces judgment | Multiple signals and a qualitative review |
| No kill criteria | Work continues after the premise fails | Pre-register stop conditions |
| Single-cycle review | One pass, then implementation | Five cycles with a written delta each |
| Reviewer as author | Same conversation approves its own work | Independent review |

## 9. Minimum viable plan

For a small, low-risk change, a one-page plan is enough:

```text
Outcome:
Non-goals:
Baseline:
Change:
Acceptance tests:
Rollback:
Kill criteria:
Evidence path:
```

The size may shrink. The fields may not disappear.
