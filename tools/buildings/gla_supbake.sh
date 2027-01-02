#!/bin/bash
# gla_supbake.sh [size]: bakes the three states of the GLA supply stash one after the other and makes their shadow bodies
cd "$(dirname "$0")"; W=../perf/work/gla
for s in ok hurt dead; do rm -f $W/sup_$s.npz; bash gla_supg.sh $s ${1:-4096} > $W/bake_sup_$s.txt 2>&1; tail -2 $W/bake_sup_$s.txt; python gla_supfix.py $s; bash gla_run.sh gla_shadow.py sup_$s -v > $W/shadow_sup_$s.txt 2>&1; grep -E "SHADOW|Error" $W/shadow_sup_$s.txt; done
