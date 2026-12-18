"""Offline CLI tests. The provider and transcriber are local stand-ins."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import soundfile as sf


TEMPLATE = Path(__file__).resolve().parents[1]


class NarrationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "editor's files"
        self.root.mkdir()
        for name in ("tts_final.sh", "meas.py", "warm.json"):
            shutil.copy(TEMPLATE / name, self.root)
        self.text = self.root / "voice text.txt"
        self.text.write_text("He’s twenty-one. We‘re reading ‘résumé’ 2!", encoding="utf-8")
        self.wav = self.root / "take one.wav"
        self.request = self.root / "request.json"
        (self.root / "tts.py").write_text(
            """import json, subprocess, sys
from pathlib import Path

Path("request.json").write_text(json.dumps(sys.argv[1:]))
subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                "sine=frequency=180:duration=1", sys.argv[5]], check=True)
"""
        )
        kit_bin = self.root / ".venv" / "bin"
        kit_bin.mkdir(parents=True)
        (kit_bin / "python").symlink_to(sys.executable)
        self.timer = self.root / "words.py"
        self.timer.write_text(
            """import json, sys
from pathlib import Path

words = [{"w": w} for w in "He's twenty one we're reading resume two".split()]
Path(sys.argv[1]).with_suffix(".words.json").write_text(json.dumps(words))
"""
        )

    def render(self, preset, *options, check=True):
        return subprocess.run(
            ["bash", "tts_final.sh", preset, self.text, self.wav, *options],
            cwd=self.root,
            env=dict(os.environ, ANIM_KIT=str(self.root), VS_PYTHON=sys.executable),
            capture_output=True,
            text=True,
            check=check,
        )

    def test_warm_without_private_presets_and_measured_contractions(self):
        self.render("warm", "--measure")
        voice, model, settings, text, raw, tag = json.loads(self.request.read_text())
        self.assertEqual(voice, json.loads((self.root / "warm.json").read_text())[0]["voice_id"])
        self.assertEqual(model, "eleven_v3")
        self.assertEqual(json.loads(settings), {"stability": 0.5, "similarity_boost": 0.8})
        self.assertEqual((text, tag), (str(self.text), "final:warm"))
        self.assertFalse(Path(raw).exists())
        info = sf.info(self.wav)
        self.assertEqual((info.samplerate, info.channels, info.subtype), (48000, 1, "PCM_24"))
        report = json.loads(self.wav.with_suffix(".meas.json").read_text())
        self.assertEqual(report["words"], 7)
        self.assertEqual(report["wer"], 0)
        self.assertEqual(report["heard"], "he's twenty one we're reading resume two")

    def test_custom_preset_without_settings(self):
        custom = {"name": "local", "voice_id": "test", "model": "v2", "settings": {}}
        (self.root / "final.json").write_text(json.dumps([custom]))
        self.render("local")
        self.assertEqual(json.loads(self.request.read_text())[:3], ["test", "v2", "-"])

    def test_unknown_preset_fails_before_synthesis(self):
        (self.root / "final.json").write_text("[]")
        result = self.render("missing", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing", result.stderr)
        self.assertFalse(self.request.exists())

    def test_failed_transcription_cannot_measure_against_stale_words(self):
        self.timer.write_text("raise SystemExit(1)")
        self.wav.with_suffix(".words.json").write_text("[]")
        self.assertNotEqual(self.render("warm", "--measure", check=False).returncode, 0)
        self.assertFalse(self.wav.with_suffix(".meas.json").exists())


if __name__ == "__main__":
    unittest.main()
