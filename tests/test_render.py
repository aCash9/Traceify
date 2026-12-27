import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


SKILL = ROOT / "skills/traceify"


class RenderTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.doc = json.loads((SKILL / "examples/orders.json").read_text())

    def render(self, doc, valid=True):
        source = Path(self.temp.name) / "input.json"
        target = source.with_suffix(".html")
        source.write_text(json.dumps(doc))
        result = subprocess.run([sys.executable, SKILL / "scripts/render.py", source, target],
                                capture_output=True, text=True)
        if not valid:
            self.assertEqual(result.returncode, 1)
            self.assertNotIn("Traceback", result.stderr)
            self.assertFalse(target.exists())
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        html = target.read_text()
        payload = html.split('id="source">', 1)[1].split("</script>", 1)[0]
        self.assertEqual(json.loads(payload), doc)

    def test_single_flow_with_and_without_review(self):
        doc = json.loads((SKILL / "examples/traceify.json").read_text())
        self.render(doc)
        doc.pop("review")
        self.render(doc)

    def test_combined_views_and_embedded_code(self):
        self.doc["flow"][0]["code"] = "</script><script>alert(1)</script>"
        for level in ["foundations", "architecture", "changes"]:
            self.render(dict(self.doc, level=level))

    def test_review_requires_named_nonempty_text(self):
        for review in [[], {}, {"cost": 1}, {"evidence": " "}, {"unknown": "x"}]:
            self.render(dict(self.doc, review=review), False)
        self.render(dict(self.doc, review={"evidence": "No checks ran."}))

    def test_invalid_paths(self):
        for steps in [[], ["missing"], ["old", "old"], [None]]:
            self.doc["diagrams"][0]["paths"][0]["steps"] = steps
            self.render(self.doc, False)

    def test_invalid_level_or_coverage(self):
        self.render(dict(self.doc, level="mystery"), False)
        self.doc["diagrams"].pop()
        self.render(self.doc, False)

    def test_comparison_requires_separate_steps(self):
        diagram = self.doc["diagrams"][0]
        diagram["paths"][1]["steps"].append("old")
        self.render(self.doc, False)

    def test_published_demo_matches_template(self):
        self.render(self.doc)
        self.assertEqual((Path(self.temp.name) / "input.html").read_text(),
                         (ROOT / "examples/orders.html").read_text())
