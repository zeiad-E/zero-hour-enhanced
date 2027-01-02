#!/bin/bash
# china_barracks.sh <draft|final> <view>...: one picture after another; waits for 1.5 GB of free memory.
# While the game (generalszh*) runs nothing is drawn: a picture in work is given up and made again once the game is closed
cd "$(dirname "$0")"; mkdir -p ../perf/work/chbar; O=$(cygpath -m "$(pwd)/../perf/work/chbar"); q=$1; shift
free(){ powershell -NoProfile -c "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)" | tr -d '\r'; }
runs(){ tasklist //FI "IMAGENAME eq $1" //NH | grep -qi "${1%\**}"; }
B=; stop(){ [ -n "$B" ] && [ -e /proc/$B/winpid ] && taskkill //F //PID "$(cat /proc/$B/winpid)" >/dev/null 2>&1; B=; }; trap stop EXIT
for w in "$@"; do
  while :; do
    while runs 'generalszh*'; do sleep 10; done
    until [ "$(free)" -gt 1500 ]; do sleep 10; done
    THREADS=2 "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python china_barracks.py -- "$O" $q $w > "$O/log.txt" 2>&1 & B=$!; cut=
    while [ -e /proc/$B/winpid ]; do runs 'generalszh*' && { stop; cut=1; break; }; sleep 3; done
    [ -z "$cut" ] && break
  done; B=; grep -E "^BUILT|^SHOT|Error|line [0-9]+" "$O/log.txt"; done
