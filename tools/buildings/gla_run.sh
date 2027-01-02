#!/bin/bash
# gla_run.sh <script.py> <arguments>...: one GLA job in Blender, two threads, low priority. Starts only when at most two Blenders run (any session) and 2.5 GB of memory is free.
# While the game (generalszh*) runs nothing is drawn: a job in work stands still (it is given up and started again if memory gets short)
cd "$(dirname "$0")"; LOCK=../perf/work/gla/blender.lock; LOG=../perf/work/gla/log_$$.txt; B=
game(){ tasklist //FI "IMAGENAME eq generalszh*" //NH | grep -qi generalszh; }
other(){ [ "$(tasklist //FI "IMAGENAME eq blender.exe" //NH | grep -ci blender.exe)" -ge 3 ]; }
free(){ powershell -NoProfile -c "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)" | tr -d '\r'; }
stop(){ [ -n "$B" ] && [ -e /proc/$B/winpid ] && taskkill //F //PID "$(cat /proc/$B/winpid)" >/dev/null 2>&1; B=; }
until mkdir "$LOCK" 2>/dev/null; do [ -e "/proc/$(cat "$LOCK/pid" 2>/dev/null)" ] || rm -rf "$LOCK"; sleep 3; done; echo $$ > "$LOCK/pid"; trap 'stop; rm -rf "$LOCK" "$LOG"' EXIT
while :; do
  while game || other || [ "$(free)" -le ${MINFREE:-2500} ]; do sleep 1; done; cut=
  THREADS=2 nice -n 10 "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python "$1" -- "${@:2}" > "$LOG" 2>&1 & B=$!
  while [ -e /proc/$B/winpid ]; do
    if game; then
      W=$(cat /proc/$B/winpid); python gla_hold.py $W stop
      while game; do [ "$(free)" -le 800 ] && { stop; cut=1; break 2; }; sleep 2; done; python gla_hold.py $W go
    fi; sleep 2
  done; [ -z "$cut" ] && break
done; B=; grep -vE "Deprec|use_nodes|^ *$|Fra:|Saved|quit|^Blender|^Info" "$LOG"
