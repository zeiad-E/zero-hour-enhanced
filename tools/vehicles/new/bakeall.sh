#!/bin/bash
# bakeall.sh <module>...: two at a time, 4 threads each
BL="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
for m in "$@"; do while [ $(jobs -rp | wc -l) -ge 2 ]; do wait -n; done; (THREADS=4 "$BL" -b --factory-startup --python bake.py -- $m "$(pwd -W)/bk/$m" 1024 0 2>&1 | grep -E "^light:|^BAKED|Error|File .*line" | sed "s/^/$m: /") & done; wait
