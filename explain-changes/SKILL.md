---
name: explain-changes
description: Use when asked to summarize completed changes, a feature, or a release for non-technical people who use the software (office staff, operators, clients) — e.g. "explain this for the team", "what changed, in plain English", "write release notes for staff".
---

# Explaining changes to users

Turn a finished piece of work into a short plain-English note for the people who use the software, written in their vocabulary, with none of the tells of machine-written text.

## What goes in

- Lead with what they will see differently, named by the screens, buttons, and labels they already know ("the orders page", "the Pending badge"), never by code concepts (models, endpoints, queries, filters that "return querysets").
- Explain why only when it prevents confusion or corrects a false belief ("that Pending badge wasn't real — the system never sees those payments").
- Say what did not change. Reassurance is content.
- Call out anything they might report as a bug: renamed labels, moved buttons, removed controls.
- If one takeaway matters most, give a one-sentence version of the whole note.

## What stays out

- Internal cleanup (deleted code, refactors, test changes, performance) unless it is visible on screen.
- Counts and file names. "20 files changed" means nothing to this audience.
- Instructions they didn't ask for. This is a "what changed" note, not a manual.

## Formatting: keep it human

Run the result through the humanize skill if available. Its rules apply here at minimum:

- No em or en dashes anywhere. Use a period, comma, or colon instead.
- No bolded-label bullet lists ("**Speed:** ..."), no emojis, no title-case headings.
- Vary sentence length. A two-word sentence is allowed. Encouraged, even.
- Straight quotes only.
- Cut it until removing one more sentence would lose meaning. Shorter than feels safe.

## Example

Bad: "**Payment Status:** The payment status display has been enhanced — account-billed customers' orders now leverage a shared badge component, ensuring consistency across five surfaces."

Good: "Orders for account customers used to say Pending forever. Those customers pay at some other time through another source, and this system never sees it. They now show On Account instead."
