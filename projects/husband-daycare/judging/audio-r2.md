# Judge: AUDIO, CAPTIONS & DELIVERY, round 2 (husband-v2.mp4, 33.07 s, 1080x1920, 992 f)
Judged 2026-12-14, 5:45a to about 7:00a. Independent: I used only the render, side-by-side-v2.mp4, the refs and the listed docs.
Work files are in `judging/work_audio_r2/`:
- boards: `boards/cand_00..05.jpg` (2 fps, with words), `boards/strip_*.jpg` (30 fps strips: handoff, handoffzoom, receipt, jar, beers, scared, hands, rope, glitch, rc, six, flash, door, uwedoor), `boards/crop_*.jpg`, `boards/capband.jpg`, `boards/sbs.jpg`
- data: `ocr10.jsonl` (Vision OCR, 10 fps), `ev_sync.json` (sfx_sync.py), `stt2` (STT of the stressed-word windows)

The render audio is master_v2.wav: the null residual is -39.5 dB at 0 lag. So sfx_bed_v2.wav and sound/work/vo_stem.wav are valid stems for the level checks.

## 1. Preview-1 defects: status in v2
| # | preview-1 defect | v2 status | evidence (timestamp / frame / measurement) |
|---|---|---|---|
| D1 | FEE masked by coins_jar (SFX louder than the voice on 20 ms peaks); no note seen dropping | **FIXED** | **Audio:** the coins cue is now a paper rustle plus a soft tap. VO over bed on "fee" (11.12 s) is **+10.7 dB RMS / +11.4 dB on 20 ms peaks** (v1 +1.5 / -1.1). **Picture:** the minder's hand carries the red note to the jar mouth, f330-338 (strip_jar). Sound at 11.04-11.10 s vs contact about f334 (11.13 s), within 2 f. The jar is small (~10% of frame width). |
| D2 | RC car pass-by 13 f late | **PARTLY** | The car is closest to the lens f826-830 (27.53-27.67 s) and has left frame by f832 (strip_rc). The sound starts rising at 27.62 s (f829) but **peaks at 27.74-27.77 s (f832-833)**, after the car is gone and while the camera is already whipping. Peak lag is now about +4 f, down from +13 f. |
| D3 | BEERS thump with no landing | **NOT FIXED** | f432-452: the minder carries the bottle(s) at her hip, then swings her arm out. Nothing is set on the desk. The thump plays at 14.96 s (f449) over the arm swing. Uwe's hoodie then wipes the frame f454-466 (strip_beers, crop_scared_beers). |
| D4 | VELVET ROPE click over legs; no "she" | **FIXED** | f726-738: the minder, the brass post and the rope are all in frame. Her arm holding the rope end drops at f736-738, and the click lands at 24.60 s (f738). sfx_sync PASS +2.0 f. She then walks ahead of the men. **Residual:** nobody holds her hand. Uwe's hand rests on her hip/back (f738-765), so "led them" reads as being pushed, not led. |
| D5 | SIX and CHILDCARE thinned by SFX | **FIXED** | VO over bed: "six" (28.32 s) **+18.7 dB RMS**, "childcare" (20.56 s) **+17.7 dB**. The tick at 28.32 s lands with the hands vertical at f850-856. STT: see section 2. |
| D6 | Hook pose pop f45→f46 (unlisted glitch) | **NOT FIXED** | It is the same pop on the same frame (strip_handoffzoom). At f45 the wife's hand grips the wrist in the CU rig. At f46 her hand is gone and every hand jumps to the main-rig pose. Then f48-51 show smeared ghost hands and a fluttering red note. The clasp SFX at 1.40 s still sits on the held pose; the pop itself is silent. sfx_sync puts the biggest picture change at 1.533 s, -4 f from the sound. |
| D7 | Line-4 hinge: blank wall, Klaus grins on SCARED, door click with no door | **PARTLY** | **Better:** no blank-wall frames. f470-490 show both men with the bar behind them. Uwe's face reads worried f506-560 (crop_scared_beers). **Still wrong:** Klaus **grins** through "looked scared" (f502-560). Both men face into the room, not toward the door. The click at 15.72 s plays with no door and no departing wife in frame, so "when their wives left" is unproven. |
| D8 | Reporter pops in front of the clock at f855 | **FIXED** | The clock holds clean f850-860 (strip_six). The boom pole enters from the right edge at f862 and the reporter at f864. The walla fades in from 28.6 s. |
| D9 | OUTNUMBERED shows ~3 reporters vs 4 husbands | **FIXED** | The hold f929-975 shows 6-7 reporters (TV camera, boom, photographers, the woman in the blue coat) around 3 husbands on the sofa (strip_flash). All 6 flashes are in sync: sfx_sync PASS at 0.0 f each (f925/931/937/943/958/972). |
| minor | Shop bell (5.63 s) with no shop in view | **NOT FIXED** | 4.9-6.1 s: through the door you see the NOX BAR HAMBURG sign and the Männergarten A-board. There is no boutique, so the bell is an orphan. |
| (delivery) | RECEIPT: no readable ticket | **NOT FIXED** | At "receipt" (2.97-3.3 s, crop_receipt / crop_receipt3), the prop in the minder's hand is the **€10 note** ("10 … EURO" readable), not a ticket "17". The ticket_rip SFX plays over the note. |

Tally: **FIXED 5** (D1, D4, D5, D8, D9), **PARTLY 2** (D2, D7), **NOT FIXED 4** (D3, D6, shop bell, RECEIPT). WORSE: none of the listed defects got worse, but there is one NEW regression (N1, HANDS).

## 2. What I measured on v2
| metric | v2 (measured) | v1 preview | reference (REFS.md) | verdict |
|---|---|---|---|---|
| Integrated / LRA / true peak (ebur128) | **-10.0 LUFS / 1.3 LU / -1.1 dBTP** | -10.0 / 1.3 / -1.1 | carts -11.0 / 1.9 | on target |
| Silences < -45 dB, >= 150 ms | **0** | 0 | bed ~95% active | on target |
| Voice onset / tail | 0.16 s / 0.42 s (same VO take) | same | 0.08 / 0.42 | on target |
| Pace | 91 words, **165 wpm** | 165 | 158.8 (all-9), 166 (top-30) | on target |
| VO over bed, voice-active 50 ms windows | median **18.4 dB**. Per line: 19.8 / 17.1 / 23.9 / 14.8 / 15.5 / 22.3 / 21.4 | 18.8 | +14.2 (all-9), +18.9 (carts) | on target |
| VO over bed on stressed words (RMS / 20 ms peak) | STRANGER 12.8/9.5, RECEIPT 16.1/11.7, HAMBURG 14.5/13.3, FEE **10.7/11.4**, NAME 13.0/4.7, BEERS 10.0/5.4, SCARED 15.5/13.6, CHILDCARE **17.7/18.8**, HANDS 10.2/**3.3**, VELVET 26.2, ROPE 28.7, TOY 24.4, CARS 9.6/8.2, SIX **18.7/14.7**, OUTNUMBERED 12.2/9.1 | FEE 1.5/-1.1 | — | every word >= +9.6 dB RMS. Peaks are thin on HANDS, NAME and BEERS, where a clasp or thump sits on the word. |
| STT (faster-whisper small.en) | full-mix STT **stopped**: the shared Mac (load ~230) killed it at the 30 min limit. Windowed STT on FEE / CHILDCARE / SIX / HANDS: see the note at the end | WER 0 | — | VO take unchanged from v1 (WER 0 then). The mix only got cleaner on the weak words. |
| Captions (Vision OCR, 10 fps, 331 frames) | ~39 cards, 2.3 w/card, max 4 ("behind a velvet rope"), centre **0.781-0.788 H**, height 0.034-0.048 H, last card off 32.6 s (VO ends 32.65) | 38 cards, 0.78 H | 2.34 w/card, 0.783 H, 0.041 H | matches carts (sbs.jpg shows the same white bold outlined style) |
| In-world text vs the caption band | Männergarten A-board 5.5-6.0 s at 0.68-0.72 H. **UWE sticker 16.5-19.1 s at 0.71-0.75 H, touching the top of the caption** (capband.jpg) | sticker/board just above | — | readable, slightly crowded |
| sfx_sync.py (tol 2 f, sfx_bed_v2.wav) | tool **8/21**. Eye-checked on 30 fps strips: most tool FAILs are camera-move or pose-pop false positives. See the table below. | 9/20 | — | — |
| Grade (measure_still, 11 beat stills) | mean luma 0.25-0.48, sat 0.32-0.51, warm 21-79% | — | carts 0.29-0.53, sat 0.36-0.60 | in range (not my lens) |

### Picture vs sound, eye-checked frame by frame
| event | picture (v2 render) | sound | result |
|---|---|---|---|
| hand-off clasp (STRANGER) | held pose f36-45; **pop f45→46** | 1.40 s | sound on a held pose; pop silent (D6) |
| note snap | note visible in the minder's hand f54-57 | 1.84 s | PASS |
| ticket rip (RECEIPT) | **€10 note** handed f84-100; no ticket | 2.97 s | sound over the wrong prop |
| door open (wife) | she reaches the door f152-164 | 5.01 s | PASS |
| door shut (wife) | off-screen, camera whipping f184-192 | 6.37-6.60 s | acceptable (quiet, off-screen) |
| door open (Uwe) | camera on the garden f286-300, no door | 9.76 s | off-screen, quiet (-13.5) |
| note into jar (FEE) | hand + red note at the jar f330-338 | 11.04-11.10 s | PASS (about -1 to -2 f) |
| sticker press (NAME) | f386-387 | 12.86 s | PASS (-0.2 f) |
| beers thump (BEERS) | **no landing**; arm swing f446-452 | 14.96 s | sound over no event (D3) |
| door click (SCARED) | no door in frame | 15.72 s | off-screen; no picture of a wife leaving |
| hand clasps (HANDS) | **minder in an A-pose, arms out, holding nobody**, f678-705 | 22.90 / 23.20 s | **sound over no event (N1)** |
| rope unhook | arm drops with the rope, f736-738 | 24.60 s | PASS (+2 f) |
| RC car pass | closest f826-830 | onset 27.62, peak 27.75 s | onset PASS, peak +4 f (D2) |
| clock on 6:00 | hands vertical f850-856 | tick 28.32 s | PASS |
| 6 flashes | f925/931/937/943/958/972 | same | PASS 0 f |

## 3. Scores (1-10 vs the references; 10 = as good as the best ref)
| sub-criterion | preview 1 | **v2** | why (v2) |
|---|---|---|---|
| Narration (timbre, pace, intelligibility) | 8 | **8** | Same take: 165 wpm, calm amused read like carts, clean onset and 0.42 s tail. |
| Mix and loudness | 7 | **8** | -10.0 LUFS, LRA 1.3, TP -1.1, no gaps. FEE went from +1.5 to +10.7 dB, SIX is +18.7 and CHILDCARE +17.7. What is left: the clasp on "hands" peaks only 3.3 dB under the voice, for an action that never happens. |
| SFX choice and coverage | 6 | **7** | Coins replaced by a paper rustle. Velvet rope and flashes now land on real events. Three cues still have no picture: the beers thump, the two HANDS clasps and the shop bell. The ticket rip plays over a banknote. |
| SFX sync to picture | 6 | **7** | 10 eye-checked events are in sync (note, door open, jar, sticker, rope, clock, 6 flashes counted as one class). The RC peak is +4 f (was +13). Hook clasp on a held pose; beers and hands have no event to sync to. |
| Captions | 9 | **9** | Copies the carts system: 0.78 H, 2.3 w/card, max 4, onset-timed, legible on every board. The UWE sticker touches the top of the band at 16.5-19.1 s (minor). |
| Delivery: does the picture prove each stressed word | 5 | **6** | **Proven (10):** STRANGER (weak), HAMBURG (sign readable), HUSBANDS, FEE (small), NAME (KLAUS sticker), CHILDCARE (URKUNDE certificate + teddy), VELVET ROPE, TOY CARS, SIX, OUTNUMBERED. **Unproven or contradicted (5):** RECEIPT (a €10 note is shown), BEERS (nothing set down), SCARED (Klaus grins; only Uwe looks worried), **HANDS (A-pose, no hand-hold: regression)**, SHOP (no boutique). |
| Glitch (GAGS.md: Klaus's feet slide, 24.5-25.8 s) | 6 | **6** | **Present and deadpan.** Klaus's brown shoes glide together without stepping, f741-771, while the minder's white trainers step (strip_glitch). No sound, push-in or caption. **But:** it is small at the bottom-right of a low, crowded frame. Uwe's jeans wipe it from f765. The **unlisted** hook pop (D6) still competes with it as a louder accidental glitch in the first 2 s. |
| **Lens mean** | **6.7** | **7.3** | |

## 4. New defects in v2
- **N1, 22.6-23.5 s (f678-705), HANDS regression.** On "just took their hands" the minder stands centre-frame in an **A-pose, arms straight out, palms open, holding nobody**. Klaus and Uwe stand at the frame edges with their hands at their sides. Two hand-clasp cues (22.90, 23.20 s; -5.5 / -6.5 dB) fire over this, and on "hands" the cue is only 3.3 dB under the voice on 20 ms peaks.
  - Why it matters: this is the emotional payoff of the "So" resolution. The words promise a tender, absurd gesture, the eye sees a T-posed rig, and the ear hears contact that isn't there.
  - Root cause: **mechanics** (the hand-hold IK/child-of never engaged; the A-pose is a rest pose) + **audio** (cues kept without a picture event).
- **N2, 2.97-3.3 s, RECEIPT shows the banknote.** The red "10 EURO" note is what the minder holds at "receipt". The ticket is never readable, and the rip SFX plays over the note.
  - Why it matters: "numbered receipt" is half of the hook's joke (a husband checked in like a coat).
  - Root cause: **staging/asset** (ticket prop missing or hidden; the note re-appears at f84-100).
- **N3, f48-51 (1.60-1.70 s), hook hand smear.** Right after the pop, ghost hands and a smeared red note flutter between the three people. This is the thumbnail window. Root cause: **mechanics** (rig hand-over).
- **N4, 16.5-19.1 s, UWE sticker abuts the caption.** The sticker text sits at 0.71-0.75 H, touching the top of the caption at 0.78 H. Still readable. Root cause: **captions/staging** (minor).
- **N5, 27.73-28.10 s (f832-843), the RC whoosh peak plays over a blurred fly-through of men's backs** (the camera whip to the clock), not over the car. Root cause: **timing/camera** (part of D2).

## 5. The 3 changes that would raise the score most (buildable)
1. **HANDS f670-705 (picture) + fallback mix.**
   - Picture: key the minder's arms bent forward. Close her left hand on Klaus's right hand by f687 and her right hand on Uwe's left by f697, with child-of grips for the rest of the line through f720, so she leads them by the hands into C6. The men's arms must reach in.
   - Re-sync: the two clasp cues to the contact frames.
   - 0-credit fallback if there is no re-render: pull hand_clasps 22.90/23.20 down 12 dB, so the ear stops claiming a contact the eye can't see.
2. **BEERS f440-458 + RECEIPT f80-100 (picture props on the word).**
   - BEERS: two brown bottles leave her hand and land on the desk top in frame at f449-450, with the camera held until f458. Delay Uwe's hoodie wipe until after f458.
   - RECEIPT: the minder tears a white "17" ticket (>= 8% frame width) off the pad at f86-90, and the wife takes it at f92-100. Keep the €10 note in the wife's other hand or already gone by f80.
   - Then re-sync the thump and the rip to the measured contact frames on the render.
   - 0-credit fallback: drop the beers thump to a -16 dB glass clink and delete the shop bell (5.63 s).
3. **Hook f40-60 + line 4 f500-560 (the two hinges).**
   - Hook: remove the f45→46 pose pop. Either blend the CU hand rig into the main rig over >= 6 f, or hold the CU pose through f60, and land the clasp cue on the real contact frame.
   - Line 4: key Klaus's scared shape (brows up and knitted, mouth closed, no smile) f500-560, and turn both men's heads toward the stairs/door. The 15.72 s click then has a motivated look.
   - Mix (0 credit, `-c:v copy` remux): shift rc_car_passby by -0.13 s so its peak sits on f828 (27.60 s), when the car fills the lens.

VERDICT: REWORK (Mix 8, Captions 9 and Narration 8 meet the bar, but Delivery 6, Glitch 6, SFX coverage 7 and SFX sync 7 are below 8)
