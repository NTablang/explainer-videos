#!/usr/bin/env python3
"""Novelty check for a Short topic: has anyone already covered it?

Checks (all measured, nothing assumed):
  1. Every Zack D. Films Short title (data/zackdfilms.tsv: views<TAB>id<TAB>title), matched by --regex.
  2. YouTube-wide search via yt-dlp for EVERY phrasing (--q, >= 3 required), each also with " shorts" appended
     (ytsearch25 each). Results whose title matches --regex are kept; missing view counts are fetched per video.

Verdict rules (from the 2026-12-09 topic rounds; see references/NOVELTY.md):
  COVERED    any Zack title match, or any matching video >= 1,000,000 views
  BORDERLINE best match 400,000 - 999,999 views (show the user; pick only with a clearly different angle)
  CLEAR      nothing >= 400,000 views and no Zack title

Usage:
  check_novelty.py --topic "fake Paris" --regex "fake paris|decoy.*paris|paris.*decoy" \
      --q "France fake Paris WW1" --q "decoy Paris 1918" --q "Jacopozzi fake Paris" [--out DIR]
  check_novelty.py --batch candidates.tsv [--out DIR]     # lines: id<TAB>regex<TAB>q1 | q2 | q3
  check_novelty.py --refresh-zack                          # re-download the Zack Shorts title list
Writes DIR/novelty_<id>.json and prints a table. Run with the skill venv python (setup.sh).
"""
import argparse, concurrent.futures as cf, json, os, re, subprocess, sys

S = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
YT = os.path.join(S, '.venv', 'bin', 'yt-dlp')
ZACK = os.path.join(S, 'data', 'zackdfilms.tsv')
COVERED_VIEWS, BORDER_VIEWS = 1_000_000, 400_000


def ytdlp(args, timeout=150):
    r = subprocess.run([YT] + args, capture_output=True, text=True, timeout=timeout)
    return r.stdout


def refresh_zack():
    out = ytdlp(['--flat-playlist', '--print', '%(view_count)s\t%(id)s\t%(title)s',
                 'https://www.youtube.com/@zackdfilms/shorts'], timeout=900)
    rows = [l for l in out.splitlines() if l.count('\t') >= 2]
    if len(rows) < 1000:
        sys.exit(f'refresh failed: only {len(rows)} rows (kept the old list)')
    open(ZACK, 'w').write('\n'.join(rows) + '\n'); open(ZACK.replace('.tsv', '.fetched'), 'w').write(__import__('time').strftime('%Y-%m-%d') + '\n')
    print(f'zackdfilms.tsv refreshed: {len(rows)} Shorts')


def search(q):
    out = ytdlp(['--flat-playlist', '--print', '%(view_count)s\t%(channel)s\t%(title)s\t%(url)s', f'ytsearch25:{q}'])
    res = []
    for l in out.splitlines():
        p = l.split('\t')
        if len(p) == 4:
            res.append([int(p[0]) if p[0].isdigit() else None, p[1], p[2], p[3]])
    return res


def views_of(url):
    out = ytdlp(['--skip-download', '--print', '%(view_count)s', url], timeout=90).strip().splitlines()
    return int(out[-1]) if out and out[-1].isdigit() else 0


def check(tid, regex, queries):
    rx = re.compile(regex, re.I)
    zack = []
    for l in open(ZACK):
        p = l.rstrip('\n').split('\t')
        if len(p) >= 3 and rx.search(p[2]):
            zack.append((int(p[0]) if p[0].isdigit() else 0, p[2], f'https://www.youtube.com/shorts/{p[1]}'))
    found = {}
    qs = [q for q in queries] + [q + ' shorts' for q in queries]
    with cf.ThreadPoolExecutor(4) as ex:
        for res in ex.map(search, qs):
            for v, ch, t, u in res:
                if rx.search(t):
                    found[u] = [v, ch, t, u]
    # fill missing view counts for matches (flat search often omits them)
    missing = [u for u, r in found.items() if r[0] is None][:12]
    with cf.ThreadPoolExecutor(4) as ex:
        for u, v in zip(missing, ex.map(views_of, missing)):
            found[u][0] = v
    matches = sorted(([r[0] or 0] + r[1:] for r in found.values()), reverse=True)
    best = matches[0][0] if matches else 0
    if zack or best >= COVERED_VIEWS:
        verdict = 'COVERED'
    elif best >= BORDER_VIEWS:
        verdict = 'BORDERLINE'
    else:
        verdict = 'CLEAR'
    return dict(id=tid, regex=regex, queries=queries, verdict=verdict, best_views=best,
                zack_matches=sorted(zack, reverse=True)[:10], matches=matches[:12])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--topic'); ap.add_argument('--regex'); ap.add_argument('--q', action='append', default=[])
    ap.add_argument('--batch'); ap.add_argument('--out', default='.'); ap.add_argument('--refresh-zack', action='store_true')
    a = ap.parse_args()
    if a.refresh_zack:
        return refresh_zack()
    jobs = []
    if a.batch:
        for l in open(a.batch):
            if l.strip() and not l.startswith('#'):
                tid, rx, qs = l.rstrip('\n').split('\t')[:3]
                jobs.append((tid, rx, [q.strip() for q in qs.split('|') if q.strip()]))
    else:
        if not (a.topic and a.regex):
            ap.error('--topic and --regex are required (or --batch)')
        jobs.append((re.sub(r'\W+', '_', a.topic.lower()).strip('_'), a.regex, a.q))
    for tid, rx, qs in jobs:
        if len(qs) < 3:
            sys.exit(f'{tid}: need >= 3 phrasings (incl. the famous person/story name); got {len(qs)}')
    os.makedirs(a.out, exist_ok=True)
    with cf.ThreadPoolExecutor(3) as ex:
        results = list(ex.map(lambda j: check(*j), jobs))
    for r in results:
        json.dump(r, open(os.path.join(a.out, f"novelty_{r['id']}.json"), 'w'), indent=1)
        print(f"== {r['id']}: {r['verdict']}  best {r['best_views']:,} views | zack titles {len(r['zack_matches'])}")
        for v, t, u in r['zack_matches'][:3]:
            print(f"   ZACK {v:>12,} | {t[:70]} | {u}")
        for v, ch, t, u in r['matches'][:5]:
            print(f"   {v:>12,} | {ch[:24]:24} | {t[:64]} | {u}")


if __name__ == '__main__':
    main()
