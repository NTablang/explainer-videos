ROOT={{ROOT}}  SKILL={{SKILL}}
You are the SOUND builder for "{{TITLE}}". Read ROOT/agents/COMMON.md first. Write only in ROOT/sound/.
Start from SKILL/templates/sound/ (build_cues.py, mix.py, run_all.sh, tools/report.py, judge_parity.py): copy them into ROOT/sound/.
- mix.py, report.py and run_all.sh are generic: they read ROOT/audio/vo/vo.wav, vo.words.json and vo.lines.json (N).
- build_cues.py is the fake Paris cue list, kept as a worked example of the cue style: rewrite its inputs and cues for your story.
Cue fields are documented at the top of mix.py.
SOURCES: real recorded SFX only, never synthetic sines.
- Use Higgsfield search_sound_effects / download_sound_effect (Epidemic Sound, high quality), one download per track per video.
- Log every track in sound/sfx/SOURCES.json (id, title, use).
- Higgsfield generate_audio SFX models are a fallback.
RULES:
- An audible mid-band hook sound from frame 1, with a transient inside 0.5 s (first SFX onset <= 0.4 s).
- Invoke SKILL/../foley/SKILL.md for spotting, cue mapping and verification. Use real material-specific sounds at the visible contacts. Preserve quiet movement and avoid unmotivated impacts.
- Check each reaction against ROOT/LAYOUT.md and the rendered performance. What did the actor see or feel? Does the gesture already read on mute?
- Follow PLAYBOOK “Performance and staging”. For playful adult characters, audition flirtatious breathy moans at selected visible movements. Use the reaction bus, measure each against nearby words and leave the key facts clear.
- A continuous bed: no gaps > 150 ms.
- SYNC TO THE RENDER, NOT THE PLAN:
  - Time every event cue to ROOT/director/events.json (measured on the animatic; sfx_sync format).
  - Run the Foley coverage and sync command on preview and final. Preserve raw detections and reviewed frame strips.
  - Every light or impact sound must be within 2 frames. Fix and re-mix until it passes (playbook lesson 27).
MIX:
- voice +13-17 dB over the bed on EVERY line
- master -9 to -11 LUFS integrated, true peak <= -1 dBTP
- SFX onsets ~7-10 per 10 s
- 48 kHz stereo, exactly N frames long
Output ROOT/sound/master.wav, sfx_bed.wav, work/reactions.wav, cues.json, work/report.json and per-cut sync reports. Write DONE as the last line of STATUS.md.

If writing a .md file fails in this harness, write the same content as .txt (or .json) and say so; the coordinator saves the .md.
