---
name: parallel-plans
description: Get several unbuilt plan folders ready to be built at the same time in separate worktrees - read every phase of the plans named, find where they would break each other, and edit the folders (move phases between plans, renumber, add the cross-plan rules and tests) so the later merge is plain rebasing. Use on /parallel-plans <slug> <slug> [...], "I'll build these plans in parallel", "make these plans merge cleanly", "can any phases be moved to make the merge easier", before starting parallel `/phasify implement` runs.
---

# parallel-plans

Goal: each plan named can be built alone in its own worktree, and when all are on main the app behaves as every plan meant, with nothing left for the merge to invent. The user names the plans up front; you make the edits without asking, then report once.

A text conflict is not a reason to change a plan: `merge-plans` rebases those. Change a plan only for what a rebase can't see.

## 1. Read

- The plans: the slugs named (`docs/plans/<slug>/`). Fewer than two named → ask which (one question).
- For each: README, CONTEXT.md and every unchecked phase file, whole. Phase files are short; don't sample, and don't delegate the reading.
- `phasify`'s `references/format.md` and `references/update.md`, and the repo's `CLAUDE.md`. Their rules for a plan folder win over this file.
- Stop and say so if a plan named has commits on a branch already (`git worktree list`, `git log main..<branch>`): its phases are being built and can't move.

## 2. Find what a rebase won't settle

List what each phase touches (files, screens and their states, tables, functions, shared state, tests), then look for these between plans. Check each in the code (`grep` the files the phases name) before acting on it.

1. **Behaviour nobody builds.** A rule that only exists once two plans are both in: a "with <other plan> built" line in CONTEXT, a new way into a flow whose state another plan moves, a new state another plan's rule must cover. Neither builder has the other's code, so neither builds or tests it.
2. **A silent break.** Both sides merge clean and compile, and the result is wrong: one plan changes where a value lives or what a function means, another adds a caller written against the old way.
3. **"Unchanged" that isn't.** A phase that says something stays as it is, which another plan rewrites.
4. **One screen designed twice.** Two phases that each design or redesign the same screen or state: two designs can't be rebased, only redone.
5. **Shared lists and numbers.** A list every new thing must join that the phase doesn't mention (a test naming every table, a registry, a manifest), and anything numbered in sequence that two plans would both take next (migration timestamps, version or build numbers, ids).

Not findings: two plans editing the same file, doc or list in different places; generated or rendered files (note in the report that they are regenerated after the rebase, not merged).

## 3. Fix, smallest first

1. **Reword** (finding 2, 3 or 1 when one line does it). State the rule so it stays true whatever the other plan adds: one question asked of the owner ("does the timer hold a session?"), not a list of today's states. Add a "Done when" line that would fail if it broke.
2. **Name it** (finding 5). Add the shared list to the phase's steps. Give each plan its own reserved number in its phase file, in the order the plans should land.
3. **Move the phase** (findings 1 and 4, and 2 when the caller and the change must be built in order). The phase goes into the plan that owns the shared thing, right before the phase that must build on it or right after the phase it must build on. Then, in the moved phase and its new neighbours:
   - `Needs first` names the phases it now follows.
   - Every cross-plan rule becomes a build step and a "Done when" line with its test, written against the code that will now be there.
   - A design brief starts from the screen as the earlier phase left it.
   - "Not in this phase" lines point at the new numbers.
4. **Leave it** when two plans want opposite behaviour from the same code. That is the user's decision: change nothing for it and put it under "Needs you".

Move as few phases as settle the findings. Never move or renumber a checked phase. Don't reorder phases inside a plan for any other reason, and don't merge two plans whole unless every phase of one would move.

## 4. Mechanics of a move

1. Write the old → new number map for every plan that changes before touching a file.
2. `git mv`, highest number first so no name is taken.
3. In every file of both plans, by the map: the `# Phase NN` title, `Needs first`, every "phase NN" and "phases NN to NN" in the text, CONTEXT's assumption labels and its lists of phases, the README checklist and `## Next up`. Change each reference by its exact sentence, never by a blanket number replace: file sizes, counts and other plans' numbers look the same.
4. CONTEXT.md: the moved phase's facts, rules, assumptions and open questions go with it; delete from the source what is no longer true there. One dated `## Decisions` line in the plan that received phases, saying which came from where and why.
5. The source plan: README intro and checklist say what is left and where the rest went. No phases left → leave the folder and say so in the report.
6. Everything else that names a moved phase: `grep -rn` the repo's docs, skills and `CLAUDE.md` for both slugs with a number after them.
7. Check: list both folders (numbers run 00 up with no gap), and `grep -n "phase [0-9]"` across the changed files, reading each hit against the map.

Don't commit unless asked. Worktrees only see the edits once they are on main: say so.

## 5. Report

```
## Ready to build in parallel: <slugs>

**Moved**
- <plan> NN (<name>) → <plan> NN: <the finding it settles, one line>

**Edited**
- <plan> NN: <what the line now says and what it guards>

**Left alone**
- <files that will conflict as text, and anything regenerated after the rebase>

**Needs you** (omit if none)
- <two plans that want opposite behaviour, and the question>

**Land in this order** - <slugs>, one reason each. Not committed: the worktrees need this on main first.
```
