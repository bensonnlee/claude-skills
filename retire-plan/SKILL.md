---
name: retire-plan
description: Retire a finished plan folder in docs/plans/ — move what is still true into the repo's real docs, fix links to it, delete the folder. Use on /retire-plan <slug>.
disable-model-invocation: true
---

# retire-plan

Goal: a finished plan leaves nothing behind in `docs/plans/`. Deleting is the job; keeping a line is the exception.

1. **Check.** Refuse and say why if `docs/plans/<slug>/README.md` has a `[ ]` phase (struck-through dropped phases count as done) or `git status --porcelain docs/plans/<slug>` is non-empty.
2. **Read every file in the folder.** `CONTEXT.md` (Facts, Rules, Decisions, Notes, Open questions), the README, each phase file's extra sections (e.g. `## Design`), `USER-STORIES.md`. Skip "Not in this phase" lines: they point at other phases or outside the plan.
3. **Drop by default.** A finished plan is now in the code. Expect most plans to keep nothing. Keep a piece only if it passes all three:
   - **Invisible.** Code, tests and git neither show it nor contradict it.
   - **Recurring.** Someone doing ordinary future work in this area would hit it, not only someone re-editing the lines this plan wrote. Edge cases, one-off gotchas, build-time choices and how a single function works all fail.
   - **Costly.** The mistake ships wrong behaviour or bad data, not just a slower or uglier change.

   Unsure → drop. Hard cap: 3 kept lines per plan; over that, keep the costliest.

   | Kept piece | Home |
   |---|---|
   | Rule an agent would break in one app | `.claude/rules/<app>.md` whose `paths:` cover the code |
   | Rule across apps | `CLAUDE.md` |
   | Decision a later change would likely undo, with the rejected option | `memory-write`, rarely; its own gate applies |
   | Staff practice or business constraint the code must keep honouring, not readable from code | `docs/overview/modules/<app>.md`, in its sections and style; a feature with its own docs folder (e.g. `docs/bills_pipeline/`) goes in that README |

   Never restate models, fields, URLs or flows the code shows. One line per kept piece; rules files stay terse.

   **Diagram** (`how-it-works.png`, if the folder has one): same default, drop. It matters only if the flow crosses apps or services and no single file shows it. If it matters:
   - A diagram in `docs/diagrams/` already covers that system → redraw that one with `diagram-design png`, adding this feature as a section. Same filename, so links hold.
   - None does → move it to `docs/diagrams/<slug>.png` and link it from the module doc.
4. **Find links.** `grep -rn "docs/plans/<slug>" . --exclude-dir=.git --exclude-dir=.venv --exclude-dir=worktrees`, outside the folder.
5. **Show one table and stop:** each kept piece → home + the mistake it prevents and who would make it; dropped pieces as one count; the diagram: dropped, merged into which diagram, or moved; each link and its rewrite. Apply only after approval.
6. **Apply.** Write each piece. Merge or move the diagram if it was kept. Rewrite each link to the new home, or delete a bare "Plan: …" pointer. `rm -r docs/plans/<slug>`. Re-run the grep; it must return nothing.
7. **Report** what went where and anything `memory-write` turned down. Don't stage or commit