#!/bin/bash
# the final pictures: every state at 4096, made smaller to 2048 by exportbar.py 2048
cd "$(dirname "$0")"; for s in ok hurt dead; do THREADS=${THREADS:-6} bash bargame.sh $s 4096; done
