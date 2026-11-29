# 09 — Failure modes and recovery

## 1. The catalogue

| # | Failure | Symptom | Root cause | Prevention | Recovery |
| -: | --- | --- | --- | --- | --- |
| 1 | **Write collision** | One writer's change disappears; unexplained diff | Two writers on one tree | One lease per tree; worktrees for disjoint work | Stop both; recover from evidence/backup; replay one patch |
| 2 | **Stale lease** | Worker cannot start; lease owner is gone | No expiry or cleanup | Expiry, owner file, heartbeat | Verify owner closed; preserve evidence; break lease with record |
| 3 | **Plan theater** | Plan exists but no decision depends on it | Plan written to satisfy a checkbox | Decision summary, acceptance tests, approval gate | Re-plan; do not implement until tests exist |
| 4 | **Evidence theater** | Confident report, no artifacts | Status treated as proof | Claim → artifact table; independent review | Re-run gates; mark unverified claims |
| 5 | **Context drift** | Worker edits stale code or wrong branch | Long-lived context, no rebase | Short slices; re-read plan; rebase before verify | Stop; rebase; re-run tests |
| 6 | **Runaway loop** | Repeated identical tool calls; cost climbs | No retry bound | One retry; stop on same failure | Stop; capture error; escalate |
| 7 | **Orphan process** | Port busy; old app still serving | Cleanup skipped | PID-specific stop; lease release checklist | Find PID; stop; verify port; preserve logs |
| 8 | **Secret exposure** | Token in log, prompt, screenshot, or URL | Secret printed or pasted | Registry, redaction, `SET`/`UNSET` | Revoke, rotate, audit, remove public copy |
| 9 | **Public leak** | Internal provider/endpoint visible publicly | Public/private surface not separated | Public manifest; leak scan; probe | Remove; rotate if needed; add regression test |
| 10 | **Integration conflict** | Clean text merge, broken behavior | Semantic conflict | One-at-a-time merge; combined test | Revert; resolve with a test; re-run gates |
| 11 | **Over-parallelization** | OOM, throttling, flaky tests, review backlog | Too many writers/builds | Admission control; caps | Pause new work; drain; reduce concurrency |
| 12 | **Reviewer bias** | Author approves own work | Same conversation | Independent reviewer | Re-review with fresh context |
| 13 | **Skill sprawl** | Many overlapping skills; unpredictable behavior | No ownership or versioning | One job per skill; catalog; changelog | Consolidate; deprecate; pin versions |
| 14 | **Model drift** | Output quality changes after a model update | No evaluation | Golden tasks; calibration log | Re-baseline; adjust prompts/skills |
| 15 | **Cost blowout** | Budget consumed before evidence | No budget or stop condition | Budget per mission; heartbeat | Stop; preserve partial evidence; re-scope |
| 16 | **Premature merge** | Main broken; no rollback | Merge before gates | Integration checklist; protected main | Revert; restore; post-incident review |
| 17 | **Handoff loss** | New worker cannot resume | Report lacks context | Handoff template; evidence paths | Reconstruct from logs; improve template |
| 18 | **Scope creep** | Plan grows; no shippable slice | No non-goals | Non-goals; smallest slice; kill criteria | Cut to the smallest slice; defer the rest |

## 2. Stop rules

Stop immediately and report `BLOCKED` when:

- a secret is exposed or suspected;
- two writers have touched the same tree;
- the same failure occurs twice;
- a public leak is detected;
- the live environment is being modified without a lease;
- the evidence contradicts the plan's core assumption;
- the cost or time budget is exhausted;
- the operator says stop.

Do not "finish the slice first". A security or collision incident gets worse with
more writes.

## 3. Recovery sequence

```text
1. Stop new writes.
2. Preserve logs, reports, screenshots, and process state.
3. Identify the blast radius: files, ports, secrets, public URLs, data.
4. Contain: revoke, disable, roll back, or isolate.
5. Recover from the last verified state.
6. Re-run the gates.
7. Record the incident and the prevention.
8. Resume only with an explicit decision.
```

## 4. Post-incident review

A short review is enough:

```text
Incident:
Date/time:
Detected by:
Impact:
Timeline:
Root cause (one sentence):
What worked:
What failed:
Prevention (owner, date):
Follow-up test or rule:
```

Do not blame a model or a person. Fix the system: a missing lease, a missing gate,
a vague brief, an over-broad permission, or an unredacted log.

## 5. Early-warning signals

| Signal | Likely failure | Action |
| --- | --- | --- |
| Same file in two patches | Collision | Check leases; sequence the patches |
| Test count drops | Deleted tests to get green | Reject; restore tests |
| "Done" with no path | Evidence theater | Request artifact or mark unverified |
| Public page grows unexpectedly | Leak or debug output | Diff and scan |
| Repeated retry of one command | Runaway loop | Stop after one retry |
| Port already in use | Orphan process | Identify PID; stop; release lease |
| Review time exceeds build time | Over-parallelization | Reduce wave size |
| Plan changes after code starts | Post-hoc justification | Freeze plan; new version |
| New dependency without review | Supply chain risk | Review and pin |
| Cost curve steepens | Context or loop problem | Inspect token usage; condense or stop |

## 6. The "five whys" for agent systems

Ask why until you reach a system cause, not a model behavior:

1. Why did the public page leak a provider name? → The template used an internal
   field.
2. Why did the template use it? → The public/private mapping was not explicit.
3. Why was it not explicit? → The plan had no public-surface manifest.
4. Why no manifest? → The plan template did not require one.
5. Why not? → The methodology lacked a gate.

Fix the template, not just the line.
