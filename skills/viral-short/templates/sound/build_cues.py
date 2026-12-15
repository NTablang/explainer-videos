# TEMPLATE NOTE (viral-short): this is the fake Paris cue builder, kept as a WORKED EXAMPLE of the cue style.
# In a new project REPLACE the DK/CE inputs (fake-Paris director keys) with ROOT/director/events.json (the sfx_sync format,
# written by the director from the measured animatic) and rewrite the cue list for your story. Keep the cue fields (see mix.py).
#!/usr/bin/env python3
"""Generate cues.json for the fake Paris short, v2 (locked VO vo.wav, voice Archie, N = 1139 frames @30 fps).
Global frame f -> timeline seconds t = (f-1)/30. Re-run: build_cues.py && mix.py > work/mix_out.json && tools/report.py.

v2 changes vs v1 (judging/audio-r1.md):
 - HOOK: audible MID-BAND twin-engine throb from frame 1 (two detuned copies of a steady prop engine + a biplane formation
   layer, 150-2000 Hz content) over the v1 sub-bass bomber body, and a fast close whoosh transient at ~0.3 s (camera chase starts).
 - Whooshes on every whip / fast move (L1 wing swing, L2 push-in, L3 dive-whip, L9 whip, L9 pull-back).
 - Light-train relay clicks ONLY while the train steps, one per hop; they stop when the train stops (no clicks over the dim).
 - Switch-off clunks one per row, the first on the first row.
EVENT FRAMES: PLANNED keys from agents/v2/director_v2.md / decoy_v2.md / paris_v2.md (FIRST PASS). After picture lock, replace
the numbers in KEYS with the director's camera_plan.py + component control keys and re-run.
Sources: sfx/SOURCES.json (Epidemic Sound via Higgsfield). No procedural audio. No music."""
import json, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
NF = json.load(open(HERE.parent / 'audio' / 'vo' / 'vo.lines.json'))['N']
END = NF / 30
LINES = json.load(open(ROOT / 'audio' / 'vo' / 'vo.lines.json'))['lines']
def F(f): return (f - 1) / 30.0
LINE = {l['line']: F(l['f0']) for l in LINES}

# ---------------- event keys (global frames) ----------------
# SOURCE: director/camera_plan.py FINAL (director DONE 3:43a): control_keys() via tools/keys_from_director.py -> work/director_keys.json,
# camera motion + bomber distances via tools/cam_events.py -> work/cam_events.json. Re-run both at picture lock, update numbers here.
DK = json.load(open(HERE / 'work' / 'director_keys.json'))
CE = json.load(open(HERE / 'work' / 'cam_events.json'))
_ob = DK['off_bands']
KEYS = dict(
    swing_peak=96,               # L1 swing past the right wing (keys f80 -> f104, "second Paris"), mid-swing
    swing_L2=197,                # L1->L2 camera rotation whip (cam 9.4 deg/f at f194; animatic diff peak f197)
    blackout=(228, 262),         # PARIS blackout 0->1 LINEAR: the wave district by district
    siren=215,                   # L2 distant air-raid siren under "Paris went dark" (dark f243)
    pushin_peak=325,             # L2 push past the right wing and DOWN onto the stray-lit blocks (f304 -> f336, accelerating)
    whip3_peak=342,              # L3 matched whip: rotation 9.4 deg/f at f340 + accel 336->348; animatic diff peak f341
    glide3_peak=356,             # L3 cruise at ~190 m/f (f348-372), decelerates to land f384
    land_L3=384,                 # lands on the engineer (medium) f384-390
    test_lamps=(405, 425),       # L3 workers' lamps around the engineer ("faking" f419)
    aisle_in=451,                # L4 rotation into the aisle under the canvas (10.8 deg/f at f451)
    roofs_on=(470, 500),         # DECOY roofs_on 0->1 LINEAR
    roof_rows=DK['roof_rows_on'],  # rows switching on in the bay (decoy law: roofs_on*1.15 crosses each row threshold)
    canvas=491,                  # "canvas"
    glow=512,                    # out of the bay's open end, roofs glow from above ("glowing")
    steam=(515, 555),            # DECOY steam 0->1
    move_L5=568,                 # L4->L5 fast relocation (cam 61 m/f at f573; animatic diff peak f565)
    train_on=587,                # DECOY train_on 586->590: circuit in
    train_hops=DK['train']['hop_frames'],  # 21 hops f595..f715 every 6 f (train moves ONLY in L5)
    dim=(730, 760, 740),         # DECOY dim 0->1 730->760; dimmer thunk on "dimmed" f740
    raid_apex=813,               # L7 last Gotha passes ~15.6 m under the camera (closest f813), flies away east
    raid_gone=next(f for f in range(840, NF) if CE['dist_B'][f - 1] > 120) + 3,  # camera chase ends, Gotha B pulls away into cloud (>120 m)
    built_ready=834,             # DECOY built 0.85 -> 1.0 on "ready"
    off_rows=[_ob[i] for i in (0, 4, 8, 12, 16, 19)],  # DECOY off 888->918: 20 bands; a clunk on band 1, then every 4th, last
    whip9_peak=978,              # L9 whip (FINAL keys): rotation 964-972 (12-14 deg/f), translation jump peak f978, lands f986-994
    era1925=(965, 1000),         # PARIS era1925 0->1
    bulbs=(990, 1075),           # PARIS eiffel_bulbs 0->1 (cascade; "lit" f992)
    pullback_peak=1114,          # pull back to the high aerial: cam 71 m/f at f1112, animatic diff rising to f1118
)
K = KEYS
EV = dict(
    swing_peak=F(K['swing_peak']), swing_L2=F(K['swing_L2']),
    bo=(F(K['blackout'][0]), F(K['blackout'][1])),
    siren=F(K['siren']),
    pushin_peak=F(K['pushin_peak']),
    whip3_peak=F(K['whip3_peak']), glide3_peak=F(K['glide3_peak']),
    land3=F(K['land_L3']),
    test=[F(f) for f in K['test_lamps']],
    aisle_in=F(K['aisle_in']),
    roofs=(F(K['roofs_on'][0]), F(K['roofs_on'][1])), roof_rows=[F(f) for f in K['roof_rows']],
    canvas=F(K['canvas']), glow=F(K['glow']),
    steam=(F(K['steam'][0]), F(K['steam'][1])),
    move_L5=F(K['move_L5']),
    train_on=F(K['train_on']),
    hops=[F(f) for f in K['train_hops']],
    dim=(F(K['dim'][0]), F(K['dim'][1])), dim_thunk=F(K['dim'][2]),
    raid_apex=F(K['raid_apex']), raid_gone=F(K['raid_gone']),
    ready=F(K['built_ready']),
    rows_off=[F(f) for f in K['off_rows']],
    whip9_peak=F(K['whip9_peak']),
    era=(F(K['era1925'][0]), F(K['era1925'][1])),
    bulbs=(F(K['bulbs'][0]), F(K['bulbs'][1])),
    pullback_peak=F(K['pullback_peak']),
)
import math
def dist_env(key, f0, f1, ref, step=3, floor=-40.0, law=20.0):
    """engine level from the real camera->bomber distance (inverse-distance law), timeline env points"""
    d = CE[key]
    return [[F(f), max(floor, -law * math.log10(max(d[f - 1], ref) / ref))] for f in range(f0, f1 + 1, step)]
ENG_OUT = (F(300), F(346))   # camera pushes past the wing (f304) and dives away: 34 m -> 720 m by f344

C = []
def cue(t, file, gain, note, **kw):
    C.append(dict(t=round(t, 3), file='sfx/' + file + '.mp3', gain_db=gain, note=note, **kw))

# ================= continuous beds (no gaps) =================
cue(0.0, 'wind_high_cliff', -13, 'BED wind at altitude, whole video; louder in the air (L1-2, L7, L9), lower at the decoy site',
    trim=[40, 100], fade_in=0.01, loop_to=END, fade_out=0.15, hp=40, width=1.0, duck_db=2,
    env=[[0, -2], [LINE[3] + 1.0, -2], [EV['land3'], -8], [LINE[6], -8], [LINE[6] + 1.5, 2], [LINE[7], 0], [LINE[8], -8],
         [EV['whip9_peak'] - 0.6, -8], [EV['whip9_peak'], -3], [EV['era'][1], -8], [F(1100), -8], [EV['pullback_peak'], -3], [END, -4]])
cue(0.0, 'bomber_twin_passbys', -4, 'BED Gotha sub-bass body (steady distant twin radials), under L1-L2; distant raid over Paris '
    'at the decoy site, gone by L7', trim=[130, 176], fade_in=0.01, loop_to=LINE[7] + 0.5, fade_out=1.0, lp=2500, width=0.8,
    duck_db=3, env=[[0, -6], [ENG_OUT[0], -6], [ENG_OUT[1], -10], [LINE[4], -16], [LINE[6], -18], [LINE[7], -30]])
cue(LINE[3] - 0.5, 'crickets_night', -9, 'BED decoy site night countryside crickets + wind (L3-L8 + dark hold)', trim=[10, 60],
    fade_in=1.5, loop_to=EV['era'][0] + 1.0, fade_out=1.0, width=0.9, duck_db=2,
    env=[[0, 0], [LINE[6], 0], [LINE[6] + 1.0, 5], [LINE[7], 5], [LINE[7] + 1.0, 0]])   # L6 rise: the wide countryside opens up
cue(EV['era'][0], 'village_night_walla', -12, 'BED 1925 peacetime Paris: quiet town night, distant voices (no traffic, no music)',
    trim=[4, 40], fade_in=EV['era'][1] - EV['era'][0], loop_to=END, fade_out=0.15, width=0.9, duck_db=2)

# ================= L1-L2: the Gotha, MID-BAND twin-engine throb from frame 1 =================
# levels follow the real camera->Gotha A distance (34-43 m chase in L1-L2, then the push past the wing and the dive-whip away)
ENG_ENV = ([[0, -3], [EV['swing_peak'] - 0.3, -3], [EV['swing_peak'] + 0.5, -3.5], [LINE[2], -4], [LINE[2] + 0.6, -5],
            [F(290), -5]] + [[t, -5 + g] for t, g in dist_env('dist_A', 300, 346, ref=40)] + [[F(350), -45]])
cue(0.0, 'prop_pass_overhead', -15.5, 'L1-L2 NEAR engine port: steady prop engine (approach side, ~100 Hz fund. + harmonics, '
    'mid-band), slowed 0.88x; presence EQ so it carries on phone speakers', trim=[15.6, 19.6], rate=0.88, fade_in=0.005, loop_to=ENG_OUT[1] + 0.05, fade_out=0.05, hp=200, af='equalizer=f=650:t=o:w=1.6:g=6,equalizer=f=1400:t=o:w=1.2:g=3',
    lp=3500, width=0.4, pan=-0.3, duck_db=3, env=ENG_ENV)
cue(0.0, 'prop_pass_overhead', -16, 'L1-L2 NEAR engine starboard: same engine +1.1% rpm -> two-engine beat (throb)',
    trim=[16.4, 19.6], rate=0.89, fade_in=0.005, loop_to=ENG_OUT[1] + 0.05, fade_out=0.05, hp=200, lp=3500, af='equalizer=f=650:t=o:w=1.6:g=6,equalizer=f=1400:t=o:w=1.2:g=3', width=0.4, pan=0.3,
    duck_db=3, env=ENG_ENV)
cue(0.0, 'biplanes_stearman_distant', -15, 'L1-L2 Gotha formation layer (biplane engines, mid-band, natural beating; '
    'wingmen far behind)', trim=[0.5, 26.0], rate=0.92, fade_in=0.005, loop_to=ENG_OUT[1] + 0.05, fade_out=0.05, hp=300,
    lp=4000, width=0.8, duck_db=3, env=ENG_ENV)
cue(0.31, 'whoosh_fast_close_zoom', -6.5, 'L1 HOOK transient: chase camera rushes in along the fuselage (frame 1 move), '
    'close air pass (short cut of the clip: sharp attack, quick tail)', trim=[0.5, 1.12], sync=0.76 - 0.5, fade_in=0.05, fade_out=0.2, duck_db=0, lp=9000)
cue(EV['swing_peak'], 'whoosh_wind_soft', -15, 'L1 camera swings past the wing to reveal the decoy ("second Paris")',
    sync=1.95, duck_db=2)
cue(EV['swing_peak'] + 0.05, 'prop_pass_overhead', -24, 'L1 prop wash as the camera passes the wing (pass apex, pitched down)',
    trim=[22, 30], sync=27.0 - 22, rate=0.85, fade_in=1.0, fade_out=1.4, lp=2500, duck_db=4)
cue(EV['swing_L2'], 'whoosh_wind_soft', -18, 'L1->L2 camera rotates over the bomber\'s shoulder (9 deg/f at f194)',
    sync=1.95, rate=1.2, duck_db=2)
cue(EV['siren'], 'siren_over_city', -13.5, 'L2 distant air-raid siren over the city under "Paris went dark"', trim=[5, 20],
    fade_in=0.6, fade_out=1.6, lp=3500, width=0.6, duck_db=3,
    env=[[EV['siren'], 0], [LINE[3], 0], [LINE[3] + 1.5, -6], [LINE[3] + 3.0, -14]])
for k in range(4):   # blackout wave: districts go dark one after another over 228->262
    t = EV['bo'][0] + 0.05 + k * (EV['bo'][1] - EV['bo'][0] - 0.1) / 3
    cue(t, 'switch_warehouse_large' if k % 2 == 0 else 'switch_warehouse_large_02', -4 - 1.5 * k,
        f'L2 a Paris district blacks out (distant mains clunk {k+1}/4)', sync=0.03, trim=[0, 2.5], lp=3000, rate=0.8,
        fade_out=0.6, duck_db=0)
cue(EV['pushin_peak'], 'whoosh_wind_soft', -18, 'L2 push past the right wing and down onto the stray-lit blocks', sync=1.95,
    duck_db=2)

# ================= L3: dive-whip + fast low glide to the decoy =================
cue(EV['whip3_peak'], 'whoosh_air_passby_fast', -9, 'L3 matched whip along the bomber\'s dive (whip peak)', sync=1.38,
    duck_db=1)
cue(EV['glide3_peak'], 'whoosh_wind_soft', -14, 'L3 fast low glide over the farmland (air rush, lands on the engineer)',
    sync=1.95, duck_db=2, rate=0.9)
for k, t in enumerate(EV['test']):
    cue(t, 'rotary_old_switch', -10 - 2 * k, f'L3 workers\' test lamp {k+1} switched on', trim=[1.0, 1.5], sync=0.07,
        fade_out=0.05, duck_db=0, pan=0.3 - 0.6 * k)
    cue(t + 0.06, 'bulbs_tink_01', -12, f'L3 test lamp {k+1} filament tink', sync=0.02, rate=1.15 - 0.2 * k, duck_db=0)

# ================= L4: under the canvas, rows of lamps on, roofs glow =================
cue(EV['roofs'][0] - 0.03, 'lever_spotlight_switch_on', -8, 'L4 big knife switch thrown + power-on buzz (roof lamp rows)',
    trim=[0, 4.3], sync=0.09, duck_db=0)
cue(EV['roofs'][0] - 0.01, 'switch_warehouse_large', -9, 'L4 knife switch body clunk (reverberant, under the canvas)', sync=0.03,
    rate=0.85, duck_db=0)
cue(EV['aisle_in'], 'whoosh_wind_soft', -20, 'L4 camera turns into the aisle under the canvas (10.8 deg/f at f451)', sync=1.95,
    rate=1.2, duck_db=2, lp=6000)
random.seed(4)
NROW = len(EV['roof_rows'])
for k, t in enumerate(EV['roof_rows']):   # one filament tink per lamp row coming on under the canvas (decoy roofs_on law)
    cue(t, 'bulbs_tink_0%d' % (1 + k % 2), -12 - 0.8 * k, f'L4 under-canvas filament tink: lamp row {k+1}/{NROW} on', sync=0.02,
        rate=random.uniform(0.85, 1.3), duck_db=0, pan=random.uniform(-0.5, 0.5))
cue(EV['canvas'], 'canvas_cloth_flaps', -10, 'L4 canvas roof skins flap in the night wind ("canvas")', trim=[1.3, 7.3], sync=0.26,
    fade_in=0.1, fade_out=1.2, lp=6000, width=0.7, duck_db=3)
cue(EV['steam'][0], 'steam_hiss_far', -15, 'L4-L8 steam hissing, until the site switches off', trim=[26, 44],
    fade_in=EV['steam'][1] - EV['steam'][0], loop_to=EV['rows_off'][-1] + 0.3, fade_out=1.0, lp=7000, width=0.6, duck_db=3)
cue(EV['roofs'][0] + 0.05, 'electrical_hum_lights', -14, 'L4-L8 electrical hum of the lit decoy (close under the canvas, then '
    'from above); drops on "dimmed", steps down row by row (L8)', trim=[1, 31], fade_in=0.25,
    loop_to=EV['rows_off'][-1] + 0.15, fade_out=0.1, width=0.5, duck_db=2,
    env=[[0, -6], [EV['roofs'][1], 0], [EV['glow'], 0], [EV['glow'] + 1.0, -3], [EV['dim'][0], -3], [EV['dim'][1], -7]] +
        [[t + d, -7 - 4 * (i + dd)] for i, t in enumerate(EV['rows_off']) for d, dd in ((0, 0), (0.05, 1))])

# ================= L5: the light-train steps =================
cue(EV['move_L5'], 'whoosh_wind_crisp', -17, 'L4->L5 fast move over the roofs to the light-train (61 m/f at f573)', sync=1.49,
    duck_db=2)
cue(EV['train_on'], 'switch_warehouse_large_02', -10, 'L5 train circuit switched in ("train")', sync=0.03, rate=1.1, duck_db=0)
n = len(EV['hops'])
for k, t in enumerate(EV['hops']):   # ONE relay click per visible hop, ends when the train ends (L5 end)
    odd = k % 2 == 1   # two relay banks (odd/even sections) alternate: the second bank is farther away and duller
    cue(t, 'relay_click', -9 - (6 if odd else 0), f'L5 relay click ({"bank B, far" if odd else "bank A"}): light-train hop {k+1}/{n}',
        trim=[0, 0.45], fade_out=0.05, duck_db=0, rate=0.9 if odd else 1.0, pan=-0.4 + 0.8 * k / max(1, n - 1),
        **({'lp': 2500} if odd else {}))
    if k % 3 == 0:
        cue(t + 0.03, 'bulbs_tink_0%d' % (1 + (k // 3) % 2), -21, f'L5 lamps of hop {k+1} catch', sync=0.02, rate=1.1,
            duck_db=0, pan=-0.4 + 0.8 * k / max(1, n - 1))

# ================= L6: dimmed =================
cue(EV['dim_thunk'], 'rotary_old_switch', -5, 'L6 dimmer turned ("dimmed")', trim=[0.1, 0.6], sync=0.13, fade_out=0.05,
    duck_db=0)
cue(EV['dim_thunk'] + 0.01, 'switch_warehouse_large_02', -9, 'L6 dimmer "thunk" body (pitched down)', sync=0.03, rate=0.7,
    lp=1500, duck_db=0)

# ================= L7: the last Gotha flies away into cloud =================
# Gotha B (camera_plan PATH_B): 188 m at f796, closest 15.6 m at f813 (passes under the camera), 245 m by f883; into cloud ~f875
REC = [[F(790), -40], [F(798), -20]] + [[t, g - (4 if t < F(812) else 0)] for t, g in dist_env('dist_B', 800, KEYS['raid_gone'] - 4, ref=16, step=4, law=17)] + [[EV['raid_gone'], -40]]
cue(EV['raid_apex'], 'prop_pass_overhead', -11, 'L7 last Gotha passes UNDER the camera (apex f813) then flies away: real pass '
    'recording (apex ~26.5 s), doppler falling', trim=[25.8, 34.5], sync=26.5 - 25.8, rate=0.88, fade_in=0.4, fade_out=0.3,
    hp=150, lp=3500, width=0.5, duck_db=3, af='equalizer=f=650:t=o:w=1.6:g=4',
    env=[[F(790), -14], [F(806), -8], [EV['raid_apex'] - 0.05, 0], [EV['raid_apex'] + 0.3, 0], [F(860), -8], [EV['raid_gone'], -40]])
cue(F(790), 'prop_pass_overhead', -17, 'L7 Gotha B engine body (steady, slowed for doppler-down), level from its real distance',
    trim=[15.6, 19.6], rate=0.84, fade_in=0.3, loop_to=EV['raid_gone'] + 0.05, fade_out=0.05, hp=200, lp=3000, width=0.5,
    duck_db=3, af='equalizer=f=650:t=o:w=1.6:g=6', env=REC)
cue(F(790), 'bomber_twin_passbys', -16, 'L7 Gotha B sub body (distance law)', trim=[130, 176], fade_in=0.3,
    loop_to=EV['raid_gone'] + 0.05, fade_out=0.05, lp=2000, width=0.7, duck_db=3, env=REC)
cue(EV['ready'], 'canvas_cloth_flaps', -16, 'L7 last canvas pulled tight on "ready" (decoy finished)', trim=[1.3, 4.3], sync=0.26,
    fade_in=0.05, fade_out=0.8, lp=5000, width=0.6, duck_db=2)

# ================= L8: rows switch off, then the dark hold =================
for k, t in enumerate(EV['rows_off']):
    cue(t, 'switch_warehouse_large' if k % 2 == 0 else 'switch_warehouse_large_02', -6 - k,
        f'L8 knife switch off: lamp row {k+1}/{len(EV["rows_off"])} goes dark', sync=0.03, rate=0.95 - 0.04 * k, duck_db=0)

# ================= L9: whip to 1925 Paris, the Eiffel bulbs cascade =================
cue(EV['whip9_peak'], 'whoosh_air_passby_fast', -10, 'L9 matched whip toward the Paris horizon (whip peak)', sync=1.38, duck_db=1)
cue(EV['whip9_peak'] + 0.3, 'whoosh_wind_crisp', -15, 'L9 glide lands low at the foot of the tower', sync=1.49, duck_db=2)
cue(EV['bulbs'][0], 'lever_spotlight_switch_on', -9, 'L9 "lit up": big switch thrown, tower power on', trim=[4.4, 8.6],
    sync=0.36, duck_db=0)
cue(EV['bulbs'][0] + 0.1, 'electric_swell', -16, 'L9 rising electrical swell as the bulbs cascade up the tower (to the end)',
    trim=[0.0, 10.0], fade_in=0.3, loop_to=END, fade_out=0.15, lp=5000, duck_db=3,
    env=[[EV['bulbs'][0], -14], [EV['bulbs'][1], 0], [F(1100), 0], [END, -3]])
t, k = EV['bulbs'][0] + 0.2, 0   # filament tinks accelerating as the cascade climbs (period 0.40 -> 0.06 s, merging into a sizzle under the swell)
random.seed(9)
while t < EV['bulbs'][1] + 0.2:
    frac = min(1, (t - EV['bulbs'][0]) / (EV['bulbs'][1] - EV['bulbs'][0]))
    cue(t, 'bulbs_tink_0%d' % (1 + k % 2), -12 - 3 * frac, f'L9 Eiffel bulbs filament tink {k+1}', sync=0.02,
        rate=0.9 + 0.5 * frac + random.uniform(-0.05, 0.05), duck_db=0, pan=random.uniform(-0.35, 0.35))
    t += 0.40 - 0.34 * frac; k += 1
cue(EV['pullback_peak'], 'whoosh_wind_soft', -20, 'L9 pull-back to the high aerial (71 m/f peak at f1112; loop to frame 1)',
    sync=1.95, rate=0.8,
    duck_db=2)

BUS_TRIM = {'BED': -5.0, 'EV': -3.5}   # measured trims (tools/layers.py) -> voice ~+15 dB over bed
for c in C:
    c['gain_db'] = round(c['gain_db'] + (BUS_TRIM['BED'] if c['note'].startswith('BED') else BUS_TRIM['EV']), 1)
C.sort(key=lambda c: c['t'])
json.dump(C, open(HERE / 'cues.json', 'w'), indent=1)
json.dump(dict(source='director camera_plan.py via tools/keys_from_director.py + tools/cam_events.py', keys=KEYS, events_s={k: v for k, v in EV.items()}), open(HERE / 'work' / 'events.json', 'w'),
          indent=1)
print(len(C), 'cues; hops', len(EV['hops']), 'rows_off', [round(x, 2) for x in EV['rows_off']])
