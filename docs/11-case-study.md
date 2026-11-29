# 11 — Case study: a three-stream product wave

This is an anonymized account of applying the model to a live product. Names,
paths, and domain details are removed so the pattern can be reused.

## 1. Situation

A product had a live public app, a small team, and three independent improvement
streams:

- a **UX stream** focused on comprehension, provenance, and honest states;
- a **UI stream** focused on the visual system, components, and responsive behavior;
- a **business stream** focused on packaging, preview surfaces, and documentation.

Each stream had its own plan and its own patch. The streams were developed in
isolated copies so they would not collide. The live app remained on its production
port while the work was prepared.

## 2. Wave shape

| Role | Access | Output |
| --- | --- | --- |
| Orchestrator | Read-only for product code; governance files | Registry, briefs, merge order, status |
| UX specialist | Isolated copy; one patch | UX plan, copy/structure changes, tests |
| UI specialist | Isolated copy; one patch | UI plan, component/CSS changes, tests |
| Business specialist | Isolated copy; one patch | Business plan, mock surfaces, docs, tests |
| Integrator | Live tree under one write lease | One patch at a time, full gates, public probe |

No specialist wrote the live tree. No specialist merged its own patch.

## 3. Integration sequence

The orchestrator used this sequence for each patch:

```text
1. Read the plan and the changed-files manifest.
2. Confirm the isolated app and tests are green.
3. Apply the patch to the live tree under the write lease.
4. Run the full unit suite.
5. Start an isolated verification app on a leased port.
6. Run the end-to-end QA script against the isolated app.
7. Restart the live app on the production port.
8. Probe the public URL and run the public QA script.
9. Record the result, then release the lease for the next patch.
```

The order was chosen by risk and dependency: the visual system first, the UX
structure second, the business surfaces last. Each merge started from the previous
verified state.

## 4. What went wrong, and what the model caught

### 4.1 A structural conflict

The UX patch added a disclosure below each result card. The UI patch had already
moved the copy action into the card's index gutter. The textual patch applied, but
three hunks did not match the new markup.

**Resolution:** the integrator read both plans, placed the disclosure after the new
copy button inside the result item, and re-ran the UI contract tests. The conflict
was semantic, not a reason to choose "ours" or "theirs".

### 4.2 A design-system drift

The UX and business patches used raw color and font values. The UI stream had added
drift tests that reject raw values outside the token root.

**Resolution:** the integrator mapped each literal to the existing semantic token
(`--fs-*`, `--sp-*`, `--c-*`, `--el-*`) and re-ran the tests. The UI tests caught a
real integration defect that unit tests for the individual patches would have
missed.

### 4.3 A verification gap

The first public probe checked that the page returned `200`, but not that the new
preview banner was present. The integration report marked the route as passing
while the content check was still weak.

**Resolution:** the probe was tightened to assert the banner text, the mock flag,
and the absence of forbidden keys. A `200` is a transport result, not a product
result.

## 5. What the evidence showed

The final report answered, from files alone:

- which patches were applied, in which order;
- which tests passed and which were skipped;
- which public routes returned the expected status and content;
- which internal fields were absent from public output;
- which conflicts were resolved and how;
- how to roll back each patch.

The integration was not declared done because the tests were green. It was declared
done because the evidence was complete.

## 6. Lessons that generalize

| Lesson | Practice |
| --- | --- |
| Integration is a role, not a step | Give it a separate owner and a gate |
| Isolated patches can still conflict semantically | Re-run the full gates after each merge |
| Design-system tests catch integration drift | Keep token/contract tests in the full gate |
| A public `200` is not a product pass | Assert content, shape, and forbidden fields |
| One patch at a time makes failure attributable | Merge queue, rebase, full gates |
| Evidence must survive the conversation | Reports, logs, manifests, captures |
| Cleanup is part of done | Release leases; stop temporary apps by PID |

## 7. Mapping back to the package

| Moment in the case study | Document |
| --- | --- |
| Roles and one writer | [02-roles-and-concurrency.md](02-roles-and-concurrency.md) |
| Briefs and state transitions | [03-conversation-protocol.md](03-conversation-protocol.md) |
| Five-cycle plans | [04-planning-and-adversarial-review.md](04-planning-and-adversarial-review.md) |
| Isolated copies and merge order | [06-isolation-and-integration.md](06-isolation-and-integration.md) |
| Public probes and manifests | [07-evidence-and-observability.md](07-evidence-and-observability.md) |
| Leak and secret checks | [08-security-and-secrets.md](08-security-and-secrets.md) |
| Cleanup and stop rules | [09-failure-modes.md](09-failure-modes.md) |

## 8. The reusable shape

```text
prepare isolated patches
        │
        ▼
apply patch 1 ──► unit gate ──► isolated QA ──► live restart ──► public QA
        │
        ▼
apply patch 2 ──► unit gate ──► isolated QA ──► live restart ──► public QA
        │
        ▼
apply patch 3 ──► unit gate ──► isolated QA ──► live restart ──► public QA
        │
        ▼
final route matrix + leak scan + integration report + cleanup
```

That shape works for documentation, a web app, a service, or a data pipeline. The
commands change; the gates do not.
