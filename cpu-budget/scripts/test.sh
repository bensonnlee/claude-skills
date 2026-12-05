#!/bin/bash
# Checks budget.sh and pytest-guard.sh with the two test variables. No real load.
dir="$(cd "$(dirname "$0")" && pwd)"
fail=0

expect() { # name want got
  if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1: want '$2', got '$3'"; fail=1; fi
}

expect "18 cores, load 0"  16 "$(CPU_BUDGET_CORES=18 CPU_BUDGET_LOAD=0 "$dir/budget.sh")"
expect "18 cores, load 30" 2  "$(CPU_BUDGET_CORES=18 CPU_BUDGET_LOAD=30 "$dir/budget.sh")"
expect "8 cores, load 0"   6  "$(CPU_BUDGET_CORES=8 CPU_BUDGET_LOAD=0 "$dir/budget.sh")"
expect "load rounds up"    15 "$(CPU_BUDGET_CORES=18 CPU_BUDGET_LOAD=2.1 "$dir/budget.sh")"
expect "--max 4"           4  "$(CPU_BUDGET_CORES=18 CPU_BUDGET_LOAD=0 "$dir/budget.sh" --max 4)"
expect "--max 1 keeps floor" 2 "$(CPU_BUDGET_CORES=18 CPU_BUDGET_LOAD=0 "$dir/budget.sh" --max 1)"
for args in "--max abc" "--bogus" "--max" "--max 4 extra"; do
  # shellcheck disable=SC2086
  out=$("$dir/budget.sh" $args 2>&1 >/dev/null); rc=$?
  expect "budget.sh $args fails" "64:usage" "$rc:${out%%:*}"
done

real=$("$dir/budget.sh"); cores=$(sysctl -n hw.ncpu)
if [ "$real" -ge 2 ] && [ "$real" -le $((cores > 4 ? cores - 2 : 2)) ]; then
  echo "ok   real reading $real"; else echo "FAIL real reading $real"; fail=1; fi

run_guard() { # command; sets rc and out (stdout+stderr)
  out=$(jq -n --arg c "$1" '{tool_name:"Bash",tool_input:{command:$c}}' | "$dir/pytest-guard.sh" 2>&1); rc=$?
}
export CPU_BUDGET_CORES=18 CPU_BUDGET_LOAD=30
fix='-n "$('"$dir"'/budget.sh)"'
nl=$'\n'

refuse() { # command, expected corrected command
  run_guard "$1"
  expect "refuse '$1'" 2 "$rc"
  case "$out" in *"$nl$2") ;; *) echo "FAIL correction for '$1': got '$out'"; fail=1 ;; esac
}
refuse "pytest -n auto" "pytest $fix"
refuse "pytest -n 16" "pytest $fix"
refuse "pytest -n logical" "pytest $fix"
refuse "pytest -nauto" "pytest $fix"
refuse "pytest -xn auto" "pytest -x $fix"
refuse "python -m pytest -n auto" "python -m pytest $fix"
refuse "uv run pytest -n auto -q" "uv run pytest $fix -q"
refuse ".venv/bin/pytest -n auto" "$(printf '%s' ".venv/bin/pytest $fix")"
refuse "/usr/local/bin/pytest -n auto" "/usr/local/bin/pytest $fix"
refuse 'pytest -n "auto"' "pytest $fix"
refuse "pytest --numprocesses=auto" "pytest $fix"
refuse "pytest --numprocesses 8" "pytest $fix"
refuse "cd x && pytest -n auto" "cd x && pytest $fix"
refuse "head -n 5 log; pytest -n auto" "head -n 5 log; pytest $fix"
refuse "echo hi
head -n 5 log
CI=1 pytest tests -n auto -q" "echo hi
head -n 5 log
CI=1 pytest tests $fix -q"

for c in "pytest" "pytest -n 2" "ls" "python -m pytest -n2" "pytest -x -q" \
  "grep pytest -n auto file" "grep -rn pytest -n 30 ." \
  'git commit -m "fix pytest -n auto use"' "echo pytest-cov -n 9" "pytest_tool -n 30" \
  "echo 'pytest -n auto'" "echo pytest-cov; head -n 30 x" \
  "cat <<EOF
x=\"pytest -n auto\"
EOF" \
  'bash -c "pytest -n auto"'; do
  run_guard "$c"; expect "pass '$c'" "0:" "$rc:$out"
done
CPU_BUDGET_LOAD=0 run_guard "pytest -n 16"; expect "pass '-n 16' when idle" "0:" "$rc:$out"

# A budget.sh error must not block the call.
bad=$(mktemp -d); cp "$dir/pytest-guard.sh" "$bad/"; printf '#!/bin/bash\nexit 1\n' > "$bad/budget.sh"; chmod +x "$bad/budget.sh"
out=$(jq -n '{tool_input:{command:"pytest -n auto"}}' | "$bad/pytest-guard.sh" 2>&1); rc=$?
expect "guard passes when budget.sh errors" "0:" "$rc:$out"
printf '#!/bin/bash\necho oops\n' > "$bad/budget.sh"
out=$(jq -n '{tool_input:{command:"pytest -n auto"}}' | "$bad/pytest-guard.sh" 2>&1); rc=$?
expect "guard passes when budget.sh prints a non-number" "0:" "$rc:$out"
rm -rf "$bad"
exit $fail
