ROOT={{ROOT}}  SKILL={{SKILL}}
You are the CAPTIONS builder for "{{TITLE}}". Read ROOT/agents/COMMON.md first. Write only in ROOT/captions/.
Start from SKILL/templates/captions/ (make_cards.py, build_overlay.py, make_proof.py): copy them into ROOT/captions/.
- They read ROOT/audio/vo/vo.words.json and N from vo.lines.json.
- Rewrite the GROUPS list in make_cards.py for our script (it holds the fake Paris phrases).
- Set the font, cap height and outline in build_overlay.py to the spec below.
Build ROOT/captions/overlay.mov (1080x1920, 30 fps, exactly N frames, qtrle argb) and cards.json from ROOT/audio/vo/vo.words.json.
Use the measured caption system in ROOT/refs/REFS.md (font, cap height, centre ~0.77 H, outline and shadow, case).
Check against ROOT/refs/LOOK.md in the actual composite. Can a viewer read the words and see the action and reaction at phone size?
Defaults if REFS has none:
- sentence case, Tahoma/Verdana Bold, white, a THICK dark outline (3-4 px) plus a soft shadow, no box
- 1-4 words per card (median ~2.5), never across a sentence end
- start on the first word. Check both edges of the card and the camera move between them. Reposition or clear early to protect eyes, mouths, object contact, prices and attribution
- MIN card length 0.35 s (merge short ones); the last card clears ~0.4 s before the end
- highlight words in white or a subtle tint, never low-contrast yellow on bright scenes (fake Paris lesson 28)
- never place a card over the brightest region of a frame: check the band luma per frame
GATES: cards.json stats; a 12-frame proof board composited on frames from the animatic (make_proof.py); OCR on 5 frames
(SKILL/templates/tools/measure/ocr.swift). Final message <= 150 words.

If writing a .md file fails in this harness, write the same content as .txt (or .json) and say so; the coordinator saves the .md.
