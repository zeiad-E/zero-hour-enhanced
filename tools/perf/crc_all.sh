#!/bin/bash
# usage: crc_all.sh <exe> <label>   runs the four reference battles side by side
cd "$(dirname "$0")"; mkdir -p work/$2
python -u crc_check.py work/x0.5.rep work/perf_x0.5.big 2000 $1 work/$2/x0.5.txt &
python -u crc_check.py work/x1.rep work/perf_x1.big 2000 $1 work/$2/x1.txt &
python -u crc_check.py work/x4.rep work/perf_x4.big 800 $1 work/$2/x4.txt &
python -u crc_check.py twilight.rep - 12000 $1 work/$2/normal.txt &
wait
