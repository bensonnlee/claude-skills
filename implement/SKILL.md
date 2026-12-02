---
name: implement
description: Implement a feature after its scope has been approved. Use when a scope report exists in the conversation and the user has approved it (or approved with amendments). Delegates the build to a subagent, reviews the output against scope, reports what changed.
---

# Implement

The approved scope is the contract. A subagent builds it; you hold the contract and review. You write no implementation code except trivial review fixes.

## 1. Restate the contract

One line confirming what's being built, amendments folded in. If approval was ambiguous, clarify with the user before dispatching.

## 2. Pick subagent caliber

Opus is the ceiling:

- **haiku** — mechanical, single-file, low-ambiguity edits
- **sonnet** — default
- **opus** — cross-cutting changes, tricky algorithms/concurrency, or 5+ non-trivial files

When in doubt, go up a tier.

## 3. Dispatch

Spawn one implementation subagent — the default. Use several only when the work splits into parts that are independent (none needs another's output, so they can run in parallel) and their file lists don't overlap; each owns its files exclusively. Prompt must be self-contained (subagent has no conversation context):

- Approved scope verbatim, amendments folded in
- Allowed file list (plus trivially necessary files: lockfiles, barrel exports)
- Codebase conventions from scoping — follow the codebase, not habits
- Load and follow the `code-quality` skill
- Drift protocol: if the approach won't work or a new file/behavior is needed, stop and report back — no improvising. Small mechanical deviations (a helper, a consistency rename) are fine; note them.
- Verification duties: run existing tests touching changed code, add tests if scope implies testable behavior, run linters/typecheckers, fix what broke
- Attempt cap: if a check still fails after 3 fix attempts, stop and report `BLOCKED` with what was tried
- The report format below, opening with a status line: `DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT`

## 4. Review

Verify, don't trust:

- **Diff, not prose** — read `git diff`, not the summary
- **Scope adherence** — every touched file on the list; no unrequested edits
- **Done when** — run each criterion's stated check from the scope; any unmet criterion is a failure
- **Conventions** — matches patterns from scoping
- **Claims** — re-run reported tests/checks, or spot-check the cheapest
- **UI** — load the changed page untouched before trying the action path
- **Drift** — surface to the user; never approve plan changes on their behalf

On failure: send back with itemized corrections. If a subagent was interrupted, don't resume it — dispatch a fresh one with the brief plus corrections. Max 2 rework rounds; after that, fix trivial issues directly (note it) or report the impasse. Direct fixes stay small — never a rewrite.

## 5. Report

```
## Implemented: <title>

**Changes**
- <path> — <what changed>

**Deviations from scope** (omit if none)
- <what and why>

**Verification**
- <each Done-when criterion: pass/fail — evidence>
- <other tests/checks run and results>

**Review**
- <subagent model; rework rounds; what was verified independently>

**Follow-ups** (omit if none)
- <noticed but deliberately not done>

**Summary**
<One short paragraph, 3–5 sentences, readable in one pass. Plain simple English: short sentences, one idea each, everyday words; a technical term that's truly needed gets a few-word explanation the first time. Tell the story of the change at the level of "what happens and why," with implementation mechanics abstracted away: what the user/system did before, what it will do now, and the one or two moves that got it there. Code specifics (file names, functions, libraries) are fine where they make it clearer, not as a tour. Optimize for two checks by the reader: does this match what I asked for, and is it the simplest thing that works. It should read like you're explaining the plan to a colleague in the hallway.>
```

Follow-ups is the pressure valve — "X is broken" goes there, not into unrequested edits.