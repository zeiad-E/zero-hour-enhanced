#!/bin/bash
# all three states of the Chinese barracks at full size, one after the other, once the war factory's bakes are done
cd "$(dirname "$0")"; until [ -e ../perf/work/chwf/gb_dead.npz ]; do sleep 20; done; sleep 15; for s in dead ok hurt; do bash china_barb.sh $s 4096; done
