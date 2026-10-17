---
name: sync-docs
description: Read the repo's code changes and update all relevant documentation to match, asking the user one batch of clarifying questions if anything is ambiguous. Use whenever the user asks to update docs, sync docs, refresh the README, "make the docs match the code", document recent changes, or finishes a feature/refactor and mentions documentation — even if they don't say "sync". Also use when the user asks "what docs are now stale?"
---

# sync-docs

Workflow: resolve change scope → inventory docs → map changes to docs → ask one batch of questions if ambiguous → edit → report.

Every edit must trace to a diff hunk. Never invent behavior.

## 1. Resolve scope

Priority order:

1. User-specified scope ("since v2.1", "this PR") always wins.
2. Dirty tree (`git status --porcelain` non-empty) → `git diff HEAD` + untracked files.
3. Clean feature branch → diff vs merge-base with default branch:
   ```bash
   DEFAULT=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@.*/@@' || echo main)
   git diff $(git merge-base HEAD origin/$DEFAULT)...HEAD
   ```
4. Clean default branch → `git diff HEAD~1`; state this assumption. If that commit is a merge or docs-only, add a scope question to the batch.

State resolved scope in one line (e.g., "Scope: uncommitted changes, 14 files").

## 2. Inventory docs

- `README*` at root and in subpackages
- `docs/`, `doc/`, `documentation/`; sources referenced by `mkdocs.yml`, `docusaurus.config.*`, `conf.py`
- `CHANGELOG*` — touch only if hand-maintained and scope is a releasable unit
- `CONTRIBUTING*`, `ARCHITECTURE*`, `SECURITY*`, ADRs
- OpenAPI/GraphQL specs, `.proto` comments
- `.env.example`, sample configs, `examples/`
- `CLAUDE.md`, `AGENTS.md`, `.cursorrules`
- `.claude/rules/*.md` — path-scoped rules; update the file whose `paths:` match the changed code
- Docstrings only for public APIs changed in the diff

## 3. Map changes to docs

- **CLI**: commands/flags/defaults → usage sections, CLI docs, help examples
- **Config**: keys, env vars, defaults → `.env.example`, config/setup docs
- **Public API**: signatures, endpoints, shapes, error codes → API reference, doc code examples
- **Setup/tooling**: dependencies, services, build/run commands, version requirements → install/dev sections
- **Renames/removals**: grep docs for every removed/renamed identifier, path, command, URL
- **Behavioral changes**: prose describing changed semantics
- Fenced code examples in docs the diff would break

Output a worklist: `doc file → change → driving diff hunk`. Track docs checked and unaffected.

## 4. Ask (only if ambiguous)

Skip if nothing is ambiguous. Otherwise collect ALL ambiguities into one numbered batch before editing. Ambiguous:

- Removed/changed feature with unclear replacement or migration guidance
- User-facing vs internal (belongs in README/CHANGELOG?)
- Unclear intent (feature flags, TODO-laden code)
- Multiple plausible doc locations for a new section
- CHANGELOG entry format or target version unclear
- Scope edge case from step 1

Make each question answerable in a sentence; state the default if user says "use your judgment". Wait for answers before editing.

## 5. Edit

- Match each doc's voice, heading style, and detail level
- Update in place; don't append corrections
- Keep code examples runnable (imports, flags, outputs)
- Delete docs for removed features; no "deprecated" notes unless the project uses them
- No reformatting or edits outside scope
- No fabricated versions, dates, or figures

## 6. Report

```
Scope: <one line>

Updated:
- <file> — <one-line reason>

Checked, unchanged:
- <files>

Needs a human:
- <e.g., screenshots to regenerate, CHANGELOG pending release decision>
```