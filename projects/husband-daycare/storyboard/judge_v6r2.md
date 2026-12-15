# Storyboard judge round 2 (LAST): board_v6r2 vs script_v7 (independent, script stage, no render seen)
Inputs read:
- script/script_v7.md
- script/GAGS.md
- storyboard/CAST.md (script_v7 wins where they differ)
- LAYOUT.md
- storyboard/judge_v6r1.md
- storyboard/board_v6r2.png (760x1500 px; read in full, then as 2x crops per row)

Sightline checks are plain geometry from the LAYOUT coordinates. I assume a 9:16 frame with a horizontal FOV of about 35-40 deg, which gives a half-angle of about 18-20 deg.

## 1. Per-panel grades (0-10)
| panel | A shot | B sound-off | C continuity | D story | one-line fix |
|---|---|---|---|---|---|
| 1a (0-2.5) | 8 | 7 | 6 | 7 | The hand-off now reads: the camel sleeve with the ring lowers the grey cuff into the black palm. Two problems remain. The reception desk at (0.3, 0.7) sits dead centre, 1.0-1.45 m in front of C1 (0.3, 1.9) looking south, and it is missing. Draw its edge, jar and teddy at frame bottom, or move the desk. Add the pull-back arrow. |
| 1b (2.5-4.9) | 6 | 5 | 5 | 5 | Three problems. (1) Klaus and the minder stand exactly where the desk should be. (2) The wife pays while already up on the stairs, facing the lens: there is no "walked out" and no door swinging. (3) The minder is faceless and the wife's face is two dots. Fix: she pays at the desk at the stairs foot, then turns her back and climbs while the door swings, and Klaus's head turns up after her in 3/4 profile. |
| 2a (4.9-6.7) | 5 | 7 | 7 | 6 | Three problems. (1) The door fills the frame. Seen by a tilt from C1, 4.9 m away, the 1.2 m door is only about 40% of the frame width. Either draw the stair walls framing a smaller door, or script a dolly or lens change. (2) The move arrow points right, not up. (3) SHOP fails: "SCHUHE" is German and the red mounds don't read as shoes. Use a big high-heel icon or shoes in the window, and draw the wife in profile, walking toward it, not standing face-on. |
| 2b (6.7-9.9) | 6 | 6 | 4 | 6 | LAYOUT has the sofa at (2.4, 3.6) facing EAST to the TV on the east wall. A camera looking east therefore sees the husbands' BACKS. The board turned them to face the lens with the TV behind their heads, so nobody is watching football. The flat slab with white bars reads as a panel desk, not a sofa. The card table has no players, although the script asks for 2. |
| 3a (9.9-11.6) | 7 | 8 | 6 | 7 | FEE lands: a clear "10 €" sign with a hanger pictogram and a note going into a glass jar. But the hand is bare skin with no black sleeve, so it isn't identifiable as the minder's. The certificate at (0.9, 0.3, z 1.5) should hang on the wall behind the desk in this south-east view, and it is missing. |
| 3b (11.6-16.2) | 6 | 6 | 5 | 6 | Five problems. (1) Klaus is drawn frontal, not 3/4. (2) The bottles float at the minder's chest and hide her whole face, instead of landing in the FOREGROUND by his elbow. (3) The sticker is already on; the press is never shown. (4) The sign, jar and teddy from 3a all vanish within the same camera move. (5) The wall behind is bare. |
| 4 (16.2-19.4) | 4 | 4 | 5 | 4 | The camera geometry is impossible. C4/C5 head south-east, and from (-0.3, 1.3) the stairs lie about 45-55 deg right of the axis, i.e. outside a 9:16 frame. The panel instead shows a south-facing view straight up the stairs, which needs an unscripted 45-deg yaw. The script also puts the stairs at frame RIGHT, not centre. SCARED is NOT fixed: the "o" mouth still reads as surprise, and Klaus looks into the lens, not over his shoulder at the door. Nobody is leaving through the door, and Uwe also faces the lens. |
| 5 (19.4-23.3) | 6 | 5 | 4 | 6 | This is meant to be a held camera, but the background jumps from the stairs/door in 4 to a bare red wall in 5. The three figures stand in a row facing the lens like a line-up. The teddy ID badge sits on the minder's chin and reads as a BEARD. Her face and her warm smile never show. The hand-holds are tiny blobs at the edge of her body. The certificate hangs high above their heads instead of at eye height behind the desk, and the desk and the teddy on it are missing. |
| 6a (23.3-26.1) | 7 | 6 | 5 | 6 | The dangling rope on the brass post reads well. But the three walk level with their arms crossed over, which reads as friends walking arm in arm, not being led. The feet are CROPPED, so the one planned glitch (Klaus's sliding feet) is invisible. The sofa again faces away from the TV. Put the minder half a step ahead, holding their hands at hip height, with the feet in frame. |
| 6b (26.1-28.2) | 7 | 6 | 7 | 7 | TOY CARS and "grown man" land. But the line from the remote to the car reads as a STRING, so it looks like a pull toy on a leash. The man is drawn standing or striding, not kneeling. Draw the antenna upright on the remote and put him on one knee, grinning down at the car. |
| 6c (28.2-28.9) | 7 | 8 | 7 | 6 | The clock now reads 6:00 (thick short hand on 6, long hand on 12), and the fish tank to its right matches LAYOUT. But the panel timing is still v6's 0.7 s, starting 0.1 s before "six" (28.3 s). script_v7 has the clock in frame from 27.4 s. Re-time the panel to 27.4-28.9 and show the fast spin after six. |
| 7 (28.9-32.1) | 5 | 7 | 5 | 7 | OUTNUMBERED reads (7 reporters against 3 men, with flashes, cameras and a boom), but the panel is not the scripted shot. From the scripted C8 position, (1.4, 5.6) looking south-east, the rope and desk would sit at frame RIGHT and the husbands would be seen from behind and their left. The board shows the TV at top centre and the rope across the bottom. Klaus is at the left, not in the middle, and has no beer. The desk is missing. The panel ends at 32.1 s, but the script ends at 33.05 s. |

Panels below 7 on at least one lens: 1a, 1b, 2a, 2b, 3a, 3b, 4, 5, 6a, 6b, 6c, 7. That is all 12.

## 2. Board score: 6/10 (up from 5)
Three biggest problems, root causes first:
1. **The v7 camera path was written as coordinates but never sightline-checked against LAYOUT, so the board cheats geometry everywhere.** Four collisions:
   - **Desk in C1's sightline.** The new desk at (0.3, 0.7) sits squarely between C1 (0.3, 1.9) and the stairs foot. Panels 1a, 1b and 4 simply omit it.
   - **Sofa facing away from every camera.** The sofa faces the east-wall TV, and every garden camera (C3, C6, C8) looks east or south-east. They can only see backs, so 2b, 6a and 7 turned the husbands around to face the lens and the TV.
   - **C4/C5 heading.** These cameras head south-east, which cannot hold "the stairs behind him" (4).
   - **C8 is not a pull-back.** Its target (1.4, 5.6, h 2.7) is about 0.4 m from the north wall, about 0.4 m from the palm at (1.0, 5.7), and 0.3 m under the ceiling. From the clock it is a push toward the wall plus a yaw of about 135 deg.

   Fix the root cause: greybox LAYOUT in Blender, put the C1-C8 cameras in, and render those 12 frames as the next board. Hand-drawn panels will keep hiding these collisions.
2. **The acting beats are still not designed: characters face the lens instead of their motivating object.**
   - SCARED (4) is still a surprised "o" aimed at the viewer.
   - The minder, the co-hero, has no readable face on the entire board:
     - 1b: no face drawn;
     - 3b: hidden behind the bottles;
     - 5: the badge reads as a beard;
     - 6a: seen from behind.
   - The wife never visibly walks out (1b).
   - Line 5 is a line-up, not "took their hands".
   - "Led" in 6a reads as arm-in-arm.
3. **The board is not synced to script_v7.**
   - The panel times are still v6's (up to 0.5 s off: line 4 starts 15.68 vs 16.2 on the board; the end is 33.05 vs 32.1).
   - 6c's clock arrives late.
   - The feet are cropped, so the glitch is invisible.
   - The panel labels are still truncated mid-word on every panel.

## 3. Status of the round-1 problems
| r1 problem | status | note |
|---|---|---|
| Panel labels cut off | NOT FIXED | Every label is still cut off ("1a she lowers his hand i…"). |
| "Copy answers" overlapping the buttons | FIXED | |
| 1a: hand-off reads as a handshake | FIXED | The camel sleeve and ring lower the grey cuff into the black palm. No pull-back arrow (minor). |
| 1b: tear-off, door swing, Klaus's head, blank faces | PARTLY | "17" is held out, but there is no pad and no tear. The door state is ambiguous. The faces are still blank. |
| 2: street shot from outside the room | FIXED | It is now seen through the door glass, though the door is over-scaled (see 2a). |
| 2: HAMBURG cue | FIXED | "NOX BAR / HAMBURG" sign. |
| 2: no picture of husbands parked | PARTLY | 2b was added, but the sofa orientation is wrong and the card table is empty. |
| 3a: jar reads as a bin | FIXED | |
| 3a: "Aufbewahrung" unreadable | FIXED | Hanger pictogram plus "10 €". |
| 3a: who paid | PARTLY | The script fixes it: the wife hands over the note in line 1. On the board, 1b's note is tiny and 3a's hand has no sleeve. |
| 3b: BEERS tiny | PARTLY | The bottles are big, but they are in the wrong place and hide the minder. |
| 4: SCARED reads as surprised | NOT FIXED | |
| 4: Klaus looking over his shoulder at the door | NOT FIXED | |
| 4: door in frame | FIXED | But the geometry is impossible from C5. |
| 4: second husband stares at the lens | NOT FIXED | |
| 5: second husband missing | FIXED | |
| 5: certificate at line 5 | FIXED | |
| 5: childcare pictogram | PARTLY | The teddy badge now reads as a beard. |
| 5: reverse angle unexplained | NOT FIXED | The background jumps under a "held" camera. |
| 6a: conga line, leading from the front | PARTLY | Now arm-in-arm, not led. |
| 6a: rope unhooked | FIXED | |
| 6a: empty garden | FIXED | |
| 6a: feet in frame | NOT FIXED | |
| 6b: no grown man | FIXED | A new string misread was introduced. |
| 6b: floating legs | FIXED | |
| 6c: clock unreadable | FIXED | |
| 6c: 0.7 s for SIX | NOT FIXED on the board | The script fixes it (27.4 s); the board timing is stale. |
| 6c: certificate | FIXED | Moved to line 5. |
| 7: not high | FIXED | |
| 7: rope in frame | FIXED | |
| 7: sofa reads as a press desk | NOT FIXED | |
| 7: Klaus with beer and sticker | PARTLY | Sticker only; no beer; he is not in the middle. |
| 7: loop | WAIVED | The script decision is evidenced (0/27 genre scripts loop). |
| Root cause 1: several destinations per line | PARTLY | Lines 2 and 6 are now split into beats. Line 1 still packs hand-off, payment, receipt, an 8-step climb and the door into 4.6 s. |
| Root cause 2: no camera path | PARTLY | The script now has C1-C8, but the path collides with LAYOUT (section 2, item 1). |
| Root cause 3: stressed words not designed | PARTLY | Now landing: HAMBURG, FEE, NAME, TOY CARS, SIX, OUTNUMBERED, STRANGER. Still failing: SCARED, SHOP, CHILDCARE (the badge), HANDS. |
| Script gap: bags | FIXED | |
| Script gap: line 2 camera | FIXED | But see the door-scale gap below. |
| Script gap: line 4 trigger | PARTLY | See gap 1 below. |
| Script gap: certificate contradiction | FIXED | |
| Script gap: line 7 time jump | FIXED | The clock spin covers it. |
| Script gap: glitch drift | FIXED | GAGS.md now says line 6. |
| Script gap: German text | PARTLY | "SCHUHE" and "Männergarten" still carry meaning. |

## 4. Lists
**Missing cast / props**
- **The minder's face and warm smile:** never readable on any panel (1b, 3b, 5, 6a).
- **The reception desk:** missing in 1a, 1b, 4, 5 and 7, although every one of those cameras would see it. The ticket pad and sticker roll never appear.
- **Certificate:** missing in 3a, 3b and 4, which are south-east views where it hangs right behind the desk.
- **2 husbands at the card table** (line 2): absent in 2b and 6a.
- **The silhouette leaving through the door** (line 4): absent.
- **Uwe's ticket in 5, and Klaus's beer in 7:** absent.
- **The kneeling RC driver** (6b): drawn standing.
- **The wife's face:** two dots, with no expression in any panel.

**Script gaps (fix in script_v7 / LAYOUT)**
1. **Line 4 trigger contradiction.** "The door just clicked shut; the wife's silhouette moves away" at 15.7 s, but Klaus's wife left at 4.7 s and was already shown walking to the shop in line 2. Make it UWE's wife leaving. That also explains Uwe, who otherwise appears from nowhere at the desk in line 4.
2. **Desk vs C1.** Either move the desk out of C1's sightline (for example to (+0.9, 1.2), beside the rope post, facing west), or move C1. Then state who stands on which side of the desk in lines 1, 3, 4 and 5. The staff side is north, inches from C4 at (-0.3, 1.3).
3. **Sofa orientation.** Turn the sofa side-on (facing NORTH, with the TV moved to the north wall beside the clock), or accept backs of heads with one husband turned. If you want faces in line 7, C8 must be EAST of the sofa, e.g. (3.9, 2.2), h 2.7, looking north-west over the husbands' faces and the reporters toward the rope and desk. (1.4, 5.6) cannot work.
4. **C4/C5 heading.** Name the yaw. Line 4 needs a heading of about S/SSW if the stairs are to sit at frame right behind Klaus, and Klaus's position must sit on that axis.
5. **Line 2a scale.** A tilt from 4.9 m makes the door about 40% of the frame width, and HAMBURG and the shop become small. Specify a dolly toward the stairs during C2, or a lens change, and the size the sign must reach in frame.
6. **SHOP picture.** Specify a non-German readable shoe icon, or shoes in the window.
7. **Line 1 timing.** Hand-off, pay, ticket, an 8-step (3 m) climb and the door shutting all fall inside 0.16-4.72 s. Give each a second mark (for example: pay at 1.5, receipt at 2.3, turn at 2.8, door shut at 4.5), or the climb becomes a run.
8. **Line 5.** Script the badge position (lanyard card at mid-chest, about A6 size), the minder's face must be visible, and the framing the hand-holds must reach (e.g. both hand-holds in the lower-middle third).

**Build-risk**
- **Desk geometry.**
  - C1 looks straight through the desk.
  - C4 sits 0.35 m off the desk edge, so the minder on the staff side falls inside the near-clip and blocks the lens.
- **C8 target** is inside the palm (1.0, 5.7), 0.4 m from the wall and 0.3 m from the ceiling.
- **Hand contact rigs.**
  - 1a: a three-hand CU in frame 0.
  - 5: a double hand-hold.
  - 6a: one woman leading two men while walking. Only Klaus's feet may slide; if all three slide, the quiet glitch turns loud.
- **SCARED** needs a brow/mouth face rig on Klaus (and readable faces on the minder). Confirm the generated characters have blendshapes, or stage it with body language.
- **Exterior through glass:** daylight exposure against the warm interior, the wife's walk cycle outside, and a sign that must be legible at about 40% of frame width.
- **Wife's stair climb plus the door swing** in about 1.5 s.
- **Line 7:** 6-7 reporters with shoulder cameras, a boom and timed flash pulses; this is moderate risk.

## 5. Verdict: REWORK
- All 12 panels fall below 7 on at least one lens.
- Board 6/10 < 8.

This was the last round, so the ask is concrete:
1. Fix LAYOUT/script gaps 1-4 above (the desk position, the sofa orientation, the C4/C5 and C8 headings and positions, and the line-4 trigger).
2. Greybox the room and render the C1-C8 camera frames as the board, so the geometry can't be cheated.
3. Then only the acting beats (SCARED, the minder's face, HANDS, "walked out", "led") need hand attention.
