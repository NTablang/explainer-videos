"""Gas-station storyboard round 2 (fixes judge_r1): night everywhere, roof edge visible whenever rain is in frame,
macro hook/loop, middle beats as camera views split into a/b panels. usage: make_board_r3.py [--ref]"""
import json, random, sys
REF = '--ref' in sys.argv
random.seed(11)
def rain(x0, x1, y0, y1, n=12, dx=-2, ln=7):
    return ''.join(f"<path class='w' d='M{random.uniform(x0,x1):.0f} {random.uniform(y0,y1-ln):.0f} l{dx} {ln}'/>" for _ in range(n))
G = lambda *a: "<g class='rough'>" + ''.join(a) + "</g>"
lab = lambda t, x=4, y=154: f"<text class='t' x='{x}' y='{y}'>{t}</text>"
def roof_edge(y=0, h=12, ghost=False):     # lit underside strip + green fascia seen from below/inside
    if ghost: return f"<rect class='gh' x='-2' y='{y}' width='94' height='{h+5}'/>"
    fx = ''.join(f"<rect class='k' x='{x}' y='{y+3}' width='9' height='3' style='fill:#fff'/>" for x in (8, 38, 68))
    return f"<rect class='gl' x='-2' y='{y}' width='94' height='{h}'/>{fx}<rect class='fas' x='-2' y='{y+h}' width='94' height='5'/>"
def person(x, y, s=1.0):   # driver: hoodie, jeans, white sneakers; (x,y)=feet centre, height ~60*s
    k = lambda v: v * s
    return (f"<g transform='translate({x} {y}) scale({s})'>"
            "<path d='M-7 -42 Q0 -46 7 -42 L6 -22 L-6 -22 Z' style='fill:#4a4a58;stroke:#cfd6e6;stroke-width:1'/>"
            "<circle cx='0' cy='-49' r='5' style='fill:#e0b89a;stroke:#2a2a2a;stroke-width:1'/>"
            "<path d='M-5 -52 Q0 -58 5 -52 L5 -48 Q0 -53 -5 -48 Z' style='fill:#4a4a58'/>"
            "<path class='jn' d='M-6 -22 L-1 -22 L-2 -2 L-6 -2 Z'/><path class='jn' d='M1 -22 L6 -22 L6 -2 L2 -2 Z'/>"
            "<ellipse cx='-4' cy='0' rx='4' ry='2' style='fill:#fff;stroke:#2a2a2a;stroke-width:.8'/><ellipse cx='4' cy='0' rx='4' ry='2' style='fill:#fff;stroke:#2a2a2a;stroke-width:.8'/>"
            "<path d='M-6 -40 L-14 -30 L-12 -28 L-5 -35 Z' style='fill:#4a4a58;stroke:#cfd6e6;stroke-width:.8'/></g>")
def macro(extra, rainn=16):
    return G("<rect class='nt' x='0' y='0' width='90' height='160'/>", roof_edge(0, 12),
             rain(0, 90, 18, 70, rainn), "<rect class='wet' x='0' y='66' width='90' height='10'/>",
             "<path class='k' d='M70 70 l8 0 M20 72 l10 0' style='stroke:#e8d27a'/>",          # far reflections
             "<rect class='kf' x='0' y='76' width='90' height='84' style='fill:#dcd6c6'/>",     # dry pad
             "<path class='car' d='M0 26 Q22 24 30 34 L32 108 L0 112 Z'/><ellipse class='dk' cx='24' cy='52' rx='5' ry='8'/>",
             "<path d='M92 16 L66 38 L58 30 L86 8 Z' style='fill:#4a4a58;stroke:#cfd6e6;stroke-width:1.2'/>",   # hoodie sleeve
             "<path d='M62 34 Q54 30 52 38 Q56 46 64 40 Z' style='fill:#e0b89a;stroke:#2a2a2a;stroke-width:1'/>",  # hand
             "<path class='k' d='M60 38 L44 50 L40 46 L56 32 Z' style='fill:#9aa0a8'/>",          # nozzle body
             "<path class='k' d='M42 48 L30 56' style='stroke-width:3;stroke:#777'/>",           # spout
             "<path class='a' d='M30 64 q-6 10 0 14 q6 -4 0 -14 z'/>",                          # big drop
             "<ellipse class='sh' cx='34' cy='128' rx='24' ry='6'/>", extra)
P = []
P.append(("1", "MACRO, low, already drifting right: the nozzle leaving the red car's filler, one big amber drop falling to a rainbow sheen on the dry pad. Roof edge above; rain only beyond it.",
          macro("<path class='cam' d='M50 148 L70 148'/>" + lab('MACRO · DRIFT'))))
P.append(("2", "Crane up from the sheen past the pump to the huge glowing white underside; beyond its green edge: rain, wet lot, store lights. The edge itself stays dry.",
          G("<rect class='nt' x='0' y='0' width='90' height='160'/>",
            "<path class='gl' d='M0 0 L90 0 L90 52 L0 66 Z'/>",
            ''.join(f"<rect class='k' x='{x}' y='{y}' width='10' height='4' style='fill:#fff;stroke:#bbb'/>" for x, y in [(8,8),(40,6),(72,4),(10,30),(42,26),(72,22),(12,52),(44,46)]),
            "<path class='fas' d='M0 66 L90 52 L90 59 L0 73 Z'/>",
            rain(0, 90, 74, 100, 14), "<rect class='k' x='30' y='86' width='34' height='10' style='fill:#f0bf99'/>",
            "<rect class='wet' x='0' y='98' width='90' height='6'/>",
            "<rect class='kf' x='0' y='104' width='90' height='56' style='fill:#dcd6c6'/>",
            "<rect class='kf' x='6' y='70' width='6' height='90' style='fill:#fff'/>",
            "<rect class='kf' x='54' y='96' width='22' height='64' style='fill:#f4f4f4'/><rect class='dk' x='59' y='104' width='12' height='9'/>",
            person(24, 152, 0.85), "<ellipse class='sh' cx='40' cy='152' rx='10' ry='3'/>", "<path class='cam' d='M84 150 L84 84'/>", lab('CRANE UP', 50, 154))))
P.append(("3", "Back down to pad height, looking out past the sheen: the roof edge right above; a curtain of rain lands on wet black ground just beyond it; the near pad and the sheen stay dry.",
          G("<rect class='nt' x='0' y='0' width='90' height='160'/>", roof_edge(0, 14),
            ''.join(f"<path class='w' d='M{x} {22+(x*7)%30} l-1 10'/>" for x in range(2, 90, 4)),
            ''.join(f"<path class='w' d='M{x} {48+(x*5)%18} l-1 10'/>" for x in range(4, 90, 5)),
            "<path class='wet' d='M0 76 L90 72 L90 92 L0 96 Z'/>",
            ''.join(f"<path class='w' d='M{x-3} {90-x*0.045} q3 -4 6 0' style='stroke:#cfe3fb'/>" for x in range(6, 90, 9)),
            "<path d='M0 96 L90 92' style='stroke:#fff;stroke-width:1.6'/>",
            "<path class='kf' d='M0 96 L90 92 L90 160 L0 160 Z' style='fill:#e4dfd0'/>",
            "<ellipse class='sh' cx='44' cy='128' rx='28' ry='8'/>",
            "<path class='cam' d='M84 104 L84 122'/>", lab('DOWN · DRY vs RAIN'))))
P.append(("4a", "WHAT-IF: the roof section lifts away (ghost); rain now hits the sheen, the rainbow streak runs across the pad into the drain grate; camera dives in after it.",
          G("<rect class='nt' x='0' y='0' width='90' height='160'/>", roof_edge(0, 10, ghost=True), "<path class='cam' d='M46 30 L46 6'/>",
            rain(0, 90, 18, 150, 34), "<path class='kf' d='M0 64 L90 60 L90 160 L0 160 Z' style='fill:#bdb8aa'/>", rain(0, 90, 64, 158, 20),
            "<ellipse class='sh' cx='22' cy='92' rx='12' ry='4'/><path class='sh' d='M30 92 Q48 108 60 126 L66 124 Q52 104 34 90 Z'/>",
            "<path class='k' d='M50 124 L84 120 L88 140 L52 146 Z' style='fill:#555'/>",
            ''.join(f"<path class='k' d='M{x} {123-(x-50)*0.1} L{x+2} {144-(x-50)*0.1}' style='stroke:#111;stroke-width:2'/>" for x in range(56, 86, 5)),
            "<path class='cam' d='M78 104 Q74 118 70 134'/>", lab('WHAT-IF · INTO DRAIN'))))
P.append(("4b", "Inside the storm pipe: the camera chases the rainbow slick through the dark concrete tube toward a circle of light (the outfall).",
          G("<rect class='nt' x='0' y='0' width='90' height='160' style='fill:#14161c'/>",
            ''.join(f"<circle cx='45' cy='80' r='{r}' style='fill:none;stroke:#6b6b6b;stroke-width:{1.6 - r/60:.2f}'/>" for r in (70, 52, 38, 27, 19, 13)),
            "<circle cx='45' cy='80' r='9' style='fill:#3a5378;stroke:#cfd6e6'/>",
            "<path class='sh' d='M10 140 Q40 120 45 92 Q52 120 80 140 Z'/>", "<path class='cam' d='M45 150 L45 112'/>", lab('STORM PIPE'))))
P.append(("4c", "Camera bursts out of the outfall: the rainbow slick spreads on the dark river. HOLD 1.5 s.",
          G("<rect class='nt' x='0' y='0' width='90' height='160'/>", rain(0, 90, 0, 90, 12),
            "<rect class='gl' x='56' y='40' width='26' height='4'/><rect class='fas' x='56' y='44' width='26' height='2'/>",
            "<path class='k' d='M0 80 Q30 74 90 82' style='stroke:#3a5a3a'/>",
            "<rect class='kf' x='0' y='70' width='36' height='38' style='fill:#9a968a'/><circle class='dk' cx='20' cy='90' r='10' style='fill:#111'/>",
            "<path class='wf' d='M0 106 Q20 102 45 106 T90 106 L90 160 L0 160 Z' style='fill:#2e4f7a'/>",
            "<path class='sh' d='M24 96 Q40 112 70 126 Q50 136 30 120 Q22 108 24 96 Z'/>",
            "<path class='k' d='M78 96 l2 -14 M84 98 l1 -16 M72 98 l2 -10' style='stroke:#4f7a4f'/>",
            lab('HOLD ON RIVER'))))
P.append(("5a", "Camera rises off the river and flies back over the lot onto the canopy TOP (deck restored): water slides down the slight slope into the hidden gutter behind the green edge and swirls into a hole above the column.",
          G("<rect class='nt' x='0' y='0' width='90' height='160'/>", rain(0, 90, 0, 150, 26),
            "<path class='kf' d='M0 40 L90 30 L90 120 L0 140 Z' style='fill:#8d8f96'/>",
            "<path class='w' d='M20 60 L26 100 M50 52 L56 92 M76 46 L80 84'/>",
            "<path class='wf' d='M0 122 L90 104 L90 110 L0 128 Z'/>",
            "<path class='fas' d='M0 128 L90 110 L90 122 L0 140 Z'/>",
            "<ellipse class='dk' cx='36' cy='118' rx='6' ry='2.5' style='fill:#111'/><path class='w' d='M28 116 q8 -4 14 2' style='stroke-width:1.5'/>",
            "<path class='x' d='M30 140 L30 160 M42 138 L42 160'/><rect class='k' x='34' y='140' width='4' height='20' style='fill:#fff'/>",
            "<path class='w' d='M36 120 L36 156' style='stroke-width:2'/>",
            "<path class='cam' d='M86 8 Q60 2 56 26'/>", lab('BACK UP', 52, 152))))
P.append(("5b", "Camera drops past the edge to a 3/4 view of the column; its steel shell turns see-through (x-ray): water falls down the white pipe inside and away under the slab. Pumps either side stay dry.",
          G("<rect class='nt' x='0' y='0' width='90' height='160'/>", "<path class='gl' d='M-2 0 L92 0 L92 16 L-2 26 Z'/>",
            "<path class='x' d='M30 26 L30 136 L46 140 L46 30 Z'/><path class='x' d='M46 30 L58 24 L58 132 L46 140'/>",
            "<rect class='k' x='38' y='28' width='7' height='114' style='fill:#fff'/>",
            "<path class='w' d='M41.5 36 L41.5 50 M41.5 64 L41.5 78 M41.5 92 L41.5 106 M41.5 120 L41.5 134' style='stroke-width:2.2'/>",
            "<path class='kf' d='M0 126 L90 116 L90 160 L0 160 Z' style='fill:#dcd6c6'/>",
            "<path class='x' d='M41.5 142 L41.5 150 L88 146' style='stroke:#3d7fd1'/>",
            "<path class='kf' d='M2 84 L18 80 L18 128 L2 132 Z' style='fill:#f4f4f4'/><path class='kf' d='M18 80 L24 82 L24 128 L18 128 Z' style='fill:#cfcfcf'/><rect class='dk' x='5' y='90' width='9' height='7'/>",
            "<path class='kf' d='M68 76 L84 72 L84 120 L68 124 Z' style='fill:#f4f4f4'/><path class='kf' d='M84 72 L89 74 L89 120 L84 120 Z' style='fill:#cfcfcf'/><rect class='dk' x='71' y='82' width='9' height='7'/>",
            "<path class='cam' d='M62 4 L62 40'/>", lab('X-RAY COLUMN'))))
P.append(("6", "Push in on the column base, still x-ray: orange rust creeps across the INSIDE of the steel wall around the pipe; flakes drop.",
          G("<rect class='nt' x='0' y='0' width='90' height='160'/>",
            "<path class='x' d='M10 0 L10 128 M66 0 L66 128 M80 0 L80 120'/><path class='x' d='M66 128 L80 120'/>",
            "<path class='k' d='M12 0 L12 128' style='stroke:#777;stroke-width:3'/>",
            "<rect class='k' x='30' y='0' width='18' height='128' style='fill:#fff'/>",
            "<path class='w' d='M39 8 L39 26 M39 44 L39 62 M39 80 L39 98' style='stroke-width:2.5'/>",
            "<path class='rust' d='M13 70 Q22 64 26 80 Q24 110 14 116 Z'/><path class='rust' d='M52 90 Q62 84 64 100 Q60 120 52 118 Z'/><path class='rust' d='M13 30 Q18 28 20 38 Q16 44 13 42 Z'/>",
            "<path class='rust' d='M22 120 l2 4 l-2 2 z M58 124 l2 3 l-2 2 z'/>",
            "<rect class='kf' x='0' y='128' width='90' height='32' style='fill:#b9b5aa'/>",
            "<path class='cam' d='M84 40 L76 62'/>", lab('PUSH IN · RUST'))))
P.append(("7", "Storm what-if, low wide from the lot: wind, green edge panels peel off; the hero column (x-ray, pipe inside) kinks at its base and that corner of the roof sags. Store behind.",
          G("<rect class='nt' x='0' y='0' width='90' height='160'/>", rain(0, 90, 0, 150, 30, dx=-7),
            "<text class='tk' x='4' y='12' style='fill:#fff;font-size:5.6px'>Katrina &amp; Rita, 2005</text>",
            "<rect class='k' x='30' y='94' width='56' height='16' style='fill:#f0bf99'/>",
            "<path class='fas' d='M0 52 L90 36 L90 44 L4 66 Z'/><path class='gl' d='M4 66 L90 44 L90 54 L8 78 Z'/>",
            "<path class='fas' d='M70 20 L80 16 L82 22 L72 26 Z'/><path class='fas' d='M54 24 L62 22 L63 26 L55 28 Z'/>",
            "<path class='x' d='M10 76 L16 75 L22 120 L14 132 L8 132 L16 120 Z'/><path class='k' d='M13 76 L18 120 L11 132' style='stroke:#fff;stroke-width:2'/>",
            "<rect class='kf' x='76' y='52' width='5' height='80' style='fill:#fff'/>",
            "<path class='car' d='M30 124 L36 116 L50 114 L60 120 L66 122 L66 130 L30 130 Z'/><circle class='dk' cx='38' cy='130' r='4'/><circle class='dk' cx='58' cy='130' r='4'/>",
            "<rect class='wet' x='0' y='132' width='90' height='28'/>", "<path class='cam' d='M4 100 L4 86'/>", lab('STORM WHAT-IF'))))
P.append(("8", "Rewind (the storm runs backwards, the column straightens) to calm rain; back down to the nozzle and the drop on the dry pad: the same frame as #1.",
          macro(''.join(f"<path class='w' d='M{x} {20+(x*7)%24} l-1 12' style='stroke:#cfe3fb'/>" for x in range(34, 90, 4)) +
                "<path class='a' d='M30 64 q-6 10 0 14 q6 -4 0 -14 z' style='stroke:#fff;stroke-width:1.2'/>" +
                "<path class='cam' d='M60 150 Q44 140 30 150'/>" + lab('REWIND · LOOP TO #1', 4, 146), rainn=8)))
lines = [l['text'] for l in json.load(open('../audio/vo/vo.lines.json'))['lines']]
LN = {'1': 0, '2': 1, '3': 2, '4a': 3, '4b': 3, '4c': 3, '5a': 4, '5b': 4, '6': 5, '7': 6, '8': 7}
REFF = {'1': 'L1', '2': 'L2', '3': 'L3', '4a': 'L4', '4b': 'L4p', '4c': 'L4b', '5a': 'L5a', '5b': 'L5', '6': 'L6', '7': 'L7', '8': 'L8'}
# time estimate at 168 wpm, split shared lines in half
t0, panels, done = 0.0, [], {}
for n, shot, svg in P:
    i = LN[n]; d = len(lines[i].split()) * 60 / 168; share = sum(1 for k in LN if LN[k] == i)
    seg = d / share; p = dict(n=n, line=lines[i] if n[-1] not in 'bc' else '(cont.)', shot=shot, svg=svg, t=f'~{t0:.1f}-{t0+seg:.1f} s'); t0 += seg
    if REF: p.update(ref=f'../../review_demo/v3frames/{REFF[n]}.jpg', ref_label='V3 built')
    panels.append(p)
spec = {"review_id": "gas-storyboard-r3", "project": "gas-station",
        "title": "Storyboard review: why does the gas station look like that?",
        "intro": "Low-fi storyboard: one camera view per beat. It checks that words and pictures tell the story together; the real shots will differ. Comment on any panel, then Copy answers.",
        "items": [{"id": "storyboard", "kind": "storyboard", "question": "Does the script + storyboard tell the story?",
                   "why": "11 panels for 8 lines, ~85 words. Times estimated at 168 words/min. Pink arrows = camera moves." + (" Right of each sketch: what V3 actually built (validation only)." if REF else ""),
                   "panels": panels}]}
json.dump(spec, open('spec_r3' + ('_ref' if REF else '') + '.json', 'w'), indent=1); print('ok')
