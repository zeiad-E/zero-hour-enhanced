#!/bin/bash
# gameb.sh <state> <size> [lo|hi|snow]: one run of gameb.py into ../perf/work/hq/gb_*
cd "$(dirname "$0")"; O=$(cygpath -m "$(pwd)/../perf/work/hq/gb"); THREADS=${THREADS:-3} "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python gameb.py -- $1 "$O" $2 $3 2>&1 | grep --line-buffered -vE "Deprec|use_nodes|^ *$|Fra:|Saved|quit|^Blender|^Info"
