#!/bin/bash
# PreToolUse hook on Bash: refuses a pytest run with -n auto/logical or more
# workers than budget.sh allows right now. Every other command passes untouched
# (exit 0, no output), including commands that only mention pytest.
cmd=$(jq -r '.tool_input.command // empty' 2>/dev/null) || exit 0

case "$cmd" in *pytest*|*py.test*) ;; *) exit 0 ;; esac

budget_sh="$(cd "$(dirname "$0")" && pwd)/budget.sh"
budget=$("$budget_sh" 2>/dev/null) || exit 0
[[ "$budget" =~ ^[0-9]+$ ]] || exit 0

exec python3 -I - "$cmd" "$budget" "$budget_sh" <<'PY'
import re, sys

cmd, budget, budget_sh = sys.argv[1], int(sys.argv[2]), sys.argv[3]

# Split into words and separators; quoted text stays inside its word.
SEPARATORS = {";", "&&", "||", "|", "&", "\n", "(", ")"}
words = []  # (start, end, text, quoted)
i, n = 0, len(cmd)
while i < n:
    c = cmd[i]
    if c == "\\" and i + 1 < n and cmd[i + 1] == "\n":
        i += 2
        continue
    if c in " \t":
        i += 1
        continue
    two = cmd[i:i + 2]
    if two in ("&&", "||"):
        words.append((i, i + 2, two, False)); i += 2; continue
    if c in ";|&\n()":
        words.append((i, i + 1, c, False)); i += 1; continue
    start, quoted = i, False
    while i < n and cmd[i] not in " \t;|&\n()":
        if cmd[i] == "\\":
            i += 2; continue
        if cmd[i] in "'\"":
            quoted = True
            close = cmd.find(cmd[i], i + 1)
            i = n if close < 0 else close + 1
            continue
        i += 1
    i = min(i, n)
    words.append((start, i, cmd[start:i], quoted))

WRAPPERS = {"uv", "run", "poetry", "pipenv", "env", "time", "nohup", "exec",
            "command", "uvx", "xvfb-run"}
VALUE = r"(auto|logical|[0-9]+)"
LONG = re.compile(r"^--numprocesses(?:=" + VALUE + r")?$")
SHORT = re.compile(r"^(-[xqvs]*)n(?:=?" + VALUE + r")?$")


def pytest_index(seg):
    """Index in seg of the pytest word if pytest is this segment's command."""
    j = 0
    while j < len(seg):
        text, quoted = seg[j][2], seg[j][3]
        if quoted:
            return None
        text = text.rsplit("/", 1)[-1]  # .venv/bin/pytest
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", text) or text in WRAPPERS:
            j += 1
        elif re.match(r"^python[0-9.]*$", text) and j + 1 < len(seg) and seg[j + 1][2] == "-m":
            j += 2
        else:
            return j if text in ("pytest", "py.test") else None
    return None


def worker_flag(args):
    """(first word, last word, short-flag prefix, value) of pytest's -n, or None."""
    for k, (_, _, text, _) in enumerate(args):
        text = text.replace('"', "").replace("'", "")  # -n "auto"
        m = LONG.match(text)
        prefix = ""
        if not m:
            m = SHORT.match(text)
            if m and m.group(1) != "-":
                prefix = m.group(1)
        if not m:
            continue
        value, end = m.group(1 if m.re is LONG else 2), k
        if value is None and k + 1 < len(args):
            value, end = args[k + 1][2].replace('"', "").replace("'", ""), k + 1
        return k, end, prefix, value
    return None


segments, seg = [], []
for w in words:
    if w[2] in SEPARATORS and not w[3]:
        segments.append(seg); seg = []
    else:
        seg.append(w)
segments.append(seg)

for seg in segments:
    p = pytest_index(seg)
    if p is None:
        continue
    args = seg[p + 1:]
    found = worker_flag(args)
    if not found:
        continue
    first, last, prefix, value = found
    if value is None or not re.fullmatch(VALUE, value):
        continue
    if value.isdigit() and int(value) <= budget:
        continue
    start, end = args[first][0], args[last][1]
    fixed_flag = (prefix + " " if prefix else "") + '-n "$(' + budget_sh + ')"'
    fixed = cmd[:start] + fixed_flag + cmd[end:]
    sys.stderr.write(
        f"Refused: pytest worker count must come from the CPU budget (now {budget}), not '{value}'. Run:\n{fixed}\n")
    sys.exit(2)
PY
