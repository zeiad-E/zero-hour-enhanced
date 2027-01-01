#!/bin/bash
# concepts.sh <name>...: two at a time
O=$(cygpath -m "$(cd "$(dirname "$0")/../perf/work/concept" && pwd)"); cd "$(dirname "$0")"
for m in "$@"; do while [ $(jobs -rp | wc -l) -ge 2 ]; do wait -n; done; (THREADS=7 "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python concept.py -- "$O" $m 2>&1 | grep -E "^CONCEPT|Error|line [0-9]+") & done; wait
