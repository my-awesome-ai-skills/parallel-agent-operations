# 07 — Evidence, reporting, and observability

## 1. The evidence contract

A report is not evidence. Evidence is an artifact that another person can inspect
without trusting the author.

Every material claim must have:

| Element | Example |
| --- | --- |
| **Claim** | "The public result page shows the new coverage banner." |
| **Artifact** | `reports/<mission>/screenshots/result-1440.png` |
| **Command or probe** | `GET /search?q=...` |
| **Result** | `200`, expected text present, no forbidden keys |
| **Timestamp** | ISO-8601 UTC |
| **Environment** | commit, branch, port, public URL, or build id |

If a claim cannot be tied to an artifact, mark it as an assumption or remove it.

## 2. Evidence directory

A portable layout:

```text
reports/<mission>/
├── 00-README.md              # human report
├── execution-log.jsonl       # append-only slice log
├── changed-files.json        # paths + SHA-256 hashes
├── verification.json         # commands, status, evidence
├── public/                   # public-surface captures
├── screenshots/              # UI/UX captures
├── logs/                     # test/build/app logs
└── patches/                  # optional patch files
```

Keep the layout stable across missions. A stranger should know where to look
without reading the conversation.

## 3. Human report

The report answers, in order:

1. What was the mission and role?
2. What shipped?
3. What did not ship, and why?
4. What tests and probes passed or failed?
5. What is live, and at which public URL?
6. What is blocked?
7. What is the rollback?
8. What is the next slice?

Use [../templates/worker-report.md](../templates/worker-report.md).

## 4. Execution log

Append one JSON object per slice. Never rewrite history; add a new record.

```json
{"ts":"2026-01-01T10:10:00Z","phase":"P1","slice":"search-banner","status":"pass","evidence":"screenshots/result-1440.png","notes":"coverage banner rendered; no forbidden keys"}
{"ts":"2026-01-01T10:24:00Z","phase":"P1","slice":"empty-state","status":"blocked","evidence":"logs/empty-state.log","notes":"server returned 500; needs error path fix"}
```

Required fields:

| Field | Meaning |
| --- | --- |
| `ts` | UTC timestamp |
| `phase` | Plan phase |
| `slice` | Stable slice id |
| `status` | `pass`, `fail`, `skip`, `blocked` |
| `evidence` | Relative path or URL |
| `notes` | What happened, in one or two sentences |

## 5. Changed-files manifest

```json
{
  "base": "<commit>",
  "generated_at": "2026-01-01T10:30:00Z",
  "files": [
    {"path": "src/search/page.py", "change": "modified", "sha256": "..."},
    {"path": "tests/test_search.py", "change": "added", "sha256": "..."}
  ]
}
```

The manifest lets the integrator compare the report to the actual diff and detect
an unrecorded change.

## 6. Verification manifest

```json
{
  "mission": "search-banner",
  "generated_at": "2026-01-01T10:31:00Z",
  "environment": {"commit": "...", "port": 4101},
  "checks": [
    {"id": "V01", "command": "pytest -q", "status": "pass", "evidence": "logs/pytest.txt"},
    {"id": "V02", "command": "GET /search?q=x", "status": "pass", "evidence": "public/search.json"},
    {"id": "V03", "command": "public leak scan", "status": "pass", "evidence": "public/leak-scan.txt"}
  ],
  "summary": {"pass": 2, "fail": 0, "skip": 0, "blocked": 0}
}
```

## 7. Status vocabulary

Use a small, unambiguous vocabulary everywhere:

| Status | Meaning |
| --- | --- |
| `PASS` | The gate ran and met its criterion |
| `FAIL` | The gate ran and did not meet its criterion |
| `SKIP` | The gate was intentionally not run; reason recorded |
| `BLOCKED` | The gate could not run; reason and next action recorded |
| `UNKNOWN` | No claim yet; not a result |

Never use "probably", "looks good", or "should work" as a status. A `SKIP` is not a
`PASS`. A `BLOCKED` is not a `FAIL`; it needs a decision.

## 8. Public-surface evidence

For any change that touches HTML, JSON, headers, routes, or errors:

- capture the public response, not only the internal one;
- check status, content type, and key fields;
- scan for internal provider names, endpoints, stack traces, loopback URLs, key
  names, and secret-shaped strings;
- check forbidden JSON keys explicitly;
- verify rejected routes return the intended 404/410, not a stack trace;
- capture a screenshot for visible UI changes;
- record the public URL and the timestamp.

A public probe is not optional because the change "looks internal".

## 9. Independent verification

The verifier must be able to run the checks without the author's shell history.
Provide:

- the exact command;
- the working directory;
- environment variables by name only (never values);
- the expected result;
- the evidence path.

If a check needs a secret, provide a `SET`/`UNSET` check and a redacted command.
Never paste the value.

## 10. Observability metrics

Track a small set from the evidence files:

| Metric | Definition | Use |
| --- | --- | --- |
| Evidence completeness | claims with artifacts / total claims | Detect report theater |
| First-pass yield | slices passing planned gates on first run | Detect planning/quality issues |
| Rework rate | slices reopened / slices shipped | Detect scope or review problems |
| Collision rate | write conflicts / waves | Detect lease failures |
| Handoff completeness | reports a new operator can resume from | Detect context loss |
| Lead time | intake to integrated | Compare with serial baseline |
| Rollback readiness | integrations with a tested rollback / total | Risk control |
| Secret incidents | confirmed exposures | Must be zero |

Do not turn these into a single score. They are signals for a conversation, not a
substitute for judgment.

## 11. Retention and privacy

- Keep evidence long enough to audit the change and its rollback.
- Do not store secrets or personal data in evidence.
- Redact tokens, cookies, emails, and user identifiers.
- Store screenshots with care; a screenshot can leak a URL, a key, or a customer
  name.
- Delete temporary runtime artifacts, not the report.
- Record the retention policy in the repository rules.

## 12. Evidence anti-patterns

| Anti-pattern | Symptom | Fix |
| --- | --- | --- |
| Report theater | Confident prose, no files | Claim → artifact table |
| Screenshot without context | Image exists, no route or commit | Record URL, commit, timestamp |
| Green local only | Tests pass locally, public broken | Public probe as a separate gate |
| Stale evidence | Report from an earlier commit | Tie evidence to a commit/build |
| Hidden skip | Skipped test counted as pass | Explicit `SKIP` with reason |
| Secret in log | Token appears in a command log | Redact; rotate; audit |
| Unverified "done" | Status says done, no gate | Block integration until evidence exists |
