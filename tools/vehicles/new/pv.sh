#!/bin/bash
# pv.sh <module>...: quick pictures of the detailed models, three at a time
BL="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; mkdir -p pv
for m in "$@"; do while [ $(jobs -rp | wc -l) -ge 3 ]; do wait -n; done; (THREADS=3 "$BL" -b --factory-startup --python bake.py -- $m "$(pwd -W)/pv/$m" 1024 1 2>&1 | grep -E "^light:|^PREVIEW|Error|File .*line") & done; wait
python - "$@" <<'P'
import sys; from PIL import Image
L=sys.argv[1:]; W=Image.new('RGB',(1800,640*len(L)))
for i,m in enumerate(L):
    for j in (0,1): W.paste(Image.open(f'pv/{m}_hi{j}.png').convert('RGB'),(900*j,640*i))
W.save('pv/sheet.png')
P
