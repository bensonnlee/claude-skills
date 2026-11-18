---
name: retire-plan
description: Retire a finished plan folder in docs/plans/ — move what is still true into the repo's real docs, fix links to it, delete the folder. Use on /retire-plan <slug>.
disable-model-invocation: true
---

# retire-plan

Goal: a finished plan leaves nothing behind in `docs/plans/` and loses nothing the code doesn't show.

1. **Check.** Refuse and say why if `docs/plans/<slug>/README.md` has a `[ ]` phase (struck-through dropped phases count as done) or `git status --porcelain docs/plans/<slug>` is non-empty.
2. **Read every file in the folder.** `CONTEXT.md` (Facts, Rules, Decisions, Notes, Open questions), the README, each phase file's extra sections (e.g. `## Design`), `USER-STORIES.md`. Skip "Not in this phase" lines: they point at other phases or outside the plan.
3. **Drop by default.** Most of a finished plan is now in the code. For each piece, check the code, tests and git first: if they show it or contradict it, drop it. Keep a piece only when you can name the mistake someone would make without it, and the code can't warn them. Expect most plans to keep a few lines, and some to keep nothing.

   | Kept piece | Home |
   |---|---|
   | Rule an agent would break in one app | `.claude/rules/<app>.md` whose `paths:` cover the code |
   | Rule across apps | `CLAUDE.md` |
   | Decision a later change would likely undo, with the rejected option | `memory-write`, rarely; its own gate applies |
   | Staff practice or the business reason behind the feature, not readable from code | `docs/overview/modules/<app>.md`, in its sections and style; a feature with its own docs folder (e.g. `docs/bills_pipeline/`) goes in that README |

   Never restate models, fields, URLs or flows the code shows. One line per kept piece; rules files stay terse.
4. **Find links.** `grep -rn "docs/plans/<slug>" . --exclude-dir=.git --exclude-dir=.venv --exclude-dir=worktrees`, outside the folder.
5. **Show one table and stop:** each kept piece → home + the mistake it prevents; dropped pieces as one count with sample reasons; the diagram move; each link and its rewrite. Apply only after approval.
6. **Apply.** Write each piece. Move `how-it-works.png` to `docs/diagrams/<slug>.png` and link it from the module doc. Rewrite each link to the new home, or delete a bare "Plan: …" pointer. `rm -r docs/plans/<slug>`. Re-run the grep; it must return nothing.
7. **Report** what went where and anything `memory-write` turned down. Don't stage or commit