#!/bin/bash
# gla_hq.sh <draft|sheet|final> <design[:view,view]>...: one after another, two threads, waits for 1.5 GB of free memory
cd "$(dirname "$0")"; mkdir -p ../perf/work/gla; O=$(cygpath -m "$(pwd)/../perf/work/gla"); q=$1; shift
for m in "$@"; do
  while [ "$(powershell -NoProfile -c '(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory')" -lt 1500000 ]; do echo "waiting for memory"; sleep 20; done
  while tasklist //fo csv //nh | grep -qi generalszh; do sleep 30; done      # never while the game runs
  v=${m#*:}; [ "$v" = "$m" ] && v=; "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python gla_hq.py -- ${m%%:*} "$O" $q ${v//,/ } 2>&1 | grep --line-buffered -E "^BUILT|^SHOT|Error|line [0-9]+"
done
