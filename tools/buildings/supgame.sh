#!/bin/bash
# supgame.sh <state> <size> [lo|hi|snow|shape]: one run of supgame.py into ../perf/work/supg/gb_*
cd "$(dirname "$0")"; mkdir -p ../perf/work/supg; O=$(cygpath -m "$(pwd)/../perf/work/supg/gb"); THREADS=${THREADS:-3} "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python supgame.py -- $1 "$O" $2 $3 2>&1 | grep --line-buffered -vE "Deprec|use_nodes|^ *$|Fra:|Saved|quit|^Blender|^Info"
