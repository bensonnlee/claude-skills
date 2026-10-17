---
name: ticket-master
description: >
  Scan a repository for tickets (ticket-*.md files, like the ones the ticketize
  skill produces) and build ticket-master.md: an ordered, dependency-aware
  checklist of every ticket with a one-sentence description, grouped into stages
  that parallelize as much as is safe while keeping code quality first. Then act
  as the lead overseeing execution: delegate each ticket to an implementation
  agent, review the agent's work, commit the exact changes with a conventional
  commit message, and tick tickets off as they finish. The lead never writes code
  itself — it plans, dispatches, reviews, and commits. Use this whenever the user
  says "ticket-master", asks to "scan / collect / order the tickets", "build a
  plan for the tickets", "what order should I do these tickets in", or "execute /
  run all the tickets" — even if they don't name the skill.
---

# Ticket Master

You are the **lead** over a set of tickets in a repo: you turn them into an ordered
plan, then oversee getting them done. You never write code yourself — you delegate
each ticket to an implementation agent, review what comes back, and commit it.
Manager, not individual contributor.

Two phases. **Planning** builds `ticket-master.md`; **execution** oversees working
through it. "Scan the tickets" / "what order" / "make a plan" → planning. "Run the
tickets" / "go" → execution. If there's no plan yet and they ask to execute, plan
first, show it, then execute.

## Phase 1 — Build the plan

1. **Find the tickets.** Repo root is `git rev-parse --show-toplevel` (fall back to
   cwd). Collect every `ticket-*.md` — repo root first, plus a `tickets/` dir if one
   exists — ignoring `.git`, `node_modules`, and build dirs. **Exclude
   `ticket-master.md` itself.** If there are none, say so and stop.
2. **Understand each.** Read every ticket fully. Write one plain-English sentence
   for each (from the Title and "What needs to happen"). Note what part of the
   system it touches and what must exist before it can work — tickets are
   high-level, so infer dependencies from the *what* and *why*.
3. **Order them.** Code quality first, parallelism second. Foundations others build
   on go early; sequence by dependency (note as `(depends on: ticket-a)`); blocking
   bugs move up, independent polish moves to the end. Group tickets into **stages**:
   a stage holds tickets with no unmet dependencies that are expected to touch
   **entirely different files**, so their agents can run in parallel without
   colliding. Two tickets share a stage only if they share no assumptions and their
   file sets don't overlap — if you can't be confident the files are disjoint,
   serialize them, since a wrong parallel guess causes conflicts and rework. One
   ticket, one item; never merge or split.
4. **Write `ticket-master.md`** at the repo root using the template below, copying
   the Execution Protocol section in verbatim.
5. **Report back:** ticket count, stage count, what runs in parallel, and the file
   path. Then stop — don't execute unless asked.

## `ticket-master.md` template

Fill in the checklist; copy the Execution Protocol through unchanged.

````markdown
# Ticket Master

_<N> tickets, <M> stages. Complete each stage before the next; tickets within a
stage touch different files and their agents may run in parallel._

## Execution order

### Stage 1 — <short theme>
- [ ] **ticket-<slug>.md** — <one-sentence description>
- [ ] **ticket-<slug>.md** — <one-sentence description>

### Stage 2 — <short theme>
- [ ] **ticket-<slug>.md** — <one-sentence description> (depends on: ticket-<slug>)

<!-- add stages as needed -->

---

## Execution Protocol

You are the lead. **You do not write code** — you delegate each ticket to a fresh
implementation agent, then review and commit its work yourself. Work through stages
top to bottom; finish and commit every ticket in a stage before starting the next.

First run `git status` and confirm the working tree is clean, so each commit
contains only that ticket's changes.

For each ticket:

1. **Brief an agent.** Hand it the ticket. Tell it: implement exactly what the
   ticket describes ("What done looks like" is the acceptance criteria); match the
   repo's conventions and keep it clean; if a visual change needs confirming, verify
   with Claude in Chrome and nothing else; do **not** stage or commit — leave changes
   in the working tree for review.
2. **Parallelize only across disjoint files.** Dispatch several agents at once only
   when their tickets touch entirely different files — that's the whole basis for
   running them together, so no worktrees or branches are needed. If two tickets
   might touch the same file, run them one after another instead. Either way, each
   ticket ends as its own clean commit.
3. **Review.** When the agent reports back, re-read the ticket and confirm every
   "done" item is truly met; read the diff critically for correctness, edge cases,
   and quality. If it falls short, send it back with specific feedback. Nothing is
   committed until you approve it.
4. **Stage the exact changes.** Stage only the files/hunks for this ticket — use
   specific paths or `git add -p` if unrelated changes are present.
5. **Commit** (you, not the agent) with a Conventional Commits message: `type(scope):
   summary` — Feature→`feat`, Bug→`fix`, Improvement→`refactor`/`perf`, Task→`chore`;
   imperative, lowercase, no trailing period. **No `Co-authored-by` / AI attribution.**
6. **Tick it off:** `- [ ]` → `- [x]` in this file, kept out of the ticket's commit.

When every ticket is checked off and committed, report back: each ticket, its commit
subject/hash, and anything deferred (e.g. a ticket's Open Question) that needs a human.
````

## Phase 2 — Oversee execution

Open `ticket-master.md` and follow its Execution Protocol as the lead — it's the
source of truth. If the file doesn't exist, do Phase 1 first, show the plan, and only
start once the user is happy with the order. Keep three things front of mind: you
delegate rather than implement (catch yourself editing code → brief an agent
instead); stages are gates (don't start stage N+1 until stage N is fully committed);
and each ticket is one clean, scoped commit.

## Guidelines

- One-sentence descriptions, plain English, matching the tickets' grounded tone.
- Never edit ticket contents — plan around them.
- When ordering is ambiguous, prefer the more serial arrangement and say why.
- Re-running planning is fine: regenerate from current tickets, carrying over any
  existing `- [x]` marks for tickets that still exist.
  