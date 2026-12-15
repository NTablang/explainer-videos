#!/usr/bin/env python3
"""v2 proof.jpg: 12 caption cards (+ a ref crop strip) from overlay.mov composited on DARK NAVY night test frames (no gate stills existed at
first pass; pass --stills a.png:frame,... to use real renders later). Test frames: navy->teal sky (#1a2c45 -> #142835 ground,
REFS night grade), a horizon, warm practicals (#f0bf99) scattered, and on 2 cells a dense warm light band right behind the
caption (worst case: lit decoy roofs / blazing Eiffel tower). Under each frame: 1:1 crop of the caption band."""
import argparse, json, os, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
OV = os.path.join(HERE, 'overlay.mov')
cards = json.load(open(os.path.join(HERE, 'cards.json')))
REFV = os.path.join(HERE, '../../refs/videos')
tmp = os.path.join(HERE, 'work', 'proof'); os.makedirs(tmp, exist_ok=True)

def night_frame(seed, warm_band=False):
    random.seed(seed)
    im = Image.new('RGB', (1080, 1920))
    d = ImageDraw.Draw(im)
    hz = 900
    for y in range(1920):
        if y < hz:
            t = y / hz; c = (int(26 + 30 * t), int(44 + 26 * t), int(69 + 20 * t))   # navy sky lighter to horizon
        else:
            t = (y - hz) / (1920 - hz); c = (int(20 + 6 * (1 - t)), int(40 - 8 * t), int(53 - 10 * t))  # #142835 ground
        d.line([(0, y), (1080, y)], fill=c)
    glow = Image.new('RGB', (1080, 1920)); g = ImageDraw.Draw(glow)
    n = 260 if warm_band else 90
    for _ in range(n):
        x = random.randint(0, 1080)
        y = random.randint(1300, 1650) if (warm_band and random.random() < 0.7) else random.randint(hz + 20, 1900)
        r = random.randint(3, 9)
        g.ellipse([x - r, y - r, x + r, y + r], fill=(240, 191, 153))
    im = Image.composite(glow, im, glow.convert('L').point(lambda v: 255 if v else 0))
    im = Image.blend(im, im.filter(ImageFilter.GaussianBlur(14)), 0.35)
    return im.convert('RGBA')

def grab(idx):
    out = f'{tmp}/ov{idx}.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OV, '-vf', f'select=eq(n\\,{idx})', '-frames:v', '1', out], check=True)
    return Image.open(out).convert('RGBA')

def card_at(idx):
    return next((c['text'] for c in cards if c['start_frame'] <= idx < c['end_frame']), '-')

ap = argparse.ArgumentParser(); ap.add_argument('--stills', default=''); a = ap.parse_args()
if a.stills:
    picks = [(Image.open(p).convert('RGBA').resize((1080, 1920), Image.LANCZOS), int(f))
             for p, f in (s.split(':') for s in a.stills.split(','))]
else:   # global frames of 8 representative cards (incl. widest + the two night-light worst cases)
    # 12 cards: opener, emphasis words (Paris, dark, engineer, canvas, train, dimmed, raid, saw, Eiffel), widest, lit up
    want = ['In 1918,', 'a second Paris', 'Paris went dark', 'So 20 kilometers away,', 'an engineer', 'were canvas',
            'A train', 'were dimmed', 'after the last raid', 'ever saw it', 'lit up', 'on the Eiffel Tower']
    gfs = [next(c for c in cards if c['text'] == t)['global_frame'] + 2 for t in want]
    picks = [(night_frame(k, warm_band=(k in (3, 5, 10, 11))), gf) for k, gf in enumerate(gfs)]
lab = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 22)
PW, PH = 405, 720
BAND = (60, 1370, 1020, 1590)
bsz = (PW, round((BAND[3] - BAND[1]) * PW / (BAND[2] - BAND[0])))
cell_w, cell_h = PW + 16, PH + bsz[1] + 44
rows = (len(picks) + 3) // 4
# reference strip: the same caption band from two craft refs at the same scale (wUWuhmvibfs t=0.2 / 10.2 s)
refs = []
for vid, t in (('wUWuhmvibfs', 0.2), ('wUWuhmvibfs', 10.2), ('kAW-bU01R3I', 8.9), ('kAW-bU01R3I', 6.2)):
    o = f'{tmp}/ref_{vid}_{t}.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', f'{REFV}/{vid}.mp4', '-frames:v', '1', o], check=True)
    refs.append(Image.open(o).convert('RGB'))
board = Image.new('RGB', (4 * cell_w, rows * cell_h + bsz[1] + 44), (20, 20, 20))
d = ImageDraw.Draw(board)
for j, (bg, gf) in enumerate(picks):
    comp = Image.alpha_composite(bg, grab(gf - 1))
    ox, oy = (j % 4) * cell_w, (j // 4) * cell_h
    d.text((ox + 4, oy + 6), f'f{gf} {card_at(gf - 1)}', fill=(255, 220, 0), font=lab)
    board.paste(comp.convert('RGB').resize((PW, PH), Image.LANCZOS), (ox, oy + 36))
    board.paste(comp.crop(BAND).convert('RGB').resize(bsz, Image.LANCZOS), (ox, oy + 40 + PH))
for j, im in enumerate(refs):
    ox, oy = j * cell_w, rows * cell_h
    d.text((ox + 4, oy + 6), 'REF caption band (same scale)', fill=(120, 200, 255), font=lab)
    board.paste(im.crop(BAND).resize(bsz, Image.LANCZOS), (ox, oy + 36))
board.save(os.path.join(HERE, 'proof.jpg'), quality=88)
print('wrote proof.jpg', board.size)
