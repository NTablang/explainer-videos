# Script judge v2: Männergarten (script/script_v2.md)

Independent script judge, 2026-12-13. Measured with `script/judge_v2_measure.py`. This is v1's script with only the
"Full text" header parser generalised; it uses the same regex word/sentence/syllable method as `measure2.py`.
Raw output: `script/judge_v2_measured.json`. Comparators: top-30 (PLAYBOOK §1, GENRE_STATS) and this round's refs
(`refs/REFS.md`, now written: all-9 and core-6 medians). The planned line-1 glitch (GAGS.md: feet slide, played straight) is
house style (§0b) and is not graded as an error.

## Previous round (judge_v1) items
| item | status |
|---|---|
| 1. L4: "velvet rope" first, pictures in story order | **FIXED**: "Then, behind a velvet rope, he watched…". The rope now lands at ~16.7 s, on the unhook, instead of 20.3 s |
| 2. L5: "the six pairs" → "her six pairs" | **FIXED** |
| A (optional). L6 "And the woman…" → "But the woman…", with her shown earlier as an ordinary barmaid | NOT APPLIED. Still optional, see below |
| B (optional). L1 "while they went shopping" → "while they shopped" | **FIXED** (-1 word) |
| Header word count | **FIXED**: 89 by whitespace tokens, which matches the header. It is 90 by the regex method, because "pick-up" counts as 2. The header's "~88 words" in line 2 is stale; nit |

## Measurements (v2)
| metric | script v2 | top-30 median [IQR] | refs all-9 / core-6 median |
|---|---|---|---|
| words (regex / whitespace) | **90 / 89** | 80.5 [72-89] | 89 / 85.5 |
| duration @166 / @170 / @158 wpm | **32.5 / 31.8 / 34.2 s** | 30.2 s [26.8-32.5] | 34.3 / 33.4 s |
| sentences | 6 | ~5-7 | 6 / 6 |
| words per sentence, mean / max | **15.0 / 19** (17, 17, 11, 19, 11, 15) | 16.4 [14.4-17.8] | 16.4 / 14.45 |
| FK grade | **5.6** (per sentence 6.3, 5.6, 1.6, 7.3, 4.8, 7.6) | 7.25 | 6.9 / 6.25 |
| "but" / "so" per 100 w | **1.1 / 0.0** | 1.1 / 0.4 | 0-2 but, 0-2 so per ref |
| "you" per 100 w | **0.0** | 3.35 | 0 in 4 of the 6 core refs |
| CTA | **none** (0 regex hits) | 1/30 | 0/9 |

Landing times at 166 wpm (+0.08 s voice-on), with the share of words spoken (@158 wpm in brackets):
| beat | t (s) | % |
|---|---|---|
| hook situation, "drop off their husbands" | 2.25 (2.36) | 7 |
| "like kids at daycare" | 3.69 (3.88) | 11 |
| "But" flip, "But it was real" | **6.22** (6.54) | 19 |
| core mechanism, "like a coat check" | 10.92 (11.47) | 33 |
| sticker, lunch, beers | 12.37 (12.99) | 38 |
| "behind a velvet rope" | **16.71** (17.55) | 51 |
| "six pairs of shoes" line | 23.21 (24.38) | 71 |
| twist, "trained childcare assistant" | **29.72** (31.22) | 91 |
| last words, "a husband cried" | 31.53 (33.12) | 97 |
Sentence starts @166: 0.08, 6.22, 12.37, 16.35, 23.21, 27.19 s. Something new arrives every 4.0-6.9 s; the refs' median
change interval is 5.39 s.

Pictures per sentence: L1 1 (the handover), L2 2-3 (note, ticket "17", coat rack), L3 3 (sticker, plate, beers), L4 5 (rope,
TV, cards, RC car, clock; now in spoken order), L5 1 (shoe tower over oblivious Klaus), L6 1 (minder comforts husband → pull-out
to the frame-0 door). The callback is thematic ("cried" pays off "like kids at daycare"), not verbal. The picture loops to the frame-0
doorway.

## Grades
**1 Hook: 8.** Voice and situation start at word 1. The absurd claim lands at 2.25 s (7%) and the daycare comparison at 3.7 s.
Frame 0 shows the handover already in progress, which is the top-30 rule. The curiosity gap is "how would that even work?". There
is no "you" (0 vs top-30 3.35/100), but 4 of the 6 core refs and both new odd-business refs (Carts, Flooded) open in the third person.

**2 Flip and escalation: 8.** "But" lands at 6.22 s, inside the measured 5-9 s window, at 1.1/100 w, which is exactly the top-30
density. The kindergarten ladder escalates: daycare → coat-check receipt → sticker/lunch/beers → velvet-rope playroom →
pick-up at six → shoes → trained childcare assistant. It stays at 8, not 9, for the same two reasons as v1:
- "But it was real" flips a belief that is implied, never stated.
- The twist opens with "And", where the refs' late twists use a second "But" at 74-83% (water torture, grilled ice).

**3 Clarity: 8 (v1: 7).** FK 5.6 (≤ 8, and under the top-30 7.25 and the refs' 6.9). Words per sentence 15.0, inside the IQR. Every
noun can be shown. Both v1 defects are fixed:
- the VO says "velvet rope" at 16.7 s, as the minder unhooks it
- "her six pairs" now has a referent

What remains is density: L4 holds 5 pictures in 19 words (~6.9 s), which is 1.4 s per picture. That is workable only because they
are now in spoken order. The storyboard must hold each one on its stressed noun (PLAYBOOK rules 11-12), and the clock sweep
must land on "six".

**4 Length: 8.** 90 words → 32.5 s at 166 wpm and 31.8 s at 170 wpm. That is inside the 28-33 s band and the script's own
31-33 s target. It is 1 word over the top-30 words IQR (89), level with the refs' all-9 median (89), and well under the 100-word
line (lesson 18). Risk: Dylan is set to speech_rate -20. At the refs' median of 158.8 wpm the script runs 34.2 s. Measure the
take's wpm before locking; if it is under ~163 wpm, cut L4's "Then," (-1). Never cut the "But".

**5 Payoff: 8.** The twist lands at 29.7 s (91%) and the last word at 97%. That is inside the refs' 90-97% payoff window (6/6 end
on the payoff). It ends on the strongest verified twist (FACTS 2.8) and on a punch word, "cried". There is no recap and no CTA.
The picture loops to the frame-0 doorway (next wife, next husband), as 19/30 of the top 30 do. The audio seam reads cleanly:
"…in case a husband cried. / In Hamburg, a bar let wives drop off their husbands…".

**6 Accuracy: 8.** Every claim maps to FACTS at H or M:
- bar, not pub (1.1); no "first" (§5.1)
- "while they shopped" (1.7/1.8)
- €10 and the numbered receipt / coat check (2.2-2.3, H)
- name sticker, hot lunch and two beers (2.4-2.5, H)
- velvet rope, football, cards and RC cars (2.9, 2.11, H)
- pick-up at six (1.6/2.13, H)
- six pairs of shoes as the bar's own promise (1.8, H)
- trained childcare assistant, and the crying case (2.8, M: training from NZZ only; DW's hand-holding quote is H)

"KLAUS" and ticket "17" are illustrative and are flagged in the script. Nothing is legend stated as fact.
Nit, unchanged from v1: "the woman minding them" implies a single minder, while the site names two (Jenny and Bianca). This is
acceptable because the shown minder is Bianca, the trained one.

**7 Originality: 9.** NOVELTY.md (row 7) and the husband-daycare novelty JSONs show 0 Zack matches. The only same-topic
videos are comedy sketches of ≤ 3.6K views. The script never uses the meme phrase "husband daycare". Its structure (receipt →
sticker → rope → pick-up → trained minder) is a dated factual walkthrough, with no sketch structure to mirror. It takes the craft,
not the topic, from refs Carts, Gold star and Flooded.

## Optional edits (nothing is < 8; none required)
- **A (raises Flip to ~9):** L6 "And the woman minding them…" → "But the woman minding them…". Only do this if the storyboard
  first plants her as an ordinary barmaid (NOX CREW tee, pouring the two beers in L3), so the line overturns a belief the viewer
  saw. The word count is unchanged.
- **B (length insurance):** if the measured take is < 163 wpm, cut L4 "Then," (-1 word, -0.36 s).
- Fix the stale "~88 words" in the header's line 2 → 89 (whitespace) / 90 (regex).

| criterion | score |
|---|---|
| 1 Hook | 8 |
| 2 Flip and escalation | 8 |
| 3 Clarity | 8 |
| 4 Length | 8 |
| 5 Payoff | 8 |
| 6 Accuracy | 8 |
| 7 Originality | 9 |

VERDICT: PASS
