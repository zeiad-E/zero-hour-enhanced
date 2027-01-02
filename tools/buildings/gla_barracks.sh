#!/bin/bash
# gla_barracks.sh <draft|sheet|final> [view...]
cd "$(dirname "$0")"; mkdir -p ../perf/work/glab; bash gla_run.sh gla_barracks.py "$(cygpath -m "$(pwd)/../perf/work/glab")" "$@" | grep -E "^BUILT|^SHOT|Error|line [0-9]+"
