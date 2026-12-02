# Update a plan folder

Read [format.md](format.md) first. Edit only the phases the decision affects.

1. Read CONTEXT.md and the affected phase files.
2. Put the decision in one place: the phase file, edited as if it was always the plan; or CONTEXT.md (`## Rules several phases share`, or a dated `## Decisions` line) if several phases need it. No "previously…" — git keeps history.
3. Delete CONTEXT.md lines the change makes untrue or redundant, and any that break format.md's limits.
4. Update the README checklist and `## Next up` if a phase was added, dropped or finished.
5. Renumber only if a phase was inserted.
6. If the change alters the end-to-end flow and the folder has `how-it-works.png`, redraw it with `diagram-design png`. No diagram yet → add one only if the flow now warrants it (create.md, Diagram); if it no longer does, delete the file and its README line.

## Output

Files changed, one line each. Nothing else.
