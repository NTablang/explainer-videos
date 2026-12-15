# Storyboard loop, worked example (gas station, 2026-12-13)
- CAST.md: the 1-page cast & world sheet written at script stage.
- board_r0.png + judge_r0.md: the first (bad) board, diagram-style, scored 4/10 BLIND; it names the same faults the user
  saw against the finished V3. That is the proof the loop works without a built video.
- board_r3.png + judge_r3.md: after 3 redraws, 6.5/10, plateau on SCRIPT gaps (underground camera path, x-ray rule,
  hero column marker) -> the next step is a script revision, not more drawing.
- make_board_r3.py: how panels are drawn (SVG helpers: roof_edge, person, macro; a/b/c panels for busy lines).
  NOTE: it reads ../audio/vo/vo.lines.json for line text and --ref adds V3 frames; both only exist because this was
  retro-fitted to a finished video. In a new video, take line text from script_vN.md and leave `t` and `ref` out.
