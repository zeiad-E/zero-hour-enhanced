#!/bin/bash
# powerplant.sh <draft|final> <design[:view,view]>...: one after another; waits for 1.5 GB of free memory and while the game runs
cd "$(dirname "$0")"; mkdir -p ../perf/work/pow; O=$(cygpath -m "$(pwd)/../perf/work/pow"); q=$1; shift
for m in "$@"; do
  while tasklist //fo csv //nh | grep -qi generalszh; do sleep 20; done
  while [ "$(powershell -NoProfile -c '(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory' | tr -d '\r')" -lt 1500000 ]; do sleep 10; done
  v=${m#*:}; [ "$v" = "$m" ] && v=; THREADS=${THREADS:-3} "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python powerplant.py -- ${m%%:*} "$O" $q ${v//,/ } 2>&1 | grep --line-buffered -E "^BUILT|^SHOT|Error|line [0-9]+"
done
