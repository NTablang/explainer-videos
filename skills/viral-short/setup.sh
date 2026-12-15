#!/bin/bash
# One-time / idempotent setup for /viral-short. Safe to re-run. Prints the paths the skill uses.
set -e
S="$(cd "$(dirname "$0")" && pwd)"
V="$S/.venv"
if [ ! -x "$V/bin/python" ]; then python3 -m venv "$V"; fi
"$V/bin/pip" install -q --upgrade pip >/dev/null 2>&1 || true
"$V/bin/python" -c "import yt_dlp, numpy, scipy, soundfile, PIL" 2>/dev/null || \
  "$V/bin/pip" install -q yt-dlp numpy scipy soundfile pillow
echo "PY=$V/bin/python"
echo "YTDLP=$V/bin/yt-dlp"
command -v ffmpeg >/dev/null && echo "FFMPEG=$(command -v ffmpeg)" || echo "MISSING ffmpeg (brew install ffmpeg)"
[ -x /Applications/Blender.app/Contents/MacOS/Blender ] && echo "BLENDER=/Applications/Blender.app/Contents/MacOS/Blender" || echo "MISSING Blender 5.1"
[ -f "$S/data/zackdfilms.tsv" ] && echo "ZACK_TITLES=$(wc -l < "$S/data/zackdfilms.tsv") (refresh: $V/bin/python $S/templates/tools/check_novelty.py --refresh-zack)"
# --- optional/external dependencies (print MISSING + how to fix) ---
T="$S/templates/tools/measure"
if [ ! -x "$T/ocr" ]; then command -v swiftc >/dev/null && swiftc -O "$T/ocr.swift" -o "$T/ocr" 2>/dev/null && echo "OCR=compiled $T/ocr" || echo "MISSING ocr (needs Xcode CLT: xcode-select --install; then re-run setup.sh)"; else echo "OCR=$T/ocr"; fi
KIT=$HOME/claude-animation-skills/kit
[ -x "$KIT/.venv/bin/python" ] && [ -f "$KIT/words.py" ] && echo "WORDS=$KIT/.venv/bin/python $KIT/words.py <wav> <txt>" || echo "MISSING word timer ($KIT/words.py + its .venv with Parakeet). Fallback: Higgsfield/ElevenLabs STT or whisper word timestamps."
if [ ! -x /tmp/demucs-venv/bin/demucs ]; then echo "demucs missing (wiped on reboot) -> creating /tmp/demucs-venv (~2 min)"; (python3.12 -m venv /tmp/demucs-venv 2>/dev/null || python3 -m venv /tmp/demucs-venv) && /tmp/demucs-venv/bin/pip install -q demucs >/dev/null 2>&1 && echo "DEMUCS=/tmp/demucs-venv/bin/demucs" || echo "MISSING demucs (pip install failed; voice/bed split for reference measurement unavailable)"; else echo "DEMUCS=/tmp/demucs-venv/bin/demucs"; fi
[ -x /Applications/Blender.app/Contents/Resources/5.1/python/bin/python3.13 ] && echo "BLENDER_PY=/Applications/Blender.app/Contents/Resources/5.1/python/bin/python3.13 (for motion.py, run with -I)" || echo "MISSING Blender 5.1 python (motion.py needs numpy; any python with numpy works)"
[ -f "$S/data/zackdfilms.fetched" ] && echo "ZACK_LIST_FETCHED=$(cat "$S/data/zackdfilms.fetched") (refresh if > 30 days old)"
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
[ -x "$CH" ] && echo "CHROME=$CH (headless screenshots of review/storyboard pages)" || echo "MISSING Google Chrome (storyboard screenshots for the blind judge; any headless browser works)"
echo "REVIEW_PAGE=$V/bin/python $S/templates/review/build_review.py <spec.json> <cwd>/.context/artifacts/<dir>  (Conductor template: short-review)"
