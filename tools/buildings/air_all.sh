#!/bin/bash
# air_all.sh: all pictures of the airfield designs, two at a time (about ten minutes)
cd "$(dirname "$0")"; export THREADS=4
(bash airfield.sh draft a:game,back b:game,back c:game,back) & (bash airfield.sh final a:hero b:hero c:hero orig:hero) & wait
