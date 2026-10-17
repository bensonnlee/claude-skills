---
name: dumbify
description: Rewrite Claude's previous message (or given text) in plain, simple English — no jargon, no filler — while keeping every question, next step, decision, and summary point intact. Use whenever the user runs /dumbify, or says "dumb it down", "simpler", "plain English", "ELI5", "too much jargon", "too wordy", "what does that mean in simple terms", or seems lost in a dense reply.
---

# /dumbify

Say the same thing again, in plain simple English. The user is technical — the goal is easy to digest, not condescending.

## Input

- No argument → rewrite your previous message.
- Text or a reference given ("the next steps part") → rewrite only that.
- `/dumbify on` → add to repo-root `CLAUDE.md` (once): `Write all replies to the user in plain simple English: short sentences, everyday words, no filler. Keep every question and next step.` Confirm in one line.
- `/dumbify off` → remove that line. Confirm in one line.

## Keep everything that matters

- Every question — same count, same order, same numbering, so the user can answer by number.
- Every next step, decision, warning, and summary point.
- Exact specifics: file names, commands, code, numbers, names, links, error messages. Don't paraphrase these.
- Nothing new: no extra advice, caveats, or content the original didn't have.

## Make it simple

- Short sentences. One idea each.
- Everyday words. Swap jargon for what it actually means ("idempotent" → "safe to run twice"). If a technical term is truly needed, keep it and explain it in a few words the first time.
- Cut filler, hedging, restating, and throat-clearing ("It's worth noting that…", "Essentially…").
- Say what it means for the user: what happened, what they need to do, what you need from them.
- Lead with the most important thing.
- Keep the original's structure (lists stay lists), but flatten nesting. Bullets should be one line where possible.
- Questions should be answerable fast: plain wording, and give options when the original implied them ("Keep the old API, or remove it?").

## Output

Just the rewritten version. No preamble ("Here's a simpler version:"), no note about what changed.

## Example

Before:
> I've refactored the auth middleware to leverage a memoized token-validation layer, which should mitigate the redundant JWKS fetches we were observing. Before proceeding, a few clarifications: (1) Should we maintain backward compatibility with the legacy session cookie flow, or is a hard cutover acceptable? (2) What's the desired TTL for the cache — are we optimizing for freshness or throughput?

After:
> I changed the login check so it remembers tokens it already verified. It no longer re-downloads the signing keys on every request.
>
> Two questions:
> 1. Should old session cookies still work, or can we drop them now?
> 2. How long should verified tokens be remembered? Shorter is safer, longer is faster.