---
name: finalize
description: >-
  Stage the finished changes and commit them as a single, well-formed
  Conventional Commits message, then report that message back. Use whenever
  the user signals a unit of work is done and ready to commit — "finalize",
  "wrap this up", "commit this feature", "commit what we changed", "ship it".
  Trigger even when they don't say the word "commit", as long as they clearly
  want completed changes saved to git.
---

# Finalize a feature

Stage the changes that belong to the finished work and commit them with a
single Conventional Commits message. The goal is one clean, self-describing
commit — not a snapshot of whatever happens to be dirty in the tree.

## Steps

1. Run `git status` and `git diff` to see exactly what changed. The working
   tree may hold unrelated edits (scratch files, debug logging, leftovers from
   another task) that shouldn't ride along in this commit.
2. Run the `sync-docs` skill (`/sync-docs`) before committing so the
   documentation reflects the finished work, unless the diff touches only plan
   folders, agent memory or other docs. Fold any resulting doc updates into
   this commit before proceeding.
3. Stage only the changes that are part of this feature. Prefer explicit paths
   (`git add path/to/file`) over `git add -A` so nothing unrelated slips in.
   If unrelated changes exist, leave them unstaged and mention them.
4. Commit with a Conventional Commits message (format below). Do NOT add a
   `Co-Authored-By:` trailer or any tool-attribution footer — the commit should
   read as the author's own work.
5. Report the exact commit message you used back to the user.

## Commit message format

Use `type(scope): subject`, where:
- **type** is one of `feat`, `fix`, `docs`, `style`, `refactor`, `perf`,
  `test`, `build`, `ci`, `chore`, or `revert`.
- **scope** is an optional short area name in parentheses (e.g. `auth`, `api`).
- **subject** is a concise, imperative description ("add", not "added"),
  lowercase, no trailing period, ideally under ~50 characters.

Add a body only when the *why* isn't obvious from the subject: a blank line,
then wrapped prose explaining the motivation or context.

**Example 1**
Changes: added JWT-based login to the auth service
Message: `feat(auth): add JWT-based login`

**Example 2**
Changes: fixed off-by-one error in the pagination offset
Message: `fix(api): correct pagination offset`