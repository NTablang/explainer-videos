#!/bin/bash
# tts_final.sh <name from final.json> <text_file> <out.wav> [--measure]
# Renders text with that entry's voice_id/model/settings via ElevenLabs (key from pretoria/.env, never printed),
# writes 48 kHz mono 24-bit wav, logs billed chars to voice_el/spend.tsv. --measure: Parakeet STT + meas.py -> <out>.meas.json
# (WER vs the text, F0 median/spread, wpm, pauses). Pauses are NOT tightened here: use tighten_vo.py on word gaps if needed (playbook lesson 19).
set -e; H=$(cd "$(dirname "$0")"; pwd); N=$1; T=$2; OUT=$3
read -r VID MODEL SETT < <(python3 -c "
import json,sys
e=[x for x in json.load(open('$H/final.json')) if x['name']==sys.argv[1]]
if not e: sys.exit('no entry '+sys.argv[1])
e=e[0]; print(e['voice_id'], e['model'], json.dumps(e['settings'],separators=(',',':')) if e['settings'] else '-')" "$N")
TMP=$(mktemp -d)/raw.wav
python3 "$H/tts.py" "$VID" "$MODEL" "$SETT" "$T" "$TMP" "final:$N"
ffmpeg -v error -y -i "$TMP" -ar 48000 -ac 1 -c:a pcm_s24le "$OUT"
if [ "$4" = "--measure" ]; then K=${ANIM_KIT:-$HOME/claude-animation-skills/kit}
  $K/.venv/bin/python $K/words.py "$OUT" >/dev/null 2>&1 || true
  ~/.claude/skills/viral-short/.venv/bin/python "$H/meas.py" "${OUT%.*}.meas.json" "$OUT" --text "$T" --heard "${OUT%.*}.words.json"; fi
echo "wrote $OUT"
