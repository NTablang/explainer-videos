# Look sheet · [project and selected variation]

Coordinator copies this to ROOT/refs/LOOK.md. Keep the decisions short. Link evidence from the working folder. Carry the selected CAST.md and this sheet into COMMON.md. Use Absurd Reality in `SKILL/references/IDENTITY.md` from the active skill as the starting point.

## One sentence a viewer can see

- The true surprise, the opening action and what remains a question
- Who has something at stake, who treats it as routine and what proves the answer
- Current brief overrides, selected images and the role of each craft reference
- If comparing art directions, keep the same action and camera. Record separate choices for structure, color and finish.

## Cast and world

| Element | Source and fixed construction | What moves or changes | Evidence and unresolved risks |
|---|---|---|---|
| Lead and counterpart, if present | Face planes, eye line, silhouette, head/shoulder ratio, hand and garment fit | Gaze, weight, gesture, release | Close view, profile or wide, joint test |
| Hero and contact surface | Size, orientation, grip, material, markings | Support and deformation | Approach, contact and aftermath |
| Place and scale | Depth cues, landmarks, traffic, colors by role | Waiting behavior, time cue, reveal | First frame, widest view, frame edges |

Record conflicting references and the chosen version. Record the scene's color settings, light sources, foreground and background texture hierarchy, post grade and approved test frame. Keep the same decisions across all workers.

## Acting and continuity

Copy this row into ROOT/LAYOUT.md for each meaningful interaction. Use one-based frame numbers and seconds. For an absent role give a short reason.

| Line and stressed word | Before and owner | Approach, contact, release | What responds and who notices | Result, next owner and visible duration | Foley, overlay clearance and proof |
|---|---|---|---|---|---|
| [word and frame] | [state, support, intent] | [three frames] | [motion on each side, gaze, recovery] | [first clear through last clear, seconds] | [event or silence, band, frame strip] |

**Example from Hong Kong.** The client has the note. He leans and presses it onto the rug at F128. By F138 the finger is clear and the note remains. Later he relaxes as the offering burns. A silent viewer should distinguish customer, practitioner and paper target.

## Measure the pair

Use the skill Python with Pillow and NumPy. Supply two matched portrait frames with equal aspect and a JSON file. Mark each side independently in its own original pixels, origin top left. Points are x and y. Rectangles are left, top, right and bottom, excluding the last two edges. Use the same names for corresponding subjects. Example coordinates below are illustrative.

```json
{
  "reference": {
    "landmarks": {"leftEye": [180, 220], "rightEye": [240, 235]},
    "boxes": {"tool": [180, 780, 620, 975]},
    "patches": {"leather": [350, 850, 400, 875]}
  },
  "candidate": {
    "landmarks": {"leftEye": [173, 221], "rightEye": [238, 240]},
    "boxes": {"tool": [177, 780, 605, 974]},
    "patches": {"leather": [335, 855, 385, 880]}
  }
}
```

```sh
"$SKILL/.venv/bin/python" "$SKILL/templates/tools/gates/compare_look.py" reference.png candidate.png marks.json --out comparison
```

Keep report.json and side-by-side.jpg. Compare at reference dimensions. Record native resolution, frame, view, occlusion, measurement uncertainty and whether captions are present. For a person in matched poses, mark the pupils, nose, lip center and chin. Add the head and shoulder boxes, seat or foot contact, elbow, wrist and grip when visible. Record head width divided by shoulder width, pupil spacing divided by head width and the hand's distance from its support. Check one profile or wide for silhouette drift. Use the report's pixel coordinates or proportions from the same view. Treat foreshortening, cropping and occlusion as sources of uncertainty. Do not grade raw distances across different poses.

Use clean patches of the same material under comparable lighting. A fixed screen window can include a different object after a move. Mark missing features explicitly in review. Self-compare for zero and try a known wrong pose. A small average difference cannot clear a missing actor.

## Review record

| Version and beat | Reference vs export | What a new viewer saw | Cause and smallest fix | Recheck and remaining gap |
|---|---|---|---|---|
| [version, frame span] | [pair, crop, landmarks, material] | [silent read, then sound] | [owner and source change] | [before/after, joins, verdict] |

Record the five roles of opening, contact, transfer, consequence and scale when applicable. Add each unique reveal, the ending and the replay boundary. For publication feedback record the cut, observation window, audience sample and one testable hypothesis separately from judge scores.
