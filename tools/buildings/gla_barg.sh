#!/bin/bash
# gla_barg.sh <ok|hurt|dead> <size> [lo|hi|snow|shape]: one run of gla_barg.py into ../perf/work/gla/bar_*
cd "$(dirname "$0")"; bash gla_run.sh gla_barg.py $1 "$(cygpath -m "$(pwd)/../perf/work/gla/bar")" $2 $3
