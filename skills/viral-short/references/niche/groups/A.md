# Group A — top-30 ranks 1-6 (all Zack D. Films; 141M-255M views)
Per-video detail: data/<id>/analysis.json + analysis.md. Measured values come from metrics.json/measured.json. Extra measurements (frame boxes, strips, bed spectrograms) were made with groups/A_tools/*.

## Measured table
| id | rank | dur s | words | wpm | speech start | FK | you/100w | "but" | hard cuts | vis events | still % | LUFS | LRA | bed under voice dB | bed active % | tonal persist | bed onsets/10s | F0 Hz | caption cards | words/card | caption y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ttuKeS5k4Uo stitches | 1 | 31.09 | 77 | 148.6 | 0.24 | 7.4 | 2.6 | 0 | 0 | 0 | 37.2 | -12.0 | 1.6 | 21.3 | 95.5 | 0.137 | 10.61 | 159.8 | 0 | - | - |
| yGw0nhlUtkQ splinter | 2 | 30.42 | 81 | 159.8 | 0.24 | 7.0 | 7.4 | 1 | 0 | 13 | 61.9 | -15.1 | 2.0 | 15.1 | 97.4 | 0.068 | 12.16 | 186.9 | 35 | 2.31 | 0.785 |
| rRAmNz6G3Tk McFlurry | 3 | 23.48 | 71 | 181.5 | 0.00 | 7.1 | 4.2 | 1 | 0 | 13 | 10.4 | -9.3 | 1.5 | 21.5 | 100.0 | 0.023 | 12.35 | 119.8 | 32 | 2.25 | 0.738 |
| c5G_25dhoeU vessels | 4 | 39.50 | 118 | 179.3 | 0.00 | 8.8 | 5.1 | 2 | 0 | 11 | 33.2 | -12.3 | 2.4 | 12.5 | 67.8 | 0.014 | 8.86 | 168.3 | 47 | 2.64 | 0.766 |
| ciIAcD4eXsI armor | 5 | 29.49 | 74 | 150.6 | 0.00 | 7.6 | 1.4 | 2 | 0 | 2 | 6.9 | -11.9 | 1.2 | 8.1 | 96.3 | 0.137 | 10.17 | 186.9 | 32 | 2.06 | 0.735 |
| GYZ1JGPDsa8 toenails | 6 | 29.26 | 80 | 164.1 | 0.00 | 8.5 | 2.6 | 1 | 0 | 2 | 3.3 | -8.4 | 1.4 | 13.8 | 95.5 | 0.066 | 6.84 | 162.1 | 36 | 2.64 | 0.78 |

Ranges: duration 23.5–39.5 s (5 of 6 fall within 23.5–31.1 s); 71–118 words; 148.6–181.5 wpm; FK 7.0–8.8; loudness −8.4 to −15.1 LUFS; LRA 1.2–2.4. All six are heavily compressed, flat-loudness mixes.

## Patterns (counts)
- **Voice in the first quarter-second: 6/6.** Speech starts at 0.00 s in 4 videos and 0.24 s in 2. None has a title card, intro or silent open.
- **Last word on the last frame: 6/6.** Dead air after the last word is 0.0 s in every video.
- **Zero hard cuts: 6/6** (ffmpeg scene >0.3). Shot changes are continuous camera moves (flyovers, dives, push-ins), whip-blurs, cutaway morphs or a **3D page-flip transition**. The page-flip appears in 3/6 (splinter 5.0 s, vessels 9.0 s and 30.5 s, armor 6.0 s), and every time it lands on a turn word ("But", "And not only").
- **Second person in the first sentence: 6/6.** The openers are "When you…" (1), "If you…" (3), "If everyone on Earth…" (1) and "Have you ever noticed…" (1). Five of the six open with a conditional "If/When".
- **A belief or default stated first, then "But": 5/6.** Examples: "most people just… pull them out", "some people think it's a straw", "you might think it would be about this long", "some people think it could actually stop", "you might think they'd float". The first "But" lands between 5.04 and 8.96 s (splinter 5.04, McFlurry 6.56, armor 6.24, toenails 8.24, vessels 8.96). Twice (armor, toenails) the wrong belief is **shown as true on screen** before the flip. The exception is #1 stitches, which is a pure process chain (As / Afterwards / Then / And over a few weeks) with 0 "but"s.
- **The answer comes late: 5/6 reveal the final answer at ≥84% of runtime** (84.5–94.2%). The splinter mechanism is revealed at 66%, and the vessels video ladders its answer from 48% to 94%. In every video the ending *is* the answer: there is no recap and no CTA (0/6).
- **Frame 0 shows a human body part or action already in motion: 6/6.** The openings are: a wound being stitched, a finger on wood, a hand presenting the spoon, a vessel body stepping out of a man, a POV gun firing at 0.2 s, and a toe being clipped. Measured first visual change is 0.1 s in 5/6 (0.6 s for the slow-mo armor opening).
- **Captions: 5/6 have them.** Measured values are 2.06–2.64 words per card, 0.65–0.84 s per card, centred at y 0.735–0.785 (lower-middle, above the UI zone), with text height 0.041–0.061 of the frame. The style is white bold sans with a drop shadow, no box and no keyword colour (observed). **#1 (255M views) has no captions at all**, and no on-screen text.
- **Sky-blue in the measured palette: 5/6** (all except the live-action McFlurry). The look is a seamless blue studio backdrop or a saturated sky behind photoreal-leaning 3D.
- **Callback or echo of the opening at the end: 4/6.** Stitches returns to the same leg framing, splinter brings the tweezers back, vessels returns to the man on the field, and armor brings the bullet back.
- **Escalation engine:** scale ladder with familiar landmarks (2/6: vessels, toenails), weapon/comparison ladder (1/6: armor), problem→failed fix→body mechanism (1/6: splinter), colour-coded process stages (1/6: stitches), myth→debunk→proof (1/6: McFlurry).
- **In-scene channel branding: 3/6** (Zack D. Films logo on the football field, the shield/breastplate and the boat). There are no watermarks or end cards.
- **Sound:** all 6 get the rule verdict "drone/ambience" (bed active 67.8–100%, tonal persistence 0.014–0.137, all below 0.35). The bed sits 8.1–21.5 dB under the voice. In the spectrograms, 2/6 show melodic note sequences (stitches, with a repeating phrase about every 8.3 s; McFlurry, with plucks), 1/6 shows rhythmic tonal pulses (vessels), and 3/6 show ambience/rumble only. The narrator is male in all 6 (inferred; F0 medians 119.8–186.9 Hz).

## Standouts
- **#1 stitches** is the most minimal: one continuous take, 0 visual-change events, 0 captions, 0 "but"s, 0 numbers. The push-in to macro, colour-coded stages and pull-back to the healed leg carry it alone. It shows that a strong visual transformation can replace every text and rhetoric device.
- **#4 vessels** has the most words (118), the longest runtime (39.5 s) and the highest FK (8.8), yet still ranks 4th. Its landmark ladder (field → New York → Grand Canyon → Pacific → Eurasia → around the world 2–4×) keeps escalating to the final second.
- **#5 armor and #6 toenails** have almost no visual-change events (2 each) but the most camera motion (still 6.9% and 3.3%). The novelty comes from constant camera travel, not cuts.

## Exceptions
- **#3 McFlurry is not 3D animation.** It is mostly live action (hands, a woman sipping, an on-camera presenter with a microphone, POV machine footage) with two CG inserts. It has the lowest colourfulness (39.2), the fastest pace (181.5 wpm) and the shortest runtime (23.48 s). Its pull comes from brand recognition and a design mystery.
- #1 has no captions and no "But" turn.
- #2 splinter is the only video with a quiet master (−15.1 LUFS); the others are −8.4 to −12.3.
