# Security policy

## Reporting

Report a suspected vulnerability or secret exposure privately to the maintainers.
Do not open a public issue with a live credential, a private URL, or personal data.

## Scope

This repository contains documentation and portable skills, not a runtime service.
Security issues include:

- a secret or credential committed to the repository;
- a skill that executes a remote script or changes package-manager configuration;
- a template that encourages an unsafe permission or a public leak;
- a link that points to an untrusted or malicious resource.

## Response

1. Stop using the affected skill or template.
2. Revoke and rotate any exposed credential.
3. Audit the repository history and public pages.
4. Remove the artifact and add a regression check.
5. Record the incident and the prevention.

See [docs/08-security-and-secrets.md](docs/08-security-and-secrets.md).
