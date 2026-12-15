# Script judge v1: Hong Kong villain hitting (script_v1.md)

Independent judge; did not write the script. Brief: `agents/script_judge_v1.md`.
**ROOT/refs/REFS.md does not exist yet** (refs agent still measuring). I used PLAYBOOK §1-3b + GENRE_STATS (top 30), plus the two
refs already measured in `refs/measure/`:
- grilledice: 82 words, 29.07 s, 169 wpm, FK 6.9, 16.4 words/sentence, 2 "but", 0 "you"
- rooster: 88 words, 34.3 s, 154 wpm

Measurement: `/tmp/sj_v1/m.py`, using the same tokenizer and FK formula as `measure2.py`. Timings are word index ÷ wpm. I used
two paces: Dylan's measured audition pace (161 wpm, `audio/VOICE.md`) and the genre median (166 wpm).

## Measured numbers (v1 text as written)
| metric | v1 | reference |
|---|---|---|
| words | **94** (`wc -w` agrees; the script header says 91, which is a miscount) | top-30 median 80.5 [72-89.25]; grilledice 82 |
| duration @161 / 166 / 170 wpm | **35.0 / 34.0 / 33.2 s** | target 28-33 s; top-30 median 30.2 [26.8-32.5] |
| sentences / words per sentence, mean (max) | 7 / 13.4 (18) | 16.4 [14.4-17.8] |
| FK grade | **4.5** | top 30: 7.25 [6.2-8.4]; niche: 3.2 |
| "but" per 100 words | 1.06 (1) | top 30: 1.1 |
| "so" per 100 words | 1.06 (1) | top 30: 0.4; niche: 1.7 |
| you/your per 100 words | 4.3 (4) | top 30: 3.35 [1.2-7.15] |
| CTA | none | 1/30 |

Beat landing times @161 / @166 wpm:
| beat | 161 wpm | 166 wpm |
|---|---|---|
| hook situation (sentence 1) | 0.0 s | 0.0 s |
| first "beat" | 4.1 s | 4.0 s |
| "But" flip | **6.3 s** | **6.1 s** |
| core reveal "paper man" | 8.9 s | 8.7 s |
| "rips" | 12.7 s | 12.3 s |
| tiger / pork fat | 14.9-16 s | 14.5-15.5 s |
| fire | 23.5 s | 22.8 s |
| bridge reveal | 27.2 s | 26.4 s |
| queue | 28.7 s | 27.8 s |
| twist "heritage" | **33.2 s (95% of runtime)** | **32.2 s** |

Sentence start times @166 wpm: 0, 6.1, 12.7, 19.2, 23.1, 26.8 and 29.3 s.

Pictures: 7 sentences give 7 beats. Sentences 1-3 each hold one continuous action with two nouns. Sentence 5 holds two ideas
(duration plus location). Sentence 7 has **no showable noun except "shoe"**. Callback: "shoe" closes the last line and echoes
"shoe" in the first sentence, and the camera returns to the frame-0 shoe macro (19/30 of the top 30 echo frame 0).

## Grades
1. **Hook: 8.** The voice starts at frame 0, and frame 0 is the shoe already swinging. The first sentence makes an absurd claim
   with a price and "you" (24/30 address "you"). There is a clear curiosity gap: why would anyone pay for that, and how does it
   work? It opens on a location ("In Hong Kong") rather than an "If you…" situation (12/30 open that way). It also nearly
   mirrors an existing video (see 7).
2. **Flip and escalation: 8.** The single "But" lands at 6.1-6.3 s, inside the measured 5-9 s window, and flips the belief the
   hook plants ("beat your enemy" becomes a paper man). "but" density is 1.06 vs 1.1. The ladder escalates: rip, then tiger, then
   fire, then the bridge pull-back, then the crowd, then official status. One weakness: sentences 1-3 each run about 6.5 s
   against the measured visual change every 3.7 s. Each holds two on-screen events, so this is acceptable.
3. **Clarity: 8.** FK 4.5 is at or below 8. All nouns are concrete except in line 7. The target has four names: "enemy",
   "them", "paper man" and "villain". Mean sentence length is 13.4 words, slightly below the top-30 IQR (14.4-17.8). That is
   fine.
4. **Length: 6.** At 94 words the script is above the top-30 p75 (89). At Dylan's measured 161 wpm it runs 35.0 s; at the genre
   166 wpm it runs 34.0 s. Both are over the 28-33 s target and the top-30 p75 of 32.5 s. This repeats playbook lesson 18
   (fake Paris ran long from an over-budget script). The budget at 32 s × 161 wpm ÷ 60 is about 86 words, so **cut 8 or more
   words**.
5. **Payoff: 8.** The twist lands at 95% of runtime (Zack holds the answer to ≥84%). There is no CTA. "shoe and all" calls back
   to the opening shoe, and the loop seam reads "…shoe and all. / In Hong Kong…", which works. The weakness is that the twist is
   abstract on screen (see the line 7 note).
6. **Accuracy: 8.** Every claim maps to FACTS:
   - The price: §4, high.
   - The grandma, shoe, paper man with the name, and the rip: §1.3 and §2 steps 2-3, high.
   - Pork fat and the tiger "too full to bite": §2 step 4, high. This is the ritual's stated rationale, framed as such.
   - Both burned: high.
   - Five minutes: high.
   - Highway bridge: §1.2, high.
   - March: §1.5, high.
   - "hundreds": med (a single report, WJ26).
   - "for hours": 3 reports.
   - Heritage: §5.1, high. It is safe because "Hong Kong" is the subject, not UNESCO.

   Risks:
   - (a) "six dollars" right after "In Hong Kong" can be heard as HK$6. The real price is HK$50 ≈ US$6.40, so a HK viewer
     would hear an 8x error.
   - (b) "put it on its official heritage list" is close to the §6 caveat: the listed item is the White Tiger sacrifice "also
     known as Beating Petty Person". "lists it as official heritage" is a little safer, and shorter.
7. **Originality: 7.** The topic is CLEAR: the best match has 22K views and there is no Zack title. But I pulled the
   auto-captions of that best match (Aakanksha Monga, https://www.youtube.com/watch?v=xTHHGHZqzoA, a vlog of about 860 words).
   It opens: *"in Hong Kong under this dark Highway you can meet the most dangerous grandmas … on your enemies by Smashing their
   name with a shoe"*. Our first sentence follows the same frame: "In Hong Kong, you can … grandma … enemy … shoe". The rest
   differs: that vlog has no price, flip, tiger, pork fat or heritage twist. Two other matches (Firstpost, Humid with a Chance
   of Fishballs) had no English subtitles, or the download hit HTTP 429, so they are unchecked.

## Line edits (for every score below 8, plus cheap wins)
- **L1 (fixes Originality, and adds the "If you" pattern):** "In Hong Kong, you can pay a grandma six dollars to beat your enemy
  with a shoe." → **"If you hate someone in Hong Kong, a grandma will beat them with a shoe for six dollars."** (18 words). This
  breaks the mirrored "In Hong Kong, you can…grandma" frame. It adds motive and jeopardy, and it ends on the price, a curiosity
  spike. Optional: "six US dollars" (+1 word) removes the HK$6 reading.
- **L3:** delete "raw" (−1): "Then she rubs pork fat on a paper tiger's mouth, so it's too full to bite you."
- **L4:** "She feeds it your villain, and both go into the fire." → **"She feeds it your villain, and both burn."** (−3). The fire
  picture is unchanged.
- **L5:** "The whole curse takes five minutes, under a highway bridge." → **"All in five minutes, under a highway bridge."** (−2).
  This keeps the bridge reveal as the single picture.
- **L7:** "And Hong Kong put it on its official heritage list, shoe and all." → **"And Hong Kong lists it as official heritage,
  shoe and all."** (−2). This is closer to FACTS §5.1. For the picture, line 7 needs something showable. Either hold the shoe in
  sharp macro as the grandma sets it down on the brick, or add one stat card ("Hong Kong Intangible Cultural Heritage · 2014";
  the niche allows stat cards). Do not invent a plaque: none is documented.

## Proposed v2 (measured)
"If you hate someone in Hong Kong, a grandma will beat them with a shoe for six dollars. But she never touches them: she beats a
paper man with their name on it, until it rips. Then she rubs pork fat on a paper tiger's mouth, so it's too full to bite you.
She feeds it your villain, and both burn. All in five minutes, under a highway bridge. Every March, hundreds queue here for
hours. And Hong Kong lists it as official heritage, shoe and all."

| metric | v2 |
|---|---|
| words | **87** |
| duration @161 / 166 wpm | **32.4 / 31.5 s** (in band) |
| FK | 3.9 |
| "but" per 100 words | 1.15 |
| "you" per 100 words | 3.45 |

| beat | 161 wpm | 166 wpm |
|---|---|---|
| "But" | 6.7 s | 6.5 s |
| paper man | 9.7 s | 9.4 s |
| tiger | 16.4 s | 15.9 s |
| burn | 22.4 s | 21.7 s |
| bridge | 25.3 s | 24.6 s |
| heritage | 30.9 s (95%) | 30.0 s |

Every other grade is unchanged or better.

| 1 Hook | 2 Flip | 3 Clarity | 4 Length | 5 Payoff | 6 Accuracy | 7 Originality |
|---|---|---|---|---|---|---|
| 8 | 8 | 8 | **6** | 8 | 8 | **7** |

VERDICT: REVISE
