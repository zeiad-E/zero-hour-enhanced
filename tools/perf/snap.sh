# snap.sh <tag> <prefix> <x,y,notches>... : pictures of a theme map with the full look
cd "$(dirname "$0")"; export REC=${REC:-3}; TESTOPT="${OPT:-..\\..\\AppData\\Local\\Temp\\zh-perf\\opt\\sh.ini}" timeout 95 python -u look.py work/v3/generalszh.exe $1 $1.big ${AT:-900} "${@:2}" 2>&1 | grep -iE 'crash|reason|error|render/s|busy' | cut -c1-260
