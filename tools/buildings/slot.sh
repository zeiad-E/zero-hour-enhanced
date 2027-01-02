#!/bin/bash
# slot.sh <command...>: waits until fewer than two Blenders run on this computer, then runs the command (several sessions share it)
while [ "$(tasklist | grep -ci '^blender.exe')" -ge 2 ]; do sleep 3; done; exec "$@"
