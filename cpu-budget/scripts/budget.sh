#!/bin/bash
# Prints how many cores a job may use right now: cores minus the 1-minute
# load (rounded up), at most cores - 2, at most --max, and never under 2.
# CPU_BUDGET_CORES / CPU_BUDGET_LOAD replace the two readings (for tests).
set -euo pipefail

usage() { echo "usage: budget.sh [--max <n>]" >&2; exit 64; }

max=""
case $# in
  0) ;;
  2) [ "$1" = "--max" ] && [[ "$2" =~ ^[0-9]+$ ]] || usage; max="$2" ;;
  *) usage ;;
esac

cores="${CPU_BUDGET_CORES:-$(sysctl -n hw.ncpu)}"
# vm.loadavg looks like "{ 1.23 4.56 7.89 }"
load="${CPU_BUDGET_LOAD:-$(sysctl -n vm.loadavg | awk '{print $2}')}"

awk -v cores="$cores" -v load="$load" -v max="$max" 'BEGIN {
  used = int(load); if (load > used) used++   # round up
  n = cores - used
  if (n > cores - 2) n = cores - 2
  if (max != "" && n > max) n = max
  if (n < 2) n = 2                            # the floor wins, even over --max
  print n
}'
