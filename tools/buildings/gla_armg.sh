#!/bin/bash
# gla_armg.sh <ok|hurt|dead> <size> [lo|hi|snow|shape]: one run of gla_armg.py into ../perf/work/gla/arm_*
cd "$(dirname "$0")"; bash gla_run.sh gla_armg.py $1 "$(cygpath -m "$(pwd)/../perf/work/gla/arm")" $2 $3
