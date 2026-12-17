# Patch-based cloud render (the standard since 2026-12-14; replaces per-project box scripts)
Why: the laptop uplink can't push a 200 MB blend reliably (110 MB PUTs timed out). Upload the first build once, then every fix pass
is a ~400 KB zstd delta.
1. `mkpatch.sh base.blend new.blend new.patch` -> PATCH_OK + raw sha. Upload the patch (media_upload, PUT octet-stream, media_confirm).
2. Per box: kit = box.sh + render_list.py + fl0..2 + put_url + cdn_user. Build it with `tar -czf kit.tgz <files by name>`
   (COPYFILE_DISABLE=1; never tar `.`). Launch with ONE exec:
   `cd /tmp && echo '<base64 kit>' | base64 -d > k.tgz && tar -xzf k.tgz -C /tmp; chown root:root /tmp; chmod 1777 /tmp;
    (setsid nohup bash /tmp/box.sh preview /workspace/<slug>_<build>/out "<base ids>" <base.blend> <patch id> <raw sha> > /tmp/box.log 2>&1 < /dev/null &)`
3. Preview mode: 3 Blender processes per box, ~7 s/frame each at 50%/16 spp. Final mode: give each box a CONTIGUOUS range,
   interleaved across its 3 processes; the box returns one mp4 chunk. Only stream-copy matching encodes with compatible timestamps.
   For mixed encodes or partial retakes, decode the chunks, trim by frame, reset timestamps and concatenate at 30 fps.
   Check each join and compare decoded hashes on retained frames before overlaying captions and adding the master WAV.
4. Check `/tmp/box.log` for `sha … expect …` (equal), then RENDERED / CHUNK, PUT 200, BOX_DONE. Stop each box the moment its PUT is 200.
Gotchas: never `pgrep -f box.sh` from an exec (it matches itself; use `[b]ox.sh`); the 4 "too many samplers" shader errors per process
are harmless; a 4-CPU box loads the scene ~2x slower.
Status: preview mode tested (husband-daycare b20, 342 frames). Final mode is written, not yet run end to end: verify on its first use.
