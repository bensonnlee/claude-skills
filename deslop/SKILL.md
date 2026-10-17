---
name: deslop
description: Remove AI-generated code slop and clean up code style
---

# Deslop a branch

Review the branch's diff against main and remove code that isn't necessary or doesn't match how the surrounding code is written. Don't try to judge what "looks AI-generated" — apply one test to each change:

> Would an engineer who knows this codebase have written it this way?

If not, cut it or bring it in line.

## Cut or fix

- **Comments that restate the code** or narrate the change ("// increment counter", "// added null check"). Keep comments that explain a non-obvious *why*.
- **Defensive code for cases that can't happen** — null checks, try/catch, or fallbacks on values the caller already guarantees. Match the file's existing error-handling style.
- **`any` casts (or equivalents) that silence the compiler** instead of modeling real types.
- **Single-use helpers, pass-through wrappers, and config for values that never vary.**
- **Deep nesting** that guard clauses or early returns would flatten.
- **Edits to untouched code** — reformatting or rewrites outside what the change required.
- Anything out of step with the file's naming, formatting, or idioms.

## Guardrails

- Don't change behavior unless fixing a clear bug; flag it when you do.
- Make minimal, focused edits; don't rewrite working code to taste.
- If you can't tell whether something is needed, leave it and note it.
- Summarize what you removed in 1-3 sentences.
