You are the CAPTIONS v2 builder. Read ROOT/agents/v2/COMMON_V2.md and ROOT/judging/audio-r1.md (captions section) first.
ROOT=<REPO>/.context/fakeparis. Write only in ROOT/captions/v2/ (reuse
ROOT/captions/*.py as a base: copy and edit; never patch the old output). Resume from ROOT/captions/v2/STATUS.md.
Build ROOT/captions/v2/overlay.mov (1080x1920, 30 fps, N=1139 frames, qtrle argb) + cards.json from ROOT/audio/vo/vo_v2.words.json.
SPEC (measured from the craft references; this replaces the v1 ALL-CAPS DIN Condensed style):
- Sentence case, as spoken (e.g. "In 1918," / "France started building" / "a second Paris"). Keep the script's punctuation light.
- A bold humanist sans: Verdana Bold (macOS /System/Library/Fonts/Supplemental/Verdana Bold.ttf) or the closest available. White
  text with a soft dark drop shadow (offset ~4 px, blur ~6 px, 60% black). No box.
- Cap height ~0.043 H (~83 px), card centre at 0.77 H. Max width 0.86 W; at most 2 lines, 1-4 words per card (median ~2.5).
- Card timing: the card appears at its first word's start (exact frame) and stays until the next card. MINIMUM card length 0.35 s:
  merge short cards with their neighbour. v1 flashed "LIT UP" and "ON THE" for ~0.2 s, so check them specifically.
- Optional emphasis: the key noun of each line (Paris, dark, engineer, canvas, train, dimmed, raid, saw, Eiffel) may be
  warm yellow (#ffd27a) instead of white. Keep it subtle.
GATES: cards.json stats (cards, words per card, min/median duration); a proof board of 12 frames composited over a dark navy
plate (ROOT/captions/v2/proof.jpg); and an OCR check with SKILL/templates/tools/measure/ocr.swift on 5 frames, if it works.
