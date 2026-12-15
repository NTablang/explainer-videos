# Sprinkler v2 plan (from judges r1, 2026-12-09 ~10:05 pm)
Reports: judging/visual-r1.md (5.0/10), judging/motion-r1.md (5/10), judging/audio-r1.md (REWORK; narration 8, captions 8).
Calibration: rivet v4 got REWORK from judges and the user loved it -> user's own notes on v1 take priority when they arrive.

## Root-cause fixes, ranked (time = v1 timeline)
1. CLIMAX 41.8-47.5 s (beat C, f1256-1425) — mechanics + camera. Glass breaks into falling shards (not 1-frame vanish + hovering
   red dots); water visibly SHOVES the plug out (no 1.3 s unsupported hang); deflector ("toothed disc") held sharp, in frame, 1.5-2 s
   while spray forms; water not a frosted rod; flame visibly goes OUT and is held; smoke thins. No fast dive (was 2.3x ref peak speed).
2. "JUST ONE" 47.7-51.8 s (beat C L16) — neighbour heads visible in the ceiling from the start; end on one dry neighbour with intact
   bulb + bubble next to the spraying head; spray still going against a dark backdrop.
3. BULB FRAMING 29-41 s (beat C L10-12) — stay on the bulb; heat arrives inside that shot (heat must read as heat shimmer, not orange
   smoke); centred through "the bubble is gone"; 68 C card never covers the bulb and never leaves frame; remove the 32.77 s hard cut.
4. TOWER 52.5-63 s — reads as placeholder + nearly black (luma 0.14): real building asset, readable exposure, slow push (no 6.3 s locked
   hold), show bulbs bursting on "ten of these little bulbs", fire visibly stopped on "stopped it"; dissolves 0.5-0.8 s on a matching shape.
5. B-beat jumps 20.67 / 22.30 / 25.97 s — kitchen background must not become a grey void; cutaway wipes in (no 1-frame snap); return at
   matching scale. Known from B: cutaway hard swap 670/780, fast pull-out 862-894.
6. HOOK 0-6 s (beat A) — fire visible on frame 0, no grey smear 4.3-5.3 s, flood 15.8-18.6 s not a 0.4 s pop, rewind not a mushy fade.
7. SOUND (no re-render) — SFX for the whole hook (fire crackle/room), spray loop whenever water visible, whoosh on every whip, flood on
   time, >= 8 SFX/10 s, duck SFX 6-8 dB under voice (keywords fire/shatters/nineteen hours/ten), master -10 LUFS with true-peak limiter.
   Keep: bubble-shrink sounds, "gone", shatter, plug drop, ten bulb pops. Re-sync all cues to the v2 picture.
8. CAPTIONS/CARDS (no re-render) — 68 C card stays in frame + fades; stat card must not duplicate captions; merge the 11 flash cards
   (<= 0.4 s) into neighbours.
Also: raise EEVEE shadow pool (logs "Shadow buffer full 2213/2048"), seam line on bulb 26.5-36 s, opaque-pearl bubble, fire source
switches pan<->toaster.

## Cost (measured)
Balance 334.6 credits (10:05 pm). L40S 71/h. Measured ~4.5 s/frame at 1080x1920 32 spp with tile2/128/32 volumes.
- Re-render beat C only (f894-1573, 680 f): ~0.85 GPU-h ~= 60 cr. + tower (337 f, heavier) ~= 30-45 cr. + B (274 f) ~= 25 cr.
- Full re-render 2066 f ~= 2.6 GPU-h ~= 185 cr + assembly ~15 cr. Sound/captions = free (local).
