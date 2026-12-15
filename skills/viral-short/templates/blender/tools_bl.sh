#!/bin/zsh
# usage: tools_bl.sh <blender args...>   -- runs local Blender under a machine-wide lock (one Blender at a time; Mac memory is tight)
L=/tmp/sprk_blender.lock
until mkdir $L 2>/dev/null; do
  # stale lock (holder pid gone) -> clear
  if [ -f $L/pid ] && ! kill -0 $(cat $L/pid) 2>/dev/null; then rm -rf $L; fi
  sleep 3
done
echo $$ > $L/pid
trap 'rm -rf $L' EXIT INT TERM
/Applications/Blender.app/Contents/MacOS/Blender "$@"
