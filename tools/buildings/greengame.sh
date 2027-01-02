#!/bin/bash
# greengame.sh <uswind|ussun|cnwind|cnsun> <state> <size> [lo|hi|snow|shape]: one run of greengame.py into ../perf/work/green/<name>_*
cd "$(dirname "$0")"; mkdir -p ../perf/work/green; O=$(cygpath -m "$(pwd)/../perf/work/green/$1"); GREEN=$1 THREADS=${THREADS:-3} "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python greengame.py -- $2 "$O" ${SIZE:-$([ "$3" = 2048 ] && echo 1024 || echo $3)} $4 2>&1 | grep --line-buffered -vE "Deprec|use_nodes|^ *$|Fra:|Saved|quit|^Blender|^Info"
