# V3 plan: make the uncanny SUBTLE (user feedback 7:15AM 2026-12-14)

User on v2d: "Yeah this is bad.. i think you're forgetting to think about how subtle the comedic gaffes (uncanny valley like things) are"

## Root cause
- We shipped ~12 LOUD uncanny moments. The house rule is ONE quiet, deadpan gaffe (memory: deliberate-glitch-gags).
- The judges graded them as separate "defects". Nobody graded the TONE: a first-time viewer reads loud rig failures as a broken video, not as the genre's deadpan Blender humour.
- Mechanism: Meshy rigs are held in static clips. IK arms go straight. Extras are cloned with identical poses. Contact beats are staged with constraints that never engage.

## Uncanny audit of v2d (coordinator, 2 fps sheet judging/uncanny/sheet_1-2.jpg) - all LOUD unless noted
| t (s) | what | fix class |
|---|---|---|
| 0-1.5 | Wife's coat lapels crumpled. CU hands stiff, then the f45 pop and ghost hands (thumbnail window) | asset / mechanics |
| 2-4.5 | Klaus's right arm twisted behind his back while the minder takes his hand | mechanics (IK flip) |
| 7-10 | Sofa extra with a bald, white, featureless head (mannequin) | asset |
| 10-11 | Minder's arm straight out, rigid (A-pose-like) at "storage fee" | mechanics / pose |
| 13.5 | Minder's arm bends backwards at "and brought him" | mechanics (IK flip) |
| 14.9-15.6 | Beers never land. Uwe's hoodie wipes the lens | staging / camera |
| 17-19 | Klaus grins on "scared" (subtle-ish) | face |
| 20-21 | Minder's straight robot arm. Hand through the desk at f618 | mechanics |
| 22-23.5 | A-pose minder holding nobody on "their hands" | mechanics - RE-STAGE |
| 23.7-26.2 | Straight arm back on the rope. Bodies fill the lens | pose / camera |
| 26.5-27.6 | Toy-car man frozen in a crouch "prayer" pose | pose |
| 29-33 | TV camera reads as a grey box head. Reporters are clones in identical raised-arm poses, and the wife's model is reused. Green card-table corner with a magenta blob in the bottom 20% | asset / variants / camera |

## Rules for v3
1. **Zero loud uncanny moments.** Every person in frame must pass this test: "would a first-time viewer at phone size notice something wrong with this body?" No.
2. **Exactly one subtle gaffe,** listed in GAGS.md and actually visible. Its level is set by the reference study (refs/UNCANNY.md, measured), not by taste.
3. **Re-stage, don't force:** if a contact beat can't be clean, show it without contact (she beckons, they follow; she holds a sleeve, etc.). Never leave an A-pose, a straight IK arm, a hovering hand, or an arm through a prop.
4. **No still mannequins:** every visible person gets idle micro-motion (breathing, weight shift, blinks if supported) with offset clips. No two extras share a pose on the same frame.
5. **The judges get a new row, "uncanny loudness":** a count of loud moments (target 0), plus a per-shot first-time-viewer check.
6. **Gate before render:** an uncanny audit at 270x480 on a 2 fps sheet. The coordinator LOOKS at it, and it must be all-clean, before any 1080p spend.
