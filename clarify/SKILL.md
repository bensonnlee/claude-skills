---
name: clarify
description: Turn an under-specified, non-technical ticket into a zero-ambiguity spec by reading the ticket, investigating the codebase, and producing one complete batch of plain-language clarifying questions for the ticket author. Use this whenever the user shares a ticket, task, feature request, or bug report that is vague, incomplete, or written by a non-technical person, or says things like "clarify this ticket", "what questions should I ask", "de-risk this ticket", or "make sure I can build this without stopping to ask questions". Also use it before scoping or implementing any ticket whose requirements leave room for interpretation.
disable-model-invocation: true
---

# Clarify

Take a ticket written by someone who wasn't thorough or technical, and produce a single, complete, numbered list of clarifying questions such that — once answered — the ticket can be implemented start to finish with **zero** further questions.

The failure mode this skill exists to prevent: drip-feeding questions during implementation. One batch, up front, exhaustive. If a question occurs to you mid-implementation later, this skill failed.

## Workflow

### 1. Read the ticket in full

Read every word of the ticket, including comments, attachments, screenshots, and linked tickets. Non-technical authors often bury the real requirement in a side comment or a screenshot annotation. Note:

- What the author explicitly asked for
- What they *probably* meant but didn't say (record these as hypotheses, not facts)
- Every word that could mean more than one thing ("update", "faster", "like the other page", "sometimes broken")

### 2. Investigate the codebase

Before writing a single question, explore the code the ticket touches. The goal is to answer as many of your own questions as possible — every question the codebase can answer is a question the author never has to see.

- Locate the files, components, routes, and data models involved
- Read existing patterns and conventions: how similar features are built, how errors are handled, how naming works
- Check for existing behavior the ticket might be describing imprecisely (for bugs: reproduce the logic mentally; the "bug" is sometimes intended behavior)
- Note constraints the author can't know about: schema shape, API contracts, permissions, performance characteristics

### 3. Triage every ambiguity

For each ambiguity found in steps 1–2, sort it into exactly one bucket:

1. **Self-answered** — the codebase, existing conventions, or the ticket itself resolves it. Do not ask. Record the resolution in your working notes so it lands in the final spec.
2. **Sensible default** — a reasonable engineer would all make the same call, and the author wouldn't care either way (internal naming, refactoring approach, library choice). Do not ask. Decide, and record the decision.
3. **Genuinely author's call** — user-visible behavior, business rules, priorities, scope boundaries, or anything where two reasonable implementations would look different to the people using the software. **Ask.**

Be honest about bucket 3. It is tempting to shrink the question list by promoting judgment calls into "sensible defaults" — but a wrong guess about user-visible behavior costs a rewrite, while one extra question costs a sentence. When in doubt between buckets 2 and 3, ask, but offer your default as the recommended option so answering is effortless.

### 4. Run the zero-ambiguity test

Before finalizing the question list, mentally walk the entire implementation start to finish: every screen, every state, every edge case, every error path, done/acceptance criteria. At each point where you would have to stop and either guess or ask — that's a missing question (or a missing recorded default). Sweep systematically across:

- **Scope**: what's in, what's explicitly out, what "done" looks like
- **Behavior**: what the user sees and does, in every state (empty, loading, error, success, permission-denied)
- **Data**: where values come from, what happens to existing/legacy data, required vs. optional
- **Edge cases**: zero items, huge inputs, concurrent edits, offline, deleted references
- **Priority/sequencing**: if the ticket bundles several asks, which matter most, and can any ship later

### 5. Write the questions

Output a numbered list of questions addressed to the ticket author. Rules:

- **Plain language only.** No jargon, no code identifiers, no schema talk. Frame everything in terms of what a person sees or what the business needs. Instead of "Should `deleted_at` soft-delete cascade to child records?" write "When someone deletes a project, should the tasks inside it disappear too, or stick around on their own?"
- **Concise, formal, human.** One to three sentences per question. Professional but warm — the register of a considerate colleague, not a legal deposition and not a chatbot. No filler ("Just wondering...", "Quick question...").
- **Closed over open.** Wherever possible, offer 2–3 concrete options and mark a recommendation, e.g. "...(a) show an error message, or (b) save it as a draft automatically — I'd suggest (b)." Multiple choice is far easier for a non-technical person to answer than a blank page, and it shows you've done the thinking.
- **One decision per question.** Never bundle two decisions into one number; a partial answer to a bundled question re-creates ambiguity.
- **Order by importance.** Scope-defining questions first, edge-case polish last, so a partial reply still resolves the big rocks.
- **Give context only when needed, in one clause.** "The page currently shows all orders, including cancelled ones — should the new export include cancelled orders too?"

Present the list with a one-or-two-sentence intro (what the ticket is, that these answers will let the work go start-to-finish without interruption) and nothing else. No preamble about your process, no summary of the codebase investigation.

### 6. After the answers come back

When the author replies:

1. Fold every answer into your understanding, alongside the self-answered items and recorded defaults from step 3.
2. Re-run the zero-ambiguity test (step 4). If an answer opened a *new* ambiguity (this happens — answers reveal hidden requirements), ask the follow-up immediately and briefly apologize for the addendum. This should be rare; treat each follow-up round as a defect in your original list.
3. Once nothing remains, produce the final artifact: a rewritten, fully-specified version of the ticket — requirements, decisions with their sources ("per your answer to Q3", "per existing convention in the app"), explicit non-goals, and acceptance criteria. This is the document implementation runs from, with no further questions permitted.

## Example question style

**Ticket says:** "Make the reports page better, it's slow and confusing"

**Bad questions (jargon, bundled, open-ended):**
1. Should we paginate the API response or virtualize the table, and do you want the aggregation moved server-side?
2. What do you want the UX to be?

**Good questions:**
1. When you say the page is slow, is the biggest pain waiting for the page to first appear, or waiting after you change a filter? (a) first load, (b) after filtering, (c) both equally — knowing this tells us where to focus first.
2. Which part is most confusing for people: (a) figuring out what the filters do, (b) understanding what the numbers mean, or (c) finding a specific report? Feel free to pick more than one, but a rough ranking helps.
3. The page currently shows all 12 report types at once. Would it be acceptable to show the 3 most-used ones first and tuck the rest behind a "More reports" section? I'd recommend this — it addresses both speed and clutter — but it does mean one extra click for the less-common reports.