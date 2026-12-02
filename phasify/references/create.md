# Create a plan folder

Read [format.md](format.md) first.

## Atomic phases

One phase = hand it to someone, they build and check it without touching the rest.

- Data model and the code using it: usually two phases.
- "Build the API" is too big; "Create customer" and "Search customers" are phases.
- No "Done when" list → not a phase yet.
- Order by dependency. Phase 00 is what everything else needs.
- Don't pad. Three real phases beat eight thin ones.

## Pull context from the session

Read the whole conversation. Capture every requirement, limit and "must not"; every decision, including picks between options you offered; every file, table, service, tool and person named; everything the user is unsure about → `Open questions`.

Each fact in exactly one place: its phase file, or CONTEXT.md if several phases need it. Add nothing the user didn't say, except ◆ choices (below).

## Ask before writing

Check the code first. Feature already exists, or the ask is a half-formed want → say so and hand to `brainstorm`.

The folder must be buildable by `/phasify implement` with nobody watching. Walk every phase start to finish; at each point a builder would guess or stop (two reasonable builds, unpinned user-visible behavior, edge case — empty, duplicate, error, permissions — uncheckable "Done when", dependency outside the repo), sort it:

- Session or code answers it → use that.
- Any engineer would make the same call, user wouldn't care (naming, structure) → decide, list as assumption.
- Two builds would look different to the user → **ask**.
- User said to decide, or declined the questions → decide, write it concretely (screen, wording, numbers, server rule), mark it ◆, and list every ◆ in CONTEXT.md `## Assumptions`.

One numbered batch before writing, never one at a time. Closed over open: two or three options, mark your pick. One decision per number, scope-defining first. Assumptions listed under the questions so one reply settles both. Nothing to ask → say so in one line and write.

Answers go into the phase files, not the chat. `Open questions` holds only what the user chose to leave open.

## Diagram

Optional. Use your own judgement: draw one only if a picture would show a reader something the README's phase list doesn't, such as several actors or systems handing off to each other, or a flow with branches. A feature that lives in one place or reads fine as a list gets no diagram.

If you draw one: after the files are written, run the `diagram-design` skill: `png`, one overview of how the finished feature works end to end (actors, systems, the main flow), from the plan, for a non-technical reader. Save it as `docs/plans/<slug>/how-it-works.png` and link it from the README as in format.md.

## Output

Folder path and the README phase list. Nothing else.
