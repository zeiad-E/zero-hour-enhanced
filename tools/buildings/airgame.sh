#!/bin/bash
# airgame.sh <state> <size> [lo|hi|snow|shape]: one run of airgame.py into ../perf/work/airg/gb_*
cd "$(dirname "$0")"; mkdir -p ../perf/work/airg; O=$(cygpath -m "$(pwd)/../perf/work/airg/gb"); THREADS=${THREADS:-3} "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python airgame.py -- $1 "$O" $2 $3 2>&1 | grep --line-buffered -vE "Deprec|use_nodes|^ *$|Fra:|Saved|quit|^Blender|^Info"
