# The full flow: topic to delivered Short to judged

SKILL is the local checkout’s skills/viral-short. Use its resolved path in generated agent briefs. ROOT is the project folder: `<cwd>/.context/<slug>/`, or `~/explainer-shorts/<slug>/`
when there is no workspace. Slug = short kebab-case topic, e.g. `fake-paris`. Everything below writes into ROOT.

Shape of a typical run, measured on fake Paris:
- v1 takes ~6-8 h wall clock: research ~1 h, voice ~30 min, parallel build ~2-3 h, preview and gates ~1 h, final render plus
  assembly ~45 min.
- Cloud spend is ~150-200 credits per version.
- Expect at least one fix round: no first version has passed all three judges yet.

## Phase 0: setup and checkpoint skeleton
- Read [user taste](USER_TASTE.md), the [playbook](PLAYBOOK.md) and [Absurd Reality](IDENTITY.md). Resolve {{SKILL}} to this checkout’s absolute skill directory in **every** brief, including early research and judges.
- Run `SKILL/setup.sh` and check that it prints PY/YTDLP/FFMPEG/BLENDER. Get the time with `date +"%-I:%M%p"`; always speak in
  12-hour am/pm.
- Create these folders:
  `ROOT/{topic,facts,refs/videos,script,audio/vo,assets,captions,sound,director,cloud,judging,renders,agents}`.
- Create `ROOT/CHECKPOINT.md`:
  - a step table (phases 0-10, with status)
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
- State the surprising truth, whose ordinary problem it solves and how the opening action can prove it on mute.
- Mode by argument: none, a topic, or a genre. The novelty check is ALWAYS run, with >= 3 phrasings plus a web search.
- Output: ROOT/topic/NOVELTY.md (and IDEAS.md in no-topic and genre modes).
- Genre mode STOPS here for the user's pick (the only planned stop). Topic mode never stops: if the topic is COVERED (or BORDERLINE
  without a clearly different angle), switch to the closest original angle, log it under "Decisions made for you", and continue.

## Phase 2: research (2 agents in parallel, background)
- **Facts:** brief from `templates/agents/facts.md`; output ROOT/facts/FACTS.md.
- **Craft references:** brief from `templates/agents/refs.md`; output ROOT/refs/REFS.md and 4-6 measured reference videos.
  Choose the PRIMARY reference for comparable storytelling and staging challenges on a different subject.
- **Coordinator.** Start ROOT/refs/LOOK.md from [the template](../templates/LOOK.md). Identify the chosen art for shape, color and materials separately. Record any supplied references, factual constraints and unresolved conflicts. Keep external craft measurements in REFS.md. If no art was supplied, use the identity guide and establish a matching Blender proof in phase 6.

## Phase 3: script (you write it, an independent judge grades it)
- **Read references/SCRIPT_ENGINE.md FIRST (husband-daycare lesson, 2026-12-14).** It is the measured retention engine of the genre
  (27 people/business Zack Shorts, top vs bottom quartile): person-act hook with the why withheld, "You see"/"So" at ~15-25%,
  a REAL reversal "But" at 30-60%, one question held past 50%, >= 2 escalation steps, a causal chain (no inventories),
  a consequence/twist payoff at 85-97%. Our first husband script followed the old rules below and scored 22/100 on its checklist;
  the revised rubric catches that mismatch before production.
- **Prepare five directions for the same verified story.** Keep facts, audience and runtime fixed. Vary the opening action, the question being held, the order of evidence or the point of view. Each option should suggest a visibly different first shot and sequence. Avoid five paraphrases.
  For unusual businesses, try one direction from the buyer’s point of view. Put the awkward problem and the offer in the first breath. Compare that opening with the founder’s story. After any hook change, check which later questions the new opening already answers.
- Give each direction a stable ID v1 through v5 and its own `ROOT/variants/<id>/` with script/ and storyboard/ subfolders. Treat it as the output root for the following steps. Share the original facts and reference paths explicitly with judges. Script revision numbers are local to each option.
- Label them **Variation 1** through **Variation 5** in order. Show the full narration as one numbered sentence per line, with blank space between variations. Keep shot descriptions and timing out of the spoken text. Use the same layout if the user asks for scripts directly in chat.
- Write ROOT/script/script_v1.md, following PLAYBOOK §1-3b and IDEATION.md (where they disagree with SCRIPT_ENGINE.md for a
  people/business story, SCRIPT_ENGINE wins: no place openers, "you" <= 2 per 100 words, loops are optional):
  - **Hook:** voice at frame 0; a "you" situation or an absurd true claim in the first sentence.
  - **Flip.** Use the 30–60% reversal for people and business stories. For a mechanical explainer, try the first reversal at 5–9 s.
  - **Middle:** a mechanism chain, one literal picture per sentence, escalating.
  - **Ending:** a late twist; the last line calls back to the first words; no CTA.
  - **Word budget.** Use speech seconds × 200 ÷ 60 as an initial estimate. Expand dates, units and prices as spoken. Reserve the end tail separately. Allow slower delivery on a complex phrase.
- Add a picture column per sentence. Identify the hero object, who acts, how the action affects something else and what the viewer can now tell. Vary the point of view across options while keeping the factual promise.
- Use the [viewer questions in the playbook](PLAYBOOK.md#viewer-questions) when scripting and boarding. For each reveal record what the viewer can guess now, what is still unknown and which visible change supplies the answer. Check that someone unfamiliar with the niche has a reason to watch the first action.
- **Write around body contact and crowds (lesson 66).** On rigs without finger bones, grips, hand-holds and hands on
  bodies caused most of the loud defects on 3 videos. Never put a stressed word on body contact; prove a relationship with a prop,
  a look or a position instead (she holds the lead/ticket; he follows). Use the fewest people that tell the story (extras multiply
  clipping and counting bugs). If a line claims a count ("outnumbered", "hundreds"), plan the shot that proves it.
- For each option, launch a blind script judge (`templates/agents/script_judge.md`) and revise until PASS (all >= 8). Usually 2-3 rounds.
- Keep author scores and the recommended pick hidden from blind judges. Use the same rubric across the five. Only the chosen script gets a full voice take.
- **Storyboard + blind storyboard judge (user request 2026-12-13).** After the script judge PASS:
  1. Write ROOT/storyboard/CAST.md (1 page): setting, time of day, weather, every hero object/person and its look
     (colours, clothes). It is the world the board, and later LAYOUT.md, must agree with.
  2. Draw one `storyboard` panel per line (hand SVG, free; pencil classes in build_review.py). EVERY panel is a CAMERA VIEW:
     what the lens sees at that moment (shot size, angle, move arrow), never a diagram, elevation or labelled cross-section.
     Draw the cast as CAST.md says (night stays night, the driver is in frame, red stays red). Screenshot the page
     (`"$CHROME" --headless=new --disable-gpu --hide-scrollbars --window-size=760,1900 --screenshot=ROOT/storyboard/board_rN.png
     file://<page>/index.html`, CHROME from setup.sh) and LOOK before judging. Panel times: no VO yet, so leave `t` out and
     build_review.py estimates them from spoken words at 200 wpm. Set `spoken` when a line abbreviates a number, date or unit.
  3. Launch `templates/agents/storyboard_judge.md` as a fresh agent that sees ONLY script + CAST.md + the screenshot
     (no renders exist yet; that is the point). PASS = every panel >= 7 on shot / sound-off / continuity / story and
     board >= 8. Fix root causes, re-judge; max 3 rounds; stop early at a plateau (rise < 0.5). When the remaining faults
     are "script gaps" (undefined camera path, no x-ray rule, hero object not marked), fix the SCRIPT (script_vN+1,
     picture column) and re-board; don't keep redrawing. Gas station: 4 -> 5 -> 6 -> 6.5, then plateaued on exactly
     those script gaps, and they are the same beats V3's final judges failed (rushed what-if, x-ray payoff).
  3b. **Glitch (house style, PLAYBOOK §0b).** At most ONE quiet, almost-accidental glitch, usually in the hook, played straight
     (no sting, prop or camera move pointing at it). Write ROOT/script/GAGS.md (one row: line | frames | what the viewer sees). Draw each one on its panel, list them on
     the review page, and pass GAGS.md to the storyboard judge, the director and every later judge.
     When a joke depends on small text, include the actual wording in the phone-size proof with captions. Check the joke in a moving preview before the HD render. See [the CareerExcuse review](../../../projects/career-excuse/review.md).
  4. Rank the passing pairs by clarity, accuracy, continuity and strength of payoff. Present **all five**, with one recommendation, in a single page alongside the voice sample. Show any unresolved judge notes. Use a `variants` item in `templates/review/build_review.py`. Each option has a unique `id`, an array of sentence strings in `lines`, and matching `panels` containing sketches in order. Use one sketch per line by default. Retain the same IDs through revisions.
  5. Wait for approval in interactive mode. Apply comments to the correct variation and line. Rejudge changed scripts and panels and show the updated choices. For overnight, publish the page and select the strongest passing pair without waiting. Log the pick and why.
  6. On approval copy the selected script, storyboard, cast, gag notes and judge reports to the canonical ROOT/script and ROOT/storyboard folders. Record the selected ID and voice. Preserve the five originals. Reconcile LOOK.md with the selected CAST.md and user comments. Only the chosen version advances to paid production. In Phase 7 show its sketches with `ref` frames alongside for comparison.
  **Overlap these steps (user-approved 2026-12-13; saves ~15-25 min):**
  - Use the warm house voice for a short sample once a draft hook exists.
  - Write CAST.md (step 1) and start drawing the board while the script judge runs. Afterwards, redraw only the lines the
    judge changed.
  - Keep in order: ONE artist draws the whole board (continuity is one of the judged lenses), and each blind-judge round
    waits for the redraw before it.
  Evidence (gas station): the blind judge scored the first, diagram-style board 4/10 and named the same faults the
  user saw against V3 (diagrams, missing driver/night/red car/green fascia, rain under the roof), without seeing V3.
  Example: `examples/storyboard_gas/`.

## Phase 4: voice (locks the timeline; SKILL/references/HIGGSFIELD.md)
- Reuse the warm sample’s preset unless the user chose another voice. Compare alternatives only on request or if the preset is unavailable.
  Measure pitch, pauses and pace with `elevenlabs/meas.py`. Listen to each splice with the lines on either side.
  Log it in ROOT/audio/VOICE.md.
- Generate the full take. Tighten silences to <= ~0.16-0.2 s (tighten_vo.py); no atempo. Target: total pause <= 1 s,
  near 192 spoken wpm over the speech span including internal pauses. Verify names, figures, stress and intelligibility. Never pad to the default runtime. See HIGGSFIELD for the measurement method.
- Use the local ElevenLabs output or download the Higgsfield result from its URL. Convert to 48 kHz mono 24-bit WAV, tighten it, and save as ROOT/audio/vo/vo.wav.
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
- Invoke [Foley](../../foley/SKILL.md) when objects move or interact. Spot the beat table on mute. Include the acting beat, material pair, contact, release and any deliberate silence.
- Write ROOT/assets/ASSETS.md: for every item, the asset-ladder rung (BlenderKit key / LIB model / NEW). Read LIB/LIBRARY.md and
  LIB/blenderkit/BLENDERKIT.tsv first. Search the catalog and inspect candidate previews before commissioning anything. Plan people as 1 rigged base per look plus variants (LIB/tools/variants.py), and
  estimate the 3D credits (NEW people: Meshy rigged, 38 each; NEW props/far figures: Hunyuan3D-2 batch ~2 each + ~8 setup if 4+,
  else Meshy 38). Justify each NEW model with the failed view or pose from the earlier rungs.
- Draft the beat table in LAYOUT.md. Include the picture, hero, camera move and [acting and continuity row](../templates/LOOK.md#acting-and-continuity) for each interaction. Track prop owner, support, deformation, release, lasting state and time in clear view across the entire story.
- Resolve SKILL in all briefs to the current checkout, including the companion Foley path. Write ROOT/agents/COMMON.md from `templates/agents/COMMON.md`. Fill {{TITLE}} (the working title), {{ROOT}}, {{N}}, {{LINES}}
  (line ranges plus stressed frames), {{LOOK}} (summarize LOOK.md and point to its selected images, per-beat targets and finish) and {{DEADLINE}} (a 12-hour time).
  For each builder also fill {{AREA}}, {{AREA_DIR}} (its folder, e.g. world/), {{LIB}} (the absolute LIB path, SKILL.md §3b) and {{JOB}} (what to build, real dimensions,
  exposed controls). For judges: {{CANDIDATE}}, {{DURATION}}, {{SBS}}, {{TOPIC}}, {{PRIMARY_REF}}, {{SCRIPT}}, {{BEATS}},
  {{LENS}}, {{ROUND}}, {{PREV_REPORTS}}.

## Phase 6: parallel build (background agents; split by area so they never edit the same file)
- Prove the opening, hardest contact and widest reveal from the same editable Blender world. Check the lead in two views and a loaded grip in motion. Compare matched stills using [the look sheet](../templates/LOOK.md#measure-the-pair). Resolve staging before surface polish. Keep concept art out of the moving footage.
- **2-4 builders** from `templates/agents/builder.md`: world/set, hero machine or prop, people. Each gets its own folder
  and .blend.
- **Captions:** `templates/agents/captions.md`. It can start as soon as the voice is locked.
- **Sound:** `templates/agents/sound.md` plus [Foley](../../foley/SKILL.md). First pass from the planned frames; final sync after the director's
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
Compare the first frame that gives away each answer with the planned word or reaction. Use frames from the actual composite, including captions and reflections. Record early reveals and the last new information before the cut. Follow PLAYBOOK § Viewer questions.
1. **Animatic.** The director renders it locally (360x640), or you render a cloud preview: pass the optional arguments to the generated job script after the frame range
   `<pct> <spp>` = `67 16` (about 723 × 1286 at 16 spp). Use `720x1280` for the assembly size in `asm.sh`.
2. **Automatic gates** (director STATUS): collisions 0; still <= 5%; first change <= frame 3; per-beat look targets in EVERY
   beat; a hero >= 25% of width. **Plus the LINE-TRUTH gate** (director.md; lesson 66): hero area per stressed word, count claims,
   no unproven person-to-person contact, no interpenetration, no pose pops. It costs minutes in Blender and replaces a 75-160 cr render-to-find-out.
3. **Preview cut.** Composite the animatic, captions and first-pass sound. Send both review links immediately. Run the [Foley check](../../foley/SKILL.md) on this render. Verify every visible action against the cue list and the actual frame of contact. Rebuild the mix if needed, remux with `-c:v copy`, send both updated links and recheck.
   - Review the actual opening separately. Watch the full composite muted at 270×480 before consulting the intended reading. Record who paid, acted or changed and what a first-time viewer could mistake. Use a fresh reviewer for that observation.
   - Check all frames around contacts, changes of support or visibility, retakes, text crossings and the loop. Check the acted response in world space as well as screen space. Measure clear aftermath time. Inspect every card over its whole duration.
4. **One preview judge per lens** (`templates/agents/judge.md`, round "preview"), in parallel.
5. **RULE (lesson 29):** if any applicable criterion scores < 8 or a judge requests rework, fix the root causes and re-preview. Do NOT start the final render.
   The preview score predicted the final score exactly on fake Paris. If you must ship anyway (the user asks), say so and why.

## Phase 8: final render, assembly, delivery (SKILL/references/CLOUD.md)
- Confirm a representative remote frame matches the saved look and settings in LOOK.md before scaling up.
- Freeze, upload, render on 6 L40S, rebalance the tail, and stop each box as it finishes, EXCEPT the last one: assemble on it
  (cost rule 5), then stop it.
- Assemble on the last render box (asm.sh), upload, download. Verify frames, duration, audio and a contact sheet you LOOK at.
- For a specific art target, pair the chosen stills on the left with the actual cut on the right, aligned by action. Label the plates, preserve the whole timeline and use the cut’s audio. Keep that reference track out of the film itself. For a moving craft comparison run the command below.
  ```
  bash SKILL/templates/cloud/sbs.sh <primary ref mp4> <ours mp4> renders/side-by-side-v<N>.mp4
  ```
  Then upload it.
- **IMMEDIATELY send the user both links** (the cut and the side-by-side), with the duration and credits spent. THEN start
  the judges. Never make the user wait for the judges.

- Verify the delivered file with [Foley](../../foley/SKILL.md) alongside the independent reviews. Retain raw detections, observed frames and any corrections. Recheck after a remix. A clean transcript alone cannot demonstrate audibility.

## Phase 9: judges and iteration
- Launch 3 judges in parallel (background), from `templates/agents/judge.md`:
  - VISUAL FIDELITY & OBJECT TRUTH
  - MOTION, CAMERA & CADENCE
  - AUDIO, CAPTIONS & DELIVERY
  Each records an unaided first impression before reading previous reports and intended actions. Then mark each prior issue FIXED / PARTLY / NOT FIXED with evidence.
- Report as results arrive: scores, verdict, top 3 changes per lens. When all are in, report the shared root cause.
- **Fix ROOT CAUSES.** Write ROOT/V<N+1>_PLAN.md, grouping the defects into ~4-6 root causes (example:
  SKILL/examples/fakeparis/V2_PLAN.md). Rebuild from the build_*.py files; never stack patch scripts.
- Change the source responsible. For a mix or title fix, reuse the verified picture or clean frames. Verify the unchanged stream, recheck the affected frames, cue alignment, both exports and first/last frame. For a scene fix, use the following render checks.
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
  1. All three judges return SHIP with every applicable criterion >= 8. Then mark SHIP. Write SUMMARY.md and stop.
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
- Record the version history, evidence, user reactions, open defects and stopping reason in the project record. Put transferable rules with evidence in PLAYBOOK.md. Attribute preferences in USER_TASTE.md. Keep story-specific settings and temporary budget exceptions local to the project.
- Append rejected topics to NOVELTY.md and the delivered topic to its "already made by us" list.
- Add new tool gotchas to CLOUD.md / HIGGSFIELD.md. Update RESUME.md.
- **The asset library is saved automatically, with no need to ask (user 2026-12-13).** Do this at phase 5/6 the moment assets are made or vetted, and check it again here:
  - every usable generated model including unused alternates is in LIB/generated/<key>/ with a LIBRARY.md row. Run `python3 assets/library/tools/catalog.py check` and confirm LFS tracking.
  - every reviewed BlenderKit asset (world, props, people agents' bk lists) is a BLENDERKIT.tsv row
  - commit just those LIB paths on the current branch (`git add assets/library/...`; GLBs via LFS); never push unless asked
  - in builder briefs, tell each builder to list its BlenderKit picks AND rejects (key, assetBaseId, verdict, note) in STATUS.md so the coordinator can copy them

## Phase 11 · after publication, when audience data exists

Record the exact cut, date range and sample size alongside stayed-to-watch versus swiped-away, average percentage viewed, retention dips and replays, shares and subscribers gained when available. Map the largest changes to frames, spoken words and newly visible information. Compare similar lengths and audiences. Record one hypothesis and vary one thing in the next comparable Short. Keep these observations separate from judge scores. A spike alone cannot distinguish delight from confusion. This step neither publishes the film nor delays delivery.
