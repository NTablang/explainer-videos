#!/usr/bin/env python3
"""tts.py <voice_id> <model> <settings_json|-> <text_file> <out.wav> [tag]
Calls ElevenLabs TTS (mp3_44100_128), converts to 44.1 kHz mono wav, appends billed chars to spend.tsv.
Key from pretoria/.env (ELEVENLABS_API_KEY); never printed. Skips if out.wav exists."""
import sys, os, json, subprocess, urllib.request, urllib.error
vid, model, sett, tf, out = sys.argv[1:6]; tag = sys.argv[6] if len(sys.argv) > 6 else ''
HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(out) and os.path.getsize(out) > 0: sys.exit(0)
key = None
REPO = os.environ.get('VS_REPO') or subprocess.run(['git','-C',os.path.dirname(os.path.realpath(__file__)),'rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip()
for l in open(os.path.join(REPO, '.env')):  # key lives in <repo>/.env (gitignored); set VS_REPO to override
    if l.strip().startswith('ELEVENLABS_API_KEY='): key = l.split('=', 1)[1].strip().strip('"').strip("'")
text = open(tf).read().strip()
body = {'text': text, 'model_id': model}
if sett not in ('-', '', '{}'): body['voice_settings'] = json.loads(sett)
req = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128',
                             data=json.dumps(body).encode(), headers={'xi-api-key': key, 'Content-Type': 'application/json'})
import time
for attempt in range(8):
    try:
        r = urllib.request.urlopen(req, timeout=180); data = r.read(); cost = r.headers.get('character-cost') or r.headers.get('x-character-count'); break
    except urllib.error.HTTPError as e:
        if e.code == 429: time.sleep(5 + 5 * attempt); continue
        print('HTTP', e.code, e.read()[:300].decode(errors='ignore')); sys.exit(1)
else: print('429 x8, giving up'); sys.exit(1)
mp3 = out[:-4] + '.mp3'; open(mp3, 'wb').write(data)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp3, '-ac', '1', '-ar', '44100', out], check=True)
with open(os.path.join(HERE, 'spend.tsv'), 'a') as f:
    f.write(f"{os.path.basename(out)}\t{vid}\t{model}\t{sett}\t{cost if cost else len(text)}\t{tag}; text_len={len(text)}\n")
print(os.path.basename(out), 'billed', cost if cost else f'~{len(text)}')
