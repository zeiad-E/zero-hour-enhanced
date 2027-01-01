#!/bin/bash
# bargame.sh <state> <size> [lo|hi|snow|shape]: one run of bargame.py into ../perf/work/bar/gb_*
cd "$(dirname "$0")"; O=$(cygpath -m "$(pwd)/../perf/work/bar/gb"); THREADS=${THREADS:-3} "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python bargame.py -- $1 "$O" $2 $3 2>&1 | grep --line-buffered -vE "Deprec|use_nodes|^ *$|Fra:|Saved|quit|^Blender|^Info"
