#!/bin/bash
# gla_supg.sh <ok|hurt|dead> <size> [lo|hi|snow|shape]: one run of gla_supg.py into ../perf/work/gla/sup_*
cd "$(dirname "$0")"; bash gla_run.sh gla_supg.py $1 "$(cygpath -m "$(pwd)/../perf/work/gla/sup")" $2 $3
