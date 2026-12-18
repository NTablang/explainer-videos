#!/bin/bash
# Render a 48 kHz mono, 24-bit WAV. Copy this directory into the project first.
set -euo pipefail

if [[ $# -lt 3 || $# -gt 4 || ( $# -eq 4 && $4 != --measure ) ]]; then
    echo "Usage: $0 PRESET TEXT_FILE OUT.wav [--measure]" >&2
    exit 2
fi

here=$(cd "$(dirname "$0")" && pwd)
name=$1
text=$2
out=$3
presets="$here/final.json"
if [[ $name == warm ]]; then
    presets="$here/warm.json"
fi

# Pass paths as arguments so quotes and spaces never become Python source.
preset=$(python3 - "$name" "$presets" <<'PY'
import json
import sys
from pathlib import Path

name, path = sys.argv[1], Path(sys.argv[2])
try:
    entries = json.loads(path.read_text(encoding="utf-8"))
    matches = [entry for entry in entries if entry["name"] == name]
    if len(matches) != 1:
        sys.exit(f"Expected one preset named {name!r} in {path.name}, found {len(matches)}")
    entry = matches[0]
    settings = json.dumps(entry["settings"], separators=(",", ":")) if entry["settings"] else "-"
    print(entry["voice_id"], entry["model"], settings, sep="\t")
except (OSError, ValueError, TypeError, KeyError) as error:
    sys.exit(f"Cannot load {path.name}: {error}")
PY
)
IFS=$'\t' read -r voice model settings <<< "$preset"

if [[ ${4:-} == --measure ]]; then
    kit=${ANIM_KIT:-"$HOME/claude-animation-skills/kit"}
    python=${VS_PYTHON:-"$HOME/.claude/skills/viral-short/.venv/bin/python"}
    if [[ ! -x "$kit/.venv/bin/python" || ! -f "$kit/words.py" || ! -x "$python" ]]; then
        echo "Check ANIM_KIT and VS_PYTHON before using --measure." >&2
        exit 1
    fi
fi

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 "$here/tts.py" "$voice" "$model" "$settings" "$text" "$tmp/raw.wav" "final:$name"
ffmpeg -v error -y -i "$tmp/raw.wav" -ar 48000 -ac 1 -c:a pcm_s24le "$out"

if [[ ${4:-} == --measure ]]; then
    # Stop on transcription failure so a previous take cannot supply the words.
    "$kit/.venv/bin/python" "$kit/words.py" "$out" >/dev/null
    "$python" "$here/meas.py" "${out%.*}.meas.json" "$out" \
        --text "$text" --heard "${out%.*}.words.json"
fi
echo "wrote $out"
