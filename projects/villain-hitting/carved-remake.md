# Hong Kong · How the carved characters came to life

[Creative direction](../../skills/viral-short/references/IDENTITY.md) · [Production look sheet](../../skills/viral-short/templates/LOOK.md) · [Original V4](SUMMARY.md)

The clearest change was giving the paying customer something to do. His hand put down the money. His shoulders relaxed as the offering burned. When the calendar changed, someone else took his place. The viewer could follow a whole small story without a line of added narration.

**Status.** 07c is the reviewed full-length Blender preview, 967 frames at 30 fps, 32.23 s, 720 × 1280. The earlier V4 was a separate 1080 × 1920 production. The 07c picture and motion reviews still requested work. This record distinguishes the director's preferences, the crew's choices and what the tests establish. Frame numbers start at 1. Time in seconds is (frame − 1) / 30.

## How we chose an identity

1. **Define what makes the series recognizable.** Keep the immediate hook, a new question after each answer, a consistent editorial promise, evidence of how we made the work and a way to learn from audience behavior. No channel growth promise or algorithm theory became a production rule.
2. **The editorial promise became Absurd Reality.** Real things that sound invented, presented completely seriously. The documentary version must verify its premise. Here the service is real. What participants believe the ritual achieves must be attributed. The people deserve dignity.
3. **We explored five voices for titles.** Apparently Real offered dry disbelief, Somehow Legal a surprising transaction, Oddly Normal an unfamiliar routine, Who Approved This? a peculiar decision and This Actually Exists plain curiosity. These were working names. No rename was selected. Unusual businesses are a strong fit, alongside other factual stories that deliver the same surprise.
4. **Recognize the style on mute.** Earlier Shorts resembled Zack D. Films. Keep measured craft comparisons for pace, camera, speech and sound. Judge authorship against the selected art, the viewer's reading and the team's own best prior work.
5. **We held the premise constant.** A suited man on a tiny chair solemnly handles a toy roof while his partner shops. Corporate Surrealism treated this as an immaculate luxury ad. Vintage Instructional gave him angular planes, a wool suit, visible joints and retro lettering. Luxury Miniatures emphasized the set. Editorial 3D simplified shapes and pushed color. The director chose **Vintage construction with Editorial color**. The combined test kept the carved face, high knees and jointed hands, with scarlet, cobalt and sunflower accents. Further scenes explored the combination before applying it to the actual villain-hitting story.
6. **Performance became part of the look.** Keep the practitioner's calm half-smile, give the client uncertainty and let the materials respond. Earlier feedback favored the subtle accidental oddity in the original series over deliberately repeated gags. Preserve restraint. Resolve anatomy errors. The narrator can be expressive while the characters play the situation straight.

## What the five pictures specified

| Reference | Measured evidence | Production choice |
|---|---|---|
| Shoe | Loafer center at 56% across and 69% down, visible width 62% | Lean over the brick, show the heel grip, client, shrine and street together. Add the named figure to the bare brick so the strike has a target. |
| Paper | 10th–90th percentile luma spans of 14, 66 and 125 levels on paper head, brick and printed cotton | Preserve a quiet paper face against porous edges, fraying and weave. Keep the separated legs and name readable from above. |
| Tiger | 91% frame width in close view. Fine residual of 5.2 levels on red cloth and 0.8 on distant brick | Use one floral print, cut silhouette, jaw pivot and distinct teeth. Keep enough contrast around the strip to read a bite. |
| Fire | Tiger spans 69% of width. Roughly a fifth of the comparison region sits below 12% luma | Keep both observers and the rim. Stage pale material against dark clothing. Let the flame illuminate the offering while retaining shadows. |
| Queue | The pair spans 84% of width low in the wide. Highly saturated pixels fall from 77.9% in the macro to 23.5% in the wide | Use the bridge and a receding line to carry the eye. Keep one near customer legible and vary the actions behind her. |

These are measurements of the plates. Extents are visible bounding boxes. High saturation means HSV S > 0.70. Near-view painted eye diameters were roughly 23–25% of pupil spacing. Brass heads measured about one third of adjoining finger width. Use these scale cues for this cast. Keep cheek planes, wedge nose, stepped jaw, pearl earrings, irregular silver grooves, dark brows, white shirt and blue lanyard consistent. Resolve conflicting glasses, tie, shoe and label variants once. The reference prep corrected an extra hand and a floating strip. Prioritize continuity over drift between images.

**A reusable way to check the sculpt.** Draw the eye line on a close view. Measure from its midpoint perpendicular to that line, in units of pupil separation. On the 941 × 1672 fire plate, the practitioner’s pupil span was 64.8 px. Nose, lips and chin sat 0.62, 0.98 and 1.49 spans below it. The client’s span was 64.5 px with offsets 0.99, 1.25 and 1.80. Similar eye spacing can hide very different jaws. The practitioner's shoe portrait is cropped, so use the fire view for construction and the wide for silhouette. At each of two hand views the four measured rivets had median diameter-to-finger ratios of 0.31 and 0.33 respectively. These are projected measurements with perspective and handmade annotation error.

Sampled display colors varied even on the same red cloth. Opening, paper and tiger medians were `#a70516`, `#d80d0e` and `#d0141a`. Paper was `#e9cab2`, tiger yellow `#fdae09` and distant blue `#002483`. Sample the lit output. A still cannot tell us the shader inputs, lens, light power or animation cadence. The final Blender build used Standard, look None, exposure −0.45, gamma 1 and motion blur off, followed by the edit grade. Carry settings with the proof for each production.

## What the reviews changed

Scores are independent overall visual, motion and audio/caption judgments in that order. They compare different cuts and sometimes different reviewers. A dash means there was no new full panel score.

| Version | Scores | What changed and what the next check caught |
|---|---|---|
| Generated video trial | 6 / 5 / 7.5 | Extra anatomy and floating objects. Discarded. The director specified editable Blender animation, using Higgsfield for GPU rendering where available. Concept images remained visual references. |
| Blender 01 | 6 / 6 / 7.9 | Carved heads, articulated hands, collar and hand-count cleanup. Feeding was obscured, tiger below rim and opening type in the way. |
| 02 | 6 / 6 / 8.1 | Enlarged heads and adjusted shoulder, hand, rim and captions. Director rejected the opening. Whole-frame color had hidden a staging failure. |
| 03 | 6 / 6 / 7.9 | Rebuilt the opening around both faces, a custom loafer and hand, shrine and street. The opening alone rose from 3.5 to 6.5 in layout and 8 after rebuilding. At F124→125 the old middle changed the grip, shoe, shrine and bill. A scene detector missed it. |
| 04 and 04b | 6 / 7 / 8 for 04 | Removed the second payment and empty fist. Corrected bill timing in 04b. The mismatch across the rest of the film remained. A new opening could never fulfill a full remake. |
| 05 | 7 / 7.5 / 7.9 | Rebuilt all 967 frames in one world with one camera. Pickup clipped, a date leaked early, an arm disappeared and the viewer missed the line advancing. |
| 06 | 7.5 / 7.8 / 8.1 | Retook F351–820. Reworked lift, jaw timing, rim landing, arm, street, calendar reveal, line movement and strike accents. Reframed the tear. Compared joins and checked the edit end to end. |
| 06b | — | Corrected a storefront disappearing across F820→821 and a three-frame jump in “hundreds.” The silent review still raised a fundamental question. Was the man paying or the victim? |
| 07 | 7.7 / 7.9 / 7.9 | Rebuilt the supporting performances, payment, grip, bite, passage of time, queue, paper identity, cloth relief and face lighting. At F589 the strip vanished with the withdrawing hand. |
| 07b | 7.9 / 8.2 / 8.2 | Retook F553–635, separated the strip's animation, shifted the view, repaired the sound bridge, moved captions and timed the seal. One frame of seal over the eye survived. |
| 07c | Same, by addendum | Moved only the seal. Rechecked F885–915 and unchanged audio. The judges preferred this version. Only audio had a SHIP verdict. |

## The last pass, beat by beat

| What was wrong | What we changed | What to test next time |
|---|---|---|
| The note was already there. It rose 12 mm by itself. The customer's torso and hands were static for 967 frames. | He leans forward, presses the note at F128 and withdraws. The finger clears by about 62 mm at F138. His shoulder drops about 35 mm between F594 and F626. | Check who owns the prop before and after. Can a stranger tell who wants the service? Anchor the wrist and solve back to the shoulder. |
| The name tore under the sole. The result was framed for only 0.87 s in 06b. | The two pieces stay in frame F320–355. During pickup F500–529, the measured pinch distance stays within about 1.65 mm. | Inspect the alpha silhouette and opposing thumb. The result still reads as unsupported in places. A geometry test alone missed that. |
| The jaw rotated 31° while the strip moved zero. | At F470 the jaw leaves about 3 mm for the strip. It catches, bends and rebounds. The feet settle at the rim at F568. | Examine both bodies in a fixed view and in the edit. Check the force, response and release against the sound. |
| The offering disappeared on the hand's visibility key. | Gave the strip its own visibility and charring. Moved the pale shapes against dark trousers. The strip survives F589 and sinks at F605–607. | Track every item until consumed. Sample every frame through occlusions and retake boundaries. Check the two edges against adjacent motion. |
| The same name came back intact for the same customer. | Incense shortens. The brick stays empty through F710. The calendar covers the handoff. A woman in mulberry with a wicker bag gets a broader figure marked 李小明 in place of 陳大文. The shoe covers the replay reset near F878. | Keep a ledger of identities and irreversible changes. Check both sides of every cover. The time jump should be legible even with audio muted. |
| The line read as set dressing. Knees pierced fabric. | The nearest two advance about 0.395 m. Phones, fans, bags, parasols and weight shifts have different timing. Props follow wrist pivots. The hem check estimated at least 9.84 mm radial knee clearance over F675–867. | Preserve near, middle and far people at phone size. Watch the edges, traffic, limb clearance and handheld props while the camera moves. |
| Skin highlights and fabric were uniform. | Softened cheek highlights, varied carving, added rubbed dye, fine cross-weave and raised hem stitches. | Compare matched skin and cloth patches and inspect the profile. The hair grooves still repeat and the cuffs still look tubular. |
| Old hits continued over the time transition. | Removed five of 121 layers for a paper pat at F653 and two slaps at F668 and F682. Kept the sweep, music, voice and stamp. | Reconcile causes and cues in both directions. Compare the master outside the changed span and the audio payload of both exports. |
| Text followed a fixed band across moving faces and hands. | Moved F695–806 near 15% height. The inventory label enters at F835. The stamp at F886 leads the red seal at F887 by one planned frame. Moving the seal from x625 to x472 clears the eye at F888. | Test every overlay frame, including fades, against faces, hands and lettering. Check the source cue before correcting a one-frame test failure. Reuse clean frames for an overlay-only fix. |

## The measurements that mattered

**First decoded frame.** The opening study used matched 720 × 1280 views. The percentage widths are visible extents. Manual edges are approximate to ±8 px and points to ±4 px. Eye tilt is clockwise. The last column here is 04, the first repaired series.

| Measure | Concept | Rejected 02 | 04 |
|---|---:|---:|---:|
| Head width | 53% | 39% | 56% |
| Pupil separation | 80 px | 59 px | 80 px |
| Eye tilt | 25° | 19° | 21° |
| Shoe width | 62% | 18% | 61% |
| Heel-to-toe angle | 1° | −87° | 2° |
| Customer present | yes | no | yes |
| Mean saturation | .587 | .561 | .585 |
| 95th percentile luma | .807 | .844 | .807 |

For the final 07c comparison, mark the two pupils in screen order, nose, lips and chin. At 720 × 1280 the reference points round to (229,223), (301,257), (264,296), (234,321), (227,384). The delivered points are (225,230), (299,258), (266,293), (237,329), (217,392). The root mean square of the five 2D distances, using unrounded reference points without alignment, fell from **122.29 px in 02 to 8.25 px in 07c**. This includes camera and pose. It cannot isolate sculpt quality.

A separate face window at x152, y203, width 165, height 129 had mean 8-bit Rec.601 luma 143.48 in the target, 166.72 in 06b and 146.75 in 07c. Fine residual was still 11.49 against 8.81. Silhouette, surface, lighting and sampling all affect this window.

**Five full-frame checks.** The final test uses 270 × 480, captions included on the export, weighted sRGB luma (0.2126, 0.7152, 0.0722) and HSV saturation. Each cell reads concept → 07c. The earlier opening study used different sampling. Keep comparisons within a study.

| Frame | Mean luma | 95th percentile | Mean saturation |
|---|---:|---:|---:|
| 1 · shoe | .3717 → .3674 | .7958 → .7975 | .5840 → .5954 |
| 251 · paper | .3210 → .3506 | .8278 → .8134 | .6669 → .6782 |
| 411 · tiger | .3293 → .3468 | .7122 → .8393 | .8114 → .7483 |
| 590 · fire | .3501 → .3303 | .7515 → .7525 | .5409 → .6020 |
| 755 · queue | .4156 → .4118 | .7993 → .8040 | .4847 → .5120 |
| Mean absolute error | .01500 | .02978 | .03484 |

The tiger's highlights overshot by .1271 and the fire was more saturated by .0611. The 06b five-frame mean saturation error was smaller at about .028. The last round's improvement came through acting and continuity even with some worse color measurements. Check the individual views.

## Where the review stopped

- The mean rose from 7.83 to 8.10, below the 0.5 improvement needed for another automatic round. An 8.2 overall motion score included a 7.5 consequence hold. Keep the per-criterion gates.
- Of the 45 clear frames needed for 1.5 s at 30 fps, the tear had 36 and the burn roughly 40. The sole hides separation. A cuff competes with the paper at ignition. The calendar, pillar and bus still obscure the scale of the line. The rectangular title grazes the returning head at F887–889.
- All 17 planned sole contacts met the modeled paper plane. Actual visual force still needs inspection. The F967→1 mean RGB change was 1.55/255 versus a median adjacent change of 10.49 at 144 × 256. This supports the replay join only.
- Audio measured −10.7 LUFS integrated and −1.3 dBTP. The reviewer placed 28 of 32 directly checked contacts within two frames. Broader cue counts included ambience. No continuous synchronized phone listening test was recorded.
- Both files decoded through F967. The scene has one camera, 1,439 objects and 18 packed images. Narration, sound, titles and grading live in the edit. The project retained versioned scenes, raw frames or source clips, rebuild instructions, comparison views, timing checks and review addenda. No generated video appears in 07c.

## Repeating the comparison

Use [the comparison instructions](../../skills/viral-short/templates/LOOK.md#measure-the-pair) on independently marked views. Keep the original stills, marks and measurements together so a reviewer can reproduce each comparison.
