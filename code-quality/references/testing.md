# Testing

A test fails **if and only if** behavior is wrong.

## What to assert
- Observable behavior and resulting state via public APIs. Never mock call counts or order.
- A test equally likely to pass correct and incorrect code (mirrors the implementation, asserts the mock sequence) has negative value. Delete it.
- One behavior per test. Name reads as a sentence. Failure message shows expected, actual, inputs. A name with "and" ⇒ split.

## How to write
- DAMP over DRY: straight-line, readable, no logic. Helpers only for building values. Tests don't have tests.
- Add assertions to the relevant existing test instead of creating a near-duplicate function.
- Non-trivial values in every field — no wildcards/placeholders for the field under test. Assert resource limits (size, CPU, memory) where they matter.
- Boundary values: 0, 1, max, empty, max+1, last-day.

## Doubles
- Order: real object → owner-provided fake → wrap-then-mock. Mock only true external boundaries (network, clock, randomness, filesystem).
- Never mock types you don't own; they keep passing after the real library changes.

## Shape
- Default to small, hermetic, in-process tests (no network, DB, filesystem, sleep). Justify anything larger. Few end-to-end.
- Test at the narrowest interface that exercises real behavior.
- Spend effort where complexity and churn concentrate.

## Process
- See the test fail first, for the expected reason. A test that passes immediately tests existing behavior.
- Bug fix: regression test first, watch it fail, then fix.
- Short test/code cycles always. Test-first for fixes and whenever in doubt.
- Tests ship in the same change as the code they cover. Test infrastructure gets its own tests.
- Legacy code: characterization tests and seams before changing it.

## Never
- Delete, skip, weaken, or edit a failing test to go green. Exit the harness early. Hard-code test inputs in production paths. If a test is wrong, say so and ask.

## Metrics
- Coverage is a diagnostic for untested code, never a target. Targets become ceilings.
- Flakiness ≪ 1%. Fix root causes; don't rerun.
