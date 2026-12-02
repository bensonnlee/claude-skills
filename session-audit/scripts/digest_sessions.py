#!/usr/bin/env python3
"""Condense Claude Code session transcripts into small digests for cheap review.

Reads ~/.claude/projects/<encoded-project-path>/*.jsonl, computes hard numbers
(tokens, cache use, tool calls, errors, repeats, skills loaded) and writes one
compact markdown digest per session plus index.json. Stdlib only.

Usage:
  digest_sessions.py [--project DIR] [--days 14] [--max-sessions 12]
                     [--out DIR] [--exclude SESSION_ID] [--all-projects]
"""
import argparse
import collections
import datetime as dt
import json
import os
import re
import sys
import tempfile
from pathlib import Path

MAX_DIGEST_CHARS = 36000
USER_TRUNC = 500
ASSISTANT_TRUNC = 260
BIG_RESULT_CHARS = 8000
CHARS_PER_TOKEN = 4  # rough, for tool-result size estimates only


def config_dir():
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")


def encode_path(p):
    return re.sub(r"[^a-zA-Z0-9]", "-", str(p))


def first_cwd(jsonl):
    try:
        with open(jsonl, "r", encoding="utf-8", errors="replace") as f:
            for i, line in enumerate(f):
                if i > 60:
                    break
                try:
                    cwd = json.loads(line).get("cwd")
                except Exception:
                    continue
                if cwd:
                    return cwd
    except OSError:
        pass
    return None


def find_project_dirs(project, all_projects):
    root = config_dir() / "projects"
    if not root.is_dir():
        sys.exit(f"No session store found at {root}")
    if all_projects:
        return [d for d in root.iterdir() if d.is_dir()]
    project = Path(project).resolve()
    hits = []
    direct = root / encode_path(project)
    if direct.is_dir():
        hits.append(direct)
    # Fallback / extras: match on the cwd recorded inside transcripts
    # (also picks up sessions started in subdirectories of the project).
    for d in root.iterdir():
        if not d.is_dir() or d in hits:
            continue
        if not d.name.startswith(encode_path(project)):
            continue
        sample = next(iter(sorted(d.glob("*.jsonl"))), None)
        cwd = first_cwd(sample) if sample else None
        if cwd and (Path(cwd) == project or project in Path(cwd).parents):
            hits.append(d)
    if not hits:
        sys.exit(
            f"No sessions found for {project}\n"
            f"Looked for {direct}. Pass --project with the directory you run "
            f"Claude Code from, or --all-projects."
        )
    return hits


def clip(s, n):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def block_text(content):
    """Flatten a message/tool_result content field to plain text."""
    if isinstance(content, str):
        return content
    out = []
    for b in content or []:
        if isinstance(b, str):
            out.append(b)
        elif isinstance(b, dict):
            if b.get("type") == "text":
                out.append(b.get("text", ""))
            elif b.get("type") == "image":
                out.append("[image]")
    return "\n".join(out)


def tool_arg_summary(name, inp):
    if not isinstance(inp, dict):
        return ""
    for key in ("file_path", "notebook_path", "path"):
        if key in inp and name not in ("Grep", "Glob"):
            extra = ""
            if name == "Read" and (inp.get("offset") or inp.get("limit")):
                extra = f" [{inp.get('offset', 0)}+{inp.get('limit', '?')}]"
            return str(inp[key]) + extra
    if name == "Bash":
        return clip(inp.get("command", ""), 160)
    if name in ("Grep", "Glob"):
        return clip(f"{inp.get('pattern', '')} in {inp.get('path', '.')}", 160)
    if name in ("Agent", "Task"):
        return clip(
            f"[{inp.get('subagent_type', '?')}/{inp.get('model', 'inherit')}] "
            f"{inp.get('description', '')}", 160)
    if name == "Skill":
        return str(inp.get("skill", ""))
    if name in ("WebFetch", "WebSearch"):
        return clip(str(inp.get("url") or inp.get("query") or ""), 160)
    return clip(json.dumps(inp, ensure_ascii=False), 120)


def parse_ts(s):
    try:
        return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except Exception:
        return None


# Claude Code injects this line, followed by the skill body, whenever a skill
# loads, whether the user typed /name or the model called the Skill tool.
SKILL_LOAD = re.compile(r"Base directory for this skill: (.+)")


def classify_skill(base_dir):
    """Return (SKILL.md path, scope) for a loaded skill's base directory.

    Scope is "global" or "project" when the user can edit the skill, otherwise
    "other" (bundled, plugin, synced, or no longer on disk).
    """
    # A worktree's copy dies with the worktree; the repo's copy is the one to edit.
    base = Path(re.sub(r"/\.claude/worktrees/[^/]+", "", base_dir.strip()))
    skill_md = base / "SKILL.md"
    if not skill_md.is_file():
        scope = "other"
    elif base.parent == config_dir() / "skills":
        scope = "global"
    elif base.parent.name == "skills" and base.parent.parent.name == ".claude":
        scope = "project"
    else:
        scope = "other"
    return str(skill_md), scope


NOISE_PREFIXES = ("<system-reminder", "<local-command", "<command-name",
                  "<command-message", "Caveat:", "<task-notification")


def analyze(path):
    usage_by_msg = {}          # message id -> (usage, model, sidechain)
    tool_calls = {}            # tool_use id -> dict
    events = []                # (kind, text)
    tools = collections.Counter()
    reads = collections.Counter()
    edits = collections.Counter()
    bash = collections.Counter()
    errors = []
    big_results = []
    stamps = []
    user_turns = interrupts = compactions = 0
    slash = collections.Counter()
    skills = {}                # SKILL.md path -> name, scope, load counts
    last_slash = None          # most recent slash command line, e.g. "/scope <args>"
    first_prompt = cwd = branch = version = None

    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                e = json.loads(line)
            except Exception:
                continue
            if not isinstance(e, dict):
                continue
            ts = parse_ts(e.get("timestamp", "")) if e.get("timestamp") else None
            if ts:
                stamps.append(ts)
            cwd = cwd or e.get("cwd")
            branch = e.get("gitBranch") or branch
            version = e.get("version") or version
            etype = e.get("type")
            side = bool(e.get("isSidechain"))

            if etype == "summary" or e.get("isCompactSummary") or \
                    e.get("subtype") == "compact_boundary":
                if etype != "summary":
                    compactions += 1
                    events.append(("X", "--- context compacted ---"))
                continue

            msg = e.get("message")
            if not isinstance(msg, dict):
                continue
            content = msg.get("content")

            if etype == "assistant":
                mid = msg.get("id") or e.get("uuid")
                if isinstance(msg.get("usage"), dict):
                    usage_by_msg[mid] = (msg["usage"], msg.get("model", "?"), side)
                if side:
                    continue
                for b in content if isinstance(content, list) else []:
                    if not isinstance(b, dict):
                        continue
                    if b.get("type") == "text" and b.get("text", "").strip():
                        events.append(("A", clip(b["text"], ASSISTANT_TRUNC)))
                    elif b.get("type") == "tool_use":
                        name = b.get("name", "?")
                        inp = b.get("input") or {}
                        arg = tool_arg_summary(name, inp)
                        tools[name] += 1
                        if name == "Read":
                            reads[str(inp.get("file_path"))] += 1
                        elif name in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
                            edits[str(inp.get("file_path") or inp.get("notebook_path"))] += 1
                        elif name == "Bash":
                            bash[clip(inp.get("command", ""), 120)] += 1
                        rec = {"name": name, "arg": arg, "idx": len(events)}
                        tool_calls[b.get("id")] = rec
                        events.append(("T", rec))

            elif etype == "user":
                if side:
                    continue
                if isinstance(content, list) and any(
                        isinstance(b, dict) and b.get("type") == "tool_result"
                        for b in content):
                    for b in content:
                        if not (isinstance(b, dict) and b.get("type") == "tool_result"):
                            continue
                        rec = tool_calls.get(b.get("tool_use_id"))
                        text = block_text(b.get("content"))
                        size = len(text)
                        if rec is None:
                            continue
                        rec["size"] = size
                        if b.get("is_error"):
                            rec["err"] = clip(text, 200)
                            errors.append(f"{rec['name']} {rec['arg']}: {rec['err']}")
                        if size >= BIG_RESULT_CHARS:
                            big_results.append((size, f"{rec['name']} {rec['arg']}"))
                    continue
                text = block_text(content).strip()
                load = SKILL_LOAD.match(text) if e.get("isMeta") else None
                if load:
                    skill_md, scope = classify_skill(load.group(1))
                    name = Path(skill_md).parent.name
                    typed = last_slash or ""
                    by_user = typed.split()[0].split(":")[-1].lstrip("/") == name \
                        if typed else False
                    rec = skills.setdefault(skill_md, {
                        "name": name, "scope": scope, "skill_md": skill_md,
                        "by_user": 0, "by_model": 0})
                    rec["by_user" if by_user else "by_model"] += 1
                    if by_user:
                        # A typed /skill is the user's prompt for that turn.
                        user_turns += 1
                        first_prompt = first_prompt or clip(typed, 200)
                        last_slash = None
                    events.append(("X", f"skill loaded: {name} [{scope}, "
                                        f"by {'user' if by_user else 'model'}]"))
                    continue
                if not text or e.get("isMeta"):
                    continue
                if "[Request interrupted by user" in text:
                    interrupts += 1
                    events.append(("X", "--- user interrupted ---"))
                    continue
                m = re.search(r"<command-name>\s*(/?[\w:-]+)", text)
                if m:
                    slash[m.group(1)] += 1
                    args = re.search(r"<command-args>(.*?)</command-args>", text, re.S)
                    last_slash = clip(
                        f"{m.group(1)} {args.group(1) if args else ''}", USER_TRUNC)
                    events.append(("X", f"slash command {last_slash}"))
                    continue
                if text.startswith(NOISE_PREFIXES):
                    continue
                user_turns += 1
                first_prompt = first_prompt or clip(text, 200)
                events.append(("U", clip(text, USER_TRUNC)))

    tok = collections.Counter()
    side_tok = collections.Counter()
    models = collections.Counter()
    peak_ctx = 0
    for usage, model, side in usage_by_msg.values():
        tgt = side_tok if side else tok
        i = usage.get("input_tokens", 0) or 0
        cw = usage.get("cache_creation_input_tokens", 0) or 0
        cr = usage.get("cache_read_input_tokens", 0) or 0
        o = usage.get("output_tokens", 0) or 0
        tgt["input"] += i
        tgt["cache_write"] += cw
        tgt["cache_read"] += cr
        tgt["output"] += o
        models[model] += o
        if not side:
            peak_ctx = max(peak_ctx, i + cw + cr)

    # Subagent transcripts stored beside the session (newer layouts).
    sub_dir = path.with_suffix("") / "subagents"
    if sub_dir.is_dir():
        for sp in sub_dir.glob("*.jsonl"):
            seen = {}
            with open(sp, "r", encoding="utf-8", errors="replace") as f:
                for line in f:
                    try:
                        m = json.loads(line).get("message") or {}
                    except Exception:
                        continue
                    if isinstance(m.get("usage"), dict):
                        seen[m.get("id")] = (m["usage"], m.get("model", "?"))
            for usage, model in seen.values():
                side_tok["input"] += usage.get("input_tokens", 0) or 0
                side_tok["cache_write"] += usage.get("cache_creation_input_tokens", 0) or 0
                side_tok["cache_read"] += usage.get("cache_read_input_tokens", 0) or 0
                side_tok["output"] += usage.get("output_tokens", 0) or 0
                models[model] += usage.get("output_tokens", 0) or 0

    start = min(stamps) if stamps else None
    end = max(stamps) if stamps else None
    # Active time: sum gaps under 5 minutes, so idle stretches don't count.
    active = 0.0
    s = sorted(stamps)
    for a, b in zip(s, s[1:]):
        gap = (b - a).total_seconds()
        if gap < 300:
            active += gap

    stats = {
        "session_id": path.stem,
        "file": str(path),
        "cwd": cwd,
        "branch": branch,
        "cc_version": version,
        "start": start.isoformat() if start else None,
        "end": end.isoformat() if end else None,
        "active_minutes": round(active / 60, 1),
        "wall_minutes": round((end - start).total_seconds() / 60, 1) if start and end else 0,
        "first_prompt": first_prompt,
        "user_turns": user_turns,
        "assistant_api_calls": sum(1 for v in usage_by_msg.values() if not v[2]),
        "tokens_main": dict(tok),
        "tokens_subagents": dict(side_tok),
        "peak_context_tokens": peak_ctx,
        "output_tokens_by_model": dict(models),
        "tool_calls": dict(tools.most_common()),
        "tool_errors": len(errors),
        "interrupts": interrupts,
        "compactions": compactions,
        "slash_commands": dict(slash),
        "skills_loaded": list(skills.values()),
        "files_read_3plus": {k: v for k, v in reads.most_common(10) if v >= 3},
        "files_edited_4plus": {k: v for k, v in edits.most_common(10) if v >= 4},
        "bash_repeated_3plus": {k: v for k, v in bash.most_common(10) if v >= 3},
        "big_tool_results": [
            {"approx_tokens": sz // CHARS_PER_TOKEN, "call": c}
            for sz, c in sorted(big_results, reverse=True)[:8]],
        "error_samples": errors[:8],
    }
    return stats, events


def render(stats, events):
    t = stats["tokens_main"]
    st = stats["tokens_subagents"]
    fresh = t.get("input", 0) + t.get("cache_write", 0)
    total_in = fresh + t.get("cache_read", 0)
    head = [
        f"# Session {stats['session_id']}",
        f"- when: {stats['start']} → {stats['end']} "
        f"(active ~{stats['active_minutes']} min, wall {stats['wall_minutes']} min)",
        f"- cwd: {stats['cwd']}  branch: {stats['branch']}  cc: {stats['cc_version']}",
        f"- user turns: {stats['user_turns']}  API calls: {stats['assistant_api_calls']}  "
        f"interrupts: {stats['interrupts']}  compactions: {stats['compactions']}  "
        f"tool errors: {stats['tool_errors']}",
        f"- main tokens: input {t.get('input', 0):,} | cache write {t.get('cache_write', 0):,} | "
        f"cache read {t.get('cache_read', 0):,} | output {t.get('output', 0):,}",
        f"- cache hit rate: {100 * t.get('cache_read', 0) // total_in if total_in else 0}%  "
        f"peak context: {stats['peak_context_tokens']:,} tokens",
        f"- subagent tokens: in {sum(st.get(k, 0) for k in ('input', 'cache_write', 'cache_read')):,} "
        f"| out {st.get('output', 0):,}",
        f"- output tokens by model: {json.dumps(stats['output_tokens_by_model'])}",
        f"- tool calls: {json.dumps(stats['tool_calls'])}",
        f"- slash commands: {json.dumps(stats['slash_commands'])}",
        "- skills loaded: " + ("; ".join(
            f"{k['name']} [{k['scope']}] by user ×{k['by_user']}, by model ×{k['by_model']}"
            for k in stats["skills_loaded"]) or "none"),
        f"- files read 3+ times: {json.dumps(stats['files_read_3plus'])}",
        f"- files edited 4+ times: {json.dumps(stats['files_edited_4plus'])}",
        f"- bash commands run 3+ times: {json.dumps(stats['bash_repeated_3plus'])}",
        f"- biggest tool results: {json.dumps(stats['big_tool_results'])}",
        "",
        "## Timeline",
        "U = user, A = assistant text, T = tool call (→ result size in ~tokens), X = marker",
        "",
    ]
    lines = []
    for kind, v in events:
        if kind == "T":
            size = v.get("size")
            tail = f" → ~{size // CHARS_PER_TOKEN:,}t" if size is not None else ""
            if "err" in v:
                tail += f" ERROR: {v['err']}"
            lines.append(f"T {v['name']}: {v['arg']}{tail}")
        else:
            lines.append(f"{kind} {v}")
    body = "\n".join(lines)
    budget = MAX_DIGEST_CHARS - sum(len(h) + 1 for h in head)
    if len(body) > budget:
        keep_head = int(budget * 0.45)
        keep_tail = budget - keep_head - 80
        cut = len(body) - keep_head - keep_tail
        body = (body[:keep_head].rsplit("\n", 1)[0]
                + f"\n\n[... {cut:,} chars of timeline omitted ...]\n\n"
                + body[-keep_tail:].split("\n", 1)[-1])
    return "\n".join(head) + body + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--project", default=os.getcwd())
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--max-sessions", type=int, default=12)
    ap.add_argument("--min-turns", type=int, default=2,
                    help="skip sessions with fewer user turns than this")
    ap.add_argument("--exclude", action="append", default=[],
                    help="session id to skip (e.g. the current one)")
    ap.add_argument("--all-projects", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    cutoff = dt.datetime.now().timestamp() - a.days * 86400
    files = []
    for d in find_project_dirs(a.project, a.all_projects):
        for p in d.glob("*.jsonl"):
            if p.stem in a.exclude:
                continue
            try:
                mtime = p.stat().st_mtime
            except OSError:
                continue
            if mtime >= cutoff:
                files.append((mtime, p))
    files.sort(reverse=True)

    out = Path(a.out) if a.out else Path(tempfile.mkdtemp(prefix="session-audit-"))
    out.mkdir(parents=True, exist_ok=True)

    sessions = []
    for _, p in files:
        if len(sessions) >= a.max_sessions:
            break
        stats, events = analyze(p)
        if stats["user_turns"] < a.min_turns:
            continue
        digest = out / f"{p.stem}.md"
        digest.write_text(render(stats, events), encoding="utf-8")
        stats["digest"] = str(digest)
        stats["digest_chars"] = digest.stat().st_size
        sessions.append(stats)

    agg = collections.Counter()
    tool_tot = collections.Counter()
    skill_tot = {}
    for s in sessions:
        for k in s["skills_loaded"]:
            # Bundled skills move to a new path every release; count them by name.
            key = k["name"] if k["scope"] == "other" else k["skill_md"]
            t = skill_tot.setdefault(key, {**k, "sessions": 0,
                                           "by_user": 0, "by_model": 0})
            t["sessions"] += 1
            t["by_user"] += k["by_user"]
            t["by_model"] += k["by_model"]
        for k, v in s["tokens_main"].items():
            agg[f"main_{k}"] += v
        for k, v in s["tokens_subagents"].items():
            agg[f"subagent_{k}"] += v
        for k, v in s["tool_calls"].items():
            tool_tot[k] += v
        for k in ("user_turns", "tool_errors", "interrupts", "compactions"):
            agg[k] += s[k]
        agg["active_minutes"] += s["active_minutes"]

    index = {
        "project": str(Path(a.project).resolve()),
        "window_days": a.days,
        "sessions_found_in_window": len(files),
        "sessions_digested": len(sessions),
        "totals": dict(agg),
        "tool_calls_total": dict(tool_tot.most_common()),
        "skills_used": sorted(skill_tot.values(), key=lambda t: -t["sessions"]),
        "sessions": sessions,
    }
    (out / "index.json").write_text(json.dumps(index, indent=2), encoding="utf-8")

    print(f"OUT_DIR={out}")
    print(f"sessions in window: {len(files)}  digested: {len(sessions)}")
    print(f"totals: {json.dumps(dict(agg))}")
    print(f"tool calls: {json.dumps(dict(tool_tot.most_common(12)))}")
    print("skills: " + (", ".join(
        f"{t['name']} [{t['scope']}] {t['sessions']} sessions"
        for t in index["skills_used"]) or "none"))
    print()
    for s in sessions:
        t = s["tokens_main"]
        print(f"{s['digest']}\n  {s['start']}  turns={s['user_turns']} "
              f"out={t.get('output', 0):,} peak_ctx={s['peak_context_tokens']:,} "
              f"errors={s['tool_errors']} compactions={s['compactions']} "
              f"digest={s['digest_chars']:,}ch\n  first: {s['first_prompt']}")
    if not sessions:
        print("No sessions matched. Try a larger --days or check --project.")


if __name__ == "__main__":
    main()
