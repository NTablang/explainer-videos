#!/bin/bash
# full v2 sound chain: cues -> mix -> report -> demucs judge-parity check
set -e; cd "$(dirname "$0")"
mkdir -p work
PY=${PY:-$HOME/.claude/skills/viral-short/.venv/bin/python}
$PY build_cues.py && $PY mix.py > work/mix_out.json && $PY tools/report.py > work/report_out.txt
ffmpeg -v error -y -i master.wav -ar 44100 work/master44.wav
/tmp/demucs-venv/bin/demucs --two-stems vocals -o work/sep work/master44.wav > work/demucs.log 2>&1
$PY tools/judge_parity.py > work/judge_parity_out.txt
$PY -c "
import json;d=json.load(open('work/report.json'));j=json.load(open('work/judge_parity.json'))
print('lines',d['vo_over_bed_per_line_db']);print('hook',d['hook']);print('I/TP',d['master.wav']['I'],d['master.wav']['TP'],'gaps',d['master.wav']['silences_over_150ms'],'frames',d['master.wav']['frames_at_30'])
o=d['sfx_onsets'];print('onsets A',o['A_rms_jump']['count'],o['A_rms_jump']['per_10s'],o['A_rms_jump']['first'],'| B',o['B_flux_judge']['count'],o['B_flux_judge']['per_10s'],o['B_flux_judge']['first'])
print('demucs parity: vmb',j['voice_minus_bed_db'],'first',j['onsets_first_s'],'n',j['onsets_count'],j['onsets_per_10s'],'/10s');print(j['onsets'])"
