# V2_PLAN (husband daycare), written 3:35a 2026-12-14
Inputs: judging/visual-preview1.md (~5.5, REWORK), motion-preview1.md (REWORK, 5-8), audio-preview1.md (mean 6.7, REWORK), director/DEFECTS_v1p.md.
All three lenses agree on one shared root cause: **the picture doesn't PROVE the stressed words** (8/15 proven). Sound, captions, voice and cadence are mostly fine (captions 9, narration 8, cadence 8).

## Root causes -> fixes (owner: director unless noted)
1. **Hero props missing or too small at the word** (RECEIPT, FEE, BEERS, SHOP): a "17" ticket ≥ 8% width at f60-100; a €10 note into the jar f333-338; two bottles set down IN FRAME f445-450 with the camera held to f460; a lit boutique shopfront outside the door.
2. **Contact mechanics** (hook hands hover, HANDS on the minder's hips, Uwe reaching for nothing, handbag through hands, sofa clips, RC car in a shoe): child-of grips, with the minder's hands closing on the men's hands; seated husbands on the cushions; remove or animate the frozen man.
3. **Camera path not gated against bodies, walls or occluders** (stair wall 16.0-16.6 s, crowd fly-through 28.5-29.9 s, lamp 30.8 s, shoulders over 40-60% at f618/f687/f720): collide over all geometry including characters at fine steps, plus a new occluder gate (≤ 30% of frame on stressed-word frames). Line 6 shot from the front/side (rope unhook visible), hold the toy car ≥ 1.5 s.
4. **Payoff tableau contradicts OUTNUMBERED**: ≥ 5-6 reporters shooting in the held frame vs 3 seated husbands, reporters present from f800 (no pop at f855), 3-4 visible flashes f925-945.
5. **Expressions** (SCARED reads as a grin, the minder's blank A-pose): scared shape key, door in frame; the minder smiling with bent arms.
6. **Asset fixes**: the wife's coat crumple f0-57 (thumbnail), the NOX sign flicker f159-168, the camo husband -> plain sweater, the blank badge.
7. **Mix (sound agent)**: FEE paper rustle under the VO, clock tick -4 dB, badge -8 dB, re-sync everything to the v2 events, then sfx_sync on the v2 mp4.

## Render plan
FULL re-render (camera, blocking and props change in every act; scene_diff would say FULL). 1080p/16 spp, render.py unchanged, multi.sh 3-4 procs/box, 3 L40S, est ~60-80 cr (measured v1 preview 84.8 cr at 720p; GPU share grows at 1080p).
Deadline: v2 blend frozen+packed 5:15a -> render ~5:20-6:15a -> assemble + links -> judges r2 (~30 min) -> SUMMARY.md by ~7:15a.
Cap: this is video review 2 of 2. Ship whichever of v1/v2 scores best.
