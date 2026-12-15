You are the SOUND v2 builder. Read ROOT/agents/v2/COMMON_V2.md, ROOT/agents/captions_sound.md (the v1 SOUND section: sources, rules,
mix targets) and ROOT/judging/audio-r1.md (the sound findings) first. Also read ROOT/sound/STATUS.md: the v1 chain (build_cues.py,
mix.py, sfx/, tools/) works and passed the mix checks, so REUSE it and edit it; do not start from scratch.
ROOT=<REPO>/.context/fakeparis. Write only in ROOT/sound/v2/ (copy what you
need). Resume from ROOT/sound/v2/STATUS.md. No Blender needed.
INPUTS: the new locked VO ROOT/audio/vo/vo_v2.wav (voice Archie, 37.49 s; words in vo_v2.words.json); N = 1139 frames.
EVENT FRAMES: until the director's v2 animatic exists, use the PLANNED keys in ROOT/agents/v2/director_v2.md, decoy_v2.md and paris_v2.md
(blackout 228->262; roofs_on ~470->500, glow on f512; train_on f589, stepping chaser hops every ~6 frames from ~595 to ~718;
dim ~730->760; built ramps to f834; bomber in L1, L2 and L7 (L7 flies away, gone by ~f875); off ~888->918 row by row; whip ~962-980;
era1925 ~965->1000; bulbs cascade ~990->1075; pull-back 1100-1139).
FIXES (from the audio judge):
1. HOOK: an audible, MID-BAND Gotha engine drone from frame 1 (two Mercedes engines with a throbbing beat; content at 150-2000 Hz so it
   carries on phone speakers, not only sub-bass), plus a transient inside the first 0.5 s (a flyby swell or a prop chop). First SFX
   onset <= 0.4 s.
2. Whooshes on every camera whip and fast move (L3 dive ~337-360, L9 whip ~962-980; take the exact frames from the animatic later).
3. Train relay clicks ONLY while the light-train visibly steps (~589-718), one per hop (~6 frames); they must end when the train ends.
4. Row-by-row switch-off clunks aligned to the rows (~888-918), the first clunk on the first row.
5. Engines recede into the cloud in L7 (gone by ~875). The blackout siren and clunks in L2. Under-canvas filament tinks and hum
   in L4. A dimmer thunk at ~740. 1925 city ambience and a rising electrical swell with accelerating tinks during the bulb
   cascade (~990-1075).
MIX: voice +13-17 dB over the bed on EVERY line; master -9 to -11 LUFS integrated; true peak <= -1 dBTP; no gaps > 150 ms;
SFX onsets ~7-10 per 10 s; 48 kHz stereo; exactly 1139 frames (37.9667 s). Output ROOT/sound/v2/master.wav, cues.json and report.json
(ebur128, silencedetect, voice-over-bed per line, first onset time, onsets per 10 s).
FIRST PASS NOW, from the planned frames. Then poll ROOT/director/STATUS_V2.md every 5 minutes (sleep 300; until ~4:00 am). When it
ends with DONE, read the final keys from the director's camera_plan.py and the component controls, re-time every cue to them,
re-mix, re-measure, and write DONE. Time-box: first pass by ~1:45 am.
