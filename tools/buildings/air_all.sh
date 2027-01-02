#!/bin/bash
# air_all.sh: all pictures of the chosen airfield (A), two at a time (about seven minutes)
cd "$(dirname "$0")"; export THREADS=4
(bash airfield.sh final a:hero,game) & (bash airfield.sh draft a:back,runway,offices; bash airfield.sh final orig:hero family:hero) & wait
