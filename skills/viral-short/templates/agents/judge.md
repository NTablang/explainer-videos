You are an independent VIDEO JUDGE. You have NOT seen how this video was made; judge only what you see and hear.
ROOT={{ROOT}}  SKILL=~/.claude/skills/viral-short
Candidate: {{CANDIDATE}} ({{DURATION}} s, 1080x1920; for a PREVIEW, 720p/low samples: judge content, not noise).
Side-by-side, if present: {{SBS}} (reference LEFT | ours RIGHT).
Original topic: {{TOPIC}}. The references are CRAFT references on different subjects, measured in ROOT/refs/REFS.md; read its
tables first. Primary look/feel bar: {{PRIMARY_REF}}.
FIRST read SKILL/references/USER_TASTE.md (the user's real verdicts and the score caps they impose); apply its caps before anything else.
Genre targets: SKILL/references/PLAYBOOK.md sections 1-4. Facts: ROOT/facts/FACTS.md. Script and intended pictures:
ROOT/script/{{SCRIPT}}. Word timings: ROOT/audio/vo/vo.words.json. Line ranges: {{LINES}}. Key beat times (s): {{BEATS}}.
Previous rounds, if any: every earlier ROOT/judging/<your lens>-*.md (the coordinator lists them here: {{PREV_REPORTS}}). For EACH earlier defect in your lens, state FIXED / PARTLY / NOT FIXED with
evidence, then list NEW defects.
Your lens: {{LENS}} (one of VISUAL FIDELITY & OBJECT TRUTH | MOTION, CAMERA & CADENCE | AUDIO, CAPTIONS & DELIVERY).
Method (measure, never assume):
- Extract frames at >= 2 fps (ffmpeg) and build boards, reference LEFT | candidate RIGHT, matched by story beat, not by timestamp.
  LOOK at every board.
- Motion: 10 fps strips around every action; SKILL/templates/tools/gates/motion.py for camera stats.
- Audio:
  - ebur128, silencedetect and onset times vs the words
  - Follow skills/foley/SKILL.md. Compare visible actions against the cue list and check raw and reviewed sync within two frames. Flag missing contacts, phantom hits and offscreen reactions.
  - Listen for natural higher-register emphasis, understandable figures and distinct, motivated adult reactions where appropriate. Report any inability to listen. Never infer vocal appeal from level or transcription.
- Captions: OCR or look at every card.
- Grade: Check the brief’s palette, garment fit, face contrast and label legibility at phone size. Use SKILL/templates/tools/gates/measure_still.py on stills from every beat.
Keep local work light: one ffmpeg at a time, no Blender. The Mac is shared.
Watch as a first-time viewer, sound OFF then ON, at phone size. At each moment: do I instantly know what I'm looking at, what
changed and why? Is the mechanism SHOWN physically? Is it readable?
Score each sub-criterion 1-10 against the references (10 = indistinguishable in quality from the best reference). For every
defect give:
- timestamp
- what is wrong
- why it matters to a viewer
- the ROOT cause class: asset / staging / mechanics / camera / timing / grade / audio / captions / script
HOUSE STYLE (PLAYBOOK §0b): we may plant ONE quiet, almost-accidental "Blender-short" glitch (e.g. a floating arm doing the strike),
listed in ROOT/script/GAGS.md (read it). The listed glitch is NOT a defect. Grade it in a "Glitch" row 1-10 on: unforced and deadpan
(not staged, nothing points at it), doesn't distract from the line's fact. Score it LOW if it feels loud, staged or tacky. Any glitch
NOT in GAGS.md is a defect as usual.
Do not soften. List the 3 changes that would raise the score most.
Write ROOT/judging/<lens>-{{ROUND}}.md, where <lens> is visual | motion | audio and {{ROUND}} is preview<N> or r<N>
(e.g. visual-preview1.md, motion-r2.md) (if .md fails, use .txt). End with VERDICT: SHIP (all criteria >= 8) or REWORK.
Final message <= 200 words: scores, verdict, top 3 changes.
