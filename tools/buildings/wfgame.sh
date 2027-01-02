#!/bin/bash
# wfgame.sh <state> <size> [lo|hi|snow|shape]: one run of wfgame.py into ../perf/work/wfg/gb_*
cd "$(dirname "$0")"; O=$(cygpath -m "$(pwd)/../perf/work/wfg/gb"); THREADS=${THREADS:-3} "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python wfgame.py -- $1 "$O" $2 $3 2>&1 | grep --line-buffered -vE "Deprec|use_nodes|^ *$|Fra:|Saved|quit|^Blender|^Info"
