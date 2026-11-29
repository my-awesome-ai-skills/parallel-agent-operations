# 01 — Principles and invariants

These are the non-negotiables. A local practice can vary; an invariant cannot. If a
rule conflicts with a local convenience, the rule wins.

## 1. One writer per writable tree

**Rule.** At most one conversation may hold write access to a repository, worktree,
subtree, database, or other mutable surface at a time.

**Why.** Two writers cannot see each other's uncommitted changes. The second write
either overwrites the first or creates an unreviewable merge.

**Mechanism.** A lease file, a lock, a single-writer queue, or a branch-per-worker
policy. The mechanism may vary; the exclusivity may not.

**Failure prevented.** Lost work, half-merged patches, "it worked on my branch".

## 2. Plan before code

**Rule.** A mission that changes behavior, architecture, public surface, pricing,
or operations starts with a written plan. The plan is approved before the first
code edit.

**Why.** An agent can produce a plausible change to the wrong problem very quickly.
A plan makes the target, the non-goals, and the acceptance tests reviewable while
they are still cheap to change.

**Exception.** A typo, a broken link, or a one-line emergency fix may use a
lightweight change note. The exception must be recorded.

## 3. Evidence or it did not happen

**Rule.** Every claim in a report points to an artifact: a file path, a command and
its output, a test result, a screenshot, a probe response, or a public URL.

**Why.** Agent prose is not evidence. A future operator cannot distinguish a real
pass from a confident hallucination without artifacts.

**Test.** A stranger should be able to open the evidence directory and reconstruct
what changed, what was tested, and what is still broken.

## 4. Least privilege, read-only by default

**Rule.** Start every role read-only. Grant write access only to the role that
needs it, only for the mission, and only for the duration of the lease.

**Why.** Most agent damage comes from broad permissions used on the wrong target,
not from a clever attack. Narrow permissions make mistakes survivable.

**Corollary.** A planner, researcher, reviewer, or QA role does not need write
access to the product tree. It writes only its own plan, note, or report.

## 5. Explicit ownership and leases

**Rule.** Every mutable resource has an owner: a tree, a port, an app instance, a
database, a deployment slot, a shared document. Ownership is recorded, time-bounded,
and released.

**Why.** "Who is using this?" must have an answer without asking the chat history.

**Corollary.** A stale lease is broken only after the reason is recorded and the
previous owner's evidence is preserved.

## 6. Small slices, one verifiable change at a time

**Rule.** A worker ships the smallest slice that can be independently verified.
Large plans are executed in phases, not in one unreviewable commit.

**Why.** Small slices localize failure, make rollback cheap, and keep review
attention high.

**Practical limit.** If a reviewer cannot describe the change in one paragraph and
point to one gate, the slice is too large.

## 7. Independent verification

**Rule.** The author does not certify the author. A reviewer or verifier who did
not write the change checks the acceptance tests and the public surface.

**Why.** Authors inherit their own assumptions. Independence is the cheapest
available defense against confirmation bias.

**Minimum.** For a small change, an independent read-only check is enough. For a
risky change, use a separate reviewer plus an automated gate.

## 8. Public and private surfaces are different products

**Rule.** Define what the public may see before implementation. Public HTML, JSON,
headers, errors, logs, and links must not expose internal provider names, endpoints,
credentials, stack traces, private identifiers, or implementation recipes.

**Why.** A feature that works but leaks its internals is not shippable.

**Mechanism.** A public-surface manifest, a leak scanner, and a route matrix. Check
both the internal and public views.

## 9. Bounded retries, explicit escalation

**Rule.** Retry a failed operation once with a changed hypothesis. If it fails
again, stop and report `BLOCKED` with the exact gate.

**Why.** Agents can loop indefinitely, burning budget and hiding the real failure.
A bounded retry converts a loop into a decision.

**Corollary.** No unbounded polling. Use a heartbeat with backoff and a stall
threshold.

## 10. Cleanup is part of done

**Rule.** Release leases, stop temporary apps, close browser sessions, remove
worktrees or copies after the report is written, and record the final status.

**Why.** Orphan processes and stale leases are how a parallel system becomes
unreliable over time.

**Corollary.** Do not delete evidence during cleanup. Preserve the report and logs;
remove only the temporary runtime.

## 11. Agent-neutral, project-neutral artifacts

**Rule.** Reusable rules, briefs, plans, and skills are written in plain Markdown
or plain data. They use relative links and placeholders, not one project's names,
paths, endpoints, or metrics.

**Why.** A method that only works with one vendor or one repository is a habit, not
a methodology. Portability also makes review easier.

**Test.** Copy the package into a different repository and a different agent
runtime. If it needs a rewrite to be understood, it was not portable.

## 12. Append-only history, explicit change control

**Rule.** Plans, decisions, execution logs, and changelogs are versioned and
append-only in spirit. A shipped plan is not silently rewritten; a new version
supersedes it. A rule change is recorded with a date and a reason.

**Why.** Parallel work generates many small decisions. Without a history, the
system cannot learn from them or audit them.

## Decision hierarchy

When instructions conflict, use this order:

1. **Operator intent and safety constraints.**
2. **Repository or organization rules.**
3. **This protocol and its invariants.**
4. **The approved mission plan.**
5. **The worker's local preference.**

A worker must not use a local preference to override a higher layer. If the plan
conflicts with the rules, stop and escalate; do not improvise a compromise.

## Definitions

| Term | Meaning |
| --- | --- |
| **Conversation** | One agent session with a role, context, and lifecycle |
| **Role** | The job a conversation is allowed to do |
| **Mission** | A bounded outcome with a slug and acceptance tests |
| **Plan** | The versioned, approved description of the mission |
| **Lease** | Time-bounded exclusive access to a mutable resource |
| **Brief** | The self-contained instruction set for one conversation |
| **Evidence** | An artifact that supports a claim |
| **Handoff** | The report and state transfer at the end of a role |
| **Wave** | A set of conversations opened for one coordinated outcome |
| **Integration gate** | The checks required before a patch reaches the shared branch |

## The one-sentence version

> Many readers, one writer per tree, a plan before code, and evidence for every
> claim.
