#!/bin/bash
# hq.sh <draft|final> <design[:view,view]>...: one after another
cd "$(dirname "$0")"; mkdir -p ../perf/work/hq; O=$(cygpath -m "$(pwd)/../perf/work/hq"); q=$1; shift
for m in "$@"; do v=${m#*:}; [ "$v" = "$m" ] && v=; THREADS=${THREADS:-7} "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python hq.py -- ${m%%:*} "$O" $q ${v//,/ } 2>&1 | grep -E "^BUILT|^SHOT|Error|line [0-9]+"; done
