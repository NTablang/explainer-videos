# Ideation: finding the most viral ORIGINAL topic

Use [Absurd Reality](IDENTITY.md) to choose a human observation. Write a plain working title and describe the one action that could earn it on mute.

## What wins (measured, references/TOP30.md + GENRE_STATS.md + PLAYBOOK §1-2)
The common thread of the top 30 Shorts (97-255M views): **an everyday thing the viewer already pictures, plus a hidden
mechanism or a surprising consequence they never saw.**

| Class | Top-30 share | Examples |
|---|---|---|
| Your body / medical procedure | 13/30 | stitches, splinters, blown veins, bee sting, skin tag |
| War / history oddities | 7/30 | armour vs bullets, Tootsie Rolls in war, bells on graves |
| Everyday object with a hidden reason | 5/30 | McFlurry spoon, SawStop, cheating dice |
| Danger scenario you could be in | 2/30 | stuck in a water slide, escaping a car trunk |

## Virality score (score every candidate 1-5 on each, then multiply hook x picture x novelty and add the rest)
1. **Hook (H):** can the first sentence put the viewer IN a situation ("If you…", "When you…") or make an absurd true claim
   ("In 1918, France built a second Paris")? Jeopardy to a body, or an impossible-sounding fact, scores 5.
2. **Picture (P):** can 3D SHOW the mechanism physically, frame by frame (a cross-section, a light switching, a part moving)?
   Is it recognisable in a still with the sound off? Abstract or statistical topics score 1.
3. **Novelty (N):** from the novelty check. CLEAR with the best match < 50K scores 5; < 400K scores 4; BORDERLINE scores 2;
   COVERED scores 0 (drop it).
4. **Twist (T):** is there a late payoff or callback, e.g. "…the same man later lit the Eiffel Tower"?
5. **Universality (U):** does everyone already have a mental picture of it (body, car, kitchen, plane, city)?
6. **Feasibility (F):** can we build it in ~1 day with real assets (BlenderKit, or Higgsfield image to 3D) at the fidelity the
   topic needs? Crowds of realistic faces, liquids and fire close-ups score low.
Score = H x P x N + T + U + F. Pick the highest. Tie-break on Hook.

## No-topic mode (generate the single best idea yourself)
1. Brainstorm >= 30 candidates across the four winning classes (lean on body/medical and war/history, the measured winners).
   Skip anything in NOVELTY.md's rejected list.
2. Cheap filter: keep the 12 with the best H x P x U.
3. Novelty-check those 12 (one `--batch` run plus a web search each). Drop COVERED.
4. Score the survivors; pick #1. Write ROOT/topic/IDEAS.md: all 12 with scores and evidence, and why #1 won.
5. Tell the user the pick in 3 lines (hook sentence, the mechanism we'll show, the novelty evidence), then run the whole flow
   without waiting: no-topic mode means "you choose". The user can still interrupt.

## Genre mode (argument is a category, e.g. "odd business ideas", "war inventions", "body hacks")
1. Brainstorm >= 25 candidates inside the genre; novelty-check them all (batch plus a web search each).
2. Present the **top 10** as a table: #, topic, hook sentence (the would-be first line), what we'd show, best existing
   match (views + link) or "none found", verdict, score.
3. **STOP and wait** for the user's pick (AskUserQuestion is limited to 4 options, so print the table and ask them to reply
   with a number). Then run the whole flow on it.

## Topic mode (argument is a specific topic)
1. Novelty-check it (>= 3 phrasings plus web).
2. CLEAR: proceed.
3. BORDERLINE or COVERED: list the evidence and 2-3 alternative angles or adjacent original topics in topic/NOVELTY.md, pick
   the one closest to the user's intent that scores CLEAR, and continue without asking (the user is away; SKILL.md §0). Log it
   under "Decisions made for you" with the evidence links. Never proceed on the COVERED topic itself.

## How to tell topic vs genre
- A genre is a plural or category noun phrase that names a family of possible videos: "odd business ideas", "medical myths",
  "WWII inventions".
- A topic names one specific thing, event, object or mechanism: "fake Paris", "why ski bindings release".
- If unsure, treat it as a genre: listing 10 costs little; building the wrong video costs a lot.
