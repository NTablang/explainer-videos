#!/bin/zsh
# Re-download BlenderKit library assets by key (or "all ok") into a cache outside the repo.
# usage: fetch.sh <key> [key...]   |   fetch.sh --ok      (every row with verdict ok)
# cache: ${BK_CACHE:-~/.cache/blenderkit_lib}/<key>/  (blend + .blend.json). BlenderKit files are NOT committed (licence + size).
HERE=${0:A:h}; BK=$HERE/../../../docs/tools/bk.py
[ -f $BK ] || BK=~/.claude/skills/viral-short/templates/tools/measure/bk.py
C=${BK_CACHE:-~/.cache/blenderkit_lib}
keys=("$@"); [ "$1" = "--ok" ] && keys=($(awk -F'\t' 'NR>1 && $7=="ok"{print $1}' $HERE/BLENDERKIT.tsv))
for k in $keys; do
  id=$(awk -F'\t' -v k=$k '$1==k{print $2}' $HERE/BLENDERKIT.tsv)
  [ -z "$id" ] && { echo "unknown key $k"; continue; }
  ls $C/$k/*.blend >/dev/null 2>&1 && { echo "cached $k"; continue; }
  python3 $BK get $id $C/$k
done
