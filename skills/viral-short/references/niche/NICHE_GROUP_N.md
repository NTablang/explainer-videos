# Group N: closest-niche engineering explainers (OddFrameFilms67 top 3 + aviontra top 3)
Per-video detail is in data/<id>/analysis.json and analysis.md. Every number comes from metrics.json or measured.json, or from the extra measurements listed at the bottom. OF = OddFrameFilms67, AV = aviontra.

## Measured table
| id | ch | views | dur s | words | wpm | FK | you/100w | but | so | numbers | hard cuts | still % | 1st vis chg s | LUFS | LRA | voice-bed dB | bed act % | tonal pers | music (rule) | onsets/10s | F0 Hz | words/card | caption y | answer % | first-last frame diff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwwf2Dp-DTw Air Force One | OF | 46.0M | 98.34 | 295 | 184.3 | 3.6 | 0.0 | 4 | 4 | 12 | 28 | 54.5 | 0.1 | -14.7 | 2.4 | 22.8 | 50.7 | 0.037 | no (sparse SFX) | 4.37 | 122.5 | 3.07 | 0.74 | 60.8 | **0.007** |
| w65jbQSq1io heli eject | OF | 36.0M | 87.63 | 257 | 178.0 | 4.2 | 0.4 | 1 | 2 | 15 | 0 | 16.5 | 1.4 | -13.1 | 2.3 | 8.8 | 31.4 | 0.183 | no (sparse SFX) | 3.54 | 126.7 | 2.57 | 0.733 | 11.4 (core) | **0.007** |
| CuYRqYP6Ink Phalanx | OF | 15.0M | 85.29 | 254 | 180.8 | 3.2 | 0.0 | 2 | 3 | 8 | 0 | 26.8 | 6.1 | -14.0 | 2.8 | 24.9 | 91.8 | 0.014 | no (drone/amb) | 5.28 | 123.9 | 3.03 | 0.786 | 56.0 | **0.007** |
| LuIEW21RW0Q nail→rivet | AV | 35.0M | 61.90 | 183 | 177.4 | 2.3 | 3.8 | 4 | 5 | 6 | 0 | 44.4 | 0.1 | -14.3 | 3.9 | 5.3 | 49.1 | 0.515 | ambiguous | 6.46 | 134.5 | 2.16 | 0.769 | 70.2 | 0.299 |
| -u3uyR8zrjk fan→jet | AV | 6.4M | 83.34 | 253 | 182.2 | 1.8 | 4.3 | 6 | 6 | 2 | 0 | 28.0 | 0.1 | -14.2 | 2.5 | 10.1 | 78.2 | 0.581 | **music** | 2.40 | 137.8 | **1.25** | 0.77 | 58.5 | 0.074 |
| yH-2b0cJDO4 fan→heli | AV | 4.6M | 56.38 | 177 | 188.4 | 3.2 | 6.8 | 5 | 4 | 2 | 0 | 21.8 | 7.5 | -14.2 | 2.0 | 14.0 | 97.0 | 0.466 | **music** | 7.27 | 143.2 | **1.33** | 0.769 | 97.5 | 0.243 |

## Patterns common to the group (counts)
- **Long runtimes: 6/6 run 56.4–98.3 s, and 5/6 run 61.9 s or more.** Scripts are 177–295 words. The most-viewed video (46M) is also the longest (98.34 s). Within this niche, length is not punished, provided the problem chain keeps escalating.
- **Voice from frame 0 and no dead air: 6/6** (speech starts at 0.0 s; dead air after the last word is 0.0 s in 5 videos and 0.22 s in 1). Same as Zack.
- **Zero hard cuts in 5/6.** The maximum ffmpeg scene score is 0.042 (w65), 0.085 (LuIEW) and 0.104 (yH). Scene changes are continuous orbiting or flying cameras plus 0.4–1.0 s cross-dissolves. OF uses match-dissolves, where the tracer line carries from the ocean into a wireframe diagram. The exception is qwwf2Dp-DTw, the #1 at 46M, which has 28 hard cuts (avg shot 3.39 s) and still pushes in slowly on most shots (zoom >1.03 in 18/29 shots).
- **Problem→solution chains with "But… So…": 6/6.** Measured "but" counts are 1–6 and "so" counts 2–6 per video, against 0–2 "but"s per Zack video. AV uses a strict invention ladder in 3/3: "If you <naive thing>, you have <machine>. But <failure>. So you <fix>. This is <term>." The "This is <term>." naming beat appears 3, 6 and 3 times in the three AV videos. OF stacks problems, each bigger than the last (stairs → EMP → fuel; detect → aim → ammo; blades → canopy → two pilots → real shoot-down).
- **Very easy reading level: FK 1.8–4.2 (6/6)**, compared with Zack's 7.0–8.8 (group A) and 3.6–8.9 (B–E). There are 7.9–10.4 words per sentence.
- **Opening premises differ by channel.** AV opens with "If you…" in 3/3, always an absurd household-object premise (a nail in a plane, a desk fan on a wing, a ceiling fan over a chair). OF opens with "you" in only 1/3 (w65). The other two OF openers are a mystery-object claim ("There is a small door… No airliner has one.") and a paradox ("This gun aims by watching its own bullets.").
- **Real dated events as proof: OF 3/3** (1962 EMP test, 1991 friendly fire, March 2022 Ukraine), each landing in the middle third as a rehook. AV has 0/3.
- **Numbers on screen as stat cards: OF 3/3** (a big number with a small sub-line at the top of frame, for example "238 mi / 383 km", "75 rounds / s", "1.0 s EJECTION"). OF uses 8–15 numbers per script; AV uses 2–6, almost all "one/two". **AV uses part-name labels** (DUCT, COMPRESSOR, SWASHPLATE) in 2/3.
- **Engineered seamless loops: OF 3/3.** The last frame equals frame 0 (mean abs diff 0.007 in all three, against a 0.018–0.082 within-shot change in the first second). Every OF ending is a short callback line: "But just in case." / "it's already gone." / an unfinished "Because to hit something that small, that fast," that the first line completes. AV makes a partial loop in 1/3 (fan→jet, diff 0.074) and none in 2/3 (0.299, 0.243); its endings restate the title instead ("…and your nail is an airplane rivet").
- **Music splits by channel.** OF has no music in 3/3 (tonal persistence 0.014–0.183): voice over a sparse SFX or ambience bed sitting 8.8–24.9 dB down. AV has music by the rule in 2/3 (-u3 78.2%/0.581; yH 97.0%/0.466) and is ambiguous in 1/3 (LuIEW 49.1%/0.515, with the loudest bed in the group at only 5.3 dB under the voice). The fan→jet music bed drops out to -57 dB from 70 to 80 s for the finale.
- **Few humans: 1/6 shows people at frame 0** (w65 pilots). Frame 0 is a machine or object in 5/6. Zack shows a human body in 6/6 in group A.
- **Mix: -13.1 to -14.7 LUFS, LRA 2.0–3.9 (6/6).** That is quieter than most Zack masters (-8.4 to -12.3 in group A). Narrator F0 medians are 122.5–143.2 Hz, deeper than Zack's 159.8–186.9 Hz.
- **Captions on in 6/6**, at y 0.733–0.786, with no keyword colour. OF uses sentence case at 2.57–3.07 words per card. AV uses ALL CAPS condensed type at 1.25–2.16 words per card, and the two less-viewed AV videos are at 1.25–1.33 (one-word cards).

## Standouts
- **qwwf2Dp-DTw (46M)** has the most hooks layered in. A mystery door is outlined on frame 0, then comes "a day that has never come", then nuclear stakes by 8.88 s. Four "But" rehooks escalate the problem. The door is explained only at 60.8%, there is a bonus reveal (an operating table), and a callback line closes the seamless loop. It is the only video with hard cuts, and they are hard cuts on slow push-ins.
- **w65jbQSq1io (36M)** gives away the shocking core trick at 11.4% ("it first blows its own blades off") and keeps people watching on HOW: First/Next/Then steps, a named concept ("rocket extraction"), a two-pilot complication, and a real 2022 shoot-down.
- **LuIEW21RW0Q (35M)** is the cleanest ladder, with the twist that the final answer is the first rejected idea ("So you go back to the nail"). It is the shortest of the AV videos with the lowest FK (2.3) and the most SFX (6.46 per 10 s).

## Exceptions
- qwwf2Dp-DTw is the only one with hard cuts (28).
- yH-2b0cJDO4 holds the title answer until 97.5% and has only 1 measured visual-change event. CuYRqYP6Ink and yH-2b0cJDO4 have late first visual changes (6.1 and 7.5 s) because they open on one slow continuous move.
- AV's 6.4M and 4.6M videos use the same template as its 35M rivet video. The template alone does not guarantee reach. (Inferred, not measured: the rivet video's "a nail becomes X" is a more surprising transformation than "a fan becomes a fan-engine".)

## How this niche differs from the Zack D. Films top 30 (groups A–E)
| | Zack top 30 (A–E) | Group N engineering |
|---|---|---|
| length | 23.5–45.5 s, mostly 24–31 s | 56.4–98.3 s (median about 84 s) |
| words | 71–118 (A) | 177–295 |
| wpm | 144–211 | 177.4–188.4 (same range) |
| FK grade | 3.6–8.9 | 1.8–4.2 (simpler) |
| "but" per video | 0–2 | 1–6, plus "so" 2–6: chained problem→solution cycles (4–7 per video) |
| answer timing | final answer at ≥84% in most | OF: core answer early or mid (11–61%) with new problems after it. AV: first title payoff at 58–70%, then refinements (yH at 97.5%) |
| hard cuts | 0–2 (continuous moves, whips, page-flips) | 0 in 5/6 (continuous camera plus dissolves); 28 in the #1 |
| frame 0 | human body in jeopardy (6/6 in A; 5/6 in E) | machine or object; danger appears only through narration (w65) |
| music | none by rule in nearly all 3D videos | OF none (3/3); AV music in 2/3 |
| on-screen text | captions only (#1 has none) | captions plus stat cards (OF) or part labels (AV) |
| loop | final shot echoes frame 0 in about 4/6 per group | OF exact loops 3/3 (diff 0.007), including a sentence-level loop |
| real-world proof | rare | OF 3/3 dated incidents |
| loudness | -8.4 to -12.3 LUFS (A) | -13.1 to -14.7 LUFS |

**Takeaway for our format (inferred from the counts above):** an engineering "how X works" short can run 60–100 s if it is built as a chain of 4–7 "But <problem>. So <fix>." cycles with a named term or stat card at each step. Make frame 0 a single outlined or absurd object (no human needed), add one dated real incident in the middle third, and close on a 3–6 word callback over a frame that matches frame 0.

## Extra measurements (beyond measure.sh/measure2.py)
- `groups/N_tools/loop.sh <id>` gives the mean abs grey diff between frame 0 and the last frame at 64x114, with a frame-0 vs t=1.0 s diff as reference.
- `groups/N_tools/shots.py <id> [window]` summarises per-shot (or per-5-s) zoom, translation and roll from motion.csv.
- `groups/N_tools/bedtime.py <id>` gives per-5-s demucs bed level and activity.
- ffmpeg max scene score: `select='gte(scene,0)',metadata=print`.
- Dissolves were checked by eye on 0.2 s frame strips (`groups/N_tools/kf.sh`; kf_tile.jpg is in each data dir).
