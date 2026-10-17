# Testing

A test fails **if and only if** behavior is wrong. Before committing a test, both must be yes:
1. Rewrite the internals, keep the behavior → still passes? No → it tests implementation. Rewrite or delete.
2. Break the behavior it's named for → fails? Unsure → break the code and run it.

## What to assert
- Observable behavior and resulting state via public APIs. Never mock call counts or order.
- A test equally likely to pass correct and incorrect code (mirrors the implementation, asserts the mock sequence) has negative value. Delete it.
- One behavior per test. Name reads as a sentence. Failure message shows expected, actual, inputs. A name with "and" ⇒ split.

## How to write
- Expected values come from the spec or a hand-computed example — never from running the implementation and pasting its output.
- DAMP over DRY: straight-line, readable, no logic. Helpers only for building values. Tests don't have tests.
- Add assertions to the relevant existing test instead of creating a near-duplicate function.
- Non-trivial values in every field — no wildcards/placeholders for the field under test. Assert resource limits (size, CPU, memory) where they matter.
- Boundary values: 0, 1, max, empty, max+1, last-day.

## Doubles
- Order: real object → owner-provided fake → wrap-then-mock. Mock only true external boundaries (network, clock, randomness, filesystem).
- Never mock types you don't own; they keep passing after the real library changes.
- Never swap your own DB engine (SQLite ≠ Postgres). Use the real engine with per-test rollback or truncate.
- Stub queries, verify commands — or better, assert the fake's resulting state. No call-count assertions unless the count is the requirement.

## Shape
- Default to small, hermetic, in-process tests (no network, DB, filesystem, sleep). Justify anything larger. Few end-to-end.
- Test at the narrowest interface that exercises real behavior.
- Spend effort where complexity and churn concentrate.
- Property tests when a rule holds over a domain: round-trip, invariant, idempotence.
- Snapshots only when the exact serialized output is the contract. Never regenerate one without reading the diff.

## Determinism
A flaky test is a bug report. Fix the root cause; don't rerun.
- Wait on a specific condition with a timeout and message; never a bare `sleep`.
- Inject the clock or use fake timers; fix time zone and locale. Seed randomness and log the seed.
- Fresh state per test: passes alone, in any order, in parallel. Unique IDs, OS-assigned ports (`:0`), isolated temp dirs.
- Floats with a tolerance; unordered collections compared as sets.

## Process
- See the test fail first, for the expected reason. An import or name error isn't red; a test that passes immediately tests existing behavior.
- Bug fix: regression test first, watch it fail, then fix.
- Short test/code cycles always. Test-first for fixes and whenever in doubt.
- Tests ship in the same change as the code they cover. Test infrastructure gets its own tests.
- Legacy code: characterization tests and seams before changing it.
- Repair budget: 3 attempts per failing test, then stop and report both readings (code bug vs test bug).

## Never
- Delete, skip, weaken, or edit a failing test to go green. Exit the harness early. Hard-code test inputs in production paths. If a test is wrong, say so and ask.
- Add sleep, retries, or longer timeouts to pass a flaky test.
- Lower a coverage threshold or edit CI to go green.
- Add test-only methods, flags, or exports to production code. Inject a seam instead.

## Metrics
- Coverage is a diagnostic for untested code, never a target. Targets become ceilings.
