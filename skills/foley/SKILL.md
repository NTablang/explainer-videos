---
name: foley
description: Design and verify synchronized sound for visible object interactions in a 3D Short. Use with viral-short at layout, sound build, preview and final export, or to repair a mismatched impact, footstep or prop sound.
---

# Foley for an animated Short

Use the same project root, timing, source permissions and budget as the parent production. Resolve the companion `viral-short` folder from this checkout. The coordinator runs this workflow even if the host has no separate slash command.

## 1. Spot the scene on mute

During layout, describe each interaction in the beat table. Follow the moving part from approach through contact to release. Identify who applies force, the two surfaces, distance, weight and the visible result. If a bill opens by itself, fix the staging before adding a page turn. Keep the interacting hand and object together through contact.

The director owns `director/events.json`. After rendering, step through every contact and mark the first frame of the consequence. Use one stable name per distinct onset. For sustained friction mark its start, then inspect its duration and release separately. Record intentional silence, offscreen ambience and any unresolved actions in the beat table. Reconcile this list against the rendered shot before judging. A timing checker cannot discover an object that everyone missed.

Example for the first depression of a rubber scale platform under a sock at frame 236 of a 30 fps render. Coordinates are fractions of the image. Set `t = (frame - 1) / fps`. Limit the search window to one action.

```json
[{"name":"step","action":"left foot depresses scale","material":"sock on rubber over steel","t":7.833333,"kind":"motion","box":[0.56,0.29,0.91,0.61],"win":0.16}]
```

## 2. Build and mix

The sound builder owns `sound/`. Search cleared recordings first, using the source ladder in `viral-short/references/HIGGSFIELD.md`. Record source ID, permitted use and trim in the project. Keep licensed media out of the repository.

- Choose the contact by material and force. For the scale, start with padded foot pressure, then spring travel and needle stop **only when each moves**. Vary repeated steps. A cup sitting untouched needs no fresh clink.
- Cue the audible transient inside the sample. Align the transient after trim and rate changes. Add approach, resonance or release layers only where they explain visible motion. Use perspective, surface, screen size and room acoustics to set level and tail.
- In `sound/cues.json`, attach `event` to each physical cue. Layers can share one event. At least one layer must have its sync point inside the event window. Give separately timed consequences separate names. Leave ambience untagged. Example for the viral-short mixer, assuming the recorded sound begins 40 ms into this file:

```json
[{"event":"step","file":"sfx/padded-step.wav","t":7.833333,"sync":0.04,"gain_db":-10,"note":"rubber pad takes weight"}]
```

- Keep actor reactions on their own bus with `"bus":"reaction"`, a beat description and no physical event ID. Follow the parent brief for performance. A vocal reaction never fills a missing contact. Mix a mono phone check with and without reactions. Verify narration, contact and punchline remain distinct.

## 3. Verify the actual cut

Run after the preview, after picture lock and after a retime or remix. From the repo root set `ROOT` to the project directory and `CUT` to the exported video. Use a different report path per version.

```sh
S=skills/viral-short
"$S/.venv/bin/python" "$S/templates/tools/gates/sfx_sync.py" "$CUT" "$ROOT/director/events.json" \
  --cues "$ROOT/sound/cues.json" --audio "$ROOT/sound/sfx_bed.wav" \
  --out "$ROOT/sound/$(basename "$CUT" .mp4)-sync.json"
```

Require a matched physical cue and onset within two frames for every marked event. Review each hit at normal speed and frame by frame, including automatic passes. Overlapping accents can fool a loudness detector. Solo the relevant layer and check the encoded mix. Record any listening limitations.

A pan or falling fabric can move more pixels before contact. Inspect a numbered strip from **this cut** and confirm the contact using a visible deformation, a separation measurement or a stop. Save the strip beside a per-cut review file. Rerun with `--contacts path/to/review.json` to compare the sound with that observed frame. The report retains both measurements. Never substitute a planned frame or move the sound to a camera sweep. Example:

```json
{"step":{"frame":236,"evidence":"pad-230-242.jpg","reason":"First visible downward motion of the pad beneath the second foot."}}
```

Correct genuine misses at the cue source, rebuild the mix and remux with the original picture. Repeat the check on the replacement. Save counts for raw misses, reviewed contacts and unresolved issues. An empty interaction list needs a written explanation in the beat table and no timing score.
