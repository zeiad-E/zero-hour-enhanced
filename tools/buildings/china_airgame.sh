#!/bin/bash
# china_airgame.sh <state> <size> [lo|hi|snow|shape]: one run of china_airgame.py into ../perf/work/chairg/gb_*, 2 threads; not while the game (generalszh*) runs.
# A big bake (4096) needs 2.5 GB of free memory, the rest 1.5
cd "$(dirname "$0")"; mkdir -p ../perf/work/chairg; O=$(cygpath -m "$(pwd)/../perf/work/chairg/gb"); need=$([ "$2" -gt 2048 ] && echo 2500 || echo 1500)
free(){ powershell -NoProfile -c "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)" | tr -d '\r'; }
game(){ tasklist //FI "IMAGENAME eq generalszh*" //NH | grep -qi generalszh; }
mine(){ powershell -NoProfile -c "@(Get-CimInstance Win32_Process -Filter \"Name='blender.exe'\" | ? { \$_.CommandLine -match 'china_|cb_r' }).Count" | tr -d '\r'; }   # only one Blender of this session at a time
B=; stop(){ [ -n "$B" ] && [ -e /proc/$B/winpid ] && taskkill //F //PID "$(cat /proc/$B/winpid)" >/dev/null 2>&1; B=; }; trap stop EXIT
while :; do
  while game || [ "$(mine)" != 0 ]; do sleep 5; done; until [ "$(free)" -gt $need ]; do sleep 10; done
  THREADS=2 "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python china_airgame.py -- $1 "$O" $2 $3 > "$O.log" 2>&1 & B=$!; cut=
  while [ -e /proc/$B/winpid ]; do game && { stop; cut=1; break; }; sleep 2; done; [ -z "$cut" ] && break; echo "the game was started: once more later"
done; B=; grep -vE "Deprec|use_nodes|^ *$|Fra:|Saved|quit|^Blender|^Info" "$O.log" | tail -25
