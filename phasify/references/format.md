# Plan folder format

## Layout

`docs/plans/<slug>/` (or the repo's existing plans folder). `<slug>`: one word or short kebab-case (`crm`, `pull-management`). Phase files: two-digit number + short slug (`00-customer-tables.md`); numbers are build order.

```
README.md         feature + checklist + status
how-it-works.png  optional: one overview diagram of the finished feature
CONTEXT.md        only what several phases need and the code doesn't show
NN-<phase>.md     one per phase
```

## README.md

Entry point for a session with zero memory: open it, find the first unchecked phase, build it from the linked files alone.

```markdown
# <Feature name>

<One or two sentences: what it does, who it's for.>

For a non-technical overview of the whole flow, see [how-it-works.png](how-it-works.png).

## How to use this folder
1. Read [CONTEXT.md](CONTEXT.md).
2. Build the first unchecked phase below. Read only that phase file.
3. When its "Done when" list passes, check it off here. Add a dated line to `## Decisions` in CONTEXT.md only if a later phase must know something the code doesn't show.

## Phases
- [x] 00 — [Customer tables](00-customer-tables.md)
  A place to store customers: name, email, company.
- [ ] 01 — [Create-customer API](01-create-customer-api.md)
  One call that adds a customer and refuses a duplicate email.
- [ ] ~~02 — Email on signup~~ (dropped, see CONTEXT.md)

## Next up
01 — Create-customer API
```

- Checkbox list in build order. `[x]` = "Done when" passed. Dropped = struck through, pointer to CONTEXT.md, no summary.
- Each phase gets one indented summary line: what the user ends up with, plain words, no jargon or file names.
- `## Next up` = first unchecked phase. Update on every tick.
- No diagram drawn → leave out the `how-it-works.png` line.

## CONTEXT.md

Only what several phases need and neither code nor a phase file says. One phase's fact → that phase file. Code shows it → leave it out. No changelog, no "previously…" — git keeps history. A page, not a log. Drop lines once untrue or moved into code.

Limits: one line per entry, 250 characters at most; the whole file under 8,000 characters. Over → cut before adding.

- An entry states the rule and, if needed, why. How something was built is in the code; what stays true after the feature ships goes in the repo's docs.
- `## Decisions` holds only what an unbuilt phase must know. Every phase that needs it is checked off → delete it.
- `## Notes`: delete when fixed or when its phase is checked off.

```markdown
# Context: <Feature name>

Only what the code and the phase files don't already say.

## Facts
<Existing systems, limits, what must not change. One line each.>

## Rules several phases share
- **Prices are stored in cents.** Every API, report and export reads and writes cents; only the UI formats them.

## Decisions
<Dated, newest last. Only choices a later phase must know that the code doesn't show. Rare.>
- 2026-10-05 — One `customers` table, not person/company. Companies are rare.

## Notes
<Noticed outside the phase that noticed it. Name the phase to fold into; delete once fixed.>

## Assumptions
<Every ◆ choice made for the user: one line each, naming its phase. Remove once the user confirms or changes it. Leave the section out if there are none.>

## Open questions
<Still unknown. Remove once answered; put the answer where it belongs.>
```

Extra sections only when several phases read them (design rules every screen must pass, accepted differences a review must not undo).

## Phase file

```markdown
# Phase NN: <Phase name>

**Goal:** <One sentence: what exists when done.>

**Needs first:** <Phase numbers, or "nothing".>

## What to build
<Numbered steps. Exact file, table, command and field names — never paraphrased.>

## Done when
<Yes/no checks a reviewer can run or look at.>
- [ ] `customers` table exists with the fields above
- [ ] `npm test -- customers` passes

## Not in this phase
<Related things that belong to another phase. Name it.>
```

## Writing rules

Technical reader; easy to digest, not condescending.

- Keep every decision, step, warning, check. Keep exact specifics (file names, commands, code, numbers, error messages) verbatim.
- Add nothing the session didn't have: no advice, caveats, best practices.
- Short sentences, one idea each. Everyday words; explain a needed term once ("idempotent" → "safe to run twice").
- No filler, hedging, restating. Lead with what matters most.
- Flat lists, one line per bullet.
- Say what to make, what it must do, how to check it.
