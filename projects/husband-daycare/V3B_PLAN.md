# V3B fix plan (from preview judges r3p, 3:10p) — all 3 lenses REWORK; loud moments 9 -> 1-2
Reports: judging/visual-r3p.md, motion-r3p.md, audio-r3p.md. Base = build21 (TIM hidden).

## Scene (director agent, build22)
A. PAYOFF f930-992 (all 3 judges): "OUTNUMBERED" shows 1-2 reporters vs 3 husbands, camera drifts off. Hold the f930 payoff framing
   to f992; >= 5 reporters fully in frame around the 3 husbands; 4+ camera flashes in f930-992. Uwe seated properly on the cushion (not sunk).
B. GAFFE WINDOW f740-790 (visual+motion, LOUD): Uwe/Klaus open hand resting on the minder's hip/waist = "groping" read. Minder leads Klaus by
   her LOW LEFT HAND only; the follower walks with NO body contact. KEEP the feet glide f748-785 exactly as is (the one quiet gaffe).
   Slow camera over f748-785 slightly so the glide is findable on re-watch (no push-in, no new framing gimmick).
C. POPS (audio): Uwe's hands snap chest->sides in 2 frames at f521-523 ("scared") = LOUD. Smaller pops f612 (20.4 s), f665 (22.17 s).
   Klaus see-through for 2 frames f734-735. Every pose change >= 8 frames; fix the see-through.
D. HANDS f660-710 (motion+visual+audio): shot from straight behind, clasps invisible, trio frozen 1.3 s. Re-angle to 3/4 rear-side at hip
   height so the hand-holds read; keep them walking. Report the measured clasp frames (sound needs them; judge measured clasp ~f678/f686).
E. FAST TURN f183-210 (6.1-7.0 s): 0.9 s whip across Klaus's face + minder's head. Slow it or re-route so it doesn't sweep faces.
F. SHOP f210-290 (7-9.6 s, visual): "could shop" never shows a shop; the exterior has mirrored "ƎH" lettering. Fix the mirrored text (must);
   add a recognisable boutique window/sign on the exterior if it fits in the time box (BlenderKit first).
G. Optional if cheap: hook 0-1.8 s handover on "stranger" (wife's hand passes Klaus's hand); slightly tighter framing on RECEIPT f92 / BEERS f450.
Outputs: build22 blend + changed_frames_b22.txt + events_scene.json re-measured + sha256 (compressed AND raw). Patch base stays build18.

## Sound (sound agent / me, after build22 events)
S1. Cut the 0.12 s opening bottle clink (-7.3 dBFS, no bottle on screen; "She" only 8 dB over bed).
S2. Sticker press at 12.86 s: hand-slap -> soft pat/peel.
S3. Delete the stray rope click at 20.63 s (KEEP rope_unhook at f745 = gaffe exception).
S4. Clasp sounds onto the re-measured clasp frames (from build22 events_scene.json).
S5. Remix master_v3.wav; gaffe window rules unchanged.

## Then
Partial preview render of changed frames (50%/16) -> assemble v3c preview -> SEND user -> judges r3p2 (same lenses) -> 1080p final (cloud/v3final).
Credit note: partial preview ~25-75 cr; final ~90 cr.
