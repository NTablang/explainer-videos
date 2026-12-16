"""Run from the repo root with skills/viral-short/.venv/bin/python -m unittest discover -s skills/foley/tests."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[3]
TEMPLATES = ROOT / "skills/viral-short/templates"
GATE = TEMPLATES / "tools/gates/sfx_sync.py"
TMP = ROOT / ".context/tmp"


class FoleyTest(unittest.TestCase):
    def setUp(self):
        TMP.mkdir(parents=True, exist_ok=True)
        project = tempfile.TemporaryDirectory(dir=TMP)
        self.addCleanup(project.cleanup)
        self.root = Path(project.name)
        (self.root / "sound").mkdir()
        # Large flash on frame 16, smaller change on frame 22 at 30 fps.
        self.ffmpeg("-f", "lavfi", "-i", "color=black:s=108x192:r=30:d=1.5,"
                    "drawbox=c=white:t=fill:enable='gte(n,15)',"
                    "drawbox=c=gray:t=fill:enable='gte(n,21)'", "-c:v", "ffv1", "cut.mkv")
        self.ffmpeg("-f", "lavfi", "-i", "sine=r=48000:d=0.1", "sound/tone.wav")
        self.hit = dict(event="step", file="tone.wav", t=0.5, gain_db=-12)
        self.save("sound/cues.json", [self.hit])
        self.save("events.json", [dict(name="step", kind="motion", t=0.5, win=0.3)])

    def save(self, path, data):
        (self.root / path).write_text(json.dumps(data))

    def ffmpeg(self, *args):
        return subprocess.check_output(["ffmpeg", "-v", "error", "-nostdin", *args], cwd=self.root)

    def bed(self, delay_ms, volume=1):
        self.ffmpeg("-i", "sound/tone.wav", "-af",
                    f"adelay={delay_ms},volume={volume},apad=whole_dur=1.5", "sound/sfx_bed.wav")

    def run_tool(self, script, *args, expected=0):
        result = subprocess.run([sys.executable, script, *args], cwd=self.root,
                                env=dict(os.environ, TMPDIR=str(self.root)), capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stderr

    def gate(self, *args, expected=0, error=None):
        stderr = self.run_tool(GATE, "cut.mkv", "events.json", "--audio", "sound/sfx_bed.wav",
                               "--cues", "sound/cues.json", "--out", "report.json", *args, expected=expected)
        if error:
            self.assertIn(error, stderr)
            return
        return json.loads((self.root / "report.json").read_text())

    def test_untagged_audio_and_reactions_cannot_cover_a_contact(self):
        self.bed(500)
        self.save("sound/cues.json", [dict(file="tone.wav", t=0.5, gain_db=-12)])
        self.gate(expected=1, error="Missing physical cues")
        self.save("sound/cues.json", [dict(self.hit, bus="reaction")])
        self.gate(expected=1, error="Unexpected physical cue")
        self.save("sound/cues.json", [dict(self.hit, file="missing.wav")])
        self.gate(expected=1, error="Missing recording")

    def test_unrelated_onset_cannot_replace_a_mistimed_cue(self):
        self.bed(500)
        self.save("sound/cues.json", [dict(self.hit, t=1.2)])
        self.gate(expected=1, error="Missing physical cues inside search window")

    def test_silence_fails_even_in_a_two_frame_window(self):
        self.save("events.json", [dict(name="step", t=0.5, win=0.05)])
        self.bed(500, volume=0)
        row = self.gate(expected=1)["events"][0]
        self.assertFalse(row["detected"])
        self.assertFalse(row["ok"])

    def test_late_hit_needs_evidence_and_review_retains_raw_miss(self):
        self.bed(700)
        raw = self.gate(expected=1)
        self.assertGreater(raw["events"][0]["delta_frames"], 2)
        mark = dict(frame=22, reason="First gray frame", evidence="contact.png")
        self.save("review.json", {"step": mark})
        self.gate("--contacts", "review.json", expected=2, error="Missing contact evidence")
        self.ffmpeg("-ss", "0.7", "-i", "cut.mkv", "-frames:v", "1", "contact.png")
        report = self.gate("--contacts", "review.json")
        self.assertEqual(report["raw_fails"], 1)
        self.assertEqual(report["reviewed"], 1)
        self.assertEqual(report["fails"], 0)
        row = report["events"][0]
        self.assertEqual(row["raw_frame"], 16)
        self.assertEqual(row["contact"], mark)
        self.assertEqual(row["picture"], 0.7)

    def test_mix_passes_sync_and_isolates_actor(self):
        (self.root / "audio/vo").mkdir(parents=True)
        self.save("audio/vo/vo.lines.json", {"N": 45})
        self.ffmpeg("-f", "lavfi", "-i", "sine=f=220:r=48000:d=0.4", "audio/vo/vo.wav")
        actor = dict(bus="reaction", t=1, file="tone.wav", gain_db=-12, note="Gasp")
        self.save("sound/cues.json", [self.hit, actor])
        shutil.copyfile(TEMPLATES / "sound/mix.py", self.root / "sound/mix.py")
        self.run_tool("sound/mix.py")
        self.assertTrue(self.gate()["events"][0]["ok"])

        # Decode to signed 8-bit mono so silence is all zero bytes.
        for path, hits in [("sfx_bed.wav", [True, False]), ("work/reactions.wav", [False, True]),
                           ("master.wav", [True, True])]:
            pcm = self.ffmpeg("-i", f"sound/{path}", "-ac", "1", "-ar", "8000", "-f", "s8", "-")
            self.assertEqual(len(pcm), 12000, path)
            self.assertEqual([any(pcm[i:i+800]) for i in (4000, 8000)], hits, path)


if __name__ == "__main__":
    unittest.main()
