import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from PIL import Image


TOOL = Path(__file__).resolve().parents[1] / "compare_look.py"


class CompareLookTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.ref = self.root / "reference.png"
        self.candidate = self.root / "candidate.png"
        self.output = self.root / "result"
        image = Image.new("RGB", (36, 64), "black")
        image.paste("red", (2, 8, 14, 20))
        image.save(self.ref)
        image.save(self.candidate)
        self.marks = {"landmarks": {"tip": [2, 8]}, "boxes": {"shoe": [2, 8, 14, 20]},
                      "patches": {"leather": [5, 11, 11, 17]}}

    def invoke(self, marks, valid=True):
        path = self.root / "marks.json"
        path.write_text(json.dumps(marks))
        existed = self.output.exists()
        result = subprocess.run([sys.executable, str(TOOL), self.ref, self.candidate,
                                 path, "--out", self.output], text=True, capture_output=True)
        if not valid:
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(self.output.exists(), existed)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads((self.output / "report.json").read_text())

    def test_self(self):
        result = self.invoke({"reference": self.marks, "candidate": self.marks})
        self.assertEqual(result["missing"], [])
        self.assertEqual(result["landmark_rms_px"], 0)
        self.assertEqual(result["reference"], result["candidate"])
        self.assertFalse(any(result["delta"]["patches"]["leather"].values()))
        sample = result["reference"]["patches"]["leather"]
        self.assertAlmostEqual(sample["luma"], 0.2126)
        self.assertAlmostEqual(sample["p95"], 0.2126)
        self.assertAlmostEqual(sample["saturation"], 1)
        self.assertAlmostEqual(sample["fine_rms_255"], 0, places=4)
        self.assertGreater(result["reference"]["frame"]["fine_rms_255"], 0)

    def test_shift_with_identical_frame_color(self):
        shifted = Image.new("RGB", (36, 64), "black")
        shifted.paste("red", (20, 32, 32, 44))
        shifted.save(self.candidate)
        candidate = {"landmarks": {"tip": [20, 32]}, "boxes": {"shoe": [20, 32, 32, 44]},
                     "patches": {"leather": [23, 35, 29, 41]}}
        result = self.invoke({"reference": self.marks, "candidate": candidate})
        self.assertEqual(result["landmark_rms_px"], 30)
        self.assertAlmostEqual(result["delta"]["boxes"]["shoe"]["cx_pct"], 50)
        self.assertEqual(result["delta"]["boxes"]["shoe"]["width_pct"], 0)
        self.assertEqual(result["delta"]["frame"]["luma"], 0)
        self.assertEqual(result["delta"]["patches"]["leather"]["luma"], 0)
        with Image.open(self.output / "side-by-side.jpg") as image:
            self.assertEqual(image.size, (72, 64))
            self.assertGreater(image.getpixel((8, 14))[0], 240)
            self.assertLess(image.getpixel((44, 14))[0], 15)

    def test_native_coordinates_at_double_size(self):
        image = Image.new("RGB", (72, 128), "black")
        image.paste("white", (4, 16, 28, 40))
        image.save(self.candidate)
        doubled = {g: {k: [2 * x for x in v] for k, v in items.items()}
                   for g, items in self.marks.items()}
        result = self.invoke({"reference": self.marks, "candidate": doubled})
        self.assertEqual(result["landmark_rms_px"], 0)
        self.assertFalse(any(result["delta"]["boxes"]["shoe"].values()))
        self.assertAlmostEqual(result["delta"]["patches"]["leather"]["luma"], 1 - 0.2126)
        self.assertEqual(result["delta"]["patches"]["leather"]["saturation"], -1)
        with Image.open(self.output / "side-by-side.jpg") as image:
            self.assertEqual(image.size, (72, 64))

    def test_missing_annotations(self):
        result = self.invoke({"reference": self.marks, "candidate": {"boxes": self.marks["boxes"]}})
        self.assertIsNone(result["landmark_rms_px"])
        self.assertCountEqual(result["missing"], ["candidate.landmarks.tip", "candidate.patches.leather"])
        self.assertEqual(result["delta"]["patches"], {})

    def test_bad_marks(self):
        for invalid in ({"boxes": {"shoe": [20, 5, 15, 10]}},
                        {"patches": {"shoe": [0, 0, 37, 64]}},
                        {"landmarks": {"tip": [36, 1]}},
                        {"landmarks": {"tip": [True, 5]}},
                        {"landmark": {"tip": [8, 5]}}):
            with self.subTest(invalid=invalid):
                self.invoke({"reference": self.marks, "candidate": invalid}, valid=False)

    def test_output_hard_link_to_reference(self):
        original = self.ref.read_bytes()
        self.output.mkdir()
        os.link(self.ref, self.output / "report.json")
        self.invoke({"reference": self.marks, "candidate": self.marks}, valid=False)
        self.assertEqual(self.ref.read_bytes(), original)
        self.assertFalse((self.output / "side-by-side.jpg").exists())

    def test_outputs_cannot_alias(self):
        self.output.mkdir()
        report = self.output / "report.json"
        (self.output / "side-by-side.jpg").symlink_to(report)
        self.invoke({"reference": self.marks, "candidate": self.marks}, valid=False)
        self.assertFalse(report.exists())

    def test_wrong_aspect(self):
        Image.new("RGB", (36, 70)).save(self.candidate)
        self.invoke({"reference": self.marks, "candidate": self.marks}, valid=False)


if __name__ == "__main__":
    unittest.main()
