# Contributing

This package is a methodology, not a product. Changes should make the method
clearer, safer, or more portable.

## Branching

Use trunk-based development with short-lived branches:

- `feat/<topic>` for a new practice, template, or skill;
- `fix/<topic>` for a correction;
- `docs/<topic>` for documentation only;
- `chore/<topic>` for tooling or maintenance.

`main` is protected. Open a pull request; do not push directly. Keep one logical
change per pull request.

## Pull request checklist

- [ ] The change states which invariant or practice it improves.
- [ ] No project names, absolute paths, vendor endpoints, or secrets.
- [ ] New links are relative and resolve.
- [ ] New skills have frontmatter, a version, and a changelog.
- [ ] `python3 tools/check_docs.py` passes.
- [ ] The change is reflected in `CHANGELOG.md` when it is user-visible.

## Writing style

- Prefer short, direct sentences.
- Define a term before using it as a shorthand.
- Separate **rules** from **recommendations**.
- Use examples that are generic enough to copy into another project.
- Do not present a preference as an invariant.

## Versioning

- **major** — a breaking protocol or invariant change;
- **minor** — a new role, template, skill, or optional practice;
- **patch** — clarification, typo, or example.

## Security

Do not open a pull request containing a secret, even a revoked one. Report a
security issue privately to the maintainers. See [SECURITY.md](SECURITY.md).
