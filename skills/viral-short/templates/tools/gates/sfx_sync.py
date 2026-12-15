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
Prints one row per event and PASS/FAIL; writes <events>_sync.json next to events.json. Exit code 1 on any FAIL.
"""
import argparse, json, subprocess, sys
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video'); ap.add_argument('events'); ap.add_argument('--audio')
    ap.add_argument('--tol', type=float, default=2); ap.add_argument('--fps', type=float, default=30)
    a = ap.parse_args()
    ev = json.load(open(a.events))
    Y = video_luma(a.video); fps = a.fps
    env, hs = audio_env(a.audio or a.video)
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
        pf = f0 + int(np.argmax(d[f0:f1 + 1]))
        a0 = max(0, int((e['t'] - win) / hs)); a1 = min(len(rise) - 1, int((e['t'] + win) / hs))
        ai = a0 + int(np.argmax(rise[a0:a1 + 1]))
        pic_t, snd_t = pf / fps, ai * hs
        delta_f = (snd_t - pic_t) * fps
        ok = abs(delta_f) <= a.tol
        fails += not ok
        rows.append(dict(name=e['name'], planned=e['t'], picture=round(pic_t, 3), sound=round(snd_t, 3),
                         delta_frames=round(delta_f, 1), rise_db=round(float(rise[ai]), 1), ok=bool(ok)))
        print(f"{'PASS' if ok else 'FAIL'} {e['name']:<18} picture {pic_t:7.3f}s  sound {snd_t:7.3f}s  "
              f"delta {delta_f:+5.1f} f  (sound {'early' if delta_f < 0 else 'late'})")
    out = a.events.rsplit('.', 1)[0] + '_sync.json'
    json.dump(dict(tol_frames=a.tol, fails=fails, events=rows), open(out, 'w'), indent=1)
    print(f'{len(rows) - fails}/{len(rows)} in sync (tol {a.tol:g} frames) -> {out}')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
