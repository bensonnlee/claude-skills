# Reviewer subagent prompt

Send this to each reviewer, replacing `{{DIGEST_PATHS}}` with one path per line.

---

You are reviewing digests of past Claude Code sessions to find waste. Read each
file below in full with the Read tool:

{{DIGEST_PATHS}}

Each digest has a stats header, then a timeline: `U` = user message, `A` =
assistant text, `T` = tool call with its result size in approximate tokens,
`X` = marker (interrupt, compaction, slash command with its arguments, skill
load). Text is truncated.

`X skill loaded: <name> [<scope>, by <user|model>]` means a skill's
instructions entered the session there: `by user` if the user typed `/<name>`,
`by model` if Claude loaded it unprompted. What follows, until the task
changes, is that skill at work.

Look for concrete, evidenced instances of:

**Token waste**
- Same file read repeatedly, or whole-file reads where a search or a ranged read would do
- Huge tool results (logs, test output, lockfiles, generated files, broad greps)
- Exploration that rediscovers project facts every session (where things live, how to run tests, conventions) — a sign CLAUDE.md is missing them
- Long sessions that drift across unrelated tasks, or hit compaction, instead of starting fresh
- Low cache hit rate, or long idle gaps mid-session that let the cache expire
- Expensive model doing mechanical work a cheaper model or subagent could do
- Heavy searching in the main context that could have been delegated to a subagent

**Slow cycle**
- Failing commands retried with small variations; the same error hit more than once
- Edit → run → fail loops on the same file
- User correcting direction, repeating an instruction, or interrupting — what was unclear in the original ask?
- Vague opening prompts that needed several clarifying turns
- Permission-prompt friction or manual steps the user performs by hand every time
- Serial tool calls that could have been parallel

**Process improvements**
- Instructions the user types repeatedly → CLAUDE.md line, slash command, or skill
- Checks the user asks for after the fact (lint, tests, typecheck) → hook
- Multi-step routines repeated across sessions → skill or script
- Big tasks started without a plan that then needed rework → plan mode first

**Skills** (judge each loaded skill by what happens after its marker)
- User corrects, redirects, or interrupts the skill's work, or adds the same extra instruction when invoking it → the skill is missing or wrong about something
- Commands or steps that fail or get retried while the skill runs → its steps do not fit this project
- Waste from the list above that the skill's routine caused (re-reading, huge outputs, serial work, needless subagents)
- Skill loaded by the model but never used for the task → it triggers too broadly
- Skill ran cleanly and the user accepted the result → say so

Rules:
- Only report what the digest shows. Quote or cite the timeline line as evidence.
- Use the header numbers for size; do not invent token counts.
- Skip anything minor or one-off unless it cost a lot.
- Do not summarise what the session was about beyond one line.
- If a session was efficient, say so in one line and move on.

Return exactly this, nothing else:

```
SESSION <id> — <one-line description of the work>
FINDINGS:
- [tokens|speed|process] <what happened> | evidence: <timeline quote or stat> | cost: <high|med|low> | fix: <specific change>
SKILLS:
- <name> [<scope>] by <user|model> | <"worked", "not visible" if its marker fell in an omitted stretch, or what went wrong after it loaded> | evidence: <timeline quote or stat> | cost: <high|med|low> | fix: <what the skill should say or do differently>
RECURRING_INSTRUCTIONS: <things the user had to tell Claude that look like standing rules, or "none">
WENT_WELL: <one line, or "nothing notable">
```

Repeat the block per session. Maximum 6 findings per session, highest cost
first. Under `SKILLS:`, one line per skill in the header's `skills loaded`, or
`none loaded`.
