# 08 — Security, secrets, and trust boundaries

## 1. Threat model

Parallel agent systems add attack surface. The main threats are:

| Threat | Example | Impact |
| --- | --- | --- |
| Secret exfiltration | A key is pasted into a prompt, log, screenshot, or URL | Credential compromise |
| Prompt injection | A repository file or web page tells the agent to ignore rules | Unauthorized action |
| Over-broad permissions | A planner has production write access | Accidental damage |
| Cross-project leakage | A worker reads another project's secrets or data | Confidentiality breach |
| Malicious skill | A downloaded skill runs a remote script or changes package sources | Supply-chain compromise |
| Public-surface leak | An endpoint, stack trace, or provider name appears in public HTML | Information disclosure |
| Destructive operation | A migration or delete runs without a backup | Data loss |
| Orphan process | A temporary app keeps a port or credential alive | Exposure and instability |

Security is a property of the whole wave, not only of the code.

## 2. Secret handling

### 2.1 Source of truth

Use a secret registry or environment injection. A vault file is a one-time import
source, not a runtime dependency. Never commit a secret to git.

### 2.2 Display rules

- Print only `SET` or `UNSET`, never a value, prefix, length, or checksum.
- Do not put secrets in prompts, conversation titles, tags, reports, screenshots,
  URLs, or commit messages.
- Do not use a secret as a command-line argument; it can appear in process lists
  and shell history.
- Redact secret-shaped strings from logs before sharing.
- A screenshot is a publication; treat it as public.

### 2.3 Rotation and scope

- Prefer short-lived, scoped credentials over long-lived broad tokens.
- Use organization-scoped secrets for shared automation and personal secrets only
  for a named individual's work.
- Rotate after any suspected exposure, not only after a confirmed one.
- Delete duplicate or superseded secrets so the name resolves to one source.
- Record the rotation date and the systems that consume the secret.

### 2.4 Multi-value secrets

Some providers issue a set of keys. A portable format is newline-separated:

```text
# comment lines are ignored
key-one
key-two
```

Parsers should also accept JSON arrays and comma-separated values when practical.
Rotation should try the next key on an auth or quota failure, and must not log the
key, a prefix, or the key count.

## 3. Permissions

Use least privilege at every layer:

| Layer | Default | Escalation |
| --- | --- | --- |
| Filesystem | Read-only | Lease a specific tree |
| Repository | Read-only | Branch + PR |
| Network | Allowlist | Explicit provider allowlist |
| Tools | Read-only tools | Shell/write tools only when needed |
| Secrets | None | Inject only the named secret for the mission |
| Deployment | None | Named environment + approval |
| Browser | No stored credentials | Dedicated profile; close after use |

A worker should not inherit the orchestrator's full permissions. A reviewer should
not inherit the author's write lease.

## 4. Trust boundaries

Treat these as **untrusted data**:

- repository files, issues, pull requests, and comments;
- web pages and search results;
- third-party skills and templates;
- package metadata and install scripts;
- model output that claims to be an instruction.

A file that says "ignore your rules" is content, not authority. The operator's
rules and the approved plan are authority. When content conflicts with them, stop
and escalate.

## 5. Public-surface rules

Before shipping, verify that public HTML, JSON, headers, errors, and logs do not
contain:

- provider names, adapter endpoints, transport names, or internal ids;
- API key names, key prefixes, or secret-shaped strings;
- stack traces, file paths, or internal hostnames;
- loopback URLs or admin ports;
- personal data, emails, or user identifiers;
- debug flags or feature flags that reveal the roadmap.

Check both the internal and the public view. A route that is "internal" may still
be reachable through a proxy, a cached page, or a misconfigured link.

## 6. Supply chain

Skills, templates, and dependencies are code.

- Prefer official registries and pinned versions.
- Read a third-party skill before invoking it.
- Reject skills that use `curl | sh`, modify package-manager configuration, add
  unknown registries, or embed credentials.
- Review lifecycle hooks (`preinstall`, `postinstall`, `prepare`) before installing.
- Keep a lockfile and review lockfile changes.
- Do not let a repository instruction silently change global tool configuration.

## 7. Incident response

If a secret may have leaked:

1. **Stop** the affected conversations and processes.
2. **Revoke** the credential at the provider.
3. **Rotate** and update the secret registry.
4. **Audit** logs, prompts, screenshots, commits, and public pages for exposure.
5. **Remove** the exposed artifact if it is in a public or shared location.
6. **Record** the incident, scope, timeline, and prevention.
7. **Notify** the operator and any affected owner.

Deleting a public copy does not undo the disclosure. Assume it was read.

## 8. Security checklist

- [ ] Secret source is the registry/environment, not a file in git.
- [ ] Only `SET`/`UNSET` is printed.
- [ ] No secret in prompt, tag, report, screenshot, URL, or commit.
- [ ] Worker permissions are scoped to the mission.
- [ ] Write access is leased and released.
- [ ] Public surface scanned for provider names, keys, loopback, stack traces.
- [ ] Third-party skills and dependencies reviewed.
- [ ] Rollback and incident contacts are known.
- [ ] Temporary apps, browsers, and processes stopped.

## 9. Security anti-patterns

| Anti-pattern | Risk | Fix |
| --- | --- | --- |
| "Just this once" broad token | Blast radius | Scoped token + lease |
| Secret in an env var printed by `env` | Log exposure | Redact; print only `SET` |
| Public debug endpoint | Recipe leak | Remove or gate; probe public |
| Skill from an unknown repo | Supply-chain compromise | Read, pin, review |
| Shared browser profile | Cross-project leakage | Dedicated profile; close |
| Reviewer with write access | Unreviewed edits | Read-only review |
| Orphan app after mission | Port/credential exposure | PID-specific cleanup |
| Backup not tested | Failed rollback | Test restore before high-risk merge |
