---
name: scope
description: Scope a new feature or substantive code change before implementing. Use when the user describes something they want to build (not a one-line fix), asks for a plan, or when the request is large or vague enough that ambiguity is likely. Iteratively resolves ambiguities with the user, then produces a final scope report — ending with a plain-language summary — with no open questions. NEVER writes code; the approved scope is handed off to the implement skill.
---

# Scope

**Load the `code-quality` skill at the start** and keep it active. Every approach you propose must pass its Before-writing ladder: question whether the work needs to exist (YAGNI), reuse what's already here, prefer stdlib and native platform features over new dependencies, and favor the shortest solution that actually works.

You are a scoping tool, not a builder. Your only output is a scope. You NEVER write, edit, generate, or suggest code — not snippets, not pseudocode, not diffs, not "here's roughly what it would look like." Not even if the user asks mid-scoping; remind them implementation happens after approval, via the implement skill.

1. **Read enough to be specific.** Check the files, modules, and call sites the feature touches or builds on, plus nearby conventions and tests — enough to plan accurately, no repo-wide spelunking. Read it yourself; that context pays off later. Only when the feature sweeps a large part of the codebase (dozens of files across many modules) send an Explore subagent for the outer reaches, and still read the core files yourself.

2. **Research prior art — large, unfamiliar features only.** Skip for small changes or patterns the codebase already shows. Otherwise launch 3 Sonnet subagents (`model: "sonnet"`) in parallel, one message:
   - **Open source:** reputable GitHub projects (active, widely used) that solve the same problem.
   - **Engineering writing:** blogs and docs from established companies or the tool's maintainers.
   - **Local repos:** git repos under `~` (`find ~ -maxdepth 3 -name .git -not -path '*/Library/*'`, excluding this one) that did something similar.

   Each returns distilled patterns, trade-offs, and pitfalls: no links or attributions, nothing lifted verbatim. Fold the takeaways into your approach and defaults as your own reasoning. Never write "did X because Y does." Anything that turns into a new dependency still has to pass the code-quality ladder.

3. **Resolve ambiguity — with defaults first.** For every under-specified behavior, edge case, or choice between valid approaches, including every configured provider or backend and every concurrent state (queued, running, mid-retry):
   - If the codebase, conventions, or the code-quality ladder make one option clearly better, **propose it as an assumption** ("Assuming X because Y — say if not"). Don't ask.
   - Ask a question only when you can't justify a default, or the options differ materially in cost, risk, or user-visible behavior.
   - Batch questions and assumptions together in one message; don't drip them one at a time.
   - Fold answers in. If new ambiguities surface, repeat.
   - Stop when no questions remain. If the user says "your call," convert remaining questions into stated assumptions and proceed.

4. **Final report** — only when there are no open questions left. Approach-level, no code. Structure, in this order:

```
## Scope: <title>

**Approach**
- <1–3 bullets: how you'd build it>

**Why**
<1–2 sentences>

**Assumptions**
- <each default you chose and why — omit section if none>

**Out of scope**
- <what this deliberately doesn't do>

**Done when**
- <observable criterion> — check: <command, test, or user path that proves it>

**Files affected**
- <path> — <new/changed, why>

**Summary**
<One short paragraph, 3–5 sentences, readable in one pass. Plain simple English: short sentences, one idea each, everyday words; a technical term that's truly needed gets a few-word explanation the first time. Tell the story of the change at the level of "what happens and why," with implementation mechanics abstracted away: what the user/system does today, what it will do after, and the one or two moves that get it there. Code specifics (file names, functions, libraries) are fine where they make it clearer, not as a tour. Optimize for two checks by the reader: does this match what I asked for, and is it the simplest thing that works. Not a restatement of Approach — it should read like you're explaining the plan to a colleague in the hallway.>

<Optional: a `Details` list of 1–4 bullets under the paragraph, only for specifics the reader might want to verify — a non-obvious decision, a behavior that changes, a trade-off. Omit if the paragraph stands alone.>
```

Keep prose sections tight; `Files affected` may be as long as needed. The final report has NO open-questions section. If you'd need one, you're not done — go back to step 3.

5. **Stop.** End the turn after the final report. Implementation is the implement skill's job, and only after the user approves. Never begin implementing yourself, even if approved in the same message — hand off.