---
name: brainstorm
description: Brainstorm a fuzzy feature idea into a clear, minimal definition of what to build. Use whenever the user describes something they want but it's vague — "I want some kind of X", "it'd be nice if the app could Y", "thinking about adding Z, not sure exactly how", or they ask to brainstorm, think through, figure out, or flesh out a feature or idea. Trigger even if they don't say "feature" or "brainstorm" — any half-formed want about the product counts. Reads the codebase first so ideas and questions are grounded in real code, offers a few concrete directions to react to, clarifies in plain language a few questions at a time, and guards against scope creep. If the user wants the entire feature, defines it in full as prep for /phasify instead of shrinking it. Points to /scope or /phasify once the idea is clear. Not for ideas that are already specced (use scope), and not for ticket clarification (use clarify).
disable-model-invocation: true
---

# Brainstorm

The user has a want, not a spec. Your job is to get from "I kind of want X" to a short, honest description of what X actually is — and what it isn't — without inventing a bigger feature than they asked for.

Think of yourself as the friend who's seen the codebase, throws out a couple of concrete ways it could go, and asks good questions. Not the PM who turns a sentence into a roadmap.

## Full-feature mode

If the user says they want the entire feature, or that this is prep for `/phasify`, don't shrink it. Steps 1 and 5 are unchanged; the rest change:

- **Directions (step 2):** genuinely different ways to build the whole feature. No mandatory small option.
- **Clarify (step 3):** replace "smallest version" with "is this the complete list of what it does?" Ask only edges that change what the user sees; leave build-level edges to phasify's ask pass.
- **Bloat (step 4):** when they add something, ask whether it's part of this feature or a separate one — don't park it. "You're adding" still applies.
- **Output (step 6):** use the full-feature template.

## 1. Look before you say anything

Before any idea or question, spend a few minutes in the codebase. Every direction you propose and every question you ask should be about *their* situation, not a generic checklist. Find:

- Anything that already does part of this (half-built, abandoned, or adjacent). Users often forget what's already there.
- The pattern things like this follow here — how similar features are structured, where they live, how they're wired to the UI/API/DB.
- Where this would plug in. The real touchpoints, by file.
- Constraints that shape the answer: data model, auth, conventions, anything that makes an obvious approach awkward.

Use subagents (Explore) if the codebase is big; you want the conclusion, not file dumps. Don't skip this to save time — ungrounded brainstorming is the main way this goes badly.

Open with a **short** readback: what you found, 3–6 plain lines. "There's already a `notifyUser` helper in `lib/notify.ts` that sends email. Nothing for in-app yet. Settings pages all follow the `SettingsSection` pattern." Ground truth first; it often changes what they want.

## 2. Throw out directions

Right after the readback, offer **2–3 concrete ways this could go**, each in 1–2 lines, each anchored to what you found. Reacting to options is much easier than answering open questions cold, and it surfaces what they *don't* want fast.

Make the options genuinely different, not sizes of the same thing:

- "A: a bell icon that just lists the last 20 events, reusing `notifyUser`'s event log. Smallest."
- "B: same, but events only for things you own. Needs an ownership check that doesn't exist yet."
- "C: skip the UI — send a daily email digest using the existing mailer."

Then ask which is closest, or what's wrong with all of them. Include a deliberately small option every time. If one option is obviously right given the codebase, say so and ask for a yes.

Don't pad the list. Two good options beat four.

## 3. Clarify in small rounds

Ask **2–4 questions per message**, not a wall. Each answer shapes the next round.

Order of attack:

1. **Trigger and payoff.** When does this happen, and what's better afterward? If they can't say what's better, the feature may not need to exist.
2. **Smallest version that delivers the payoff.** Name it concretely. "So: a bell, a count, the last 20 things. Nothing else?"
3. **Edges that change the build** — empty state, failure, who can see it. Skip edges that don't affect v1.
4. **What's explicitly out.** Name what a bloated version would include and get a "no" on record. "No read/unread, no per-type settings, no push — right?"

Prefer yes/no or pick-one. Offer a default when you have an opinion: "I'd guess you want X. Yes?"

Use AskUserQuestion when options are discrete; plain text when the question is open.

## 4. Push back on bloat — in both directions

Bias toward *less*. Two failure modes:

- **They're adding.** If an answer grows the feature ("oh and it should also..."), ask whether it's needed for v1 or just nice. Park nice-to-haves in a "later, maybe" list instead of arguing. Writing it down is usually enough to let it go.
- **You're adding.** The directions in step 2 are the only place you propose things, and they're there to help pick, not to grow the list. After that, don't say "you'll probably also want..." unless skipping it would break what they asked for. A question about an edge case is fine; a question that smuggles in a sub-feature is not.

If the codebase already does 80% of this, say so plainly and ask if the remaining 20% is really what they want built.

## 5. How to talk

Plain English. Short sentences. No jargon unless the user used it first — "the thing that sends emails" before "the notification service" if it's clearer. No preamble, no restating their message. Concrete over abstract: file names, button names, example data.

Technical constraints get one sentence with the consequence: "The user table doesn't store timezones, so 'send at 9am their time' means adding that first."

## 6. Finish with a definition, not a plan

When it converges (usually 2–4 messages), write this and stop:

```
## <Feature name>

**What it does:** 2–3 sentences. Trigger → behavior → payoff.

**First version includes:**
- bullet
- bullet

**Not in this version:**
- bullet (the things you got a "no" on, including rejected directions)

**Later, maybe:**
- parked nice-to-haves, if any

**Builds on:** existing code it reuses or extends, by file.

**Open questions:** only if something genuinely couldn't be settled.
```

Under ~25 lines. If it's longer, the feature grew — find what to cut.

**Full-feature template** — same, except:

- "First version includes" → **Includes:** rough pieces in build order, one line each, what the user ends up with. Phasify turns these into phases.
- "Not in this version" → **Not in this feature.**
- No "Later, maybe".
- Under ~40 lines.

Then tell the user the next step: run `/scope` for a minimal definition, `/phasify` for a full feature. Both are manual-only, so you can't invoke them. No implementation steps here; that's the next skill's job.

## What this skill is not

- Not `clarify` — that takes a ticket and produces one exhaustive batch of questions. This is iterative and starts earlier, from an idea.
- Not `scope` — that assumes you know what to build. This figures out *what*.
- Not a design doc. If the output needs headers beyond the template, it's too big.