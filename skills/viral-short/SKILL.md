---
name: viral-short
description: Create original vertical 3D explainer Shorts from a topic, genre or open idea request. Research facts and novelty, offer five paired scripts and storyboards with a narration sample, reuse 3D assets, animate in Blender, synchronize Foley, render and review. Use for /viral-short or requests to make an explainer video. Overnight mode chooses a direction without waiting.
---

# /viral-short: topic to finished, judged Short

Use this checkout’s `skills/viral-short` as SKILL. Resolve the sibling [Foley skill](../foley/SKILL.md) and `assets/library` from the same repo, even when invoked via a symlink.
Proven on: the rivet video (user: "I really really love it" on v4), the sprinkler short (dropped: not original) and fake Paris
(v1 judged 4/10, v2 judged 6.5-7/10). Their lessons are folded into `references/PLAYBOOK.md`.

## 0. Operating mode: user-present until the storyboard is approved, then AFK
**Before the storyboard approval (user request 2026-12-13): the user is present.** Run topic, facts, script, the blind
storyboard judge loop and the narration sample on your own, then send ONE review page (five paired variations + a warm voice sample, §6b)
and END THE TURN to wait for the pasted `review_answers`. If they ask for changes, apply them (re-judge if the board
changed), re-send the page and wait again. Stop waiting only on an `approve` verdict for the storyboard. A voice left
blank = the warm house voice unless unavailable. Approve only the chosen script and its matching storyboard. Genre mode also waits for the topic pick.
**Overnight mode (user request 2026-12-13) skips every stop.** Turn it on when the request says so in any words:
`--overnight`, "unattended", "end to end without my approval", "no approvals", "while I sleep". Then:
- Still run the blind storyboard judge loop and still build + publish the storyboard + voice page (so the user can look later),
  then proceed with the highest-ranked passing board and the house voice unless the brief specifies another voice. Log both under "Decisions made for you".
- Genre mode: take the #1 idea from the top-10 table yourself (log the table + why) instead of waiting.
- Everything else is the normal AFK mode below, from the start. Put the page link in SUMMARY.md so the user can review later.
Without such words, the storyboard + voice page is a real stop.
**After the storyboard is approved (or from the start in overnight mode): the user is AFK (or asleep).** The job is the best possible video with as little user
intervention as possible. Assume they walked away and will read the results later. Every rule below serves that goal:
- **Don't block on the user.** When a choice comes up, make the best call from the playbook, the measurements and the
  judges, write it in CHECKPOINT.md under "Decisions made for you" (what, why, how to reverse it), and keep going. No AskUserQuestion,
  and never end a turn with a question while work remains. The only deliberate stops come before this point: the genre-mode
  topic pick and the storyboard + voice review page.
- **Keep the pipeline moving.** Long work runs in background agents and cloud boxes. While waiting, do the next independent task;
  use a timed wake-up or monitor instead of ending the turn. A finished turn with unfinished work is a failure of this mode.
- **Quality is driven by the judges, not the user.** Iterate on your own (PIPELINE phase 9: autonomous fix loop with stop rules
  and a credit cap) until the video ships or the stop rules fire. The user should come back to the BEST version, not a v1
  and a question.
- **Real blockers don't stop the pipeline.** For something only the user can do (a login or paid account, publishing, pushing
  to git, buying credits, going over the credit cap), take the best workaround, carry on, and list the need under
  "Needs you" in the summary.
- **Leave a "while you were away" summary** (ROOT/SUMMARY.md and the final message), readable cold in 1 minute:
  - the best cut's link and the side-by-side link
  - the judges' scores per version
  - credits spent
  - decisions made for you
  - what "Needs you" (usually nothing)
  - the one or two things that would most improve the video
- The safety rules still hold while the user is away: stop GPU boxes, never print secrets, original topics only, the credit cap.

## 1. Read first (in this order, fully)
1. Read [USER_TASTE.md](references/USER_TASTE.md) for the user's verdicts. Apply the [Miss Ventures Shorts checklist](references/USER_TASTE.md#miss-ventures-shorts-checklist) when choosing topics, writing hooks and reviewing cuts. Every judge reads the verdicts before scoring.
2. `references/PLAYBOOK.md`: the law. Measured genre DNA, every lesson (§3 rivet, §3b fake Paris), the review rules, tooling
   gotchas and the pre-flight checklist.
3. [Absurd Reality](references/IDENTITY.md) defines the creative and visual identity. Use it in every production brief.
4. `references/PIPELINE.md`: the phase-by-phase flow with gates. Follow it step by step.
5. Per phase: `IDEATION.md` and `NOVELTY.md` (topic), `HIGGSFIELD.md` (voice, images, 3D, SFX, uploads), `CLOUD.md`
   (render and assembly).
6. Worked example of every artefact: `examples/fakeparis/`:
   - REFS, FACTS, script and script judge
   - VOICE, ASSETS, LAYOUT
   - the V2_PLAN root-cause plan
   - round-2 judge reports
   - the CHECKPOINT log

## 2. Mode: decide from the argument
| Argument | Mode | What happens |
|---|---|---|
| (none) | **invent** | Brainstorm >= 30, novelty-check the best 12, score them (IDEATION.md), announce the #1 pick in 3 lines, then run the full flow without waiting. |
| a specific topic ("fake Paris", "why ski bindings release") | **topic** | Novelty-check it. If CLEAR, run the full flow. If COVERED, don't stop: pick the closest ORIGINAL angle or adjacent topic (IDEATION.md), log the evidence and the switch under "Decisions made for you", and run the full flow on it. If BORDERLINE, continue only with a clearly different angle; otherwise switch the same way. |
| a genre or category ("odd business ideas", "WWII inventions") | **genre** | Brainstorm >= 25 in the genre, novelty-check them all, print a **top-10 table** (hook line, what we'd show, best existing match + views + link, score). **STOP and wait** for the user's pick (overnight mode: take #1 yourself), then run the full flow. |
If unsure whether it's a topic or a genre, treat it as a genre.
**Overnight flag:** any mode + `--overnight` (or "unattended" / "end to end without my approval" / "no approvals") = no stops at
all (§0). Example: `/viral-short why do bridges have expansion joints --overnight`.

**The novelty check is ALWAYS run, in every mode** (`references/NOVELTY.md`):
- `templates/tools/check_novelty.py`: >= 3 phrasings, every Zack D. Films title and a YouTube-wide search
- plus WebSearch for TikTok, Reels and big channels
Never script a topic that an existing Short or explainer with >= 1M views already covers.

## 3. Standing rules from the user (always in force)

### Defaults for new productions

Use the current brief first. The following are creative defaults. Reference medians describe other videos.
- **Identity.** Tell an extraordinary truth with deadpan precision. Make the first frame recognizable on mute through carved silhouettes, articulated hands, tactile materials and saturated color. Direct a specific human response. Use the [Hong Kong study](../../projects/villain-hitting/carved-remake.md) to calibrate judgments.
- **Moving image.** Build the full performance in editable Blender scenes. Use Higgsfield GPUs for Blender whenever practical. No AI video generation. Supplied and generated stills can guide design. Keep comparisons separate from the moving film.
- **Five directions.** Write five distinct scripts, one sentence per line. Pair each with its own camera-view sketches. Offer all five in one review and produce only the selected direction. See PIPELINE phase 3.
- **Color.** Choose the roles of scarlet, cobalt and sunflower against rich black, ivory and brass in the [look sheet](templates/LOOK.md). Test the hero, skin tones, shadow detail and lettering at phone size. Preserve factual colors and use another palette when the story needs it.
- **Voice.** Use the [warm preset](templates/audio/elevenlabs/warm.json) near 192 spoken wpm unless the brief says otherwise. Keep natural pitch and complete each statement, especially the last one. Follow [voice direction](references/HIGGSFIELD.md#voice-direction-for-either-provider) for samples, fallbacks and measurement.
- **Performance.** For playful adult scenes, use audible, breathy, flirtatious vocal reactions on selected character movements. Give each a visible motivation. Keep the hook and payoff intelligible. See [performance notes](references/PLAYBOOK.md#performance-and-staging).
- **Object sound.** Invoke [Foley](../foley/SKILL.md) for every production with object interactions. Plan contacts at layout, build separate physical and reaction tracks, then verify both preview and final. Read and run the linked instructions directly if the command is unavailable.

### Production rules
- **House style: at most ONE quiet, almost-accidental "Blender-short" glitch** (user 2026-12-13, revised after v3 felt tacky).
  Example: a floating arm doing the strike while she sits calmly. Play it totally straight: no prop, sting or camera move pointing at it.
  Never a gag reel. Rules are in `references/PLAYBOOK.md` §0b.
- **Original topics only.** Reference videos are for CRAFT (pacing, camera, sound, captions), never the same subject or shots.
- **Times:** always 12-hour clock with am/pm (e.g. 7:44p), never 24-hour. Take the time from `date`, never guess.
- **Never make the user wait for the judges.** The moment a cut is assembled, send its link and the side-by-side link, THEN
  launch the judges. The same for every re-cut and preview.
- **Measure, never assume.** Every claim about a reference or our output comes from a saved measurement.
- For each important beat, apply [Viewer questions](references/PLAYBOOK.md#viewer-questions) at script, board and preview.
- **Real assets first, via the asset ladder:** (1) free BlenderKit, (2) our paid-model library `LIB`, (3) only then a new
  Higgsfield image-to-3D model, which is then ADDED to LIB. Preview every asset and LOOK. Every object must be
  recognisable in a still with the sound off. One continuous world, one continuous camera, mechanisms shown physically.
- **Independent judges** grade against the reference and a first-time viewer. Fix root causes; never stack patch scripts.
- **Checkpoint everything:**
  - ROOT/CHECKPOINT.md (append-only log)
  - saved agent prompts in ROOT/agents/
  - a STATUS.md per agent ending "DONE <time>"
  - ROOT/RESUME.md (top line = newest status) plus one pointer line in the shared `<cwd>/.context/RESUME.md`
  - resumable renders
  - **When:** append to CHECKPOINT.md (12-hour time) at every phase gate, every agent launch or finish, every spend (credits plus
    the job/media/GPU box IDs), every decision the user makes, and before any long wait. Rule of thumb: if this session died now
    (a power cut), a new session must be able to resume from the files alone, including finding and stopping any live GPU box.
- **Parallelise with multiple background agents.** Give each agent its own folder; never two editing the same file.
- **Higgsfield spend is pre-approved** (GPU, TTS, generations). Spend efficiently, stop every GPU box the moment it's done,
  and report the credits at each delivery.
- **Local machine:**
  - Blender only headless, via `templates/blender/tools_bl.sh` (a lock: one Blender at a time).
  - Never touch the user's open GUI Blender.
  - The Mac is shared with other Claude sessions: announce heavy local batches.
- **Never print or commit secrets** (e.g. an ElevenLabs key in .env). Commit to git only when the user asks, EXCEPT the asset library (next rule), which is committed automatically.
- **Progress:** when asked for status, use the /progress skill format if available (a % table with 12-hour ETAs).

## 3b. Cost rules (user-approved 2026-12-11; fake Paris cost 468 credits, under these rules the same video is about 295)
`LIB` = `<repo>/assets/library/` in the active checkout. Resolve it from `$SKILL/../../assets/library`. Read its LIBRARY.md at phase 5.
1. **Asset ladder.** Use free BlenderKit first (LIB/blenderkit/BLENDERKIT.tsv lists assets we already vetted; fetch.sh re-downloads).
   Test reusable bases with the necessary silhouette, materials, hands and movement before changing rungs. Generate new (38 cr) only if both fail. Every new GLB goes into
   LIB with source.jpg, stats.json, preview.jpg (LIB/tools/lib_preview.py) and a LIBRARY.md row (generation method, credits).
   **Save to LIB automatically, without asking (user 2026-12-13):**
   - Before generation run `python3 assets/library/tools/catalog.py search` with role or clothing terms. Preview suitable matches and test a rig variant. Fetch missing LFS objects before rejecting a candidate.
   - Save each usable generation immediately, including alternates. Follow [library intake](../../assets/library/LIBRARY.md#save-each-new-model), run `python3 assets/library/tools/catalog.py check` and verify LFS tracking. Keep private job IDs in CHECKPOINT.md.
   - after asset vetting: every BlenderKit asset you reviewed goes into LIB/blenderkit/BLENDERKIT.tsv as ok / REJECT / unused, with a note
   - then `git add` only those LIB paths and commit on the current branch (GLBs go through LFS)
   - never sweep in other files, and never push unless asked
   Who generates rung 3 (tested 2026-12-11): **people = Higgsfield Meshy rigged** (38 cr; open-source faces broke). **Props and far-background figures = open-source Hunyuan3D-2 on a rented L40S** (~2 cr/model + ~8 cr setup), when 4+ such models can be batched on one box; for 1-3 models Meshy is simpler and about the same cost. Recipe: references/HIGGSFIELD.md.
2. **One character + variants.** Animation here means editable 3D rig clips for Blender. Generate at most one rigged person per look, and make it **rigged + animated in ONE job**
   (never static then rigged). Build crowds with LIB/tools/variants.py (tints, scale, clip offsets, accessories). All Meshy rigs
   share one 24-joint skeleton, so any clip drives any rig.
3. **Voice sample.** Use one or two short lines. Render the whole script only with the selected voice.
4. **Preview gate.** Render a 720p/16-spp preview (~16 cr), judge it, and fix it before ANY full-resolution render. Never do a final render to find problems.
5. **Assemble on the last render box.** No separate assembly box; run asm.sh on the box that finishes last, after the others stop.
6. **Partial re-renders.** For fix passes, run templates/tools/gates/scene_diff.py (dump old + new, then diff).
   PARTIAL means copy the old frames into the new out dir, delete the listed frames, and render.py fills only those.
   FULL (a global, grade, light or camera change, or more than 60% of frames) means re-render everything. Check the seams.
7. **Credits.** If the balance runs low, tell the user that plan credits (~2¢ each) beat top-up packs (~5.5¢ each) before buying packs.
8. Report credits per phase in CHECKPOINT.md and at each delivery.

## 4. The flow (details and gates in references/PIPELINE.md)
| # | Phase | Output | Gate |
|---|---|---|---|
| 0 | Setup: `bash SKILL/setup.sh`, ROOT=`<cwd>/.context/<slug>/`, CHECKPOINT and RESUME | folders, checklist | setup prints all tools |
| 1 | Topic + novelty | topic/NOVELTY.md (+ IDEAS.md) | CLEAR (if not, switch to an original angle and log it; genre mode waits for the pick) |
| 2 | Facts agent + craft-refs agent (parallel) | facts/FACTS.md, refs/REFS.md, refs/LOOK.md | every number sourced or measured |
| 3 | Five script and board pairs, blind reviews, one selection page with a narration sample | script/script_vN.md, storyboard/CAST.md, storyboard/judge_rN.md, review artifact | script judge PASS (all >= 8); storyboard judge PASS (every panel >= 7 on all lenses, board >= 8) or plateau -> fix script gaps; page sent; **WAIT for the user's approve** (the last stop; AFK from here on). Overnight mode: don't wait, lock your picks |
| 4 | Voice for the selected script | audio/vo/vo.wav, words, lines | pauses <= 1 s, pitch and spoken pace checked against the brief |
| 5 | Layout + contact plan with Foley + COMMON.md | LAYOUT.md, agents/COMMON.md | every line has a hero and a stressed-word frame |
| 6 | Parallel build: builders, captions, sound, director | packed .blends, overlay.mov, master.wav | STATUS DONE + measured gate stills |
| 7 | Preview: animatic + gates + preview cut to the user + preview judges | renders/<slug>-v<N>-preview.mp4 | Foley coverage and sync plus all automatic gates; **all three judges pass every applicable criterion at 8 or higher before the final render** |
| 8 | Final: cloud render, sound re-sync, assembly, side-by-side | renders/<slug>-v<N>.mp4 + side-by-side | frames == N, sfx_sync all within 2 frames; **send links at once** |
| 9 | 3 judges, then the AUTONOMOUS fix loop (root-cause plan → fix → preview → partial or full render → judges) | judging/*-r<N>.md, V<N+1>_PLAN.md, SUMMARY.md | loop until SHIP (all >= 8) or a stop rule fires (PIPELINE phase 9) |
| 10 | Write the lessons back | PLAYBOOK.md, USER_TASTE.md, project record, NOVELTY.md lists | Distinguish verdict, measurement and inference |
| 11 | Audience follow-up when available | Audience observations by cut and time window | Optional after publication. Never blocks delivery |

If ROOT already exists with a CHECKPOINT.md, **resume** from its last log line instead of restarting.

## 5. Templates and tools (copy into ROOT before adapting them to a project)
- `templates/review/`: review.html + build_review.py: the user review page (choice / approve / storyboard / text), §6b.
- `templates/agents/storyboard_judge.md`: the blind storyboard judge (PIPELINE Phase 3). Example run: `examples/storyboard_gas/`.
- `templates/agents/`: briefs with {{PLACEHOLDERS}}: COMMON, facts, refs, script_judge, builder, director, captions, sound,
  judge. `example_fakeparis/` holds the real filled-in briefs.
- `templates/tools/check_novelty.py`: novelty checker (`--refresh-zack` re-downloads the Zack title list in data/).
- `templates/tools/gates/`:
  - compare_look.py compares manually marked portrait frames, landmark error, subject bounds and material patches. Use [LOOK.md](templates/LOOK.md).
  - measure_still.py: mean, p95, saturation, warm%
  - gate_collide.py: camera clearance in Blender
  - gate_motion.py + motion.py: still %, cuts, first change
  - sfx_sync.py: picture events vs sound onsets on the final mp4
- `templates/tools/measure/`: reference measurement (measure.sh, measure2.py, ocr.swift), BlenderKit (bk.py),
  preview_asset.py, aggregate.py.
- `templates/audio/`: meas_vo.py (F0, pauses, wpm per take), tighten_vo.py (shorten silences on word gaps).
- `templates/captions/`: make_cards.py, build_overlay.py, make_proof.py (fake Paris versions; edit their CONFIG and GROUPS blocks).
- `templates/sound/`: build_cues.py, mix.py, run_all.sh, tools/ (report, judge_parity); fake Paris versions.
- `templates/tools/gates/scene_diff.py`: per-frame scene-state diff, which decides PARTIAL vs FULL re-render (cost rule 6).
- `LIB/tools/`: lib_preview.py (stats plus preview for a library GLB), variants.py (crowd variants from one rig).
- `templates/cloud/patch/`: THE standard cloud render (zstd patch + one box.sh for preview and final; README inside).
- `templates/cloud/`: job.tmpl, render.py, asm.sh, sbs.sh (older per-chunk flow). `templates/blender/tools_bl.sh` is the Blender lock wrapper.
Python: `SKILL/.venv/bin/python` (numpy, scipy, soundfile, PIL, yt-dlp). Blender Python for motion.py:
`/Applications/Blender.app/Contents/Resources/5.1/python/bin/python3.13 -I`.

## 6. Talking to the user (who is probably away; §0)
- Short status lines while working: what you're doing now, plus 12-hour times. Write every message so it reads cold
  later: links, numbers and outcomes, not "see above".
- End with the "while you were away" summary (§0). Never end a turn waiting on a question, except for the genre-mode pick.
- At each delivery: the links (mp4 and side-by-side), duration, frames, credits spent, then the judges' scores as they arrive.
- Be honest about weaknesses. Never call something fixed without a measurement.


## 6b. User reviews in a page, not in chat (user request 2026-12-13)
Whenever the user must pick or approve something (genre top-10 pick, script, voice, look stills, any judgement call), do NOT dump a
blurb + loose audio files in chat. Build a review page instead:
1. For the five script and board pairs use one `variants` item plus a voice `choice` containing the warm sample. Add other options only when comparing voices. Use `storyboard` for single-board revisions and drift checks. Write a spec JSON (`templates/review/build_review.py` docstring: items of kind `variants` (five pairs), `choice` (options with audio/image/facts and
   your `recommended` pick), `approve` (script lines; per-line comments), `storyboard` (one low-fi sketch panel per
   script line, per-panel comments; PIPELINE Phase 3), `text`).
2. `SKILL/.venv/bin/python SKILL/templates/review/build_review.py spec.json <cwd>/.context/artifacts/<dir>` (embeds the clips; <= 8 MB).
3. `PublishArtifact(directory=<dir>)` (Conductor MCP) and put the returned `<artifact …>` embed on its own line in the reply,
   with a 1-line /plain-eng note. Conductor template: `short-review` (if it's missing, `CreateArtifactTemplate` from
   `templates/review/review.html`; after editing review.html, copy it into the workspace and `UpdateArtifactTemplates`).
4. The user presses **Copy answers** and pastes `{"review_answers": "<review_id>", "answers": {...}}`. Apply it, log it in CHECKPOINT.md.
The five-variation + voice page is the one page you WAIT on (end the turn; the user pastes answers), except in overnight mode (§0). Any later page (look stills,
V2 options) is AFK: build it, proceed with your recommended pick, and say the page can override it.
