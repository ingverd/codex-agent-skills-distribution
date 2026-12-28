---
name: conventional-commits
description: Write Conventional Commit messages using the repository's scopes and release rules.
metadata:
  version: "1.0.0"
---

# Conventional Commits

## Overview
Use Conventional Commits when the repository adopts them. Read its contribution rules, commit configuration and release tooling before choosing a type or scope. Repository requirements determine scope, language, issue references and breaking-change metadata. Descriptive commit logs help readers trace changes and support automated releases.

---

## Commit Format

Start with a header containing a type and subject. Include a scope when useful or required by the repository, and add a body or footer when there is context or metadata to preserve:

```
<type>(<scope>): <subject>

[optional body]

[optional footer(s)]
```

### Types (Типы коммитов)
Use the repository's accepted types. Common types include:
- `feat`: A new feature or user-facing capability.
- `fix`: A bug fix or correction.
- `refactor`: Code change that neither fixes a bug nor adds a feature (cleanups, restructuring).
- `style`: Changes that do not affect the meaning of the code (formatting, missing semi-colons, white-space).
- `test`: Adding missing tests or correcting existing tests.
- `docs`: Documentation only changes.
- `chore`: Updating build tasks, package manager configs, or internal utilities (no production code changes).
- `perf`: A code change that improves performance.
- `ci`: Changes to our CI configuration files and scripts.

### Meaningful Scopes (Осмысленный Scope)
Choose a scope that identifies the affected area. Follow the repository's accepted names and whether it requires a scope. Neutral examples include:
- `ui`: Components, views or styling.
- `cache`: Cache behavior or storage.
- `parser`: Input parsing and normalization.
- `tests`: Test configuration or fixtures.
- `docs`: Documentation and guides.

---

## Examples

### Good Commits
- `feat(ui): add keyboard navigation to the menu`
- `fix(cache): expire entries after their configured lifetime`
- `refactor(parser): simplify whitespace normalization`
- `test(cache): cover expiration at the time boundary`

### Bad Commits (Avoid!)
- `fix: fixed stuff` (does not identify the defect)
- `added new screen` (missing type and subject format)
- `feat(misc): update things` (scope and subject do not explain the change)
