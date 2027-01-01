#!/bin/bash
# the final pictures, about 25 minutes: every state at 4096, made smaller to 2048 by exportb.py
cd "$(dirname "$0")"; for s in ok hurt dead; do THREADS=6 bash gameb.sh $s 4096; done
