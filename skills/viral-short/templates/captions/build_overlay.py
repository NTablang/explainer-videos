#!/usr/bin/env python3
"""Caption overlay v2 for the fake Paris short (craft-ref system; replaces the v1 ALL-CAPS DIN Condensed style).
Overlay frame index i (0-based) = global timeline frame i+1.

Reads v2/cards.json ([{text, markup, start_frame, end_frame}...], *word* in markup = emphasis) and writes
v2/overlay.mov: 1080x1920, qtrle/argb, 30 fps, exactly N_FRAMES frames. Hard cuts, no animation.

Style, measured from the craft refs (wUWuhmvibfs "When a firing squad", "and kicks back"; kAW-bU01R3I "a bullet"):
  sentence case, Tahoma Bold (the refs' face: ink widths 748/549/279 px vs Tahoma Bold 768/561/288, Verdana Bold 858/628/321),
  cap height 54 px (ref ink: cap top y1469 -> baseline ~1525), white, thin dark outline + soft dark drop shadow, no box.
  ink centre at 0.77 H. Max line width 0.86 W, at most 2 lines.
  Emphasis words warm yellow #ffd27a.

Usage: python3 build_overlay.py [--cards cards.json] [--out overlay.mov] [--png-dir DIR] [--font verdana]
"""
import argparse, json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
N_FRAMES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'audio', 'vo', 'vo.lines.json')))['N']   # from ROOT/audio/vo/vo.lines.json

FONTS = {'tahoma': '/System/Library/Fonts/Supplemental/Tahoma Bold.ttf',
         'verdana': '/System/Library/Fonts/Supplemental/Verdana Bold.ttf'}
FONT_PATH = FONTS['tahoma']
CAP_HEIGHT = 54            # px (0.028 H): ink widths 0.984-0.989x the refs (56 px was +2.5 %)
OCR_CENTRE_Y = round(0.77 * H)   # 1478: centre of the ink (cap top .. descender bottom) of a 1-line card
OCR_HALF = 35              # cap top -> ink centre (cap 54 + descender ~16 = 70 px span)
LINE_PITCH = 1.22          # x font size, for 2-line cards
CENTER_X = W // 2
MAX_W = round(0.86 * W)    # 929 px
WHITE = (255, 255, 255, 255)
YELLOW = (0xff, 0xd2, 0x7a, 255)
STROKE = 2                 # px dark outline (refs show a thin dark edge)
STROKE_FILL = (8, 10, 16, 235)
SHADOW_OFFSET = (4, 4)
SHADOW_BLUR = 6
SHADOW_ALPHA = 0.60


def cap_font(path, cap):
    lo, hi = 20, 400
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if -ImageFont.truetype(path, mid).getbbox('H', anchor='ls')[1] < cap:
            lo = mid
        else:
            hi = mid
    return ImageFont.truetype(path, hi)


def runs(markup):
    """'a second *Paris*' -> [('a second ', WHITE), ('Paris', YELLOW)]"""
    out, emph = [], False
    for k, part in enumerate(markup.split('*')):
        if part:
            out.append((part, YELLOW if k % 2 else WHITE))
    return out


def wrap(markup, f):
    """Split into <= 2 lines no wider than MAX_W (balanced split); returns list of line markups."""
    plain = markup.replace('*', '')
    if f.getlength(plain) <= MAX_W:
        return [markup]
    toks = markup.split(' ')
    best = None
    for k in range(1, len(toks)):
        a, b = ' '.join(toks[:k]), ' '.join(toks[k:])
        if a.count('*') % 2:      # never split inside an emphasis span
            continue
        wmax = max(f.getlength(a.replace('*', '')), f.getlength(b.replace('*', '')))
        if best is None or wmax < best[0]:
            best = (wmax, [a, b])
    return best[1]


def render_card(markup, font_path=FONT_PATH):
    f = cap_font(font_path, CAP_HEIGHT)
    lines = wrap(markup, f)
    while max(f.getlength(l.replace('*', '')) for l in lines) > MAX_W:   # only if a single word is too wide
        f = ImageFont.truetype(font_path, f.size - 1)
    pitch = round(LINE_PITCH * f.size)
    base0 = OCR_CENTRE_Y - OCR_HALF + CAP_HEIGHT - (len(lines) - 1) * pitch // 2
    text_l = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(text_l)
    placed = []
    for i, line in enumerate(lines):
        plain = line.replace('*', '')
        x0 = CENTER_X - f.getlength(plain) / 2
        by = base0 + i * pitch
        placed.append((line, plain, x0, by))
        d.text((x0, by), plain, font=f, anchor='ls', fill=STROKE_FILL, stroke_width=STROKE, stroke_fill=STROKE_FILL)
    for line, plain, x0, by in placed:          # fills on top of all outlines
        x = x0
        for seg, col in runs(line):
            d.text((x, by), seg, font=f, anchor='ls', fill=col)
            x += f.getlength(seg)
    a = text_l.split()[3]
    sh = Image.new('L', (W, H), 0)
    sh.paste(a, SHADOW_OFFSET)
    sh = sh.filter(ImageFilter.GaussianBlur(SHADOW_BLUR)).point(lambda v: int(v * SHADOW_ALPHA))
    frame = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    frame.putalpha(sh)
    return Image.alpha_composite(frame, text_l), lines, f.size


def frame_cards(cards, n_frames=N_FRAMES):
    out = [None] * n_frames
    for k, c in enumerate(cards):
        for i in range(max(0, c['start_frame']), min(n_frames, c['end_frame'])):
            out[i] = k
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cards', default=os.path.join(HERE, 'cards.json'))
    ap.add_argument('--out', default=os.path.join(HERE, 'overlay.mov'))
    ap.add_argument('--png-dir', default=os.path.join(HERE, 'work', 'cards'))
    ap.add_argument('--font', default='tahoma', choices=list(FONTS))
    args = ap.parse_args()
    cards = json.load(open(args.cards))
    os.makedirs(args.png_dir, exist_ok=True)
    rendered = []
    for k, c in enumerate(cards):
        im, lines, size = render_card(c['markup'], FONTS[args.font])
        im.save(os.path.join(args.png_dir, f'card{k:02d}.png'))
        if len(lines) > 1 or size != cap_font(FONTS[args.font], CAP_HEIGHT).size:
            print(f'  card {k} {c["text"]!r}: {len(lines)} lines, size {size}')
        rendered.append(im.tobytes())
    blank = bytes(W * H * 4)
    seq = frame_cards(cards)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}',
           '-r', str(FPS), '-i', '-', '-frames:v', str(N_FRAMES), '-c:v', 'qtrle', '-pix_fmt', 'argb', args.out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in seq:
        p.stdin.write(blank if k is None else rendered[k])
    p.stdin.close()
    if p.wait() != 0:
        sys.exit('ffmpeg failed')
    print(f'wrote {args.out}: {len(seq)} frames, {len(cards)} cards, font {args.font}')


if __name__ == '__main__':
    main()
