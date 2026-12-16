"""Exercise the standalone page builder without requiring a browser or paid media."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


BUILDER = Path(__file__).resolve().parents[1] / "build_review.py"


class ReviewTest(unittest.TestCase):
    def setUp(self):
        self.options = [
            dict(id=f"v{i}", lines=["A $20 room?", "She asks for less."],
                 panels=[dict(svg="<rect/>", spoken="A twenty dollar room"),
                         dict(svg="<circle/>")])
            for i in range(1, 6)
        ]

    def build(self, item, error=None):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            spec = path / "review.json"
            spec.write_text(json.dumps(dict(items=[item])))
            run = subprocess.run([sys.executable, BUILDER, spec, path], text=True, capture_output=True)
            if error:
                self.assertNotEqual(run.returncode, 0)
                self.assertIn(error, run.stderr)
                return
            self.assertEqual(run.returncode, 0, run.stderr)
            html = (path / "index.html").read_text()
            data = html.split("/*__REVIEW_JSON__*/", 1)[1].split("</script>", 1)[0]
            return json.loads(data)["items"][0]

    def test_five_pairs_with_independent_clocks(self):
        item = self.build(dict(kind="variants", options=self.options, recommended="v3"))
        for option in item["options"]:
            self.assertEqual(option["lines"], [p["line"] for p in option["panels"]])
            self.assertEqual(option["panels"][1]["t"], "~1.2-2.4 s")

    def test_split_shot_does_not_repeat_the_sentence(self):
        panels = self.options[2]["panels"]
        panels[0].update(line_no=1, t="0–0.6")
        panels[1].update(line_no=2)
        panels.insert(1, dict(line_no=1, t="0.6–1.2", svg="<path/>"))
        item = self.build(dict(kind="variants", options=self.options, recommended="v3"))
        frames = item["options"][2]["panels"]
        self.assertEqual([p["n"] for p in frames], ["1a", "1b", "2"])
        self.assertEqual(frames[-1]["t"], "~1.2-2.4 s")

    def test_single_board_counts_split_sentence_once(self):
        panels = [dict(n="1a", line="He runs."), dict(n="1b", line="He runs."),
                  dict(line="She stops."), dict(line="They smile.")]
        board = self.build(dict(kind="storyboard", panels=panels))
        self.assertEqual(board["panels"][2]["t"], "~0.6-1.2 s")
        self.assertEqual(board["panels"][3]["t"], "~1.2-1.8 s")

    def test_reject_inconsistent_pairs(self):
        item = dict(kind="variants", recommended="v1")
        self.build(dict(item, options=self.options[:-1]), "exactly five")
        self.build(dict(item, options=self.options[:4] + [self.options[0]]), "unique")
        self.options[1]["panels"].pop()
        self.build(dict(item, options=self.options), "cover every script line")

    def test_single_board_override(self):
        board = self.build(dict(kind="storyboard", panels=[dict(line="One more.")], wpm=150))
        self.assertEqual(board["panels"][0]["t"], "~0.0-0.8 s")
