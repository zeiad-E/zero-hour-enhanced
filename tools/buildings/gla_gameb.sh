#!/bin/bash
# gla_gameb.sh <ok|hurt|dead> <size> [lo|hi|snow|shape]: one run of gla_gameb.py into ../perf/work/gla/gb_*
cd "$(dirname "$0")"; bash gla_run.sh gla_gameb.py $1 "$(cygpath -m "$(pwd)/../perf/work/gla/gb")" $2 $3
