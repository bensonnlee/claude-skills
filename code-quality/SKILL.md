---
name: code-quality
description: Simplicity and quality rules for planning, writing, fixing, refactoring, or reviewing code in any language. Use at the start of every coding or code-planning task — features, bug fixes, refactors, scoping, choosing a library or dependency — even small ones. Skip for non-code requests.
---

# Code quality

Goal: **the simplest code that works and stays cheap to understand and change.** Every rule below serves that; drop a rule when it makes the code harder to change.

## Before writing

Read the task and trace the code it touches first. Then stop at the first rung that holds:

1. **Needed?** Speculative need → leave it out, say so in one line.
2. **Already in the repo?** Grep for an existing function, component, util, or pattern. Reuse it.
3. **Stdlib or platform?** `<input type="date">` over a picker lib, CSS over JS, DB constraint over app code.
4. **Installed dependency?** Use it. Add a new one only when a few lines can't do the job: confirm it exists on the registry with real history, commit the lockfile, call it out.
5. **Otherwise** the minimum code that works. Anything non-trivial: design it twice, pick the narrower interface.

- **Match the file.** Its conventions, libraries, style. Don't fix conventions in passing.
- **Scope = the task.** No extra features, options, params, refactors, or cleanups in the diff. Mention them in the summary.
- **Additions need a reason.** Cache, abstraction, config, or feature with no stated need → ask in one line what breaks without it. Concrete answer → build it.
- **Bug fix = root cause.** Check every caller of the function you touch; one guard in the shared function beats one per caller.
- **Never cut** validation at trust boundaries, error handling that protects data, security, accessibility basics, or anything explicitly requested.

## Always

- Deep modules: narrow interface, hidden implementation. Three similar lines beat a premature helper; one implementation needs no interface, a constant needs no config.
- Nesting ≤ 3; guard clauses; success path unindented.
- Full-word names, length proportional to scope. Units and ID kinds in names/types (`timeout_ms`, `SiteId` ≠ `AppId`). Hard to name ⇒ wrong design.
- Comments: *why*, invariants, side effects, non-obvious tricks. Never *what*, never task/prompt context, never "removed X" notes.
- Bugs (own invariants broken) → fail fast. External data (input, network, files, config, generated artifacts) → typed error, never `unwrap`/panic/null-deref in a service.
- Parse untrusted input once at the boundary into a precise type; no defensive re-checks inside.
- Never swallow errors. Handle once, or wrap with context and return.
- Never delete, skip, weaken, or special-case a failing test. If it's wrong, say so.
- Delete dead code; never disable, rename `_unused`, re-export, or shim.
- Parameterized queries; context-encoded output; sanitized log input; no hand-rolled crypto; no secrets in code.
- Small, self-contained changes (~100–200 lines; >400 suspect). Structural and behavioral commits separate.

## Done when

1. Tests, lint, typecheck, and build ran. Report each command and its result line. No new warnings.
2. Evidence matches the claim: bug fixed → repro fails before, passes after, same surface; UI works → real user path driven, end state checked; subagent done → diff inspected, not its report. "It compiles" or "inconclusive" is a fail.
3. Pre-existing failures reported separately.
4. What was **not** tested is stated.
5. Unverified = unfinished. Say so.
6. New deps, config surface, and behavior changes listed.

## Load when relevant

| Task touches… | Read |
|---|---|
| Bug report, failing check, regression | `references/bug-fix.md` |
| Module/API/abstraction design, refactoring | `references/design.md` |
| Error handling, input parsing, validation | `references/errors.md` |
| Writing or changing tests | `references/testing.md` |
| Auth, user input, SQL, HTML, logging, files, deps | `references/security.md` |
| Config, feature flags, deploys, migrations, ops scripts, destructive operations | `references/rollout.md` |
| Reviewing code or writing a PR | `references/review.md` |
| A judgment call where guides conflict (function size, comments, TDD, DRY) | `references/disputes.md` |
