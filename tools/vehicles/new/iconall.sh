#!/bin/bash
# iconall.sh <vehicle>...: three at a time
BL="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
for m in "$@"; do while [ $(jobs -rp | wc -l) -ge 3 ]; do wait -n; done; (THREADS=3 "$BL" -b --factory-startup --python icons.py -- $m 2>&1 | grep -E "^ICON|Error|line [0-9]+") & done; wait
