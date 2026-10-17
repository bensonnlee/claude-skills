# Changes & review

## Shaping a change
- Small, self-contained, system works after it: ~100–200 lines normal, >400 suspect, 1,000 too large.
- Working vertical slices, not broad partial layers.
- Structural (refactor) and behavioral commits separate. Run tests before and after a pure refactor.
- Tests ship with the code they cover.
- Description: one-line summary + the *why*. Pre-annotate anything non-obvious for the reviewer. Understanding the reason for a change is the reviewer's biggest cost.
- Call out new dependencies, config surface, behavior changes, and what was not tested.

## Reviewing
Priority order; stop at the first level with blocking problems:
1. Design — does it belong here, does it fit the system?
2. Functionality — edge cases, concurrency, error paths, user-visible effects.
3. Complexity — over-engineering, speculative generality, unneeded abstraction.
4. Tests — correct, behavior-asserting, would fail if the code broke.
5. Naming, comments (*why* only), style (tooling's job), consistency with surroundings, docs.

- Understand every line. Review data changes, not just code.
- Merge bar: the change improves overall code health. Not perfection.
- Technical facts beat preferences. Among equally valid options, the author's choice stands. Escalate, don't stall.
- Label every comment: blocking vs `nit:`/`suggestion:`/`question:`. Say what's good too.
- Discussion reduces defects; rubber-stamps and self-approval don't. Owners of the touched files give the deepest feedback.
- First response within one working day.

## Self-review (agents)
- Review in a fresh context. Flag only gaps that affect correctness or stated requirements; don't invent abstraction layers, defensive code, or tests for impossible cases.
- Security and auth changes get a human reviewer.

## Enforcement
- Formatting, lint, static analysis in presubmit so review is about substance. Every style rule states its goal and maps to a lint rule.
- Lint severities are hygiene, not defect risk. Static-analysis "bug" labels don't predict faults.
- Never use review metrics for performance evaluation.
