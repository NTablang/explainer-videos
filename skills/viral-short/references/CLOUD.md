# Cloud render runbook (Higgsfield L40S; measured on the sprinkler and fake Paris videos)

## Why the cloud
- An L40S (71 credits/GPU-hour, `gpu_type:"L40S"`) renders our EEVEE scenes 4.5x faster than the M2: 1.3-7.6 s/frame,
  pixel-identical.
- Avoid H100/H200/B200: AI GPUs without RT cores.
- A full ~1,150-frame render on 6 boxes: ~20 min, ~126 credits. Assembly on the last render box: ~5 credits (a separate box was ~18). A 720p preview: ~16 credits.

## Steps
1. **Freeze.**
   - Use only components whose STATUS.md ends with DONE.
   - Pack the scene (`bpy.ops.file.pack_all()`), save `<slug>_v<N>.blend`, copy render.py next to it.
   - Zip both. Check the .blend mtime inside the zip (`unzip -l`).
2. **Upload** in <= 140 MB parts (`split -b 140m`, parts named .zip): `media_upload`, PUT, `media_confirm` type file.
   Note the sha256 of the whole zip.
3. **Job script.** Fill `templates/cloud/job.tmpl` (__OUT__ __BLEND__ __CDN__ __PARTS__ __SHA__) with sed, then base64 it:
   `base64 < job.sh | tr -d '\n' > job.b64`. Keep the md5.
   - **__OUT__ must be a NEW dir per version** (`/workspace/<slug>_v<N>/out`): render.py skips existing frames.
4. **Split the frames by cost, not count.**
   - Benchmark 1 heavy frame per act on one box first; per-frame cost varied 2.7-7.6 s in fake Paris.
   - Give heavier acts shorter ranges, 6 boxes total.
   - Write the box/session/range table to cloud/RUNBOOK.md before renting (checkpoint).
5. **Rent** with `gpu_rent` (`gpu_type:"L40S"`, `max_credits_per_hour:71`, `auto_pause_minutes:10`, a unique
   `idempotency_key` per box; reuse it on retry).
   - Poll `gpu_rental` until "working". A box can take ~2 min; exec errors with "still starting" until then.
6. **Launch** on each box with `gpu_rental_exec` (90 s limit, so use nohup):
   ```
   echo <b64> | base64 -d > /tmp/job.sh && md5sum /tmp/job.sh && cd /tmp && nohup bash /tmp/job.sh <S> <E> > /tmp/job.log 2>&1 &
   ```
   - Read the b64 from the file; NEVER retype it.
   - Verify the md5, then the "sha <got> expect <want>" line in job.log.
   - The first box ever installs Blender into persistent /workspace (job.tmpl does this from the mirror).
7. **Monitor.** `grep -c RENDERED /tmp/job.log; tail -1 /tmp/job.log` every ~5-10 min (background `sleep`, never foreground).
   - **Rebalance the tail.** When boxes finish early, give them the end of the slowest box's range: `bash /tmp/job.sh <S'> <E>`
     (the blend is already in /tmp/blend). Stop the slow box once it passes S'.
   - **Stop each box the moment it prints JOB_DONE.**
8. **Assemble.**
   - Upload asm.zip (captions overlay.mov + sound master.wav).
   - `media_upload` the final mp4 name to get its PUT URL; write it to /tmp/put_url on the box with a quoted heredoc and
     check the md5 against your local copy.
   - Run:
     ```
     bash asm.sh /workspace/<slug>_v<N>/out <N> <asm zip url> <slug>-v<N>.mp4
     ```
     on the LAST render box, after all the others have stopped (cost rule 5: no separate assembly box, which saves ~18 cr and
     the boot wait). `/workspace` syncs between live boxes with a lag, so wait until every other box has stopped and
     `ls <out> | wc -l` == N on this box.
   - **A stopped box's frames may NEVER appear** (odd-business v2 preview, 2026-12-13): box A finished 1-483 and was stopped,
     but box B's `/workspace` showed only A's frames 1-111, and nothing more turned up within ~1 min. Don't wait blind. On the last box,
     run `bash /tmp/job.sh <missing range>` (render.py skips frames it can see, at ~1 s/frame in a 16-spp preview), and arm an
     auto-assemble script: wait for JOB_DONE in the new log, then for count == N, then asm.sh. Cost: ~6 extra box-minutes.
   - **Keeping box A alive does NOT fix it** (v3 preview, same night): A was still running, yet B saw only 23 of A's 483 frames.
     **Reliable method: ship A's frames directly.** Scripts: `templates/cloud/ship.sh` (zip, split ≤115 MB, PUT) on each finished box, then `templates/cloud/fetch.sh` (download, sha check, merge into /tmp/allfr) on the last box, then `asm.sh /tmp/allfr ...`. For 1080p finals (~3 MB/frame, ~2.9 GB per film) ship a near-lossless chunk per box instead: `chunk.sh` (x264 crf 8 yuv444, mean error ~1/255) then `unchunk.sh <url> <start>` on the last box rebuilds frame_####.png. Automate the hand-off with `fin.sh` on the slowest box (PLAYBOOK lesson 58).
     1. When A prints JOB_DONE, zip its frames (ZIP_STORED). Split them into parts of 115 MB or less: a single 552 MB PUT returned **413**, so the upload cap is about 140 MB per file.
     2. PUT each part to its own `media_upload` slot. Ask for the slots BEFORE A finishes, and write the URLs to the box with a quoted heredoc.
     3. Confirm the parts as type file, then stop A.
     4. On B, cat the parts in order, verify the sha256, extract into /tmp/allfr together with B's own frames, and run asm.sh on /tmp/allfr.
     Cost: about 3 min of box time (552 MB, 5 parts), instead of a ~12 min re-render. Make this the DEFAULT for every 2+ box render.
   - `pkill -f <script>` inside gpu_rental_exec kills the exec's own shell, because the pattern is in its command line
     (exit 143). Use a bracket pattern: `pkill -f 'bash /tmp/[g]o\.sh'`.
   - **Preview assemblies (render.py pct 67):** frames come out at ~723x1286, but overlay.mov is 1080x1920. Scale both to
     720x1280 in the filter: `[0:v]scale=720:1280[b];[1:v]scale=720:1280[o];[b][o]overlay`. Otherwise the captions crop off
     and an odd width breaks yuv420p.
   - asm.sh copies the frames to /tmp first.
   - Then `media_confirm` type video and stop the box.
9. **Download** the mp4 with curl. Check it: ffprobe frames == N, duration, audio present, plus a 12-frame contact sheet that
   you LOOK at.

## Preserve the approved look
Both renderers keep the saved EEVEE or Cycles engine and apply the requested sample count. The launchers set `RENDER_CUDA=1` for L40S workers. A Cycles job fails if CUDA is unavailable. Leave the variable unset for local tests with the scene’s device. EEVEE still uses the production ray tracing, volume and shadow settings.

Save the chosen transform, look, exposure, gamma, compositor and motion blur in the Blender scene. The full and frame-list renderers log and preserve these settings. For older scenes that relied on forced AgX, compositing and a 0.5 shutter, set the intended values explicitly before saving. Compare the same proof frame locally and remotely at the same scale and grade. Review color patches, shadow detail and fast contacts. Record settings and evidence in LOOK.md. A change of renderer or finish invalidates reuse until verified.

## Partial re-render (fix passes; cost rule 6)
- Decide with `scene_diff.py` (PIPELINE phase 9): PARTIAL <ranges> or FULL.
- PARTIAL: new __OUT__ dir as always; on the box `cp -r /workspace/<slug>_v<N-1>/out/. /workspace/<slug>_v<N>/out/`, then the
  printed `rm -f` (use `--rm-cmd /workspace/<slug>_v<N>/out`), then run job.sh over the full range: render.py skips existing
  frames. Split the boxes by the CHANGED frames, not the full range.
- Keep render.py byte-identical between versions (it sets resolution, spp and EEVEE options at render time; scene_diff can't
  see it). Same Blender version too.
- Check the seams: at each range edge, compare the mean abs diff of frames (e-1, e) and (e, e+1) against the neighbours.
  A jump means a hidden change (a sim, a driver, a render-time setting); re-render that act.
- When it's worth it: fixes that touch a few objects or acts. Grade, lighting, world and camera changes come out FULL,
  correctly. Fake Paris v2's fixes were mostly global (grade, sky, lamps), so they would have been FULL.

## Credits (measured)
- ~2¢/credit on the Ultra plan vs ~5.3-5.9¢ in top-up packs. Plan credits reset monthly; packs expire in 90 days.
- Budget for a typical Short under the cost rules: ~180-300 credits (render ~130-165, 3D 0-115 depending on LIB hits,
  voice ~14, images ~5).

## Gotchas (all hit for real)
- `gpu_rental_exec` times out at 90 s, so start anything long with nohup.
- `pkill -f pattern` matches its own shell; use `'blende[r] -b'`.
- Idle boxes auto-stop after auto_pause_minutes. A stopped box loses /tmp but keeps /workspace.
- zsh aborts a whole command chain on a glob with no match (`rm -f part_*`). Avoid globs in chained cleanups.
- EEVEE world volumes dominate cost: tile 2, 128 samples and 32 shadow samples (vs tile 1/256/64) was 4x faster with
  ~0.9/255 difference.
- **BLENDED materials multiply render time** (gas station: 6 → 29 s/frame from 2 blended rain shaders). Benchmark one frame on ONE box
  after any material change; only then rent the rest (PLAYBOOK rule 39).
- Upload PUTs often return HTTP 000 on the first try (~140 MB parts): retry up to 5x; 200 always came by the third try.
- A job.sh written to the shared /workspace by one box is NOT visible to a box started a minute later (sync lag). Launch every box from
  the b64 file instead.

## Lessons from the husband-daycare short (2026-12-14, measured)
- **EEVEE at 1080p is CPU-bound on the L40S** (one core does scene evaluation while the GPU idles). Running **3 Blender processes per
  box** (split the range three ways) doubled throughput: 1080p/16 spp took ~7-11 s/frame per process, which is ~3 s/frame per box.
  992 frames on 3 boxes took ~20 min and ~89 credits.
- **Fetch the blend once before going multi-process.** First run `job.sh <f> <f>` alone (it downloads and unzips the blend), then
  start the parallel processes. If all 3 start at once they race on job.zip.
- **Probe-first:** each process renders its stressed-word frames first (probesheet.sh builds an hstack jpg and PUTs it). LOOK at the
  probes while the rest renders. That's how the HANDS defect was caught 15 min into the render.
- **Never run more than one apt-get at a time.** Parallel `apt-get install ffmpeg` calls broke dpkg ("Unmet dependencies").
  Fix it with `apt-get -f install -y && apt-get install -y ffmpeg`. Install ffmpeg once, in one background loop.
- **pkill self-match also applies to the exec's own command line.** If the exec's command contains the script name, `pkill -f`
  kills the exec (exit 143). Use a bracket pattern (`[c]hunk[o]wn`) in a separate exec.
- **A shipper that waits for the render must wait long enough.** Sleep ≥ 60 s and then wait while any `job.sh`/blender process is
  alive. A 20 s wait fired before the blend had even downloaded ("miss 330 NOT_SHIPPING").
- **/workspace *does* end up shared:** after the render, a new box saw all 992 frames from 3 boxes in /workspace/<slug>_v2/out.
  The sync lags, so still ship chunks via the CDN for assembly. For a later PARTIAL re-render, a new box can copy the old out/
  directly. Use a NEW out dir per version.
- **auto_pause_minutes counts idle exec time.** A box waiting on a local agent's blend stopped itself after 15 min. Rent only when the
  input is uploaded.
- **The Mac can hit load 200-380 when shared.** Scene_diff dumps (~8 s/frame) and full-res ffmpeg passes become unusable. Do the
  heavy ffmpeg (sbs, contact sheets) at low res with `nice`, or on the box. `-preset veryfast` sbs took ~10 min locally.
- **Mix finished after the remux:** check the master wav's mtime against the mp4 before uploading, and remux again if it's newer.
- **Never `tar -xzf pay.tgz -C /tmp` with a tarball made from `.`**: it resets /tmp to 755 owned by uid 501. apt then fails with
  "Couldn't create temporary file /tmp/apt.conf…" / "repository not signed". Fix: `chown root:root /tmp; chmod 1777 /tmp`. Better: tar the
  files by name (`tar -czf p.tgz a.sh b.py`), and set COPYFILE_DISABLE=1 on macOS.
- **Slow or flaky laptop uplink: upload a zstd delta, not the blend.** Blender 4.2+ blends are zstd-compressed, so a byte diff
  of two .blend files is useless (everything shifts). Decompress both (`zstd -d a.blend -o a.raw`), then
  `zstd -19 --long=31 --patch-from=a.raw b.raw -o b.patch.zst`. A 200 MB build changed by a fix pass gave a **408 KB** patch.
  On the box: fetch the old blend already on the CDN, decompress it, then run `zstd -d --long=31 --patch-from=a.raw b.patch.zst -o new.blend`
  (it stays uncompressed, which Blender opens fine). Check the sha256 of new.blend against the local b.raw before rendering. The 110 MB part PUTs
  timed out (HTTP 000 after 400 s); the patch went in seconds. Keep the last CDN-uploaded blend and its media ids in the CHECKPOINT as the patch base.
- **Signed PUT content-type must match exactly.** A tar/zip is signed as application/octet-stream; sending application/x-tar returns 403
  and the frames are lost if they lived in /tmp. Render to /workspace/<slug>_<build>/out so a failed ship can be retried.
- **Modal /workspace propagation can never arrive for a given box.** A shared kit dir on /workspace was invisible to one box for 10+ min.
  Ship the kit inline (base64 tgz in the exec command, ~8 KB) instead.

### Blender workers · December 2026

On one Ubuntu worker, package installation took about ten minutes, including an optional 27 MB speech package pulled in with FFmpeg. Log setup separately from frames. Install the explicitly required packages with `--no-install-recommends` and check Blender and the encoder before allocating more workers. CUDA with OpenImageDenoise was usable after the OptiX denoiser failed on this image. Check the per-worker log before diagnosing a blank frame count as a hung render.
