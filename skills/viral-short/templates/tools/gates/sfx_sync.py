#!/usr/bin/env python3
"""SFX sync gate on the FINAL render (playbook lesson 27 / R18): every light or impact sound must land within
--tol frames of the picture event it belongs to, measured on the rendered video, not on the plan.

events.json: [{"name": "roofs_on", "t": 15.9, "kind": "light"|"motion", "box": [x0,y0,x1,y1] (optional, 0-1 of frame),
               "win": 0.6 (optional search half-window, s)}]
  t     = where you THINK the event is (planned time). The tool searches +-win around it in both picture and sound.
  light = picture event is the largest frame-to-frame brightness change (mean luma of the box) inside the window.
  motion= picture event is the largest frame-difference spike (impacts, whips, cuts).
Audio onset = the largest RMS rise (10 ms hops) inside the window, measured on --audio (use the SFX-only bed if you have
one, e.g. sfx_bed.wav, so the voice does not mask the onsets; default = the video's own audio track).

Usage: sfx_sync.py final.mp4 events.json [--audio sfx_bed.wav] [--tol 2] [--fps 30]
See skills/foley/SKILL.md for --cues, --contacts and --out.
Prints one row per event and PASS/FAIL; writes <events>_sync.json next to events.json. Exit code 1 on any FAIL.
"""
import argparse, json, subprocess, sys
from pathlib import Path
import numpy as np


def video_luma(path, w=108, h=192):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'scale={w}:{h},format=gray', '-f', 'rawvideo', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32) / 255.0


def audio_env(path, sr=16000, hop_s=0.01):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:a:0', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    hop = int(sr * hop_s); n = len(x) // hop
    rms = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    return 20 * np.log10(rms + 1e-9), hop_s


def check_coverage(events, cues_path):
    """Cues can layer on one physical event. Voices and room tone cannot cover it."""
    expected = {e['name']: e for e in events}
    covered = set()
    for cue in json.loads(cues_path.read_text()):
        if 'event' not in cue:
            continue
        name = cue['event']
        if name not in expected or cue.get('bus', 'bed') != 'bed':
            raise ValueError(f'Unexpected physical cue: {name}')
        source = cues_path.parent / cue['file']
        if not source.is_file() or not source.stat().st_size:
            raise ValueError(f'Missing recording: {source}')
        event = expected[name]
        if abs(cue['t'] - event['t']) <= event.get('win', .6):
            covered.add(name)
    missing = expected.keys() - covered
    if missing:
        raise ValueError(f'Missing physical cues inside search window: {sorted(missing)}')


def validate(events, contacts, duration, fps):
    if not events:
        raise ValueError('Empty event list. No sync score.')
    names = set()
    for e in events:
        name = e['name']
        if not name.strip() or name in names:
            raise ValueError(f'Empty or duplicate event ID: {name!r}')
        names.add(name)
        if not 0 <= e['t'] < duration or not 0 < e.get('win', .6) < float('inf'):
            raise ValueError(f'Invalid time or window: {name}')
        if e.get('kind', 'light') not in ('motion', 'light'):
            raise ValueError(f'Unknown detection method: {name}')
        x, y, x2, y2 = e.get('box', [0, 0, 1, 1])
        if not (0 <= x < x2 <= 1 and 0 <= y < y2 <= 1):
            raise ValueError(f'Invalid region: {name}')
        if name in contacts:
            mark = contacts[name]
            f = mark['frame']
            if type(f) is not int or not 1 <= f <= round(duration * fps):
                raise ValueError(f'Invalid observed frame: {name}')
            if abs((f - 1) / fps - e['t']) > e.get('win', .6):
                raise ValueError(f'Contact outside search window: {name}')
            if not mark['reason'].strip():
                raise ValueError(f'Explain contact evidence: {name}')
    if contacts.keys() - names:
        raise ValueError('Review contains unknown event IDs')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video'); ap.add_argument('events', type=Path); ap.add_argument('--audio')
    ap.add_argument('--tol', type=float, default=2); ap.add_argument('--fps', type=float, default=30)
    ap.add_argument('--cues', type=Path, help='Require matching physical recordings in the mixer cue list')
    ap.add_argument('--contacts', type=Path, help='Reviewed picture frames with evidence (see Foley skill)')
    ap.add_argument('--out', type=Path, help='Report path, defaults to <events>_sync.json')
    a = ap.parse_args()
    if not 0 < a.fps < float('inf') or not 0 <= a.tol < float('inf'):
        ap.error('Invalid frame rate or tolerance')
    ev = json.loads(a.events.read_text())
    contacts = json.loads(a.contacts.read_text()) if a.contacts else {}
    if a.cues:
        if not a.audio:
            ap.error('Use the isolated physical bed with --cues')
        check_coverage(ev, a.cues)
    for name, mark in contacts.items():
        evidence = a.contacts.parent / mark['evidence']
        if not evidence.is_file() or not evidence.stat().st_size:
            ap.error(f'Missing contact evidence for {name}')
    Y = video_luma(a.video); fps = a.fps
    validate(ev, contacts, len(Y) / fps, fps)
    env, hs = audio_env(a.audio or a.video)
    if len(env) < 3 or abs(len(env) * hs - len(Y) / fps) > 1 / fps + hs:
        ap.error('Check audio length and frame rate')
    rise = np.diff(env, prepend=env[0])
    rise = np.convolve(rise, np.ones(3), 'same')            # 30 ms rise
    rows, fails = [], 0
    for e in ev:
        win = e.get('win', 0.6)
        f0 = max(1, int((e['t'] - win) * fps)); f1 = min(len(Y) - 1, int((e['t'] + win) * fps))
        if e.get('box'):
            x0, y0, x1, y1 = e['box']; H, W = Y.shape[1:]
            reg = Y[:, int(y0 * H):max(int(y1 * H), int(y0 * H) + 1), int(x0 * W):max(int(x1 * W), int(x0 * W) + 1)]
        else:
            reg = Y
        if e.get('kind', 'light') == 'light':
            m = reg.mean(axis=(1, 2)); d = np.abs(np.diff(m, prepend=m[0]))
        else:
            d = np.r_[0, np.abs(np.diff(reg, axis=0)).mean(axis=(1, 2))]
        if f1 < f0:
            ap.error(f"Empty picture window for {e['name']}")
        pf = f0 + int(np.argmax(d[f0:f1 + 1]))
        a0 = max(0, int((e['t'] - win) / hs)); a1 = min(len(rise) - 1, int((e['t'] + win) / hs))
        if a1 < a0:
            ap.error(f"Empty audio window for {e['name']}")
        ai = a0 + int(np.argmax(rise[a0:a1 + 1]))
        mark = contacts.get(e['name'])
        pic_t = (mark['frame'] - 1) / fps if mark else pf / fps
        snd_t = ai * hs
        raw_delta = snd_t * fps - pf
        delta_f = (snd_t - pic_t) * fps
        # Flat windows otherwise pass whenever both argmax calls return index zero.
        detected = bool(d[pf] > 0 and rise[ai] > 0)
        ok = detected and abs(delta_f) <= a.tol + 1e-8
        fails += not ok
        rows.append(dict(name=e['name'], planned=e['t'], picture=round(pic_t, 3), sound=round(snd_t, 3),
                         detected=detected, raw_frame=pf+1, raw_delta_frames=round(raw_delta, 1),
                         raw_ok=detected and abs(raw_delta) <= a.tol + 1e-8, contact=mark,
                         delta_frames=round(delta_f, 1), rise_db=round(float(rise[ai]), 1), ok=bool(ok)))
        print(f"{'PASS' if ok else 'FAIL'} {e['name']:<18} picture {pic_t:7.3f}s  sound {snd_t:7.3f}s  "
              f"delta {delta_f:+5.1f} f  (sound {'early' if delta_f < 0 else 'late'})")
    out = a.out or a.events.with_name(a.events.stem + '_sync.json')
    raw_fails = sum(not row['raw_ok'] for row in rows)
    report = dict(tol_frames=a.tol, raw_fails=raw_fails, reviewed=len(contacts), fails=fails, events=rows)
    out.write_text(json.dumps(report, indent=1) + '\n')
    print(f'{len(rows) - fails}/{len(rows)} in sync (tol {a.tol:g} frames) -> {out}')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as exc:
        sys.exit(f"Media decode failed: {exc.stderr.decode(errors='replace').strip()}")
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as exc:
        sys.exit(f'Invalid sync input: {exc}')
