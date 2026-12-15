# Script judge (second, independent): script_v2.md ("France's fake Paris")
Judge: independent script judge #2 (brief: agents/script_judge.md), 2026-12-09. I formed and wrote down my scores before reading judge_v1.md.
Inputs: PLAYBOOK §1/2/3/7, GENRE_STATS.md, TOP30.md, FACTS.md, CHECKPOINT.md (novelty re-check: CLEAR). REFS.md does not exist yet,
so the craft refs come from refs/data/*/measured.json + transcript.txt (word@time) for six Zack war/history Shorts.
Code: /tmp/fpjudge/m.py. It uses the same tokenizer and syllable heuristic as docs/tools/measure2.py, so it compares like for like with the refs.
Spoken count expands "1918" to "nineteen eighteen". Times = words before the phrase / 172 wpm. The refs' wpm already includes their sentence pauses.
(Note: m.py overwrote judge_v1's file of the same name in /tmp/fpjudge. It was a temp file, and judge_v1's numbers live in judge_v1.md.)

## 1. Measurements

### Candidate v2 (narration = "Full text:")
| metric | v2 | compare to |
|---|---|---|
| words | 108 (tool, digits dropped) / **110 spoken** | top-30 median 80 [72-89], max 123. War refs 67-110 (median 84) |
| est. duration @172 wpm | **38.4 s** | top-30 median 30.2 s [26.8-32.5]. PLAYBOOK §7 Zack band 25-35 s. War refs 24.6-38.4 s |
| sentences | 9 | war refs 4-7 |
| words/sentence mean / max | **12.2 / 20** (17,16,9,10,14,11,8,5,20) | top-30 16.4 [14.4-17.8]. Niche 9. War refs 13.4-20.0 |
| FK grade | **5.8** (tool) / 6.1 (spoken) | top-30 7.25 [6.2-8.4]. War refs 6.0-8.9. Niche 3.2 |
| "but" per 100 w | **1.82** (at 8.4 s, 26.9 s) | top-30 1.1, niche 1.6. Blank Round "but" at 8.40 s, Tootsie at 10.56 s |
| "so" per 100 w | 1.82 (3.1 s purpose "so"; 11.5 s consequence "So") | top-30 0.4, niche 1.7 |
| "you" | 0.91/100 w (only "You see,") | top-30 3.35. War refs 0-1.2, all situation openers, 0/6 "If you" |
| hook situation | 0.0 s. Absurd claim "second Paris" lands at 2.4 s, jeopardy "hit the wrong one" at ~4.5 s | voice at frame 0. Blank Round claim "isn't real" at 4.8 s |
| "But" flip | **8.4 s** ("…went dark, but pilots still hunted…") | group A 5-9 s |
| core reveal (the fix) | 11.5 s ("So…an engineer started faking them") | Tootsie "You see…codename" 5.2 s |
| mechanism ladder | roofs 14.7 s, train 18.1 s, dimmed (twist 1) 23.0 s | new picture every 3-5 s |
| twist 2 ("But…after the last raid / No bomber…") | 26.9 s / 29.7 s (70% / 77%) | |
| payoff (Eiffel, quarter million) | starts at 31.4 s (82%). "real Paris" 34.5 s, "Eiffel Tower" ~37.7 s (98%) | Zack holds the answer to >= 84% |
| sentence gaps (s) | 5.9, 5.6, 3.1, 3.5, 4.9, 3.8, 2.8, 1.8, 7.0 (mean 4.3) | top-30 visual change every 3.73 s |
| pictures | 9 sentences, 9 picture rows | one per sentence (ok) |
| callback | "second Paris" (2.4 s) to "**real** Paris" (34.5 s). The visual loop to the frame-0 night aerial is planned | 19/30 loop |
| CTA | none | 1/30 |

### War/history craft refs (refs/data, measured.json + transcript)
| ref | views | words | last word s | wpm | w/sent | FK | first "but" |
|---|---|---|---|---|---|---|---|
| Blank Round wUWuhmvibfs | 139M | 80 | 26.9 | 178.5 | 20.0 | 7.1 | 8.40 s |
| Tootsie Rolls dOn3rgeW1Jg | 125M | 101 | 35.3 | 171.8 | 16.8 | 8.9 | 10.56 s |
| Cartridge Traps kAW-bU01R3I | 99M | 67 | 24.6 | 163.3 | 16.8 | 7.0 | none |
| Footprints b_91iefwRy4 | 47M | 67 | 25.1 | 160.2 | 13.4 | 7.8 | none |
| Trojan Horse QlxA4p88dNc | 30M | 88 | 34.7 | 152.0 | 14.7 | 7.0 | none |
| Sound cones jJZuwels7U0 | 13M | 110 | 38.4 | 171.8 | 15.7 | 6.0 | 32.48 s |
v2 matches the **longest and lowest-viewed** ref (110 w / 38.4 s, 13M). The three 99-139M refs are 67-101 w / 24.6-35.3 s.

## 2. Grades (1-10, vs measured refs)
| # | criterion | score | why (numbers) |
|---|---|---|---|
| 1 | Hook | **8** | Voice at frame 0. Sentence 1 (17 w, top-30 median 16.4) states an absurd claim plus jeopardy ("second Paris… hit the wrong one"), which opens a strong curiosity gap: how do you fake a city? Frame 0 shows the wrong belief (a bomber over the decoy) as true, and L8 flips it. That is the PLAYBOOK §1 device. Minus: it opens on a date ("In 1918,"). 0/30 top-30 and 0/6 war refs open with a date. All six open on a concrete noun or action, which puts the key noun ("second Paris") at 2.4 s instead of ~1.4 s. |
| 2 | Flip/escalation cadence | **8** | "but" at 8.4 s sits in the 5-9 s band, and matches Blank Round's 8.40 s almost exactly. but/so are 1.82/100 w each (niche 1.6/1.7, Tootsie 2.0 "but"). The "But → So" cycle is at 8.4 → 11.5 s. The ladder escalates roofs → moving train → "trying to hide" (the cleverest trick last), then twist, then irony. Weak spot: 14.7-26.9 s (12 s) is a list joined by "And", with no turn word. The cleverest fact (FACTS §7 twist 1, dimmed on purpose) arrives as an afterthought ("And…"). |
| 3 | Clarity | **7** | FK 5.8 and 12.2 w/sent mean (max 20) are in band, with one picture per sentence and concrete, showable nouns (bomber, canvas roofs, patch of light, track, bulbs, tower). First-time-viewer problems: (a) "an engineer" (11.5 s) is never **shown**. No picture row contains a person, yet the payoff depends on "**the same man**" 20 s later. Without a recurring figure the irony is heard, not seen. (b) "Factory roofs were canvas" reads as if real factories had canvas roofs. The word "fake" is not in the mechanism ladder until "fake track". (c) "But **it** was finished": after three sentences about parts, "it" (the whole decoy) and "the last raid" (raids are never named) are vague, and the picture "sky empties" does not show *lateness*. |
| 4 | Length & pace | **7** | 110 spoken w / 38.4 s at 172 wpm. That is above top-30 p75 (89 w / 32.5 s), outside PLAYBOOK §7's Zack band (25-35 s), and equal to the 13M ref, the weakest of the six. The upper end is defensible, because the story stacks three payoffs like Tootsie (101 w / 35.3 s, 125M). Target that analog: <= ~36 s. |
| 5 | Payoff | **8** | Twist 2 at 70-77%, and the payoff runs 82-100%, ending on the biggest number + landmark (Zack >= 84%). There is a verbal callback ("second Paris" → "real Paris") and a visual loop to the frame-0 aerial, with no CTA. Bright Paris at the end → dark Paris at frame 0 loops cleanly. Risk: "No bomber ever saw it" deflates. The Eiffel line rescues it only if "the same man" is visually the same man (see Clarity). |
| 6 | Accuracy | **9** | Every line maps to FACTS at high or med: 2.4-2.6 and §5 ("started building", so no myth), 1.8/1.10 (med: navigation by lights, blackout), 2.6 (18-20 km), 4.1-4.2 (Jacopozzi, an electrical engineer, designed it), §3.1, §3.6 (2 km), 1.11/§3.2 (high), 2.9 (med-high), 2.10 (high), 4.4-4.5 (1925 = 1918 + 7; ≈250k). No legend is stated, and no "first to light the tower" (4.7). Nits: "finished" vs 2.6 "signals still under construction" (the source word is "ready"), and "sliding" vs §3.6 "step by step". |
| 7 | Originality | **9** | Novelty re-check CLEAR (CHECKPOINT: 4 phrasings, Zack none, max 148K long-form segment). It avoids the stock "France built a fake Paris to trick bombers" wording, and the dim-light + Jacopozzi/Eiffel irony angle is absent from the coverage cited in FACTS. It borrows only genre idiom: "You see, …, but…" mirrors Blank Round's line-2 *structure*, not any script's text, on a different subject. |

## 3. Line edits (for every score < 8)

### Clarity (7 → 8+)
- **Picture L3 + L9 (the key fix):** put Jacopozzi on screen. L3: a period-suited man (bowler or trilby, moustache) at the decoy site flicks a lamp switch or unrolls a plan, as the camera glides past him into the trusses. L9: the **same figure**, same costume, small in the foreground, looking up at the blazing tower. That makes "the same man" visible with sound off. Still-frame gate: the stranger must say "same guy".
- **L4:** "Factory roofs were canvas…" → "**Fake** factory roofs were canvas, glowing from underneath like dirty glass." (+1 w; fakeness is now explicit at 14.7 s.)
- **L7:** "But it was finished after the last raid." → "But it was **only ready** after the last raid." (Clearer lateness. It also matches FACTS 2.9/2.6 wording.)
  - Picture L7: show the lateness. **The last bomber turns for home as the decoy lights switch on behind it**, then the sky stays empty. This replaces "sky empties", which shows nothing late.

### Length & pace (7 → 8)
- **L2:** "You see, at night Paris went dark, but pilots still hunted for any lights left on." → "You see, Paris went dark at night, but pilots still hunted for lights." (-3 w; "but" still 8.4 s)
- **L5:** "A train was a patch of light, sliding along two kilometers of fake track." → "A train was a patch of light, **stepping** along two kilometers of track." (-1 w. "stepping" = §3.6 "step by step" and matches the picture row. "fake" is now carried by L4.)
- **L9:** "…lit up the real Paris, with…" → "…lit the real Paris, with…" (-1 w)
- Measured result with the Clarity edits applied (the text below): **107 spoken w, 9 sentences, mean 11.9 / max 19 w, FK 5.6, but 1.87/100 (8.4 s, 25.8 s), so 1.87/100, payoff from 30.7 s (82%), "real Paris" 33.5 s, Eiffel 36.6 s; 37.3 s at 172 wpm.**
- **Pace:** set atempo to **~177 wpm**, the Blank Round pace (178.5 wpm, 139M), which is inside the war refs' 152-178.5. That gives 107 w ≈ **36.3 s**, about Tootsie's 35.3 s. Otherwise the narration stays above the §7 band. Do not cut a beat to get there. Every remaining sentence carries one picture/fact.

### Optional (scores already 8, cheap upgrades)
- **Hook:** "In 1918, France started building a second Paris…" → "France started building a second Paris **in 1918**, so German bombers would hit the wrong one." (0 w; "second Paris" moves from 2.4 s to ~1.4 s, and the line opens on a noun like 6/6 war refs.)
- **Flip:** make twist 1 a felt flip instead of a list item: "And the lights were dimmed…" → "But they were dimmed, like a city trying to hide." This makes 3 "but" (2.8/100 w, above Tootsie's 2.0), so only do it if the line before ends on brightness. Do not say "every light": §3.2 says one of the two lamp rows was the dimmed row.

### Proposed v3 narration (measured: 107 spoken w, 37.3 s @172 / ~36.3 s @177)
In 1918, France started building a second Paris, so German bombers would hit the wrong one. You see, Paris went dark at night, but pilots still hunted for lights. So twenty kilometers away, an engineer started faking them. Fake factory roofs were canvas, glowing from underneath like dirty glass. A train was a patch of light, stepping along two kilometers of track. And the lights were dimmed, like a city trying to hide. But it was only ready after the last raid. No bomber ever saw it. Seven years later, the same man lit the real Paris, with a quarter million bulbs on the Eiffel Tower.

## 4. Check against judge_v1 (read after scoring)
v2 is judge_v1's proposed narration, word for word. Every v1 concern is resolved: "but" moved from 35.2 s to 8.4 s; the triple "so" is gone; the river-bend set-up was dropped; 139 → 110 w; the "real Paris" callback was added. Where we differ: judge_v1 capped length at <= 110 w / 38.4 s, using the longest war ref as the ceiling. I grade against the top-30 p75 and PLAYBOOK §7 (25-35 s) and the best stacked-twist analog (Tootsie 35.3 s), so I ask for -3 w + ~177 wpm. Judge_v1 did not flag the new issue I raise: an **unseen engineer** set against the "same man" payoff. That is the most important remaining fix, and it is mostly a picture-table change.

VERDICT: REVISE
(Two scores at 7: Clarity and Length. Both fixes are small: show the engineer at L3/L9, add "Fake" and "only ready", trim 3-5 words, set atempo ~177 wpm. Resubmitting with these changes should pass.)
