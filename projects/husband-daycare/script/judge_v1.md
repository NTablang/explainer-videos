# Script judge v1: Männergarten (script/script_v1.md)

Independent script judge, 2026-12-13. Measured with `script/judge_v1_measure.py` (the same regex word, sentence and syllable
method as `templates/tools/measure/measure2.py`, so the numbers compare directly with the references). Raw output is in
`script/judge_v1_measured.json`; the proposed edit is in `script/judge_v1_proposed_measured.json`.
Comparators: top-30 (PLAYBOOK §1, GENRE_STATS) and this round's 9 refs (`refs/summary_print.txt`, MEDIAN all9 / core6;
`refs/REFS.md` was not written yet, so I also used `refs/round1/REFS_round1.md`).

## Measurements
| metric | script v1 | top-30 median [IQR] | refs all9 / core6 median |
|---|---|---|---|
| words | **91** (regex; 90 whitespace tokens. The header's "89 words" is wrong) | 80.5 [72-89] | 89 / 85.5 |
| duration @166 / @170 / @158 wpm | **32.9 / 32.1 / 34.6 s** | 30.2 s [26.8-32.5] | 34.3 / 33.4 s |
| sentences | 6 | ~5-7 | 6 / 6 |
| words per sentence, mean / max | **15.2 / 19** (18, 17, 11, 19, 11, 15) | 16.4 [14.4-17.8], max 23.6 | 16.4 / 14.45 |
| FK grade | **5.6** (per sentence 6.5, 5.6, 1.6, 7.3, 4.8, 7.6) | 7.25 [6.2-8.4] | 6.9 / 6.25 |
| "but" / "so" per 100 w | **1.1 / 0.0** (1 but, 0 so) | 1.1 / 0.4 | 0-2 but, 0-2 so per video |
| "you" per 100 w | **0.0** | 3.35 | 0 in 4 of the 6 core refs |
| CTA | **none** | 1/30 | 0/6 |

Landing times at 166 wpm (+0.08 s voice-on), with the percentage of words spoken:
| beat | t (s) | % |
|---|---|---|
| hook situation, "drop off their husbands" | 2.25 | 7 |
| "like kids at daycare" | 3.69 | 11 |
| "But" flip, "But it was real" | **6.59** | 20 |
| core mechanism, "like a coat check" | 11.28 | 34 |
| sticker, lunch, beers | 12.73 | 38 |
| "velvet rope" (line 4 starts at 16.71) | **20.32** | 62 |
| "six pairs of shoes" | 23.57 | 71 |
| twist, "trained childcare assistant" | **30.08** | 91 |
| last words, "a husband cried" | 31.89 | 97 |

Pictures per sentence: L1 1 (the handover), L2 2-3 (note, ticket, coat rack), L3 3 (sticker, plate, beers), **L4 5** (rope,
TV, cards, RC car, clock), L5 1, L6 1. Last line vs first words: a thematic callback ("cried" pays off "like kids at daycare"),
not a verbal one. The picture loops to the frame-0 doorway (next wife, next husband).

## Grades
**1 Hook: 8.** Voice and situation from word 1. The absurd claim lands by word 6 (2.25 s) and the daycare comparison by 3.7 s.
Frame 0 already shows the handover in progress (top-30 rule: situation in progress at frame 0). The curiosity gap is "how
would that even work?", and the script answers it step by step. 0 "you" vs top-30 3.35/100, but 4 of the 6 core refs also open
in the third person with no "If you", so this is fine for odd-business. The planned line-1 glitch (feet slide, GAGS.md) is played
straight and is not graded as an error.

**2 Flip and escalation: 8.** The "But" lands at 6.6 s, inside the measured 5-9 s window, at 1.1/100 w, exactly the top-30
density. Escalation is a kindergarten ladder (daycare → coat-check receipt → name sticker and lunch → pick-up at six → a trained
childcare assistant), so something new arrives every 4-7 s (sentence starts 0.1, 6.6, 12.7, 16.7, 23.6, 27.6 s). Two soft spots:
"But it was real" flips a belief that is never said aloud (only implied), and the twist opens with "And", so it doesn't flip
anything. The refs with a late twist use a second "But" at 74-83% (water torture 24.7 s, grilled ice 24.2 s). Optional edit A
below.

**3 Clarity: 7.** FK 5.6 (≤ 8, and below the top-30 7.25). Sentences average 15.2 words, inside the IQR. Every noun is showable.
Two defects:
- **L4 word order fights the storyboard.** The picture opens on the minder unhooking the velvet rope (at 16.7 s), but the VO says
  "velvet rope" at 20.3 s, after football, cards and toy cars. By then the camera is past the rope. This breaks PLAYBOOK rules 11-12
  (focus on the spoken noun; land each action on its stressed word). L4 also packs 5 pictures into ~6.9 s, the most of any line.
- **L5 "the six pairs of shoes"**: "the" points back to shoes nobody has mentioned. A first-time viewer hears it as a non-sequitur
  until the boxes appear.

**4 Length: 8.** 91 words → 32.9 s at 166 wpm and 32.1 s at 170 wpm. That is in the 28-33 s band but at its top edge, and just
above the top-30 words IQR (89). It is well under the 100-word line (lesson 18). Risk: Dylan is set to speech_rate -20, and the take's wpm is not
measured yet. At this round's refs' median 158.8 wpm the script runs **34.6 s**. Measure the take's wpm before locking; if it is below ~163 wpm,
take trim B.

**5 Payoff: 8.** The twist lands at 30.1 s (91%) and the last word at 97%, matching the refs' payoff window of 90-97% (6/6
end on the payoff). The ending is the strongest verified twist (FACTS §7 #1) and lands on a punch word, "cried". There is no CTA
and no recap. The picture loops to frame 0 (19/30 in the top 30 do). The seam reads cleanly: "…in case a husband cried. / In
Hamburg, a bar let wives drop off their husbands…". The callback is thematic rather than a repeat of the opening words, which is
acceptable.

**6 Accuracy: 8.** Every claim maps to FACTS at H or M:
- bar, not pub (1.1, §5.2); no "first" (§5.1)
- €10 and the numbered receipt / coat check (2.2-2.3, H)
- sticker, hot lunch and two beers (2.4-2.5, H)
- football, cards, RC cars and the velvet rope (2.9, 2.11, H)
- pick-up at six (2.13, H; "at the latest")
- six pairs of shoes as the bar's own pitch (1.8, H, the website line)
- trained childcare assistant and crying (2.8, M: training is from NZZ only; DW's hand-holding quote is H)

Nits: "the woman minding them" implies a single minder, while the site names two (Jenny and Bianca, 2.7). The minder shown must
be Bianca (the MÄNNERGÄRTNERIN tee, 3.3), which the storyboard already does. Ticket "17" and "KLAUS" are illustrative inventions,
noted in the script. Nothing is legend stated as fact.

**7 Originality: 9.** NOVELTY.md and `novelty_husband_daycare.json` / `novelty_husband2.json` show 0 Zack matches. The only
same-topic videos are comedy sketches of ≤ 3.6K views ("Husband Daycare", the Hobby Lobby skit). The script never uses the meme
phrase "husband daycare". It is a factual, dated mechanism walkthrough (receipt → sticker → rope → pick-up → trained minder),
with no sketch structure to mirror.

## Line edits (required for Clarity < 8)
1. **L4 (required):** "Then he watched football, played cards and raced toy cars behind a velvet rope until pick-up at six." →
   **"Then, behind a velvet rope, he watched football, played cards and raced toy cars until pick-up at six."** It has the same
   19 words. "velvet rope" now lands at ~16.7-17.5 s, on the rope unhook, and the pictures run in story order (rope → TV → cards →
   RC car → clock).
2. **L5 (required):** "…he'd never notice the six pairs of shoes." → **"…he'd never notice her six pairs of shoes."** It has the
   same word count and the referent is now clear.

Optional (raise Flip and Length):
- **A.** L6 "And the woman minding them…" → **"But the woman minding them…"** This makes it a felt late flip, as in the refs
  (2 "but" = 2.2/100, the same as grilled ice and water torture). It only works if the picture first plants the belief: show her
  earlier as an ordinary barmaid in the NOX CREW tee (pouring the two beers in L3), so the "trained childcare assistant" line
  overturns it.
- **B.** If the measured take is below ~163 wpm, trim L1 "while they went shopping" → "while they shopped" (-1). If more is
  needed, cut L4 "Then," (-1).

With edits 1, 2, A and the first part of B applied, the script measures 90 words, FK 5.6, 32.5 s at 166 wpm, the "But" at 6.2 s,
"velvet rope" at 16.7 s (51%), the twist at 29.7 s (91%) and the end at 97%.
Proposed text: "In Hamburg, a bar let wives drop off their husbands, like kids at daycare, while they shopped. But it was real: she
paid ten euros and got a numbered receipt, like a coat check. He got a name sticker, a hot lunch and two beers. Then, behind a
velvet rope, he watched football, played cards and raced toy cars until pick-up at six. The bar promised he'd never notice her six
pairs of shoes. But the woman minding them was a trained childcare assistant, in case a husband cried."

Also fix the header's word count (89 → 90/91) so the voice and timing budget use the real number.

| criterion | score |
|---|---|
| 1 Hook | 8 |
| 2 Flip and escalation | 8 |
| 3 Clarity | 7 |
| 4 Length | 8 |
| 5 Payoff | 8 |
| 6 Accuracy | 8 |
| 7 Originality | 9 |

VERDICT: REVISE
