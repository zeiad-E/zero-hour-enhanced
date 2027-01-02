#!/bin/bash
# air_all.sh: all pictures of the chosen airfield (A), day and night, two at a time (about eight minutes)
cd "$(dirname "$0")"; export THREADS=${THREADS:-4}
(bash airfield.sh final a:hero,game; bash airfield.sh draft a:back) & (NIGHT=1 bash airfield.sh final a:hero; NIGHT=1 bash airfield.sh draft a:game,offices,runway; bash airfield.sh final family:hero) & wait
