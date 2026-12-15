# Judge: AUDIO, CAPTIONS & DELIVERY, preview 1 (husband-v1-preview.mp4, 33.07 s, 720x1280)
Judged 2026-12-14 ~3:30a. Independent: only the render, the side-by-side, the refs and the listed docs were used.
Work files: `judging/work_audio/` (boards/, strips, ocr10.jsonl, stt_cand.json, ev_sync.json, sep/).

## What I measured (render audio = master.wav: null residual -38 dB, so the stems sound/sfx_bed.wav and sound/work/vo_stem.wav are valid for level checks)
| metric | ours (measured) | reference (REFS.md) | verdict |
|---|---|---|---|
| Integrated loudness / LRA / true peak | **-10.0 LUFS / 1.3 LU / -1.1 dBTP** (ebur128) | carts -11.0 / 1.9; all-9 -11.0 / 2.1 | on target |
| Silences (< -45 dB, >= 150 ms) | **0** | bed active ~95% | on target |
| Voice onset / tail after last word | 0.16 s (words.json) / **0.42 s** (VO ends 32.65, file 33.07) | 0.08 / 0.42 (max 0.22 onset) | on target |
| Pace | 91 words / 33.07 s = **165 wpm** | 158.8 (all-9), 166 (top-30) | on target |
| Voice over bed (vo_stem vs sfx_bed, voice-active 50 ms windows) | median **18.8 dB**; per line 20.1 / 16.5 / 26.2 / 14.6 / 16.5 / 24.5 / 24.0 | +14.2 (all-9), +18.9 (carts) | on target overall; **local masking, see D1/D5** |
| STT of the full mix (faster-whisper small.en) | **WER 0** on 91 words. Low confidence: "six" 0.50, "childcare" 0.54, "Euro" 0.53, "Hamburg" 0.74 | — | intelligible, 3 stressed words weakened |
| First SFX | 0.10 s (hand clasp) | all-9 1.01 s, carts 3.10 s | fine |
| SFX density | 48 onsets (>8 dB rise/30 ms on the SFX stem) = 14.5/10 s (not the ref's method); maker's parity number 7.26/10 s | 5.68 (all-9), 7.4 (top-30) | no deficit |
| Captions (Vision OCR at 10 fps, 331 frames) | 38 cards, 2.39 w/card, max 4, median 0.83 s, centre **0.78-0.79 H**, height 0.033-0.050 H, 0 cards across a sentence end, last card off at 32.67 s | 2.34 w/card, 0.83 s, 0.783 H, 0.041 H | matches the reference; side-by-side shows the same white bold outlined sentence-case style |
| sfx_sync.py (tol 2 f, sfx_bed.wav) | tool says 9/20; **eye-checked on 30 fps strips** (below), many tool FAILs are camera-move false positives | — | see table |

### Picture-vs-sound sync, eye-checked frame by frame (strips in work_audio/boards/strip_*.jpg)
| event | picture (render) | sound onset/peak | result |
|---|---|---|---|
| ticket rip (RECEIPT) | f88-90 | 2.97 s | PASS (+1 f) |
| note snap | f55-56 | 1.84 s | PASS |
| door shuts behind wife | door closes f189-190 (6.30-6.33 s) | 6.37-6.39 s | PASS (+1-2 f) |
| sticker press (NAME) | f386-387 | 12.86 s | PASS |
| clock on 6:00 (SIX) | hands vertical at f850 (28.33 s) | tick 28.32 s | PASS |
| 5 flashes (OUTNUMBERED) | f921/930/939/951/962 | 30.70-32.07 s | PASS (0-2 f) |
| hand-off "clasp" (STRANGER) | the hand already rests in the palm from f33; **the only event is a pose POP at f45->f46** | 1.40 s | sound on a held pose; the pop itself is silent |
| RC car pass (TOY CARS) | car closest to lens f821-822 (27.37-27.40 s), **out of frame by f823** | peak **27.82 s** (-6 dB span 27.74-27.94) | **FAIL, +13 f late**, plays over legs and the clock |
| note into jar (FEE) | hand reaches the jar base f333-338; **no note visibly drops** | coins 11.18 s | no picture event; wrong material (coins for a paper note) |
| two beers thumped (BEERS) | minder holds ONE bottle at her hip f429-448; it vanishes at f449 as the camera pans; **nothing lands on the desk** | thump 14.97-15.02 s | sound over no event |
| rope unclipped (VELVET ROPE) | 24.2-26.0 s frame = two men's legs; **no hand, no hook, no minder in frame** | clip 24.60 s, clink 24.78 s | sound over no event |
| door CLICK (Uwe's wife, line 4) | door at top-left while the camera pans away f459-476; she is still standing at the glass, no readable shut | 15.72 s | ambiguous; does not read as "she left" |

## Scores (1-10 vs the references; 10 = as good as the best ref)
| sub-criterion | score | why |
|---|---|---|
| Narration (timbre, pace, intelligibility) | **8** | 165 wpm, WER 0, clean onset and 0.42 s tail, calm amused read like carts. |
| Mix and loudness | **7** | Master is on target (-10 LUFS, LRA 1.3, no gaps, 18.8 dB median voice over bed). But SFX step on 3 stressed words: FEE (D1), SIX, CHILDCARE (D5). |
| SFX choice and coverage | **6** | Real Epidemic recordings, continuous pub bed + walla, dense punctuation. Three cues are for actions that never happen on screen (jar, beers, rope), and the jar uses coins for a banknote. |
| SFX sync to picture | **6** | 7 eye-checked events are in sync. The RC car is 13 f late, and 3 cues have no visible event to sync to. |
| Captions | **9** | They copy the carts system: 0.78 H, 2.39 w/card, 0.83 s, same font, outline and shadow, timed on word onsets, legible on every board. In-world text (chalkboard 5.5-6.4 s, KLAUS sticker 17-20 s) sits right above the band but never collides. |
| Delivery: does the picture prove each stressed word | **5** | OK: STRANGER (weak), HAMBURG, NAME, CHILDCARE (certificate), HANDS, TOY CARS (early), SIX. Missing or contradicted: RECEIPT (no readable ticket), FEE (no note), BEERS (one bottle, never set down), SCARED (Klaus grins), VELVET ROPE (no unhook, no minder), OUTNUMBERED (~3 reporters vs 4 husbands in the hold). |
| Glitch (GAGS.md: Klaus's feet slide, 24.5-25.8 s) | **6** | Unforced and deadpan: no sound, no push-in, no caption. But the minder who "leads" is out of frame for the whole beat. The shot is just two pairs of legs, so the slide reads as part of a confused shot rather than a quiet wink. An unlisted pop at 1.50 s in the hook competes with it (D6). |
| **Lens mean** | **6.7** | |

## Defects (timestamp, what is wrong, why it matters, root cause)
- **D1, 11.12-11.60 s, FEE masked.** The coins_jar cue (gain -3.5) is louder than the voice on "fee": RMS +1.5 dB voice over SFX, and on 20 ms peaks the SFX is 1.1 dB louder than the voice. It is the clatter of coins into glass, but the story says a red €10 note, and no note is seen dropping (f333-338, the hand only reaches the jar base). Why it matters: the money beat is the business model, and the viewer hears coins but sees nothing. **audio + staging.**
- **D2, 27.37-27.82 s, RC car sound 13 f late.** The car fills the lens at f821-822 and has left by f823. The pass-by peaks at 27.82 s over trouser legs, then the clock. Why it matters: the one "grown men play with toys" gag loses its whoosh, and the sound reads as random. **timing** (cue synced to the director's f831, not the render).
- **D3, 14.3-15.1 s, BEERS thump with no thump.** Only one bottle is ever visible, held at the minder's hip. It pops out at f449 while the camera pans away, and the "two bottles on the bar" sound plays over Klaus's torso. Why it matters: the line says two beers, and the ear hears a landing the eye never gets. **staging/mechanics + camera.**
- **D4, 24.2-26.0 s, VELVET ROPE click over legs; no "she".** The rope_unhook (24.60) and brass clink (24.78) play over two men's legs. No hand, hook or minder is in frame for all of "Then she led them behind a velvet rope". Why it matters: the payoff object of the line is heard, not seen, and "she led them" has no she. **camera/staging.**
- **D5, 28.10-28.56 s and 20.44-21.10 s, stressed words thinned.** The clock tick cue is at +3.5 dB gain under "six" (STT confidence 0.50). The badge swish and jingle (20.51/20.63) sit on "childcare" (STT 0.54). Why it matters: these are the two facts a first-time viewer must catch (time, and the training). **audio (gain/duck).**
- **D6, 1.50→1.53 s (f45→f46), unlisted hook pop.** The hands close-up snaps to a different pose in one frame: the wife's hand vanishes and Klaus's hand jumps out of the minder's palm, on "stranger". The clasp SFX at 1.40 lands on the held pose before the pop, so neither the contact nor the pop has a matching sound. Why it matters: frame 1-2 s is the thumbnail and the hook, and a pop here reads as an error, not the house glitch. **mechanics/camera hand-off.**
- **D7, 15.83-16.40 s, "But some husbands" over a blank orange wall.** Then from 16.6 to 18.9 s "looked scared" plays over Klaus smiling warmly (boards cand_02/03). The door click at 15.72 s happens while the camera pans off the door, and Uwe's wife is still visible at the glass. Why it matters: the "But" reversal is the retention hinge (SCRIPT_ENGINE), and here picture contradicts word. **staging (expression) + camera.**
- **D8, 28.50 s (f855), reporter pops in front of the clock in one frame,** before "And in the first weeks" (28.88). There is no transition sound, and the walla enters low at 28.6. Why it matters: the time jump reads as a glitch, not "weeks later". **timing/staging.**
- **D9, 31.0-32.6 s, OUTNUMBERED hold.** About 3 reporters are visible against 4 seated men. The left husband (cap) has a mottled blue-white skin/texture. The flashes are in sync, but the count the word claims is not shown. **staging/asset.**
- Minor: the shop_door_bell (5.63 s) rings while the wife is still standing at the glass door, with no boutique in view (weak SHOP). Captions show "ten-euro" while the voice says "10 euro" (matches the script, fine).

## Top 3 changes that would raise the score most (buildable)
1. **Put the three heard-but-unseen events on screen on their words, then re-sync to the RENDER.**
   - FEE: the red €10 note visibly drops into the jar mouth f333-338. Replace coins_jar with a paper rustle + one soft glass tap at about -12 dB, ducked 6 dB under "fee" (11.12-11.60).
   - BEERS: two bottles are set down on the desk, in frame, at f445-450. Hold C4 until f455 before the pan, and sync the thump to the contact frame.
   - VELVET ROPE: frame C6 on the minder's hand unclipping the brass hook at f735-742, with both men's hands in hers. The rope_unhook cue then lands on a real event.
2. **Fix the line-4 hinge (f471-570).**
   - Start C5 on Klaus's face, ≥ 30% of frame width, by f478, with no blank-wall frames f476-490.
   - Show the door swinging shut in frame at f472 (camera still on it), with Uwe's wife walking out of view.
   - Key a scared expression on Klaus and Uwe f500-565: brows up and knitted, mouth tight, no smile.
3. **Mix and sync pass (0 credits, remux with `-c:v copy`).**
   - Move rc_car_passby so its peak lands at 27.38 s (-13 f), or re-key the car to pass the lens at f826-834 so it peaks on "cars".
   - clock_tick from +3.5 dB to -4 dB.
   - swish_fast + rope_clip_undo at 20.5-20.6 s down 8 dB.
   - Coins/jar cue as in fix 1.
   - Also remove the f45→f46 pose pop in the hook: blend the hands-CU rig into the main rig over ≥ 6 frames, or hold the CU pose through f60. This one is picture work, not mix work.

VERDICT: REWORK
