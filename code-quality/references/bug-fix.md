# Bug fix

## Steps
1. Restate the bug: expected, actual, surface, trigger.
2. Reproduce on the same surface the user hit. No repro, no fix.
3. Save the failing repro (test or script) before touching code.
4. Narrow the cause: bisect commits, inputs, or layers. Instrument; read runtime evidence, not guesses.
5. Fix the root cause only. Every changed line traces to evidence.
6. Verify on the same surface: repro fails before, passes after.
7. Check blast radius: callers, wire formats, flags, library source. Note what grep won't show.

## Rules
- No guards for states that aren't legitimate. "Might help" is a hypothesis; it doesn't ship.
- Don't suppress the error, catch-and-ignore, or widen a type to make it pass.
- Two fixes failed on the same check: stop patching, name the assumption both relied on, and test it.
- After a failed edit, re-read the region before retrying.
- Same shape elsewhere → fix the class, not the instance. Grep after fixing.
