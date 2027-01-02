#!/bin/bash
# the final pictures: every state at 4096, made smaller to 2048 by exportair.py 2048
cd "$(dirname "$0")"; for s in ok hurt dead; do THREADS=${THREADS:-5} bash airgame.sh $s 4096; done
