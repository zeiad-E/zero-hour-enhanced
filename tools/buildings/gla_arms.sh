#!/bin/bash
# gla_arms.sh <a|b|c> <draft|sheet|final> [view...]
cd "$(dirname "$0")"; mkdir -p ../perf/work/gla/arms; bash gla_run.sh gla_arms.py "$1" "$(cygpath -m "$(pwd)/../perf/work/gla/arms")" "${@:2}" | grep -E "^BUILT|^SHOT|Error|line [0-9]+"
