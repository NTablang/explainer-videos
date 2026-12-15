# Judge: AUDIO, CAPTIONS & DELIVERY (preview2)
Candidate: `renders/villain-v2-preview.mp4` (EEVEE 720x1280, 30 fps, 32.23 s, AAC 48 kHz stereo). Judged 2026-12-13, about 4:05pm.
Previous round: `judging/audio-preview1.md` (v1 animatic). Root-cause plan: `V2_PLAN.md` RC6/RC7.
Scratch files: `judging/_audio_p2/` (boards, 10 fps strips, sfx_sync output `ev_sync.json`, ASR `cand.words.json`, `measure_still.txt`).

## What I measured
- **Muxed audio = `sound/master.wav`**: cross-correlation lag 0 samples, r = 0.9999 (AAC residual −37 dB).
- **Loudness** (ebur128 on the muxed track): I −10.7 LUFS, LRA 1.5 LU, TP −1.3 dBFS. Refs: −10.65 LUFS, LRA 2.15 (median).
- **Gaps** (silencedetect −45 dB, 0.15 s): none.
- **ASR** (Parakeet `kit/words.py`, raw, no script, on the muxed track): 87/87 words correct. "heritage" at 29.44 s vs vo.words 29.52 s; all onsets within 0.08 s.
  - Tail after the last word: 31.92 → 32.23 = 0.31 s (refs 0.36–0.57; unchanged from v1).
  - Local voice-minus-bed minimum (demucs, `sound/work/judge_parity.json`): 5.7 dB at 10.5 s ("rips" + strike + rip), 8.1 dB at 21.0 s (crane whoosh under "minutes"), 8.5 dB at 30.0 s (stamp under "heritage"). Every word is still recognised.
- **Sync**:
  - `sfx_sync.py` (render vs `director/events.json`, `--audio sound/sfx_bed.wav`, tol 2 f): 22/66. The picture detector is unreliable on the tiny queue and wide figures (and it locks onto neighbours that are 1–5 f apart), so I checked every hero event by eye on 10 fps strips (`s_note`, `s_rip`, `s_fat`, `s_bite`, `s_feed`, `s_end`, `s_wide3`).
  - SFX levels: peak and rise per event on `sfx_bed.wav` (10 ms RMS).
- **Density** (demucs no_vocals, judge-parity detector): 16 onsets, 4.96 per 10 s overall.
  - Hook 0–10.4 s: 7 detected (6.7/10 s). By cue count it's 9 (7 strikes + note + rip), 8.7/10 s.
  - **19.5–30.46 s: 0 detected onsets (11 s).**
- **Captions**: `cards.json` is unchanged (36 cards, 2.42 words per card, max 4, every card starts on its word). Verified on strips: "rips" turns on at f310 (word 10.32 s) and "heritage" at f887 (word 29.52 s). The stamp card pops at f887, is full size by f890 and is gone by f910.
- **Grade** (`measure_still.py`, 13 beat stills, `measure_still.txt`): mean 0.30–0.48, p95 0.72–0.93, sat 0.35–0.52, warm 39–76%. The close-up acts run warm 69–76% (the red cloth); grilled ice A1 is 54%. This belongs to the visual lens and is noted only.

## Earlier defects (preview1) — status
| # | v1 defect | status | evidence |
|---|---|---|---|
| RC | The re-time never happened (name mismatch, false "measured" label, circular gate) | **FIXED (mostly)** | Cues now sit on the director's frames (cues.json: strikes 0.233/2.167/3.667/5.933/7.667/9.0/10.333/30.467 = f8/66/111/179/231/271/311/915). `build_cues` exits non-zero on unmapped names. **But** the new gate still checks the cue against the director's *declared* frame, not against the rendered picture, so a wrong director frame passes (see N1). |
| 1 | Strikes 3–9 f late, 5 silent | **FIXED** | Hook strikes, checked by eye: f8, 66, 111, 179, 231, 271 within ±1 f (sfx_sync PASS). f311: shoe contact on f310–312, slap at f310. The end loop: the only contact is f915 (slap at 30.467). After that the shoe rises and holds (f941–965), so no swing is silent. |
| 2 | Rip SFX with no tear | **FIXED (small)** | The paper man visibly splits into two pieces on the block at f318 and stays split to f348+. The rip cue at 10.587 s = f317.6. The tear is small (white on grey, about 8% of the width). |
| 3 | Pork-fat squish with no fat or hand | **PARTLY** | The fat (pink sliver) and hand now enter at f374 (12.47 s) and sit at the mouth from about f380. But the loudest mid-act SFX (`squish_wet` at 0 dB, peak −13.2 dBFS on the stem) still fires at **11.967 s (f359)**, about 14 f before anything is in frame. See N1. |
| 4 | Line-2 slaps with no visible hit | **FIXED** | Every hook slap lands on the block or paper man in frame (f179, f231, f271, f311 confirmed). |
| 5 | Hook density 18–31/10 s, metronome | **FIXED** | 9 cues in 10.4 s (8.7/10 s by cue; 6.7 demucs) vs ref 8.6–14. HEAVY strikes fall on grandma/shoe/touches/paper man/rips, with the light f271 at −16 dB. There's a breath under "But she never" (4.5 → 5.93 s holds only the note). |
| 6 | Queue slaps inaudible (1–3 dB over bed) | **PARTLY** | 27 row slaps plus 7 wide strikes in 23.2–26.8 s (about 10 per second). Each rises only 2.6–6.7 dB over the local stem bed, with peaks about −25 dBFS (hook strikes about −12.5), all under continuous VO. They read as a faint texture, not as shoe hits, and demucs finds 0 onsets there. The visible row-grandma arm motions are tiny (s_queue.jpg). |
| 7 | Stamp SFX with no card | **FIXED** | The card pops at f887 (scale 0.55 → 1.06 by f890); stamp_press + thud at 29.533 s = f886. In sync. |
| 8 | Caption names what the frame doesn't show | **PARTLY** | "a grandma": face in frame from f0 — fixed. "rips": tear visible — fixed. "heritage": card — fixed. "pork fat": fat arrives 0.23 s after the card — mostly fixed. Still weak: "touches them", "a paper man", "your villain", "Every March" (see N4). |

## NEW / remaining defects
**N1. 11.97 s (f359) · a loud wet squish with no visible cause.**
- What's wrong: `fat_in_frame` is published at f360, but on the render the hand and fat first appear at f374 (12.47 s) and touch the tiger's mouth at about f379. The squish (gain 0 dB, the loudest non-strike SFX) plays over "Then she rubs" while the frame shows only the static tiger.
- Why it matters: a wet noise with nothing happening reads as an error, and it steals the reveal of the fat.
- Root cause: **timing** (the director's event frame doesn't match the render) plus **audio** (the gate trusts declared frames). Also, a "squish" on mere *entry* has no contact to cause it.

**N2. 15.77 s (f473) · the bite squish is about 3 f early.**
- What's wrong: the hand's push into the jaw peaks at f475–477.
- Why it matters: it's borderline, but it's the payoff sound of "too full to bite".
- Root cause: **timing**.

**N3. 18.73 s · `tin_can_fall` (a metallic clatter) as a paper tiger is lowered by hand into a can that doesn't move.**
- Why it matters: the material is wrong. Paper doesn't clank, and the sound implies the can fell over.
- Root cause: **audio** (clip choice). A soft paper drop or brush against the tin rim fits better.

**N4. Caption-to-picture: the nouns are still weak on 4 cards.**
- The cards:
  - "touches them" (5.93–6.97 s): the client is only a hand or cuff at the right edge.
  - "a paper man" (7.52–8.4 s): a small flat white cut-out lies on a grey block under the shoe. A first-time viewer reads "block".
  - "your villain" (17.36–18.33 s): what goes into the tiger's jaw isn't recognisable as the torn halves.
  - "Every March" (23.12–24.17 s): the MARCH header is legible at full res (calendar about 55 px of 720 wide), but it's tiny at phone size and the first 0.4 s of the card is whip blur.
- Why it matters: with the sound on, the caption names a thing the eye can't find.
- Root cause: **staging/asset** (other lenses own the fix).

**N5. 19.5–30.46 s · 11 s with no SFX a judge detector can find.**
- What's wrong: the whip swishes (23.13 s, 27.13 s) and the stamp (29.53 s) all sit directly under spoken words ("Every", "And", "heritage"), and the queue slaps are a texture (N6/#6).
- Why it matters: refs do go quiet in crowd acts (grilled ice A3 0/10 s), but grilled ice's payoff act runs 4.3/10 s. Ours has no distinct accent from the crane to the loop strike, so the last third feels flat compared with the hook.
- Root cause: **audio** (cue design and gain).

**N6. 20.7 s and 21.2 s (wide strikes f622, f637).**
- What's wrong: the grandma is only partly in frame (a leg at the top-left on f622) and no shoe is visible. Two slaps play over an empty cloth.
- Why it matters: it's low level (−16 dB), so it's minor. But after "both burn" she is beating an empty cloth, because the paper man is gone. The same applies in 27.2–28.7 s, where the swings are visible and in sync but hit nothing.
- Root cause: **staging/script logic** (what is she hitting after the burn?).

**N7. The voice is masked at 10.5 s.**
- What's wrong: the local voice-minus-bed is 5.7 dB, where the strike, rip and "rips" coincide.
- Why it matters: it's intelligible per ASR, but this is the hook's key verb. Ducking the rip by 3–4 dB under the word costs nothing.
- Root cause: **audio** (mix).

Not verified (no playback on this Mac): the slap timbre by ear. The strike layer is `slap_newspaper_hard` + `kick_shoe`, and may read as "paper" more than "leather".

## Scores (1–10 vs refs; 10 = indistinguishable from the best ref)
| sub-criterion | v1 | now | evidence |
|---|---|---|---|
| VO delivery and intelligibility | 8 | 8 | ASR 87/87, 162 wpm; local VMB minimum 5.7 dB at "rips"; tail 0.31 s |
| Mix: loudness, bed, no music | 8 | 8 | −10.7 LUFS / LRA 1.5 / TP −1.3, 0 gaps, the bed runs throughout |
| SFX-to-picture sync | 3 | **7** | Hook 7/7 strikes, note, rip, can, fire, stamp card and loop all within 2 f by eye. fat_in is 14 f early (loud); the bite is −3 f. |
| SFX meaning (visible cause ↔ sound) | 4 | **6** | Rip, stamp and loop are fixed. The fat squish plays before the fat; a tin clatter for paper; queue slaps are inaudible texture; slaps on an empty cloth after the burn. |
| SFX rhythm and density vs refs | 5 | **6** | Hook 8.7/10 s with accents on stressed words (good). 11 s with 0 detectable onsets in 19.5–30.46 s. |
| Caption style, size and position | 9 | 9 | Unchanged spec, legible on every plate. The stamp card sits in the upper third, clear of the band. |
| Caption timing | 9 | 9 | Every card starts on its word (0 lead); the card pop matches "heritage" exactly. |
| Caption-to-picture agreement | 4 | **6** | grandma/rips/heritage/pork fat fixed; touches/paper man/villain/March weak |

## The 3 changes that would raise the score most
1. **Sync against the RENDER, not the declared frame.**
   - The director should re-measure event frames on the rendered preview, giving boxes for fat_in / fat_rub / bite / halves / lift. For example, run `sfx_sync.py` on the render with tight boxes and publish the measured frame.
   - `sound/tools/sync_director.py` should fail when the picture's frame and the declared frame differ by more than 2 f.
   - Immediate fixes:
     - Move the fat squish to the fat-on-mouth contact (about f379) and use a soft handle or rustle on entry.
     - Bite squish to about f476.
     - Swap `tin_can_fall` for a paper-into-tin brush or drop.
2. **Give the last third 2–3 audible accents.**
   - Thin the queue to about 6–8 distinct slaps from the 2 nearest stalls, at about −10 dBFS stem peak, placed in the VO gaps (24.6–24.8, 25.5–25.7, 26.0–26.9 s), and drop the rest to a −30 dB texture.
   - Let the whip swishes and the stamp lead their words by 2–3 f, or shave 2–3 kHz under the words, so they register.
   - Duck the rip 3–4 dB under "rips".
3. **Make each caption noun findable in its frame** (owned by the visual/motion lenses, graded here):
   - client's knees and cuff in frame on "touches them"
   - the paper man upright or larger and contrasted on "a paper man"
   - the torn halves visible in the hand on "your villain"
   - the MARCH header 2x and the camera settled by 23.4 s
   - after the burn, give the wide strikes a target (a fresh paper man), or keep the shoe out of contact and the slaps off

VERDICT: REWORK
