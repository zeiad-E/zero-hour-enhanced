#!/bin/bash
# all three states of the Chinese power plant, one after the other
cd "$(dirname "$0")"; for s in ok hurt dead; do bash china_powgame.sh $s 2048; done
