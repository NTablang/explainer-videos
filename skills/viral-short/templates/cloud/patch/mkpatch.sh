#!/bin/bash
# LOCAL. mkpatch.sh <base.blend> <new.blend> <out.patch>  -> zstd delta (~400 KB for a fix pass on a 200 MB blend) + raw sha256
# The base must already be on the CDN (its media ids go to box.sh). Upload <out.patch> as a file (signed application/octet-stream).
set -e; B=$1; N=$2; O=$3; W=$(mktemp -d)
zstd -q -d -f "$B" -o $W/a.raw; zstd -q -d -f "$N" -o $W/b.raw
zstd -q -19 --long=31 --patch-from=$W/a.raw $W/b.raw -o "$O" -f
zstd -q -d -f --long=31 --patch-from=$W/a.raw "$O" -o $W/c.raw && cmp -s $W/c.raw $W/b.raw && echo PATCH_OK
echo "size $(stat -f %z "$O") raw_sha $(shasum -a 256 $W/b.raw | cut -c1-64)"; rm -rf $W
