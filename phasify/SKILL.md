---
name: phasify
description: Turn everything the user has told you in this session about a feature into a plain-English plan folder — a README with a table of contents, one atomic phase file per step (00-, 01-, …), and a terse CONTEXT.md for what the code and phase files don't already say. Use whenever the user runs /phasify, asks to "write this up", "document the plan", "break this into phases", "save the context", "make a plan folder", or when a big feature has been discussed and nothing durable has been written down yet. Also use when decisions change mid-build and the user says "update the plan", "note that", or "log this decision" — then update CONTEXT.md and the affected phase files instead of starting over.
disable-model-invocation: true
---

# /phasify

Capture all the context the user gave this session about one feature and write it down as a plan folder a technical reader can follow without any jargon. Each phase is one thing that can be built, reviewed, and tested on its own.

## Input

- `/phasify` → plan the feature discussed in this session. If more than one feature was discussed, ask which one (one question).
- `/phasify <feature>` → plan that feature using whatever the session says about it.
- `/phasify update` (or any ask to note a change) → the folder already exists. Edit every phase the decision affects; record it in `CONTEXT.md` only if several phases need it. Never rewrite phases that didn't change.

## Folder layout

Put the folder at `docs/plans/<slug>/` unless the repo already has a plans/specs folder — then follow that. `<slug>` is one word or a short kebab-case name for the feature (`crm`, `pull-management`).

```
docs/plans/<slug>/
├── README.md        what the feature is + table of contents + status
├── CONTEXT.md       only what several phases need and the code doesn't show
├── 00-<phase>.md    first phase
├── 01-<phase>.md
└── NN-<phase>.md
```

Phase file names are two-digit number + short slug of the phase (`00-customer-tables.md`, `01-create-customer-api.md`). Numbers are the build order.

## What goes in each file

### README.md

The README is the entry point for a fresh session with zero memory of this feature. Anyone — or any agent — must be able to open it, find the first unchecked phase, and build it with only the linked files.

```markdown
# <Feature name>

<One or two sentences: what it does and who it's for.>

## How to use this folder
1. Read [CONTEXT.md](CONTEXT.md).
2. Build the first unchecked phase below. Read only that phase file.
3. When its "Done when" list passes, check it off here. Add a dated line to `## Decisions` in CONTEXT.md only if a later phase must know something the code doesn't show.

## Phases
- [x] 00 — [Customer tables](00-customer-tables.md)
  A place to store customers: name, email, company.
- [ ] 01 — [Create-customer API](01-create-customer-api.md)
  One call that adds a customer and refuses a duplicate email.
- [ ] 02 — [Search customers](02-search-customers.md)
  Type part of a name or email, get the matching customers.
- [ ] ~~03 — Email on signup~~ (dropped, see CONTEXT.md)

## Next up
01 — Create-customer API
```

Rules:
- Phases are a checkbox list, in build order. `[x]` means its "Done when" list passed. A dropped phase is struck through with a pointer to CONTEXT.md.
- **Every phase has a one-line summary** on an indented line under it: what exists when it's done, in plain words a non-technical reader gets at a glance. One short sentence, no jargon, no file names. Say what the user ends up with ("An order line can say '120, 40 of them free'"), not what the code does. A dropped phase gets none.
- `## Next up` always names the first unchecked phase. Update it every time a box is checked.
- The "How to use" steps are the only instructions a new session needs. Everything else it needs is in CONTEXT.md and the phase file.

### CONTEXT.md

Only what several phases need and neither the code nor a phase file already says. If a fact belongs to one phase, it goes in that phase file. If the code shows it (names, APIs, formats, how something was built), leave it out. Git keeps history, so no changelog, no "previously…", no record of what a phase did. Aim for a page, not a log.

Sections, each kept short. Drop a section's lines once they stop being true or move into code or a phase file.

```markdown
# Context: <Feature name>

Only what the code and the phase files don't already say. Detail for a phase lives in its phase file.

## Facts
<Things every phase needs: existing systems, limits, what must not change. One line each.>

## Rules several phases share
<Product rules more than one phase builds on. Bold name + one or two sentences.>
- **Prices are stored in cents.** Every API, report, and export reads and writes cents; only the UI formats them.

## Decisions
<Dated, newest last. Only choices a later phase must know that the code doesn't show. Rare.>
- 2026-10-05 — One `customers` table, not person/company tables. The user said companies are rare.

## Notes
<Things noticed outside the phase that noticed them. Name the phase to fold into; delete once fixed.>

## Open questions
<Anything still unknown. Remove once answered; put the answer where it belongs.>
```

Add other sections only when several phases read them (for example design rules every screen phase must pass, or accepted differences a review phase must not undo).

### Phase files (`NN-<phase>.md`)

```markdown
# Phase NN: <Phase name>

**Goal:** <One sentence. What exists when this phase is done.>

**Needs first:** <Phase numbers this depends on, or "nothing".>

## What to build
<Short numbered steps. Exact file names, table names, commands, field names — don't paraphrase those.>

## Done when
<Checks a reviewer can run or look at. Each one is yes/no.>
- [ ] `customers` table exists with the fields above
- [ ] Running `npm test -- customers` passes

## Not in this phase
<Things that sound related but belong to another phase. Name the phase.>
```

## Making phases atomic

One phase = one thing you could hand to someone, have them build it, and check it without touching the rest. Split until that's true:

- Data model and the code that uses it are usually two phases.
- "Build the API" is too big. "Create customer" and "Search customers" are phases.
- A phase should be checkable: if you can't write a "Done when" list for it, it isn't a phase yet.
- Order by dependency, not by importance. Phase 00 is whatever everything else needs.
- Don't pad. Three real phases beat eight thin ones.

## Pulling context from the session

Read the whole conversation before writing. Capture:

- Every requirement, limit, and "must not" the user stated.
- Every decision made, including ones made by picking between options you offered — those are the user's decisions.
- Names of existing files, tables, services, tools, and people the user mentioned.
- Anything the user said they're unsure about → `Open questions`.

Put each fact in exactly one place: in the phase that needs it, or in `CONTEXT.md` if several phases need it. Don't repeat.

Don't add anything the user didn't say. No extra advice, no "best practices", no guessed requirements. If something essential is missing, put it under `Open questions` and ask the user — one short batch of numbered questions, before writing the files.

## Writing rules (apply to every file)

The reader is technical. The goal is easy to digest, not condescending.

Keep everything that matters:

- Every decision, step, warning, and check.
- Exact specifics: file names, commands, code, numbers, names, links, error messages. Never paraphrase these.
- Nothing new: no advice, caveats, or content the session didn't have.

Make it simple:

- Short sentences. One idea each.
- Everyday words. Swap jargon for what it means ("idempotent" → "safe to run twice"). If a technical term is truly needed, keep it and explain it in a few words the first time it appears.
- Cut filler, hedging, restating, and throat-clearing ("It's worth noting that…", "Essentially…").
- Lead with the most important thing.
- Lists stay lists. Flatten nesting. One line per bullet where possible.
- Say what it means for the builder: what to make, what it must do, how to check it.

## Updating (`/phasify update`)

1. Read `CONTEXT.md` and the affected phase files.
2. Put the decision in one place: the phase file it affects, edited to read as if it was always the plan; or `CONTEXT.md` (`## Rules several phases share` or a dated `## Decisions` line) if several phases need it. No "previously…" text anywhere — git keeps history.
3. Delete any `CONTEXT.md` line the change makes untrue or redundant.
4. Update the README checklist and `## Next up` if a phase was added, dropped, or finished.
5. Renumber only if a phase was inserted; otherwise keep numbers stable so links don't break.

## Output

After writing, reply with the folder path and the phase list from the README — nothing else. Don't explain what you did.