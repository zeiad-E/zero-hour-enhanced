#!/bin/bash
# gla_view.sh <ok|hurt|dead> [snow] [bar]: -> ../perf/work/gla/view_<gb|bar>_<state>.jpg, four sides of the baked light model
cd "$(dirname "$0")"; n=gb; s=; for a in "${@:2}"; do case $a in bar|arm|sup) n=$a;; *) s=$a;; esac; done; bash gla_run.sh gla_view.py $1 $n $s | grep -E "miss|Error|line"; cd ../perf/work/gla; python tile.py view_${n}_0 view_${n}_1 view_${n}_2 view_${n}_3 view_${n}_$1$s.jpg
