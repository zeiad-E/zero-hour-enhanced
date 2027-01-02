#!/bin/bash
# all three states of the Chinese supply center, one after the other
cd "$(dirname "$0")"; for s in ok hurt dead; do bash china_supgame.sh $s 2048; done
