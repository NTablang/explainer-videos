# V4 plan (NOT run: fix loop stopped at plateau after v3 — preview mean 6.1 -> 6.5). Ready for a future round; needs ~200 cr for a new final.
Sources: judging/{visual,motion,audio}-preview3.md. Ranked by summed judge estimates.
1. WHAT-IF REBUILD (9.5-14.4 s, f285-433) — camera/staging + timing. One elevated wide where the roof section visibly lifts away
   (no ceiling fly-through, no navy flash, no 180° flip), rain pours onto the drops; one dolly follows the streak; grate lands ON
   "drain", river ON "river", roof whip ON "roof's" (whole block currently 0.45-0.9 s late). Est: visual +0.7, motion +0.7, audio +0.35-0.5.
2. COLLAPSE + PAYOFF (25-31 s) — film the bend from OUTSIDE the corner, column >= 20% frame width, deck corner visibly drops,
   x-ray shows the pipe on "with pipes inside"; payoff = un-bend + one reverse crane to a HIGHER wide held >= 1.3-1.5 s with every
   column see-through (ghost_cols reads), then push in before the L8 drop falls on screen. Est: visual +0.7, motion +0.5-0.9.
3. L3 frame (7.75-9.4 s): drops + rain line in one frame for 1.5 s; regrade under-deck (warm% 64-72 -> 25-35, p95 .9 -> ~.7).
   Est: visual +0.5.
4. Audio: close mid-sentence gaps (15 pauses/2.6 s -> <= 8, keep 0.44 s pre-payoff) via audio/retime_vo.py; rust onset 8 f earlier;
   hurricane label caption-sized and pinned to the column; >= 1 dB true-peak headroom after AAC. Est: audio +0.4.
Render: grade/camera changes => FULL re-render (~200 cr) per scene_diff rules.
5. FULL-QUALITY-ONLY defects (visual-final.md): stray grey cylinder on the roof casts a jagged shadow (15.2-15.9 s); storm-pipe tunnel
   walls stepped/blocky (12.9-13.0 s); fuel flap closed at 0-3 s / 30-31 s but open at 8.5 s / 11.75 s; motion blur smears the
   what-if and grate dives (slow those camera moves). Est: visual +0.3.
6. Storm read (audio-final.md): slanted heavier rain on "Hurricanes" (the dithered rain is softer than the sound), a white pipe visible
   on "pipes", opening clunk with a nozzle that actually moves. Est: audio +0.25.
