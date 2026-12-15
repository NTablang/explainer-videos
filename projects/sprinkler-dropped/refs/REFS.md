# REFS — existing fire-sprinkler Shorts, measured (2026-12-08)

Scope: the 5 most-viewed *animated* fire-sprinkler explainers under 3 min (see CANDIDATES.md §C), plus one control (a re-upload).
Every number below comes from `data/<id>/metrics.json` (measure.sh) or `data/<id>/measured.json` (measure2.py). Beat timestamps
come from the 2 fps contact sheets `data/<id>/sheet.jpg` (±0.5 s) and the word timings in `data/<id>/words.json`.
**Inferred** = my reading of frames or meaning, not a measurement. Physics claims flagged "check FACTS" must be verified against
`../facts/FACTS.md` before we use them.

## 0. Summary table (measured)

| ref | views | dur s | words | wpm | w/sent | FK | but/so | hard cuts | vis change every s | cam still % | caption cards (w/card, y) | SFX onsets/10s | voice-bed dB | narrator F0 | LUFS / LRA | sat / luma |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Z** Zack D. Films 5OKnVNMItsM | 5.19M | 21.7 | 58 | 160 | 19.3 | 9.0 | 0/0 | 1 | 2.17 | 30.2 | 20 (2.45, 0.75) | 8.75 | +11.2 | 172 Hz | -9.8 / 1.9 | 0.20 / 0.46 |
| **V** VariEx Fire tPLGcxMIngU (Hindi) | 4.41M | 58.7 | ~198 Hindi words¹ | ~203¹ | n/a | n/a | n/a | 4 | 14.68 | 48.9 | **0 captions** | 19.25 | +8.0 | 140 Hz | -13.5 / 5.7 | 0.41 / 0.33 |
| **F** FrameFoundry 6ZaqPGhIjHA | 108K | 36.0 | 117 | 195 | 23.2 | 8.8 | 1/1 | 12 | 2.25 | 57.8 | 42 (2.79, 0.75) | 7.23 | +12.9 | 133 Hz | -16.2 / 3.0 | 0.30 / 0.55 |
| **O** Oak Light 4Khuu-YfoMY | 85K | 42.2 | 127 | 181 | 9.0 | 2.3 | 1/1 | 11 | 2.11 | 80.7 | 39 (2.59, **0.66**) | 2.61 | +9.8 | 123 Hz | -14.1 / 1.5 | 0.46 / 0.42 |
| **G** Auf dem Papier G2GPaNUsroY (German, 2D) | 219K | 65.9 | ~116² | ~106² | n/a | n/a | n/a | 26 | 0.75 | 82.2 | 115 (**1.01**, **0.47**) | 7.28 | +17.2 | 143 Hz | -14.3 / 2.4 | 0.14 / 0.81 |
| control: Dunia Adivasi -nSadtWNy_k (re-upload of Z) | 277K | 25.8 | (Indonesian) | | | | | 5 | 2.15 | 59.4 | captions blurred out | 6.2 | +21.1 | 193 Hz | -8.4 / 1.2 | 0.23 / 0.45 |
| *genre target (PLAYBOOK §1 / §2 niche)* | | 30 / 84 | 80 | 166 / 179 | 16 / 9 | 7.2 / 3.2 | | 0 | | 30 | 2.3 w, 0.78 | 7.4 | +17 | 170 / 131 | -9..-12 | 0.45 / 0.33 |

¹ from YouTube's Hindi auto-captions (`subs/tPLGcxMIngU.hi-orig.vtt`); Parakeet is English-only so its word stats for V, G and the control are invalid and not shown.
² from OCR'd one-word captions (115 cards × 1.01 w/card); approximate.
Voice starts at 0.0–0.24 s in all six (measured). Music bed by the playbook rule (bed active >70 % AND tonal persistence >0.35): **none of the six**;
O is the most tonal (0.22) and YouTube's ASR tags V with "[संगीत]" (music) throughout, so V likely has a soft music bed that our rule misses (*inferred*).

Context (measured from the @zackdfilms Shorts tab, 4,296 videos): Zack's sprinkler Short is his **rank 3,939 / 4,296 (bottom 8 %)**;
channel median 14M, median of the 100 Shorts around it in upload order 9.15M. The topic is proven to travel (two videos >4M) but the
best-known version under-performed its channel. Why is *inferred*: no hook, no flip, no "you", no number (see Z below).

---

## Z. Zack D. Films — "How Fire Sprinklers Actually Work 🤔" (5,192,799 views, 21.7 s, 2026-07-20)
https://www.youtube.com/shorts/5OKnVNMItsM

**Transcript (Parakeet):** "When the heat reaches the sprinkler, it warms a tiny glass bulb inside, which is sealed with liquid. And as the
temperature rises, the liquid expands until the pressure shatters the bulb. This releases the seal, and water sprays out of that one head,
while every other sprinkler in the building stays sealed, unless the fire keeps growing."

**Hook:** "When the heat reaches the sprinkler…" with frame 0 = a fire burning under a ceiling sprinkler, camera looking up (situation already in
progress). No "you", no question, no belief to flip.

**Beats:**
| t (s) | words | picture |
|---|---|---|
| 0–1.5 | When the heat reaches | worm's-eye view of an office ceiling grid, flames under one head; push-in |
| 1.5–3.5 | the sprinkler, it warms a tiny | sprinkler close-up; bulb glows yellow (object highlight, not text) |
| 3.5–6 | glass bulb inside, which is sealed with liquid | cut-away of the head: water in the pipe (with bubbles), seal glows green, bulb outlined yellow; bulb drawn **100 % full of red liquid** |
| 6–7.5 | And as the temperature rises | pull back: thermometer icon + big red up-arrow beside the head, fire below |
| 7.5–9.9 | the liquid expands until the pressure | macro cut-away of bulb; yellow outward arrows; crack lines appear |
| 9.9 (hard cut) –11 | shatters the bulb | medium cut-away: bulb bursts into red shards |
| 11.5–12.5 | This releases the seal | macro from below: gold seal/cap falls, water bulges out of the orifice |
| 12.5–16 | and water sprays out of that one head | spray cone from ceiling onto the fire |
| 16–18.5 | while every other sprinkler in the building stays sealed | wide office (cubicles): one head spraying, neighbours highlighted yellow; cut-away of a neighbour, its bulb glows **green** and intact |
| 19–21.7 | unless the fire keeps growing | fire floods the office, more heads spray |

**Mechanism shown:** bulb ✔ (great cut-away), liquid ✔, bubble ✘ (absent), shatter ✔, cap/seal ✔ (best cap shot of all refs), water already in pipe ✔ (shown, not said),
deflector ✘ (spray just appears), spray ✔, "only one head" ✔ (wide shot + neighbour cut-away).
**Wrong / unclear:**
- No bubble: the bulb is drawn completely full, so "expands until pressure shatters" has no visible mechanism (*check FACTS*: real bulbs carry a small vapour/air bubble).
- No temperature number, no smoke-vs-heat contrast, no "why at the ceiling".
- Deflector never shown — water goes from orifice to cone with nothing in between.
- The neighbour's bulb is green while the hot one is red (*inferred*: a highlight colour, but it reads as a different bulb rating).
- The last 2.5 s show the whole office on fire with many heads spraying, so the final image is the movie myth the script just denied. No loop.
- Script: 0 "but", 0 "you", 19.3 words/sentence, FK 9.0 (all worse than the genre median).
**Craft numbers worth copying:** 1 hard cut in 21.7 s, camera still 30 %, SFX 8.75/10 s, captions 2.45 w/card at 75 % height, -9.8 LUFS.

Control: **Dunia Adivasi -nSadtWNy_k (277K)** is these same frames (ZACK D FILMS watermark visible, captions blurred), new Indonesian voice
and an end card. It confirms the visuals carry the video without English narration.

---

## V. VariEx Fire — "Sirf 30 Second Mein Jaaniye Fire Sprinkler Ka Sach" (4,407,142 views, 58.7 s, Hindi, 2026-08-04)
https://www.youtube.com/shorts/tPLGcxMIngU

**Transcript (YouTube Hindi auto-captions; English translation is mine, *inferred*):** "Whenever a fire starts in a building, the sprinklers on the
ceiling start raining water by themselves. **But they have no electronic sensor or camera, so how do they know there is a fire?** The mastermind
of the whole system is this little glass bulb. Inside is a special red liquid, and at the very top a small air bubble. As soon as the fire's
heat reaches up, the red liquid warms and expands. The expanding liquid squeezes the air bubble until it vanishes completely. As soon as the
temperature reaches about 68 °C, the liquid's pressure rises so much that the glass bulb breaks with a small bang. The moment the bulb breaks,
the seal holding back the water drops, and the high-pressure water in the pipe rushes down with full force. But the water doesn't fall as a
straight stream. Hitting this special deflector plate below, it spreads out all around like an umbrella, so the fire [is controlled quickly]…"

**Hook:** situation + a sharp question at ~5–9 s ("no sensor, no camera — so how does it know?"). Frame 0: a brass sprinkler, flames rising into frame.

**Beats (cuts measured at 20.0, 29.9, 38.8, 48.8 s; ~10 s clip lengths suggest AI video generation, *inferred*):**
| t (s) | picture |
|---|---|
| 0–5 | brass pendent sprinkler, stylised flames rise from below |
| 5–10 | slow push-in to the red bulb in the flames |
| 10–20 | bulb macro; blue water visible above it |
| 20–30 | extreme macro inside the liquid: the bubble at the top, then a droplet-like bubble shrinking in hot red liquid with flame reflections |
| 30–33 | a **different, round, orange** bulb cracks with star-shaped fractures |
| 33–38 | glass explodes into shards and orange droplets; a grey plug floats away with meaningless dimension callouts ("0.898") |
| 38–40 | a **different** brass sprinkler (with a red plug) |
| 40–48 | a straight water column falls on a blueprint-grid background |
| 48–55 | the column hits the deflector; splash; deflector macro |
| 55–58.7 | umbrella-shaped spray from the head |

**Mechanism shown:** bulb ✔, liquid ✔, bubble ✔ (most screen time of any ref, but abstract), shatter ✔ (spectacular), cap ✔ (floating, out of context),
deflector ✔ (best deflector beat of all refs), spray ✔ (umbrella), "only one" ✘.
**Wrong / unclear:** the bulb changes shape and colour between shots and the sprinkler model changes (*inferred*); the bubble is shown as a free droplet
inside the liquid rather than a gap at the top of the bulb; dimension labels are nonsense; no room, no neighbour sprinklers, nothing about
smoke; 8 s of a lone water column with no context. **No captions at all.** Loudness -13.5 LUFS with LRA 5.7 (the most dynamic of the set);
SFX onsets 19.25/10 s (busiest bed).
**Takeaway:** a gorgeous macro "inside the bulb" world plus one clear question pulled 4.4M with no captions. The audience will reward
macro spectacle of the bubble → shatter → deflector chain.

---

## F. FrameFoundry — "How Do Fire Sprinklers Know There's a Fire? 🤔" (108,480 views, 36.0 s, 2026-11-15)
https://www.youtube.com/shorts/6ZaqPGhIjHA

**Transcript (Parakeet):** "When a fire starts in your office, the only thing holding back the water in the ceiling is this tiny glass bulb full of
liquid. But smoke can't set it off, and unlike in the movies, the sprinklers around it stay dry because each one only opens when its own bulb
gets hot. As soon as the fire heats the bulb to about 155 degrees Fahrenheit, the liquid inside swells and squeezes its tiny bubble until the
glass shatters. Then the water blasts the plug out of the way and slams into this metal plate, which spreads it into a wide spray. So only the
sprinkler above the fire opens, soaking the flames right where they started."

**Hook:** "When a fire starts in your office…" + "the only thing holding back the water is this tiny glass bulb" (a stakes line). "But" at 6.9 s.
**Beats (12 hard cuts, measured at 1.7, 4.1, 6.9, 8.7, 12.2, 15.5, 17.1, 19.7, 23.0, 24.6, 28.6, 30.8 s):**
| t (s) | picture |
|---|---|
| 0–1.7 | brass sprinkler, looking up; blurred flame below |
| 1.7–4.1 | cross-section: blue water in a T-pipe running down to the head |
| 4.1–6.9 | macro of the red bulb in the gold frame |
| 6.9–8.7 | dark smoke swirls around the head ("smoke can't set it off") |
| 8.7–12.2 | wide white ceiling plane with tiny heads, small flame on a teal floor ("unlike the movies… stay dry") |
| 12.2–15.5 | candle flame, embers rising toward the ceiling |
| 15.5–19.7 | head lit orange; bulb macro "155 °F" |
| 19.7–23.0 | macro of the bulb tip: a clear gas gap (the bubble) gets filled as the red liquid rises |
| 23.0–24.6 | glass shatters (medium) |
| 24.6–28.6 | cross-section: blue water pushes the plug out; water column hits the plate |
| 28.6–36 | wide spray from the ceiling over the flame |

**Mechanism shown:** bulb ✔, liquid ✔, bubble ✔ (clearest, but small), shatter ✔ (brief), plug ✔ (diagram), water in pipe ✔ (diagram), deflector ≈ (white blur),
spray ✔, smoke ✔, "only one" ≈ (neighbours are specks on a wide white plane, *inferred* unreadable on a phone).
**Wrong / unclear:** "your office" is said but the world is a teal void with one ceiling plane (no office); 12 hard cuts break the single-world rule;
the bubble beat sits at 20–23 s, too late and too small; 195 wpm with 23 words/sentence is a rush; bed active only 40 % (dead gaps); -16.2 LUFS (quiet).

---

## O. Oak Light — "Movies Get Fire Sprinklers Wrong" (84,766 views, 42.2 s, 2026-10-17)
https://www.youtube.com/shorts/4Khuu-YfoMY

**Transcript (Parakeet):** "In movies, one match sets off every sprinkler in the room. Real ones don't, they can't even smell smoke. So how do they
know? A tiny glass bulb holds each one shut. Inside is a liquid with one small bubble. Heat makes the liquid swell, the bubble shrinks and
vanishes. Now the liquid has nowhere to go, the glass bursts. The plug drops out, and water that was already in the pipe hits a toothed plate
that spreads it wide. But the sprinkler next to it stays shut. Its bubble is still there. In most fires that set one off, it's the only one
that opens. And the color is a code. Red bursts at about 68 degrees Celsius. Next time you're in a hotel look up."

**Hook:** myth stated AND shown as true (0–4.5 s: one match, every head sprays), then flipped ("Real ones don't") at 3.6 s — the only ref that does
the playbook's "show the wrong belief, then flip" move. Frame 0 is static for 1.8 s (first visual change measured at 1.8 s).
**Beats (11 hard cuts at 4.5, 6.5, 10.1, 13.0, 16.8, 21.1, 26.5, 30.7, 32.5, 34.6, 39.3 s):**
| t (s) | picture |
|---|---|
| 0–2 | tabletop miniature: red pipe with three brass heads; a hand holds a lit match under the first |
| 2–4.5 | all heads spray (the myth, shown) |
| 4.5–6.5 | reset; smoke puffs around a head, match below ("can't even smell smoke") |
| 6.5–10 | low angle on head → bulb close-up |
| 10–13 | bulb macro "one small bubble" — the bubble is a tiny bright dot at the top that reads as a specular highlight (*inferred* from frame at 12.0 s) |
| 13–19.5 | match flame beside the bulb; "bubble shrinks and vanishes"; "nowhere to go" |
| 19.5–21 | glass bursts into shards |
| 21–26.5 | plug drops, water column, spray off the toothed deflector |
| 26.5–30.7 | neighbour head stays shut; neighbour bulb close-up with a big clear bubble (readable) |
| 30.7–32.5 | row: one head spraying, others dry |
| 32.5–34.6 | **cut to a clay-style cartoon man** smiling ("it's the only one that opens") |
| 34.6–39.3 | row of coloured bulbs on the table (orange, red, yellow, green, blue…); "Red bursts at about 68 °C" |
| 39.3–42.2 | back to the pipe row with spray: "Next time you're in a hotel look up" (echoes frame 0's framing) |

**Mechanism shown:** bulb ✔, liquid ✔, bubble ✔ (weak on the hot bulb, strong on the neighbour), shatter ✔, plug ✔, water already in pipe ✔ (said),
deflector ✔ ("toothed plate"), spray ✔, smoke ✔, "only one" ✔✔ (neighbour bubble as proof — the best idea in the set), colour code ✔, loop ≈.
**Wrong / unclear:** the hot bulb's bubble is not legible, so "shrinks and vanishes" is heard, not seen; the cartoon character insert breaks the
world; camera still 80.7 % (static), SFX 2.61/10 s (sparse), captions at 66 % height; "In most fires that set one off, it's the only one"
is a statistic (*check FACTS*). Script craft is the best of the set (FK 2.3, 9 words/sentence, myth→flip, a callback-ish end).

---

## G. Auf dem Papier — "Meist geht nur ein Sprinkler an" (218,569 views, 65.9 s, German, flat 2D, 2026-11-21)
https://www.youtube.com/shorts/G2GPaNUsroY

**Transcript (rebuilt from OCR of the one-word captions; English translation is mine, *inferred*):** "In a fire usually only one sprinkler goes
off. The whole ceiling at once only happens in films. Really, every sprinkler has its own little glass vial and decides entirely on its own.
The cinema lied to me! Smoke leaves the head completely cold; it waits for heat, and only at 68 degrees does its red glass burst. Behind it the
water has been waiting the whole time, under pressure in the pipe right above you while you stand at the DIY-store checkout. In the cold
underground car park where you park in winter, compressed air waits instead, so nothing freezes. When the glass bursts, the pressure shoots the
plug out, and only this one head rains; its neighbours hang dry beside it. One head alone pours about half a bathtub per minute, and that is
usually enough. At the same time the flowing water drives a bell on the outside wall, with no electricity at all. I love this bell. It rings
until the fire brigade closes the valve downstairs, because a head does not stop by itself. Afterwards someone unscrews exactly this one head,
screws in a new one, and the system is armed again. So the soaking-wet film hero was really just standing under the wrong [head, because —]"
(the last caption is "DENN" ("because"), which runs into the opening line, so the video loops. The final frame redraws the opening photo's
composition in 2D, with the same elbow pipe and head in the same place. Checked by eye in `peek/zoom/g_loop.jpg`.)

**Mechanism shown:** bulb ✔ (diagram), bubble ✘, shatter ✔ (red shards), water under pressure ✔ (cut-away + people below), plug ✔, deflector ≈, spray ✔,
"only one" ✔, plus things no 3D ref covers: dry-pipe in cold garages, ~half a bathtub per minute, the water-motor alarm gong, the brigade
closing the valve, the head being replaced (*all check FACTS*).
**Craft:** 26 hard cuts, 1 word per caption at 47 % height (centre), visual change every 0.75 s, luma 0.81 (white paper look). Not our style,
but its structure (myth → mechanism → consequences the viewer never thought about → loop) is the most complete.

---

## What everybody misses or muddles (our opportunity)

Evidence-based gaps (each from the beat tables above):
1. **The bubble is the whole trick and nobody makes it legible on a phone.** Z omits it; O shows it as a dot on the hot bulb; F shows it for ~3 s
   at 20 s; V shows it beautifully but as a free droplet, not as the gap at the top of the bulb. A large, clean macro of the bubble shrinking to
   nothing, then the snap, is unclaimed. (Why the bubble sets the temperature and what fills it: *check FACTS*.)
2. **Nobody shows heat travelling.** Z uses a thermometer icon and an up-arrow; F uses rising embers; nobody shows the hot plume rising and
   spreading along the ceiling to the nearest head (and thinning out before it reaches the next one) — which is the physical reason only one
   opens. (*check FACTS* on ceiling jet.)
3. **Nobody shows the bulb as a strut holding back pressure.** Z shows the seal and water above it; no ref shows that the tiny glass is
   squeezed between the cap and the frame against the pipe pressure, which is why the cap leaves the instant it breaks. (*check FACTS*.)
4. **The deflector is under-served in 3D.** Only V (AI, out of context) gives it a real beat; Z skips it, F blurs it, O names it in passing.
5. **"Only one goes off" is said by all, proven by one.** O's neighbour-still-has-its-bubble shot is the single best proof; Z's ending undoes its own
   point by showing many heads spraying.
6. **One continuous world + camera.** Every ref cuts: Z 1, V 4, O 11, F 12, G 26 hard cuts. Z is closest; nobody follows one unbroken path
   flame → plume → ceiling → bulb → bubble → snap → cap → deflector → spray → neighbour.
7. **Script engine:** only O uses the myth-shown-then-flipped hook (but its views are low; channel size likely dominates, *inferred*). Z has no
   "but"/"you" and sits in Zack's bottom 8 %. V proves the "no sensor, no camera, no electricity — so how does it know?" question works at scale.

Suggested angle (*inferred* from the gaps; for the script step, not decided here):
"Hollywood myth shown as true → flip ('Real ones can't smell smoke. There's no sensor, no wire, no battery.') → one continuous dive from the flame up
the plume into the bulb → the bubble shrinks to nothing → snap → cap flies → deflector → umbrella → pull back: the neighbour's bubble is still
there → loop to frame 0." Keep Z's craft numbers (≈1 hard cut, ~30 % still, ~8–9 SFX onsets/10 s, 2.4 w/card at ~0.75–0.78 height, -10 LUFS)
and O's script register (FK ≈ 2–3, ~9 words/sentence). Facts to verify first: bubble role, 68 °C red / 57 °C orange etc., "usually only one
head opens" statistic, flow per head, ceiling-jet physics.

## Files
- Measured data: `data/<id>/{metrics.json, measured.json, words.json, transcript.txt, sheet.jpg, open.jpg, ocr.jsonl}`
- Videos: `videos/<id>.mp4` (also bs60ssf9DWU, AMNv7EOcFg4 downloaded, not measured)
- Hindi auto-captions: `subs/tPLGcxMIngU.hi-orig.vtt`
- Detail frames used above: `peek/zoom/zack_trip.jpg` (Z at 4.6/9.0/12.2 s), `peek/zoom/oak_ff.jpg` (O at 12.0/15.6/29.5 s, F at 21.0/22.4/27.5 s)
