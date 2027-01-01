#!/bin/bash
# armies.sh <rounds> <view> <tag>...: frames per second, old against new, one game at a time
export SCR="$(cygpath -m "$LOCALAPPDATA")/Temp/zh-perf" AT=100 PAUSE=1; R=$1; V=$2; shift 2
for r in $(seq $R); do for t in "$@"; do for v in old new; do python cost.py work/v4/generalszh.exe ${t}_$v $V ${MODES:-normal low} | sed -E "s/ +samples.*render ([0-9.]+).*private ([0-9]+MB).*median ([0-9.]+).*/ \1 fps \2 \3ms/; s/^/$t $v /"; done; done; done
echo finished
