#!/bin/bash
# all three states of the Chinese war factory at full size, one after the other
cd "$(dirname "$0")"; for s in ok hurt dead; do bash china_wfgame.sh $s 4096; done
