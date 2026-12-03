---
name: merge-plans
description: Put several finished branches or worktrees onto main, one at a time - pick the order, rebase each onto main, resolve its conflicts, run the repo's tests, fast-forward main, then the next - until all are on main. Use on /merge-plans [<branch or plan> ...], "merge the plans", "land the worktrees", "rebase them onto main one by one", "put the built plans on main".
---

# merge-plans

Goal: every finished branch is on main, as its own commits, and main passed the repo's tests after each one. Main only ever moves to a tip that was tested. Never a merge commit, never `-X ours` or `-X theirs`, never a force push.

The user hears from you twice: the order before the run (plus questions, only if something blocks), and one report after.

## 1. Find and check

- Branches: the ones named, else every worktree branch with commits ahead of main (`git worktree list`, `git log --oneline main..<branch>`).
- `git fetch`. Main behind its remote → fast-forward it first. Main diverged from its remote, or the main checkout dirty → stop and say so.
- Per branch: dirty tree → out of the run, say what is in it. A plan folder (`docs/plans/<slug>/README.md`) with unchecked phases → ask whether a half-built plan goes in.
- Read the repo's `CLAUDE.md` for how it tests, where tests may run, and its rules for commits and migrations. Those win over this file.

## 2. Pick the order

`git diff --name-only main...<branch>` for each, then:

1. A branch another one needs goes first (its plan's CONTEXT.md or phase files say so, or it adds what the other calls).
2. Database migrations go in timestamp order.
3. Then the branch that changes the most files others also touch: later, smaller branches adapt to it once, not the other way round.
4. Ties: the oldest branch first.

Tell the user the order, one line of reason each, and start. Wait only if step 1 raised a question.

## 3. Each branch, in order

Work in the branch's own worktree; note its tip first (`git rev-parse HEAD`).

1. **Rebase** onto main: `git rebase main`.
2. **Conflicts.** Both sides were built on purpose, so the result keeps both behaviours. Before editing, read what each side meant: the two plans' phase files and CONTEXT.md, and `git log -p` for the hunk on each side.
   - Docs, plan folders, changelogs, lists (routes, registrations, project files): keep both entries.
   - Lockfiles and generated files: take main's, then regenerate.
   - A migration that collides with or sorts before one already on main: rename it to sort after main's latest; if it redefines something main also changed, redo it from main's version.
   - Code: one `opus` subagent per branch, given the conflicted files and both plans' paths, when it is more than keeping both entries.
   - Two plans that want opposite behaviour from the same code is the user's decision: `git rebase --abort`, leave this branch and any that needs it, go on with the rest.
3. **Test** the rebased tip with the repo's own checks (a `sonnet` subagent; reply is the result lines only). The full suite, plus the database tests when the branch carries a migration.
   - A failure: one repair by a subagent, as a new commit on the branch that says what the rebase broke. Test again.
   - Still failing: leave the branch rebased and unlanded, leave main where it is, go on with the branches that don't need it.
4. **Land**: fast-forward main to the tested tip (`git merge --ff-only <branch>` in the main checkout). The next branch rebases onto this.

## 4. After the last one

- Don't push, remove worktrees or delete branches unless the request said to; then follow the repo's own rules for each.
- Report:

```
## Merged: <n> of <m> onto main

| # | Branch | Why here | Conflicts | Tests | Main at |
|---|---|---|---|---|---|
| 1 | <branch> | <reason> | none | <result line> | <hash> |
| 2 | <branch> | <reason> | 3 files: <how each was settled> | <result line> | <hash> |
| - | <branch> | - | <the decision it needs, or what still fails> | - | not landed |

**Needs you** (omit if none)
- <each unlanded branch and the question it raises>

**Next** - push, remove the worktrees, `/retire-plan` each finished plan.
```
