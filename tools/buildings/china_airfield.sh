#!/bin/bash
# china_airfield.sh <draft|final> <design[:view,view]>...: one picture after another. Waits until 1.5 GB of memory is free.
# While the game (generalszh*) runs nothing is drawn: a picture in work is given up and made again once the game is closed
cd "$(dirname "$0")"; mkdir -p ../perf/work/chair; O=$(cygpath -m "$(pwd)/../perf/work/chair"); q=$1; shift
free(){ powershell -NoProfile -c "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)" | tr -d '\r'; }
game(){ tasklist //FI "IMAGENAME eq generalszh*" //NH | grep -qi generalszh; }
B=; stop(){ [ -n "$B" ] && [ -e /proc/$B/winpid ] && taskkill //F //PID "$(cat /proc/$B/winpid)" >/dev/null 2>&1; B=; }; trap stop EXIT
for m in "$@"; do v=${m#*:}; [ "$v" = "$m" ] && v=hero,game,back
  for w in ${v//,/ }; do
    while :; do
      if game; then echo "WAIT game"; while game; do sleep 15; done; fi
      until [ "$(free)" -gt 1500 ]; do sleep 10; done
      THREADS=2 "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python china_airfield.py -- ${m%%:*} "$O" $q $w > "$O/log.txt" 2>&1 & B=$!; cut=
      while [ -e /proc/$B/winpid ]; do game && { stop; cut=1; break; }; sleep 3; done
      [ -z "$cut" ] && break
    done; B=; grep -E "^SHOT|^BUILT|Error|line [0-9]+" "$O/log.txt"; done; done
