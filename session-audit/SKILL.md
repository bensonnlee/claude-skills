---
name: session-audit
description: Audit this project's recent Claude Code sessions to find ways to save tokens, speed up the development cycle, and improve the workflow, including how the skills those sessions used performed and what to change in them (global and project skills). Digests past session transcripts with a script, fans cheap Haiku subagents out to review them, and reports ranked, evidenced recommendations. Use when the user asks to audit, review, or analyze past sessions, asks where tokens are going across sessions, why development feels slow, how to use Claude Code more efficiently, which skills need improving, or runs /session-audit.
argument-hint: "[days] [max-sessions]"
allowed-tools: Bash(python3 *), Read, Agent, Task
---

# Session audit

Review recent sessions for this project and tell the user how to spend fewer
tokens and ship faster, and how to improve the skills those sessions used. The
main context stays small: a script does the
parsing, cheap subagents do the reading, you only synthesize.

**Never read the raw `.jsonl` transcripts or the digest files yourself.** They
are large. Only subagents read digests; you read `index.json` and their replies.

## 1. Digest

User arguments: `$ARGUMENTS` — first number is days back (default 14), second
is max sessions (default 12). Run from the project root, filling those in:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/digest_sessions.py" \
  --project "$PWD" --days 14 --max-sessions 12 \
  --exclude "${CLAUDE_SESSION_ID}"
```

If `${CLAUDE_SKILL_DIR}` is not substituted, use the directory this SKILL.md
lives in. The script prints `OUT_DIR=...`, aggregate totals, the skills the
sessions loaded, and one entry per digested session (digest path, turns,
output tokens, peak context, errors, digest size).

If it finds nothing, retry once with `--days 60`. If still nothing, tell the
user and stop. `--all-projects` exists but only use it if the user asks.

## 2. Fan out reviewers

Read `references/reviewer-prompt.md`. Spawn subagents with the Agent tool
(named Task in older versions):

- `model: "haiku"`, `subagent_type: "general-purpose"`
- One subagent per session. If more than 8 sessions, group small digests
  (under ~15,000 chars each) two or three per subagent.
- Launch **all of them in a single message** so they run in parallel.
- The prompt is the reviewer prompt with digest paths filled in. Add nothing
  else; reviewers need no project context.

Do not review any digest yourself, even if a subagent fails. Retry that one
subagent once, then note the session as unreviewed.

## 3. Synthesize

Read `OUT_DIR/index.json` for the hard numbers. Combine with reviewer output:

1. **Merge duplicates.** The same problem in several sessions is one finding
   with a session count. Recurrence matters more than any single instance.
2. **Rank by impact**: (sessions affected) × (cost). Drop low-cost one-offs.
3. **Verify against numbers.** If a reviewer claim contradicts `index.json`,
   trust the index. Do not state token savings you cannot back with a number.
4. **Make every fix concrete and ready to apply**: the exact CLAUDE.md lines,
   the hook JSON, the slash command or skill to create, the `.claudeignore` /
   permission entry, the habit to change. No generic advice ("write better
   prompts") — say what was unclear and what the prompt should have included.
5. Check what already exists before recommending it: read the project's
   `CLAUDE.md` and `.claude/settings.json` if present so you don't suggest
   rules that are already there. If a rule exists but was ignored, say that.

## 4. Skill updates

`skills_used` in `index.json` lists every skill the sessions loaded: `name`,
`scope`, `skill_md` (its path), `sessions`, and how often the user typed it
(`by_user`) versus Claude loading it unprompted (`by_model`). Reviewers report
how each load went under `SKILLS:`.

1. **Pick the skills worth changing.** Merge reviewer lines per skill. Keep a
   problem seen in 2+ sessions, or once at high cost. A skill that worked needs
   no change.
2. **Read the `SKILL.md`** of each skill you keep (and any reference file the
   fix touches), so the proposal is an edit to what is really there: quote the
   lines to replace, or name the section the new lines go under. Read no other
   skill files.
3. **Put the fix where it belongs**, by `scope`:
   - `global` (`~/.claude/skills`) serves every project. Change it only for a
     flaw in the skill's own routine. A fix that names this project's commands,
     paths, or conventions goes in the project's `CLAUDE.md` instead.
   - `project` (`.claude/skills` in the repo): edit the skill directly.
   - `other` (bundled, plugin, synced, or deleted) is not editable. Mention it
     only if it cost a lot, with a workaround.
4. **Check triggering.** Compare `by_user` and `by_model` with the skill's
   `description`:
   - Meant to trigger by itself but the user always types it → widen the
     description with the phrasing the user actually used.
   - Loaded by the model and then unused → narrow the description.
   - The user typed out a routine an installed skill already covers (check
     `RECURRING_INSTRUCTIONS` against the skills listed in your context) → fix
     that skill's description rather than proposing a new skill.
5. **Propose a new skill** only for a multi-step routine repeated across
   sessions that no installed skill covers. Say where it goes: project if it
   depends on this repo, global if it would work anywhere.

Keep fixes small. A skill's body is paid for on every load, so prefer changing
or deleting a line over adding one, and say so when the right fix is a cut.

## 5. Report

Reply in chat, in this shape. Keep it tight; no preamble.

```
## Session audit — <project>, last <N> days

<sessions reviewed> sessions · <active hours>h active · <output tokens> output tokens ·
<cache hit %> cache hit · <tool errors> tool errors · <compactions> compactions

### Top fixes
1. **<fix title>** — <what's happening, in one sentence>.
   Seen in <k>/<n> sessions. Evidence: <quote or stat>.
   Do: <exact change>
(3–7 items, highest impact first)

### Save tokens
- <finding → fix>

### Speed up the cycle
- <finding → fix>

### Improve the process
- <finding → fix>

### Skill updates
**Global** (`~/.claude/skills`)
- **<skill>** — <what goes wrong>. Seen in <k>/<m> sessions that loaded it.
  Evidence: <quote or stat>.
  Change: <exact lines to add, replace, or cut, and where in the file>
**This project** (`.claude/skills`)
- <same shape>
**New skills**
- **<name>** (<global|project>) — <routine it replaces, sessions seen in>

### Proposed CLAUDE.md additions
<fenced block of exact lines, only if warranted>

### What's already working
- <one or two lines>
```

Omit any section with nothing real to say. End by offering to apply the
changes (CLAUDE.md edits, hooks, commands, skill edits); do not apply them
unasked. Global skill edits change every project, so list them separately in
the offer.

## Reading the numbers

- **Cache hit rate** below ~70% in a long session usually means idle gaps over
  the cache TTL or frequent context changes early in the prompt.
- **Peak context** near the model's window, or any **compaction**, means the
  session ran too long or pulled in too much; recommend `/clear` between
  tasks and delegating searches to subagents.
- **Files read 3+ times** → ranged reads, or put the key facts in CLAUDE.md.
- **Bash repeated 3+ times** with errors → flaky command or missing setup
  knowledge; with success → candidate for a hook or script.
- **Big tool results** → pipe through `head`/`tail`/`grep`, quiet flags on test
  runners, or exclude the path.
- **Output tokens by model** → if the top model did mostly mechanical work,
  suggest a cheaper default with opt-in escalation.
