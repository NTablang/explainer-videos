# Script judge v2: Hong Kong villain hitting (script_v2.md)

I am an independent judge and did not write this script. Brief: `agents/script_judge_v2.md`.
**ROOT/refs/REFS.md still does not exist.** I used PLAYBOOK §1-3b and GENRE_STATS (top 30), plus the refs already measured
(grilledice: 82 words, 29.07 s, 169 wpm, FK 6.9; rooster: 88 words, 34.3 s, 154 wpm; from judge_v1 / `refs/measure/`).

How I measured: `/tmp/sj_v2/m.py`, the same tokenizer and FK formula as the v1 judge. Times = word index ÷ wpm, at
Dylan's measured audition pace (161 wpm, `audio/VOICE.md`) and at the genre median (166 wpm). `wc -w` = 87, which matches
the header.

## Measured numbers
| metric | v2 | reference |
|---|---|---|
| words | **87** | top-30 median 80.5 [72-89.25]; grilledice 82 |
| duration @161 / 166 / 170 wpm | **32.4 / 31.5 / 30.7 s** (+~0.33 s tail → file ~32.8 s @161) | target 28-33 s; top 30: 30.2 [26.8-32.5] |
| sentences / words per sentence, mean (max) | 7 / 12.4 (18) | 16.4 [14.4-17.8]; niche 9 |
| FK grade | **3.8** | top 30: 7.25 [6.2-8.4]; niche 3.2; gate ≤ 8 |
| "but" per 100 words | 1.15 (1) | top 30: 1.1 |
| "so" per 100 words | 1.15 (1) | top 30: 0.4; niche: 1.7 |
| you/your per 100 words | 3.45 (3) | top 30: 3.35 [1.2-7.15] |
| opening words | "If you" | 12/30 open "If you" |
| CTA | none | 1/30 |

Beat landing times:
| beat | @161 wpm | @166 wpm | % of words |
|---|---|---|---|
| hook situation ("If you hate") | 0.0 s | 0.0 s | 0% |
| first "beat" (shoe slap) | 3.7 s | 3.6 s | 11% |
| price "bucks" | 6.3 s | 6.1 s | 20% |
| **"But" flip** | **6.7 s** | **6.5 s** | 21% |
| core reveal "paper man" | 9.7 s | 9.4 s | 30% |
| "rips" | 13.0 s | 12.7 s | 40% |
| pork / tiger | 14.5 / 16.4 s | 14.1 / 15.9 s | 45-51% |
| "burn" | 22.4 s | 21.7 s | 69% |
| "bridge" (pull-back reveal) | 25.3 s | 24.6 s | 78% |
| "queue" | 26.8 s | 26.0 s | 83% |
| **twist "heritage"** | **30.9 s** | **30.0 s** | **95%** |
| last word "shoe…all" | 31.3 s | 30.4 s | 97% |

Sentence start times @166 wpm: 0, 6.5, 13.0, 19.2, 22.1, 24.9 and 27.5 s.

Pictures: 7 sentences, 7 pictures (shoe slap, paper man tearing, pork on tiger, burner flare, bridge pull-back, queue,
stat card + shoe macro). Each of sentences 1-3 holds two on-screen events, so something changes roughly every ~3 s (measured
top-30 visual change: every 3.73 s). Callback: "shoe" is in sentence 1 and the second-to-last word, and the camera returns to
the frame-0 shoe macro (19/30 of the top 30 echo frame 0).

## Previous round (judge_v1) items
| v1 item | status |
|---|---|
| Length: cut ≥ 8 words (94 → ≤ 86-87) | **FIXED** (87; 32.4 s @161) |
| L1 rewrite to "If you hate someone in Hong Kong…" (originality + If-you) | **FIXED** |
| L1 HK$6 mis-hearing of "six dollars" | **FIXED (partly)**: "bucks" reads as US slang. "six US dollars" was not taken. Acceptable. |
| L3 delete "raw" | **FIXED** |
| L4 "both burn" | **FIXED** |
| L5 "All in five minutes, under a highway bridge" | **FIXED** |
| L7 wording "lists it as official heritage" (FACTS §5.1/§6) | **FIXED** |
| L7 needs a showable picture | **FIXED** (stat card on "heritage" + shoe macro on "shoe"; no invented plaque) |
| Header word-count miscount | **FIXED** (87 = measured) |

## Originality re-check (new this round)
I pulled English captions for 2 more NOVELTY matches. Firstpost (YH9UyRDM3R0), Humid with a Chance of Fishballs
(A0wTgBaz7AE) and Asia HOT returned HTTP 429 again, so those three are unchecked.
- **HKeye** (osmkQgIBfBI, 12K): a presenter vlog. It opens "according to Chinese folklore on this day all living creatures
  are awakened by thunder…". It never says shoe, grandma, tiger, pork or heritage.
- **MoGOGOGO** (n3JxPB0hVtQ, 15K, translated subs): a travel vlog. It mentions a queue, "at least 5 minutes" and HK$50 as
  plain facts. "pork" and "tiger" hits are a meat market, not the ritual. No hook, no flip, no heritage.
- **Aakanksha Monga** (v1 check): v2 no longer uses her "In Hong Kong… you can… grandmas… shoe" frame. What remains shared is
  only the topic's unavoidable nouns (Hong Kong, grandma, shoe).

None of the 3 checked videos uses an "If you hate someone" hook, a "But she never touches them" flip, the pork-fat tiger as a
narrated beat, or the heritage twist. All matches are ≤ 22K views and none is a Zack title.

## Grades
1. **Hook: 9.** It opens "If you…" (12/30 of the top 30), drops the viewer into a situation with motive (hate) and gives an
   absurd paid claim with a price in sentence 1. That leaves a clear curiosity gap: why pay a grandma to hit someone? Frame 0
   is the shoe already swinging, and the voice starts at frame 0. The first shoe slap lands at 3.6 s.
2. **Flip and escalation: 8.**
   - The "But" lands at 6.5-6.7 s, inside the measured 5-9 s window. It flips a belief the hook planted *and* showed (the
     shoe swings at an unseen target until L2).
   - Density: "but" 1.15 vs 1.1, and "so" 1.15 (between the top-30 0.4 and the niche 1.7).
   - The ladder: tear, then tiger, then fire, then the bridge pull-back, then the crowd, then state recognition. A new beat
     arrives every 2.6-6.5 s.
   - It is held below 9 because there is only one But/So cycle. That is fine for a 30 s Zack-format script (19/30 use exactly
     this).
3. **Clarity: 9.**
   - FK 3.8 (≤ 8).
   - Mean 12.4 words per sentence (max 18), between the niche 9 and the top-30 16.4. Good for a ritual with many props.
   - Every sentence has a concrete, showable noun: shoe, paper man, name, pork fat, paper tiger, burner, bridge, queue, card.
   - Minor: the target is named four ways ("someone / them / their / your villain"). "Villain" first appears in L4, but the
     picture (torn paper man into the tiger's mouth) carries it.
4. **Length: 8.**
   - 87 words is inside the top-30 IQR (≤ 89.25) and 7 over the median.
   - 32.4 s at Dylan's measured 161 wpm (~32.8 s with the 0.33 s tail) is inside 28-33 s but at the top-30 p75 (32.5 s).
   - Margin is thin. The colon in L2 can make the TTS pause. Measure the full take (pause ≤ 1 s) and, if the take runs over
     33 s, cut "Then" in L3 (−1) and "here" in L6 (−1). Never use atempo (lesson 19).
5. **Payoff: 8.**
   - The twist "heritage" lands at 95% of runtime (Zack holds the answer to ≥ 84%).
   - No CTA. The callback is "shoe" plus the frame-0 shoe macro, and the loop seam "…shoe and all. / If you hate someone…"
     plays naturally.
   - Optional +1: end exactly on the callback noun so the last word and the loop frame match: "And Hong Kong lists it as
     official heritage, right down to the shoe." (+1 word, still ~32.8 s @161). Only take this if the voice take has room.
6. **Accuracy: 8.** Every claim maps to FACTS at high or med confidence:
   - grandma: §1.3, high.
   - shoe / paper man / name / tear: §2 step 2-3, high.
   - pork fat on the tiger's mouth, "too full to bite": §2 step 4, high. This is the ritual's own rationale, told as her action.
   - feeding the tiger and burning both: high.
   - five minutes: high. Highway bridge: §1.2, high. March (Jingzhe 5-6 Mar every year): §1.5, high.
   - "hundreds": med (one 2026 report, WJ26). "for hours": 3 reports.
   - "official heritage": §5.1, high. The listed item 3.16 is the White Tiger sacrifice "also known as Beating Petty Person",
     and we show the tiger feeding, so the claim holds. "shoe and all" is figurative, not a claim that the inventory text
     names the shoe.
   - "six bucks" = US$6.40 / HK$50 (high). It rounds down slightly; TIME 2009 itself said "$6".
   - The stat card should read "Hong Kong Intangible Cultural Heritage Inventory · 2014" (the word "Inventory" keeps it off
     UNESCO, per §6). Never "UNESCO".
7. **Originality: 9.** The novelty verdict is CLEAR (best match 22K, no Zack title). The v1 mirroring of Aakanksha's opening
   is gone. Of 3 captioned matches, none shares the hook, flip, tiger beat or twist (see the re-check above). Three matches
   are still unchecked (HTTP 429). They are low-view (≤ 12K) news and vlog clips.

| 1 Hook | 2 Flip | 3 Clarity | 4 Length | 5 Payoff | 6 Accuracy | 7 Originality |
|---|---|---|---|---|---|---|
| 9 | 8 | 9 | 8 | 8 | 8 | 9 |

No grade is below 8, so no edits are required.

Notes for downstream (non-blocking):
- (a) Stat-card wording as in item 6.
- (b) Re-measure the full Dylan take. 33 s is the hard ceiling, so use the cut list in item 4 if needed.
- (c) L6 "here" needs the bridge deck still in frame (it is, from the L5 pull-back).
- (d) Optional ending "…right down to the shoe."

VERDICT: PASS
