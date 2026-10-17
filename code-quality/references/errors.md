# Error handling

Most catastrophic failures come from mishandling *non-fatal* errors the code already detected — a quarter from silently ignoring one.

## Two tiers
- **Bug** (own invariant/contract violated): assert, panic, abandon. A dead program does less damage than a crippled one.
- **Expected failure** (anything crossing a trust boundary: user input, wire, files, DB rows, config, internally generated artifacts, env): explicit typed value in the signature. In a long-running service never `unwrap`, bare `panic`, or null-deref on it; degrade to last-known-good or default-off.

## At the boundary
- Parse, don't validate: convert once into a precise type; trust it internally. No shotgun re-checks in the core; no handling for impossible internal states.
- Every length/count from outside is checked against bytes actually received and the schema actually in use before indexing or copying.
- Define errors out of existence first: clamp, make the empty case valid, make the zero value useful.

## Handling
- Never swallow: no broad `catch`/`except: pass`. Make ignoring an error impossible or loudly visible.
- Handle exactly once: handle it, or wrap with context and return. Never log *and* return.
- Structured errors (types, sentinels, wrapping); never branch on message text. Messages: what failed, what to do.
- Libraries return errors; they don't exit. Panics never cross package boundaries.
- Fix root causes. Never suppress or special-case to make a check pass.

## Control flow
- Every loop has a provable progress guarantee. Boundary values (0, max, 366, empty, last-day) go in tests.
- Safety-relevant decisions never rest on one unvalidated input: cross-check, disable on disagreement, bound automated authority.
- Fail-safes live in a separate fault-containment region from what they protect, and are tested to detect the failures they exist for.
- Representations need headroom and explicit width. A boolean is never stored in a counter.

## Tests
- Write and run the negative test for every error branch (bad signature, missing field, oversized input, zero/impossible metric). Most catastrophic failures were catchable by trivially exercising handler code.
