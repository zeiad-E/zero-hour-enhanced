#!/bin/bash
# china_supfinish.sh: after china_supbake.sh. Pushes the shadow bodies inside the walls (peek.py fix), exports, checks the files and draws docs/look-proposals/25-supply-china-game.jpg
cd "$(dirname "$0")"; V=../perf/work/chsupg; A=$(cygpath -m "$(pwd)/$V")
free(){ powershell -NoProfile -c "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)" | tr -d '\r'; }
for s in ok hurt dead; do
  [ $V/gb_${s}_shadow.npy -nt $V/gb_$s.npz ] && continue      # done before
  rm -f $V/gb_${s}_shadow.npy; while tasklist //FI "IMAGENAME eq generalszh*" //NH | grep -qi generalszh || [ "$(free)" -lt 1500 ]; do sleep 5; done
  "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b -t 2 --factory-startup --python peek.py -- "$A/gb_$s.npz" fix 2>&1 | grep -E "PEEK|push|still|SAVED|Error"
  "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b -t 2 --factory-startup --python peek.py -- "$A/gb_$s.npz" saved 2>&1 | grep -E "PEEK|body|Error"
  [ -e $V/gb_${s}_shadow.npy ] || { echo "no shadow file for $s"; exit 1; }
done
python china_exportsup.py 1024 > $V/export.txt 2>&1 || { tail $V/export.txt; exit 1; }; cut -c1-90 $V/export.txt
python china_testsup.py > $V/check.txt 2>&1 & 
v(){ ZC=21 VIEW="chsupg nbsupcent 168" python china_view.py $V/$1.png $2 38 "$3" ""; }
v p0 -25 ""; wait; v p1 155 "" & v p2 -25 _d & wait; v p3 -25 _e & v p4 25 _s & wait
python - <<'P'
from PIL import Image, ImageDraw, ImageFont
V='../perf/work/chsupg/'; F=ImageFont.truetype('arialbd.ttf',26); W,H=900,570; S=Image.new('RGB',(2*W,3*H),(20,20,20))
L=[('../../docs/look-proposals/25-supply-china-b-3d.jpg','Approved 3D draft B')]+[(V+f'p{i}.png',t) for i,t in enumerate(('Game model, original size (1x)','From behind','Damaged','Destroyed','Snow'))]
for k,(f,t) in enumerate(L):
    i=Image.open(f).convert('RGB'); s=max(W/i.width,H/i.height); i=i.resize((round(i.width*s),round(i.height*s)),Image.LANCZOS); i=i.crop(((i.width-W)//2,(i.height-H)//2,(i.width+W)//2,(i.height+H)//2)); d=ImageDraw.Draw(i); d.rectangle((0,0,d.textlength(t,F)+24,40),fill=(20,20,20)); d.text((12,6),t,(240,240,235),F); S.paste(i,(k%2*W,k//2*H))
S.save('../../docs/look-proposals/25-supply-china-game.jpg',quality=90)
P
rm -f $V/p?.png; cat $V/check.txt
