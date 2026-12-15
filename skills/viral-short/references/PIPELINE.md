# The full flow: topic to delivered Short to judged

SKILL=~/.claude/skills/viral-short. ROOT is the project folder: `<cwd>/.context/<slug>/`, or `~/explainer-shorts/<slug>/`
when there is no workspace. Slug = short kebab-case topic, e.g. `fake-paris`. Everything below writes into ROOT.

Shape of a typical run, measured on fake Paris:
- v1 takes ~6-8 h wall clock: research ~1 h, voice ~30 min, parallel build ~2-3 h, preview and gates ~1 h, final render plus
  assembly ~45 min.
- Cloud spend is ~150-200 credits per version.
- Expect at least one fix round: no first version has passed all three judges yet.

## Phase 0: setup and checkpoint skeleton
- Run `SKILL/setup.sh` and check that it prints PY/YTDLP/FFMPEG/BLENDER. Get the time with `date +"%-I:%M%p"`; always speak in
  12-hour am/pm.
- Create these folders:
  `ROOT/{topic,facts,refs/videos,script,audio/vo,assets,captions,sound,director,cloud,judging,renders,agents}`.
- Create `ROOT/CHECKPOINT.md`:
  - a step table (phases 0-9, with status)
  - the pre-flight checklist (PLAYBOOK §7)
  - an append-only log, one line per milestone: time, what happened, ids and paths, credits
- Keep `ROOT/RESUME.md`; its top line is the newest status, so a new session can resume. Also add ONE pointer line at the top
  of the shared `<cwd>/.context/RESUME.md`: `## <time> <slug>: see .context/<slug>/RESUME.md`. Never rewrite the other
  projects' lines.
- Save every agent prompt verbatim in ROOT/agents/ before launching it. Every agent keeps a STATUS.md ending "DONE <time>".
- If other Claude sessions share this Mac, tell them before heavy local batches (ListAgents, then SendMessage, if those tools
  are available).

**After any outage or restart (lesson 66):** before anything else, (1) `gpu_my` scope live: stop or re-adopt every box;
(2) for every agent whose STATUS.md lacks a final `DONE <time>`, resume it with SendMessage (its id is in CHECKPOINT.md) and the
one-line "where you were" from its STATUS; (3) append one CHECKPOINT line listing what was resumed. Never wait for the user to say "resume".

## Phase 1: topic and novelty (SKILL/references/IDEATION.md + NOVELTY.md)
- Mode by argument: none, a topic, or a genre. The novelty check is ALWAYS run, with >= 3 phrasings plus a web search.
- Output: ROOT/topic/NOVELTY.md (and IDEAS.md in no-topic and genre modes).
- Genre mode STOPS here for the user's pick (the only planned stop). Topic mode never stops: if the topic is COVERED (or BORDERLINE
  without a clearly different angle), switch to the closest original angle, log it under "Decisions made for you", and continue.

## Phase 2: research (2 agents in parallel, background)
- **Facts:** brief from `templates/agents/facts.md`; output ROOT/facts/FACTS.md.
- **Craft references:** brief from `templates/agents/refs.md`; output ROOT/refs/REFS.md and 4-6 measured reference videos.
  The PRIMARY reference is the one whose setting and look is closest to ours (night, machine, body, etc.).
  Craft only: never the same subject.

## Phase 3: script (you write it, an independent judge grades it)
- **Read references/SCRIPT_ENGINE.md FIRST (husband-daycare lesson, 2026-12-14).** It is the measured retention engine of the genre
  (27 people/business Zack Shorts, top vs bottom quartile): person-act hook with the why withheld, "You see"/"So" at ~15-25%,
  a REAL reversal "But" at 30-60%, one question held past 50%, >= 2 escalation steps, a causal chain (no inventories),
  a consequence/twist payoff at 85-97%. Our first husband script followed the old rules below and scored 22/100 on its checklist;
  the user called it "so bad". Write 3 genuinely different drafts, then let a BLIND judge pick (candidates labelled P/Q/R/S, judge
  never sees self-scores) using the SCRIPT_ENGINE §5 checklist + accuracy + first-time-viewer swipe point.
- Write ROOT/script/script_v1.md, following PLAYBOOK §1-3b and IDEATION.md (where they disagree with SCRIPT_ENGINE.md for a
  people/business story, SCRIPT_ENGINE wins: no place openers, "you" <= 2 per 100 words, loops are optional):
  - **Hook:** voice at frame 0; a "you" situation or an absurd true claim in the first sentence.
  - **Flip:** "But" at 5-9 s.
  - **Middle:** a mechanism chain, one literal picture per sentence, escalating.
  - **Ending:** a late twist; the last line calls back to the first words; no CTA.
  - **Word budget:** target s x wpm / 60. Default ~28-33 s at ~165-170 wpm, so ~80-90 words (top-30 median: 80 words, 30 s).
    Never over ~100 without a reason (lesson 18).
- Add a picture column per sentence: what the 3D shows, and the hero object in frame.
- **Write around body contact and crowds (lesson 66).** Our rigged characters have no finger bones: grips, hand-holds and hands on
  bodies caused most of the loud defects on 3 videos. Never put a stressed word on body contact; prove a relationship with a prop,
  a look or a position instead (she holds the lead/ticket; he follows). Use the fewest people that tell the story (extras multiply
  clipping and counting bugs). If a line claims a count ("outnumbered", "hundreds"), plan the shot that proves it.
- Launch the script judge (`templates/agents/script_judge.md`) and revise until PASS (all >= 8). Usually 2-3 rounds.
- **Gate:** the script is fixed BEFORE the voice is made.
- **Storyboard + blind storyboard judge (user request 2026-12-13).** After the script judge PASS:
  1. Write ROOT/storyboard/CAST.md (1 page): setting, time of day, weather, every hero object/person and its look
     (colours, clothes). It is the world the board, and later LAYOUT.md, must agree with.
  2. Draw one `storyboard` panel per line (hand SVG, free; pencil classes in build_review.py). EVERY panel is a CAMERA VIEW:
     what the lens sees at that moment (shot size, angle, move arrow), never a diagram, elevation or labelled cross-section.
     Draw the cast as CAST.md says (night stays night, the driver is in frame, red stays red). Screenshot the page
     (`"$CHROME" --headless=new --disable-gpu --hide-scrollbars --window-size=760,1900 --screenshot=ROOT/storyboard/board_rN.png
     file://<page>/index.html`, CHROME from setup.sh) and LOOK before judging. Panel times: no VO yet, so leave `t` out and
     build_review.py estimates them from word counts (168 wpm).
  3. Launch `templates/agents/storyboard_judge.md` as a fresh agent that sees ONLY script + CAST.md + the screenshot
     (no renders exist yet; that is the point). PASS = every panel >= 7 on shot / sound-off / continuity / story and
     board >= 8. Fix root causes, re-judge; max 3 rounds; stop early at a plateau (rise < 0.5). When the remaining faults
     are "script gaps" (undefined camera path, no x-ray rule, hero object not marked), fix the SCRIPT (script_vN+1,
     picture column) and re-board; don't keep redrawing. Gas station: 4 -> 5 -> 6 -> 6.5, then plateaued on exactly
     those script gaps, and they are the same beats V3's final judges failed (rushed what-if, x-ray payoff).
  3b. **Glitch (house style, PLAYBOOK §0b).** At most ONE quiet, almost-accidental glitch, usually in the hook, played straight
     (no sting, prop or camera move pointing at it). Write ROOT/script/GAGS.md (one row: line | frames | what the viewer sees). Draw each one on its panel, list them on
     the review page, and pass GAGS.md to the storyboard judge, the director and every later judge.
  4. Run the voice auditions (Phase 4 step 1 only), then send ONE review page (SKILL.md §6b): the storyboard item + a voice
     `choice` item (your recommended pick marked). **WAIT for the user** (end the turn). Changes requested -> apply, re-judge
     if the board changed, re-send, wait again. On storyboard `approve`: lock the script + voice and go AFK for the rest.
     **Overnight mode** (SKILL.md §0): still publish the page, but don't wait: lock your picks, log them, continue.
  5. After the animatic exists (Phase 7), rebuild the page with `ref` frames beside each sketch: a drift check.
  **Overlap these steps (user-approved 2026-12-13; saves ~15-25 min):**
  - Start the voice auditions (step 4) as soon as a draft hook exists, even during Phase 2. They cost ~0.5 cr per voice,
    so a re-run is cheap if the hook changes.
  - Write CAST.md (step 1) and start drawing the board while the script judge runs. Afterwards, redraw only the lines the
    judge changed.
  - Keep in order: ONE artist draws the whole board (continuity is one of the judged lenses), and each blind-judge round
    waits for the redraw before it.
  Evidence (gas station): the blind judge scored the first, diagram-style board 4/10 and named the same faults the
  user saw against V3 (diagrams, missing driver/night/red car/green fascia, rain under the roof), without seeing V3.
  Example: `examples/storyboard_gas/`.

## Phase 4: voice (locks the timeline; SKILL/references/HIGGSFIELD.md)
- Audition 3-5 voices on 1-2 SHORT lines only (~0.45 cr each; cost rule 3). Never generate the full script per candidate.
  Measure F0, pauses and wpm with meas_vo.py; pick by measurement plus a listen.
  Log it in ROOT/audio/VOICE.md.
- Generate the full take. Tighten silences to <= ~0.16-0.2 s (tighten_vo.py); no atempo. Target: total pause <= 1 s,
  ~165-175 wpm.
- Download the TTS result (curl its URL), convert it to 48 kHz mono 24-bit WAV, tighten it, and save it as ROOT/audio/vo/vo.wav.
  Save the exact text as vo.txt.
- Get word timings (words.py), saved as vo.words.json: `[{"w":"In","s":0.0,"e":0.32},…]`.
- Write vo.lines.json:
  `{"N":<frames>,"fps":30,"lines":[{"line":1,"first":"In","start_s":0.0,"end_s":6.48,"f0":1,"f1":194},…]}`
  - one line per script sentence
  - global frame f = round(s*30)+1
  - consecutive lines tile the timeline: line k ends where line k+1 starts
  - the last f1 = N
  Captions, sound and every brief read N from here.
- List the STRESSED word of each line with its frame: actions land there.
- N = total frames = ceil((speech end + 0.3-0.5 s tail) x 30).

## Phase 5: plan, layout and contracts (you)
- Write ROOT/LAYOUT.md: one continuous world in metres; where every set, hero and character lives.
- Write ROOT/assets/ASSETS.md: for every item, the asset-ladder rung (BlenderKit key / LIB model / NEW). Read LIB/LIBRARY.md and
  LIB/blenderkit/BLENDERKIT.tsv first. Plan people as 1 rigged base per look plus variants (LIB/tools/variants.py), and
  estimate the 3D credits (NEW people: Meshy rigged, 38 each; NEW props/far figures: Hunyuan3D-2 batch ~2 each + ~8 setup if 4+,
  else Meshy 38). Every NEW model is justified by a failed still of the rungs above it.
- Draft the beat table: per line, the picture, the hero, the camera move, the event frames.
- Write ROOT/agents/COMMON.md from `templates/agents/COMMON.md`. Fill {{TITLE}} (the working title), {{ROOT}}, {{N}}, {{LINES}}
  (line ranges plus stressed frames), {{LOOK}} (per-act targets from REFS.md) and {{DEADLINE}} (a 12-hour time).
  For each builder also fill {{AREA}}, {{AREA_DIR}} (its folder, e.g. world/), {{LIB}} (the absolute LIB path, SKILL.md §3b) and {{JOB}} (what to build, real dimensions,
  exposed controls). For judges: {{CANDIDATE}}, {{DURATION}}, {{SBS}}, {{TOPIC}}, {{PRIMARY_REF}}, {{SCRIPT}}, {{BEATS}},
  {{LENS}}, {{ROUND}}, {{PREV_REPORTS}}.

## Phase 6: parallel build (background agents; split by area so they never edit the same file)
- **2-4 builders** from `templates/agents/builder.md`: world/set, hero machine or prop, people. Each gets its own folder
  and .blend.
- **Captions:** `templates/agents/captions.md`. It can start as soon as the voice is locked.
- **Sound:** `templates/agents/sound.md`. First pass from the planned frames; final sync after the director's
  events.json, and again after the final render.
- **Director:** `templates/agents/director.md`. Starts when the builders report DONE, or works on proxies until then.
- **You (coordinator):**
  - run Higgsfield generations (images, then 3D) for the builders, ONLY for items ASSETS.md marks NEW; add each result to LIB
    (model.glb, source.jpg, lib_preview.py stats+preview, LIBRARY.md row) right after it downloads
  - watch STATUS files and answer questions
  - keep CHECKPOINT.md current
  - never edit an agent's files while it runs; message it instead
- Agents run on the same Mac: every local Blender call goes through `templates/blender/tools_bl.sh` (one at a time).

## Phase 7: preview gate (the cheapest place to fail)
1. **Animatic.** The director renders it locally (360x640), or you render a cloud preview: job.tmpl with render.py args
   `<pct> <spp>` = `67 16` (720x1280, 16 spp; ~16 credits on 2 boxes).
2. **Automatic gates** (director STATUS): collisions 0; still <= 5%; first change <= frame 3; per-beat look targets in EVERY
   beat; a hero >= 25% of width. **Plus the LINE-TRUTH gate** (director.md; lesson 66): hero area per stressed word, count claims,
   no body contact, no interpenetration, no pose pops. It costs minutes in Blender and replaces a 75-160 cr render-to-find-out.
3. **Preview cut.** Composite the animatic, captions and first-pass sound. Then **re-sync the sound on THIS render** (lesson 48):
   sound runs `sync_director.py --measured --video <preview mp4>`, rebuilds master.wav, and you remux it locally
   (`ffmpeg -i preview.mp4 -i master.wav -map 0:v -map 1:a -c:v copy -c:a aac`). Scene-frame "PASS" is circular, never proof.
   Send the user the link immediately.
4. **One preview judge per lens** (`templates/agents/judge.md`, round "preview"), in parallel.
5. **RULE (lesson 29):** if any lens scores < 8, fix the root causes and re-preview. Do NOT start the final render.
   The preview score predicted the final score exactly on fake Paris. If you must ship anyway (the user asks), say so and why.

## Phase 8: final render, assembly, delivery (SKILL/references/CLOUD.md)
- Freeze, upload, render on 6 L40S, rebalance the tail, and stop each box as it finishes, EXCEPT the last one: assemble on it
  (cost rule 5), then stop it.
- Re-sync the sound to the rendered frames:
  ```
  SKILL/.venv/bin/python SKILL/templates/tools/gates/sfx_sync.py <final mp4> director/events.json --audio sound/sfx_bed.wav
  ```
  All events within 2 frames. Use a "box" on local events.
- Assemble on the last render box (asm.sh), upload, download. Verify frames, duration, audio and a contact sheet you LOOK at.
- Build the side-by-side:
  ```
  bash SKILL/templates/cloud/sbs.sh <primary ref mp4> <ours mp4> renders/side-by-side-v<N>.mp4
  ```
  Then upload it.
- **IMMEDIATELY send the user both links** (the cut and the side-by-side), with the duration and credits spent. THEN start
  the judges. Never make the user wait for the judges.

## Phase 9: judges and iteration
- Launch 3 judges in parallel (background), from `templates/agents/judge.md`:
  - VISUAL FIDELITY & OBJECT TRUTH
  - MOTION, CAMERA & CADENCE
  - AUDIO, CAPTIONS & DELIVERY
  Each gets the earlier-round reports so it can mark FIXED / PARTLY / NOT FIXED.
- Report as results arrive: scores, verdict, top 3 changes per lens. When all are in, report the shared root cause.
- **Fix ROOT CAUSES.** Write ROOT/V<N+1>_PLAN.md, grouping the defects into ~4-6 root causes (example:
  SKILL/examples/fakeparis/V2_PLAN.md). Rebuild from the build_*.py files; never stack patch scripts.
- Re-render only what changed (cost rule 6). Dump both versions with scene_diff.py and diff them:
  ```
  tools_bl.sh -b old.blend -P SKILL/templates/tools/gates/scene_diff.py -- dump cloud/old.state.json
  tools_bl.sh -b new.blend -P SKILL/templates/tools/gates/scene_diff.py -- dump cloud/new.state.json
  python3 SKILL/templates/tools/gates/scene_diff.py diff cloud/old.state.json cloud/new.state.json --margin 2
  ```
  PARTIAL: on the box, `cp -r` the previous version's out dir into the NEW out dir, delete the listed frames, and run render.py
  over the full range; it renders only the missing frames. Then check the seams (2 frames on each side of every range).
  FULL: a global, grade, light, camera or material change that touches most frames; render everything. Put the verdict and
  the frame count in V<N+1>_PLAN.md with its credit estimate.
- **Autonomous fix loop (the user is away; SKILL.md §0).** Don't ask. After each judged version:
  1. All lenses >= 8: SHIP. Write SUMMARY.md and stop.
  2. Otherwise: write V<N+1>_PLAN.md (root causes + credit estimate), fix, re-preview (preview judges >= 8 before rendering),
     render (PARTIAL via scene_diff if possible), assemble, send the links, run the judges again.
  3. Stop rules, whichever comes first: (a) 3 fix rounds after v1; (b) a plateau, i.e. the mean score rose < 0.5 over the last round;
     (c) the credit cap: ~600 credits total for the video (a normal one is ~180-300). If the next round would cross the cap,
     stop and put it under "Needs you" with the estimate.
  4. When the loop stops without SHIP, deliver the best-scoring version (not necessarily the latest) and say plainly what still holds it below 8.
- Credits: if the balance won't cover the pass, tell the user before buying; plan credits (~2¢) beat top-up packs (~5.5¢).
- Calibration: the user's first-viewer reaction is the real bar. On the rivet video the user loved a cut that the judges
  scored 4-7.

## Phase 10: write the lessons back (every project, before you finish)
- Append new, generalisable lessons to SKILL/references/PLAYBOOK.md (§3b-style: rule, evidence, number). This file IS the repo copy
  (`<repo>/skills/viral-short/`); commit it with the project's LIB changes.
- Append rejected topics to NOVELTY.md and the delivered topic to its "already made by us" list.
- Add new tool gotchas to CLOUD.md / HIGGSFIELD.md. Update RESUME.md.
- **The asset library is saved automatically, with no need to ask (user 2026-12-13).** Do this at phase 5/6 the moment assets are made or vetted, and check it again here:
  - every new generated model is in LIB/generated/<key>/ with a LIBRARY.md row
  - every reviewed BlenderKit asset (world, props, people agents' bk lists) is a BLENDERKIT.tsv row
  - commit just those LIB paths on the current branch (`git add assets/library/...`; GLBs via LFS); never push unless asked
  - in builder briefs, tell each builder to list its BlenderKit picks AND rejects (key, assetBaseId, verdict, note) in STATUS.md so the coordinator can copy them
