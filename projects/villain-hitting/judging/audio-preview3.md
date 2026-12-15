# Judge: AUDIO, CAPTIONS & DELIVERY (preview3)
Candidate: `renders/villain-v3-preview.mp4` (EEVEE 720x1280, 30 fps, 967 frames, 32.23 s, AAC 48 kHz stereo). Judged 2026-12-13, about 6:43pm.
Previous rounds: `judging/audio-preview1.md`, `judging/audio-preview2.md`. Plan: `V3_PLAN.md` RC0, RC6, RC7. Gags: `script/GAGS.md`.
Scratch: `judging/_audio_p3/`:
- boards: `board2fps_0/1.jpg` and `board_ref_vs_ours.jpg` (grilled ice LEFT | ours RIGHT, matched by beat)
- per-frame strips: `s_*.jpg` (hook, 179, 231, 271, rip, fat, rub, bite, halves, can, g2, g2b, snap, crane, queue, row, row_zoom, 7strikes, card, card2)
- other: ASR `cand.words.json`, `ev_sync.json`, `measure_still.txt`, and the full-res frames `hr_f197.jpg` / `hr_f790.jpg`

Frame convention: F = director frame; F1 = video frame 0; t = (F-1)/30. This matches `events.json` and `cues.json`.

## What I measured
- **Mux = `sound/master.wav`.** Lag 0, r = 0.99988, AAC residual −36 dB. The VO (`audio/vo/vo.wav`) sits in the mix at a lag of +1 ms.
- **Loudness** (ebur128 on the muxed track): I −10.7 LUFS, LRA 1.5 LU, TP −1.2 dBFS. Refs: −10.65 / 2.15.
- **Gaps:** silencedetect (−45 dB, 0.15 s) finds none.
- **ASR** (Parakeet `kit/words.py`, raw, on the muxed track):
  - 87/87 words correct, every onset within 0.08 s of `vo.words.json`.
  - Voice starts at 0.00 s.
  - The tail after the last word is 0.31 s (refs 0.36–0.57, top-30 0.33).
- **Local voice-minus-bed** (demucs stems of the current master, judge-parity detector): minimum 7.0 dB at 30.0 s (the loop strike falls in the gap after "heritage"). Under "rips" (10.5 s) it is 9.0 dB, up from 5.7 in preview2.
- **Sync, automatic:** `sfx_sync.py` (render vs `events.json`, `--audio sfx_bed.wav`, tol 2 f) scores 26/63.
  - As in preview2, its picture detector locks onto approach/rebound motion, camera whips and neighbouring events 1–5 f apart, so I checked **every hero event by eye on per-frame strips**.
  - The SFX levels per event come from a 10 ms RMS envelope of `sfx_bed.wav`, checked against `work/vo_stem.wav`.
- **Sync, by eye** (picture contact → sound onset):

| event | picture | sound | Δ |
|---|---|---|---|
| hook strikes | F8 / F66 / F111 | F8 / F66 / F111 | 0 |
| line-2 strikes | F179 / F231 / F271 / F311 | same | 0 |
| rip | tear opens F317, split F318 | F318.6 | +1 |
| fat touches mouth | **F372** | **F376** | **+4** |
| bite (jaw jams open, fat across fangs) | F468–473 | transient F471 | 0 |
| halves pushed into jaw | F515–519 | F519–520 | +1..+3 |
| tiger into can | F564–567 | F567 | 0 |
| fire | F570 | F568–569 | −1 |
| incense burn-down | F604–608 | F604 | 0 |
| crane rush | F644–656 | swell F643–652 | ok |
| G2 snap | F191–192 | flick F193 | +1 |
| 7a strikes | F830 / 846 / 861 / 879 | same | 0 |
| close strikes | F897 / F915 | same | 0 |
| card pop | F887 | stamp F886 | −1 |

- **Density** (demucs `no_vocals`, flux): 17 onsets = 5.3 per 10 s overall (ref median 5.52, grilled ice 4.82).
  - Per line: L1 5.7, L2 5.1, L3 5.5, L4 9.6, **L5 0**, L6 10.6, **L7 1.9** per 10 s.
  - Longest stretches with no detectable onset: 19.54 → 24.44 s (4.9 s) and **25.21 → 30.46 s (5.3 s)**. In preview2 the longest was 11 s.
- **Captions.**
  - `cards.json` is unchanged (md5 71c845e3; 36 cards, 2.42 words per card, max 4).
  - Checked on strips: "touches them" turns on at F179 (word 5.92 s), "rips" at F311 (word 10.32 s), "heritage" at F887.
  - Heritage card (`captions/stamp.json`):
    - pops at F887 (scale overshoot by F889)
    - fully on F889–928 = 1.33 s
    - fades F929–931, gone at F932
    - top right, clear of grandma's head
  - (The brief says f887–909; the render actually carries the V3 card to F931.)
- **Grade** (`measure_still.py`, 17 beat stills, `measure_still.txt`): mean 0.36–0.54, p95 0.74–0.92, sat 0.38–0.52.
  - The lines 3–4 close-ups run bright: 13.5–19.2 s means 0.49–0.54, against 0.39 for grilled ice A1.
  - This belongs to the visual lens; noted only.

## Earlier defects — status
| # | earlier defect | status | evidence |
|---|---|---|---|
| RC | Gate trusted declared frames, not the render | **PARTLY** | events.json is now measured on the SCENE, so the strikes are frame-exact on the render. But `report.json` shows `sync_director.video = None`: the sound was mixed at 6:18pm, before the render existed (6:36pm), and was never re-measured on the render. That is the residual cause of the fat squish (+4 f) and the queue-accent mismatch. |
| p1-1 | strikes late / silent | **FIXED** | 15 visible strike contacts checked frame by frame: all 0 f |
| p1-2 / rip | rip with no tear | **FIXED** | big white tear at the waist F317–318, halves held; rip cue F318.6 |
| N1 | squish before the fat is in frame | **PARTLY** | no squish on entry any more. But the contact squish (−9.7 dB RMS on the stem, as loud as a hook strike) lands at F376, while the fat visibly meets the mouth at F372 (+4 f, outside the 2 f rule). |
| N2 | bite squish 3 f early | **FIXED** | the transient at F471 sits inside the jaw-jam F468–473 |
| N3 | tin clatter for paper | **FIXED** | crumpled paper drop at F567, as the tiger disappears into the can |
| N5 / p1-6 | 11 s with no detectable SFX; queue slaps inaudible | **PARTLY** | 4 queue accents now read (24.44 / 24.67 / 24.85 / 25.21 s, +12 dB over the local bed). There are still 4.9 s and 5.3 s holes, and line 7 has 1 onset in 5.4 s even though 6 strikes are visible (new N3). Only 4 accents vs the 6–8 target, and 2 of them have no visible cause (new N4). |
| N6 | slaps on an empty cloth | **FIXED** | the fresh paper man is laid at F660, and every wide/7a strike lands on it |
| N7 | "rips" masked by the rip/strike | **FIXED** | local VMB 9.0 dB (was 5.7) |
| N4 (captions) | nouns not findable | **MOSTLY FIXED** | "a paper man" (big, upright, named 陳大文), "your villain" (halves sticking out of the jaw F526–541), "Every March" (the MARCH 5 calendar fills ~25% of the width) and "pork fat" all read. "touches them" now shows the whole T-posed client, **but** see new N1. |
| p1-7 | stamp with no card | **FIXED** | card F887–931, stamp onset F886 |

## NEW defects
**N1. 6.40–6.80 s (F192–204) · a giant white-sleeved arm comes down from the top of the frame and grabs the client's head, under the caption "touches them".**
- What's wrong:
  - As G2 snaps out of the T-pose, an arm about 3x the client's body length enters from the upper right. Its hand lands on his head and stays there ~0.4 s during the reframe (`hr_f197.jpg`, `s_g2b.jpg`).
  - It is not in GAGS.md.
- Why it matters:
  - The line is "she never touches them". The picture shows someone grabbing him: the caption and the image contradict each other at the fact the line exists to set up.
  - It also steps on the G2 gag a few frames after it lands.
- Root cause: **staging/asset** (a client-rig snap or arm passing near the lens during the reframe). Not audio. No sound covers it, which is correct.

**N2. 12.37 → 12.50 s · the fat squish is 4 f late.**
- What's wrong:
  - The contact is visible at F372; the squish plays at F376.
  - It is the loudest mid-act SFX, and it lands on the word "fat" (local voice-over-SFX ≈ 2 dB at that instant; ASR still gets "fat").
- Why it matters: a wet hit 133 ms after the touch reads as a lag on the one tactile beat of line 3.
- Root cause: **timing**. The event frame was measured on the scene, not the render, and there was no render re-sync (RC6 coordinator step skipped).

**N3. 27.6–29.9 s (F830, 846, 861, 879, 897) · five clearly visible strikes are effectively silent.**
- What's wrong:
  - 7a is a medium shot with the shoe landing on the fresh paper man in frame. The slaps were classed WIDE (−16 dB) and then ducked 6 dB under the VO.
  - Measured: SFX peak −21.4 to −25.6 dB RMS, only 2.6–8.8 dB over the local bed, 13–17 dB under the voice. Demucs finds 0 onsets in 25.2–30.4 s.
  - F897 is a big, sharp close-up contact (the shoe fills ~30% of the width), but it rises only 1.6 dB.
- Why it matters:
  - The viewer watches her beat the paper man 5 times in silence. Then only the loop strike F915 is loud, so the last third feels flat and the "shoe and all" payoff has no build.
  - This is the same last-third flatness flagged as N5 in preview2, moved later.
- Root cause: **audio** (the gain class is chosen by box area < 2–2.5% of the frame, not by how readable the shot is, plus the VO duck).

**N4. 24.67 s and 24.83 s (F741, F746) · two of the four queue accents have no visible cause.**
- What's wrong:
  - The nearest, biggest row grandma (left, `s_row_zoom.jpg`) holds her arm UP from F740 to F751. She strikes at F754–755.
  - The accents at F741 (stall 1, mid-frame, tiny) and F746 (stall 6, far) fire while the eye is on her raised arm.
  - Her real downstroke F755 only gets a −24 dB texture slap. The accent at F757 rescues it at +2 f.
- Why it matters: loud slaps on a raised arm read as out of sync, even though they match distant, tiny figures.
- Root cause: **audio cue selection.** Accents are picked by VO gap and stall index, not by on-screen size at that frame. Also **staging**: her contact is not inside a VO gap.

**N5. 21.8–23.0 s · a coach crosses the top third of the crane wide in silence.**
- The cue sheet has `bus_peak` absent. The traffic bed lifts 2 dB but there is no pass-by.
- Why it matters: it's minor, but it's the biggest moving object in the "highway bridge" shot.
- Root cause: **audio** (no event published).

**N6. 25.0–25.6 s · the caption "queue here" sits over the stall row and then a blurred pan.**
- The queue itself only settles in frame under "for hours" (F772+).
- Why it matters: it's minor, but the noun lags its picture by ~0.5 s.
- Root cause: **camera/timing**.

**N7. F8 / F66 / F111 / F915 · the hook and loop contact (shoe on the paper man on the brick) sits partly behind the caption text.**
- Grilled ice also captions over its process, so this is low.
- But our contact is the single most important pixel of the hook.
- Root cause: **staging/camera** (raise the brick about 5% H, or tilt down).

**N8 (process).** The render-level sync was never run (`sync_director.py --measured --video <render>`). `sfx_sync` on the render gives 26/63 because its detector is unreliable here. So "PASS 63/63" in `sound/STATUS.md` again means scene-frame agreement, not proof on the render.

Not verifiable here (no playback): the slap timbre by ear. The strike layer is still `slap_newspaper_hard` + `kick_shoe`.

## Gags (graded on read / intentional / funny / fact intact; audio lens = the sound treatment and how each reads with captions)
| gag | score | evidence |
|---|---|---|
| G1 floating shoe arm | 7 | In the hook (F1–115) the floral-sleeved forearm swings the shoe while her real hand rests calm on the fan and she smiles: it reads in a still. It's played straight, and the slaps are exactly on contact. In lines 2–4 the arm is a bare pale arm with no sleeve or cut visible, so the gag drops out there. |
| G2 T-pose client | 7 | The whole body is T-posed F165–190 (0.85 s), sharp and instantly readable on "But she never / touches them". The tiny cloth flick lands on the snap (+1 f) and is barely audible, which is correct. Marred by N1 two frames later. |
| G3 queue stares at the lens | 6 | Every copy-paste man faces the lens F773–800 (`hr_f790.jpg`). But faces are ~3.5% of frame height, so at phone size it reads as "they face us" more than "they stare". The swish is inaudible (+2.3 dB), which is fine played straight. |

## Scores (1–10 vs refs)
| sub-criterion | p1 | p2 | now | evidence |
|---|---|---|---|---|
| VO delivery and intelligibility | 8 | 8 | 8 | ASR 87/87, onsets ±0.08 s; local VMB minimum 7.0 dB; "rips" 9.0 dB; tail 0.31 s |
| Mix: loudness, bed, no music | 8 | 8 | 8 | −10.7 LUFS / LRA 1.5 / TP −1.2; no gaps; continuous bed |
| SFX-to-picture sync | 3 | 7 | **8** | 15/15 strikes at 0 f; rip, bite, can, fire, incense, card all ≤ 1 f. Fat +4 f; 2 queue accents with no visible cause. |
| SFX meaning (cause ↔ sound) | 4 | 6 | **7** | Paper drop, contact squish and fresh paper man are fixed. 5 visible strikes are silent in 7a; the coach is silent. |
| SFX rhythm and density vs refs | 5 | 6 | 6 | 5.3/10 s overall (≈ ref). L5 0 and L7 1.9/10 s; a 5.3 s hole right before the payoff strike. |
| Caption style, size, position | 9 | 9 | 9 | Unchanged spec, legible on every plate, matches grilled ice side by side |
| Caption timing | 9 | 9 | 9 | Every card starts on its word; the card pops on "heritage" and holds 1.33 s |
| Caption-to-picture agreement | 4 | 6 | **7** | paper man / villain / March / pork fat / heritage fixed; "touches them" contradicted by the head-grab arm (N1); "queue here" lags |
| Gags | – | – | 7 / 7 / 6 | see the table |

## The 3 changes that would raise the score most
1. **Remove the head-grab arm at F192–204 (N1).**
   - Find which rig owns the white-sleeved arm in the G2 snap/reframe: likely the client's arm going through the lens path, or a mis-parented copy.
   - Fix it at source, so "touches them" shows an untouched client right after the T-pose snap.
2. **Re-sync the sound on the RENDER and pick accents by what's visible.**
   - Run `SYNC_ARGS="--measured --video renders/villain-v3-preview.mp4" ./run_all.sh`.
   - Fat squish → F372.
   - Queue accents chosen by the on-screen box at that frame: the nearest row grandma's F754–755 becomes the accent; F741/F746 drop to texture or move to visible contacts.
   - Give the coach a soft pass-by.
3. **Make line 7 audible (N3).**
   - Treat 7a F830/846/861/879 as medium strikes: about −8 to −10 dB, light slap + thump, VO duck ≤ 2 dB. Where possible, nudge a contact into the VO gaps after "Kong" / "it" / "official".
   - Treat F897 as a close strike.
   - That gives the last 5 s a rising beat into the loop strike F915 and closes the 25.2–30.5 s hole.

VERDICT: REWORK
