# Judge: AUDIO, CAPTIONS & DELIVERY, round 3 preview (husband-v3b-preview.mp4, 33.07 s, 720x1280, 992 f)
Judged 2026-12-14, 2:56p to about 3:40p. Independent: I used only the render, side-by-side-v3b-preview.mp4, the refs and the listed docs.
Resolution and render noise were not marked down (preview).

Work files are in `judging/work_audio_r3p/`:
- sheets: `sheets/s_*.jpg` (5 fps, every tile stamped with time, frame and spoken word)
- strips: `strips/*.jpg` (30 fps): jar, sticker, beers, click, hands, handsz, rope, ghost, glide, childcare, pivot, pop517, pop665(b), six, flash, hook, ticket
- crops: `crops/scared2.jpg` (faces in line 4), `hands_board.jpg`, `ghost.jpg`, `t_r.jpg` (ticket + reporters), `misc.jpg`, `sbs.jpg`
- data: `ev_sync.json` (sfx_sync.py on the render vs sfx_bed_v3.wav), `vob.txt` (VO over bed), `stills/` (measure_still)

Audio identity check: the mp4 track nulls against `sound/master_v3.wav` at -30 to -46 dB in every 1 s window (AAC residual), so master_v3 is the mix that is muxed.
The master is 0.96 x vo_stem + 0.96 x sfx_bed_v3, both 48 samples (1 ms) late (least-squares residual -18.7 dB, the limiter). So the stems are valid for the level checks once shifted by 1 ms.
STT was not run: faster-whisper is not installed in any venv on this Mac. The VO take and word timings are the same as v2 (WER 0 in round 1).

## 1. Round-2 defects: status in v3b
| # | r2 defect | v3b status | evidence (timestamp / frame / measurement) |
|---|---|---|---|
| D1 | FEE masked by SFX; no note seen dropping | **FIXED** (held) | "fee" (11.12 s) is **+10.7 dB RMS / +12.0 dB on 20 ms peaks** over the bed. The minder's hand carries the red note to the jar mouth f332-338, and the note is in the jar at f340 (strip_jar). Paper + soft coin cues at 11.23/11.33 s (f337-340) are in sync by eye. The tool's +11.9 f FAIL is body motion. Residual: the jar is small (~6% of frame width). |
| D2 | RC car pass-by peak late | **FIXED** | The bed envelope peaks at **27.63 s (f829)**. The car fills the lens f826-828 and leaves at f830. sfx_sync PASS -1.7 f. |
| D3 | BEERS thump with no landing | **FIXED** | The minder sets the bottles on the desk top f446-450 (strip_beers). Thump onset 14.97 s (f449), so it is in sync by eye. Residual: the bottles are ~3% of frame in the mid-ground, not "in the foreground by his elbow". |
| D4 | VELVET ROPE click over legs | **FIXED** (held) | Her hand is at the brass post top f744-747. Unhook click onset **24.80 s (f744)**, in sync by eye. The rope and post are in frame 23.6-26.4 s. Residual: the unhook itself is not readable; the rope stays a red line on the floor. |
| D5 | SIX and CHILDCARE thinned by SFX | **FIXED** (held) | VO over bed: "six" **+17.7 dB**, "childcare" **+17.5 dB**. The clock reaches 6:00 at f850 and the tick onset is 28.32 s (f849.6). |
| D6 | Hook pose pop f45→46 | **FIXED** | The hook is restaged with no hand contact. There is no frame-difference spike anywhere in f0-100 (top-15 spike list), and the hook strip is clean. |
| D7 | Line 4: Klaus grins on SCARED, door click with no door | **FIXED** | The click at 15.72 s (f472) lands as the door enters at the right edge. Uwe's wife (green coat) is visible **behind the door glass** f476-490 (crops/scared_board.jpg). Both men turn their heads up to the door f476-486. Then both faces read worried, brows up (crops/scared2.jpg, f510/530/555). Residual: Klaus keeps a nervous half-smile. **But see NEW U1: Uwe's pose pops f521-523 on "scared".** |
| D8 | Reporter pops in front of the clock | **FIXED** | The clock holds clean f850-866 (strip_six). |
| D9 | OUTNUMBERED reporters vs husbands | **WORSE** | In v2 there were 6-7 reporters around 3 husbands. In v3b, at "outnumbered" (30.96-31.7 s, f930-951), the frame shows **3 husbands fully and ONE reporter fully** (blue coat with a TV camera). Behind her there are only a red-haired head, a camera and 3-4 pairs of feet cut off by the right edge (crops/t_r.jpg, strips/flash.jpg). A first-time viewer counts about 1-2 reporters against 3 husbands. The two flashes (f930, f957) are in sync (0.0 f), but the photographers who fire them are off frame. |
| minor | Shop bell with no shop | **FIXED** (sound) / NOT FIXED (picture) | The bell is gone: there is no onset near 5.6 s. SHOP is still unproven: 8.48 s shows men's backs at the TV, and no boutique ever appears. |
| (delivery) | RECEIPT shows the €10 note | **FIXED** | A white ticket ("7"/"17", readable at full res, ~5% of frame) is held out f84-100 and taken by the wife (crops/t_r.jpg left). Rip onset 2.93 s (f88), sfx_sync PASS +1.9 f. |
| N1 | HANDS: A-pose minder holding nobody, clasps over no event | **PARTLY** | No A-pose. Seen from behind, her hands meet Klaus's left and Uwe's right at hip height, **from about f676-680**, held to f705 (crops/hands_board.jpg). They are readable on a crop, but each joined pair is ~1-2% of frame, so at phone size it is barely legible. The first clasp cue fires at **22.17 s (f665)**, 11-15 f before any contact, and lands on a stride pop (NEW U3). |
| N3 | Hook ghost hands f48-51 | **FIXED** | The note hand-over f54-66 is clean. The banknote snap at 1.87 s is sfx_sync PASS +0.1 f. |
| N4 | UWE sticker abutting the caption | **FIXED** | 16-19 s: the sticker sits at ~0.55-0.62 H, well above the caption band at 0.78 H. |
| N5 | RC whoosh peak over blurred backs | **FIXED** | Peak at f829 with the car in the lens (see D2). |

**Tally (14 rows): FIXED 11, PARTLY 1 (N1), NOT FIXED 0 (SHOP picture is a residual of the fixed bell row), WORSE 1 (D9).**

## 2. Scores, r2 (v2) vs r3p (v3b)
| sub-criterion | v2 | **v3b** | why (v3b) |
|---|---|---|---|
| Narration (timbre, pace, intelligibility) | 8 | **8** | Same take: 91 words, 165 wpm, voice on 0.16 s, tail 0.42 s. Calm, amused read like carts. |
| Mix and loudness | 8 | **8** | **-10.0 LUFS, LRA 1.2, TP -1.2 dBTP, 0 gaps** (silencedetect -45 dB/150 ms). VO over bed median **18.1 dB** (carts 18.9). Per line: 18.6 / 16.6 / 18.4 / 15.5 / 15.9 / 20.6 / 24.8. Weak spots: "She" **+8.0 dB RMS / +4.0 dB peak** (opening clink), NAME peak **+4.2** (sticker slap), BEERS peak +6.5, CARS +9.1 RMS. |
| SFX choice and coverage | 7 | **7** | The orphans are gone: no shop bell, the beers land, the ticket rip is on a ticket, the clasps sit on real hands. **But the two loudest transients in the film are both wrong.** (a) The bottles-on-bar clink at **0.12 s** peaks at **-7.3 dBFS**, louder than the first word (VO peak -9.1), with no bottle moving on screen. (b) The sticker press at **12.86 s** uses a hand-slap at **-9.5 dBFS**, 1.6 dB under the voice peak on "name", for a soft press. There is also a quiet rope-clip cue at 20.63 s on "childcare" with no rope on screen (-25.5 dBFS). |
| SFX sync to picture | 7 | **8** | Tool 10/19. Eye-checked on 30 fps strips, **12 events are in sync**: note, ticket, door open, jar, sticker, beers, door click, rope, RC, clock, and 2 flashes. Tool FAILs on jar/sticker/beers/click/rope/clock are motion-detector false positives (the picture events are confirmed at f338/386/449/472/744/850). One real miss: the hands clasp is **11-15 f early** (f665 vs contact about f676-680). Off-screen door 6.52 s: acceptable. |
| Captions | 9 | **9** | Same carts system: ~38 cards, 2.4 words/card, max 4, centre 0.78 H, white bold outlined, onset-timed, last card off before 32.8 s. Minor: "raced toy cars" sits over the RC car as it passes the lens, f820-826. |
| Delivery: does the picture prove each stressed word | 6 | **7** | **Proven (12):** RECEIPT, HAMBURG, HUSBANDS, FEE (small), NAME (KLAUS sticker), BEERS (small), SCARED (wife behind the glass + worried faces), CHILDCARE (URKUNDE + teddy, ~5%), HANDS (from behind, tiny), VELVET ROPE, TOY CARS (BEN + Beetle), SIX. **Unproven (3):** STRANGER (nobody hands anyone over: the minder holds an open palm while Klaus and the wife smile, f0-45), SHOP (no shop), **OUTNUMBERED (1-2 reporters visible vs 3 husbands: the payoff line fails)**. |
| Glitch (GAGS.md: Klaus's feet slide, 24.9-26.15 s) | 6 | **7** | **Present and deadpan.** Klaus's feet glide together f748-776 while the minder steps (strip_glide). He is ~12-15% of frame, mid-ground right. The only onsets in the 24.65-26.4 window are the allowed rope click (24.80 s) and a -28 dBFS tick at 24.98 s. No push-in, and the caption names the rope. **Docked** because it is not alone, against the GAGS rule of a clean surround from 22.9 to 29.2 s: a 2-frame body ghost sits 0.4 s before it (U4, f734-735), and a stride pop sits at f665 (U3). It also sits under the stressed words VELVET and ROPE (24.96-25.9 s), which UNCANNY §5 asked to avoid. |
| **UNCANNY LOUDNESS** (new row) | n/a (v2d audit: 9 LOUD) | **7** | **1 LOUD + 1 borderline** (see section 3). The GAGS gaffe is present and SUBTLE. 10 - 2 (U1) - 1 (U2 borderline). |
| **Lens mean (7 r2 rows)** | **7.3** | **7.7** | With the uncanny row: 7.6. |

## 3. UNCANNY LOUDNESS (sheets at 5 fps, plus a frame-difference spike scan at 30 fps)
| # | t (s) / frames | what | dur | % frame | stressed word? | pointed at by cam / cap / SFX? | rating |
|---|---|---|---|---|---|---|---|
| U1 | **17.37-17.43 / f521-523** | **Uwe's pose pops.** His hands snap from clasped at the chest to hanging at his sides in 2 smeared frames, while Klaus keeps his clasp. This is the only motion in a static frontal two-shot. | 0.1 s (snap) | ~17% (hero, right of centre) | **Y** ("scared" ends 17.4) | cam: static 2-shot on him. SFX: a bed swell onset at 17.31 s (-17.8 dBFS) | **LOUD** |
| U2 | 20.37-20.43 / f611-613 | **Minder's pose pops:** akimbo arm plus a reaching arm become arms down, with a 1-frame smear, as she turns. | 0.07 s | ~15% (mid-ground, left) | next to CHILDCARE (20.56) | SFX: the swish at 20.51 s lands 3 f after it | **borderline** (the blur half-sells it as a fast turn) |
| U3 | 22.13-22.23 / f664-666 | **Stride pop from behind:** Klaus's legs jump from mid-stride to feet together and back; the minder's posture jumps. | 0.07 s | ~20% | "just took" | **SFX: the hand clasp at 22.17 s lands exactly on it** | SUBTLE |
| U4 | 24.47-24.50 / f734-735 | **Ghosting:** Klaus is semi-transparent, with the minder's legs and the brass post visible through him; the minder's head is smeared on f734 (crops/ghost.jpg). | 2 f | ~15% | "led them" | no | SUBTLE (a blip in a moving shot), but it sits inside the gaffe's clean window |
| U5 | 16.8-17.37 | Klaus and Uwe in near-identical hands-at-chest wringing poses, facing the lens | 0.6 s | 35% | Y | cam | SUBTLE (the scared faces explain it) |
| U6 | 0.0-1.4 | The minder holds an open palm out, static | 1.4 s | ~8% | "handed" | no | SUBTLE (reads as a gesture) |
| U7 | 7.0-9.6 | Sofa extra in a navy hoodie and cap reads as a lumpy dark mass | 2.6 s | ~6%, background | "husbands" | no | SUBTLE |
| U8 | 31-33 | The 3 husbands sit stiffly; the reporter holds her TV camera static | 2 s | 30% | "outnumbered" | cam | SUBTLE (the story explains it: posing for press) |
| GAG | 24.9-26.15 / f748-785 | Klaus's feet slide (GAGS.md) | 1.25 s | 12-15% | velvet/rope | rope click only (allowed) | SUBTLE (as intended) |

Versus v2d: 9 LOUD went to 1 LOUD. The lapels, twisted arm, mannequin head, backwards elbow, A-pose, prayer crouch and box-head camera are all gone. The remaining class is **animation-clip transition pops** (U1-U3), a mechanics root cause, plus one render ghost (U4).

## 4. New defects in v3b (all in my lens or flagged by the mandatory row)
- **A1, 0.12 s, orphan opening clink (audio).**
  - What: `bottles_on_bar` transient at -7.3 dBFS, the loudest SFX transient in the film. It sits on frame 3 with no bottle moving, and puts "She" at only +8.0 dB RMS / +4.0 dB peak.
  - Why it matters: the first word of the hook is the most important for retention, and a bar clink with nothing on screen reads as noise.
  - Root cause: audio.
- **A2, 12.86 s, the sticker press is a loud hand-slap (audio).**
  - What: -9.5 dBFS peak on "name" (20 ms peak margin +4.2 dB).
  - Why it matters: it reads as her slapping his chest, louder than any real impact in the film, and thins the stressed word.
  - Root cause: audio (cue choice and level).
- **A3, 22.17 s, hands clasp early.**
  - What: the first clasp fires at f665, but the hands meet at about f676-680. It lands on the U3 stride pop and points at it.
  - Root cause: timing (a director event frame, not the measured contact).
- **A4, 20.51-20.63 s, swish + rope-clip on "childcare" with no rope (audio, minor).**
  - What: -24.5 / -25.5 dBFS. The swish lands 3 f after the U2 pop.
- **D9 regression, 30.96-31.7 s, OUTNUMBERED unproven.**
  - What: covered in section 1. It is the twist-payoff line at 97%.
  - Root cause: camera (the C8 end frame crops the press pack off the right edge) / staging.
- **STRANGER, 0.0-2.2 s, unproven.**
  - What: the wife never hands Klaus to anyone. The minder's palm is out, and all three smile. "Handed her husband" is shown only as a cash exchange.
  - Root cause: staging (the contact was removed for v3, and nothing replaced it: e.g. the wife nudging his elbow toward the minder, cropped per UNCANNY §3 rule 1).
- **U1-U4 pops and ghost:** mechanics (clip transitions with no blend) and render (U4).

## 5. The 3 changes that would raise the score most (buildable)
1. **OUTNUMBERED, f900-992 (camera / staging).**
   - Re-aim C8 so that at f930-975 the whole press pack is inside the frame:
     - swing the aim ~0.8 m toward the reporters (or widen 28 → 22 mm), OR
     - move 4 reporters (2 photographers, the boom, a second TV camera) to the open floor at frame left/front of the sofa.
   - Target: >= 5 reporters fully visible, against 3 husbands.
   - The photographers whose flashes fire at f930 and f957 must be in frame. Keep the flash cues as they are (0.0 f).
2. **Kill the clip-transition pops and the ghost (mechanics / render), then retime the clasp.**
   - Blend the NLA transitions over >= 8 frames:
     - Uwe hands-at-chest → arms down, f515-530. Better: hold his clasp through f565, so it never moves on "scared".
     - The minder's turn, f605-620.
     - The walk-cycle swap at f660-670.
   - Re-render f733-736, the ghost frames.
   - Then move the hand-clasp cues to the measured contact, **f678 (22.60 s) and f686 (22.87 s)**.
3. **Mix pass (0 credit, `-c:v copy` remux).**
   - Delete the 0.12 s bottles_on_bar hit, or start the ambience bed without it, so "She" gets >= +14 dB.
   - Swap the 12.86 s hand_clasps for a soft sticker pat/peel at <= -18 dBFS peak, so "name" gets >= +10 dB peak margin.
   - Delete the 20.63 s rope_clip_undo.
   - Optional picture fix for STRANGER on the same pass: the wife's camel sleeve guides Klaus's elbow toward the minder's open palm, f20-45, cropped at the waist.

VERDICT: REWORK (Narration 8, Mix 8, SFX sync 8 and Captions 9 meet the bar; SFX choice 7, Delivery 7, Glitch 7 and Uncanny loudness 7 are below 8)
