import json
import pathlib
import re
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import funnel_report as fr

KNOWN_TOOLS = {"Read", "Grep", "Glob", "Write", "Bash", "WebSearch", "WebFetch"}


class Funnel(unittest.TestCase):
    def setUp(self):
        self.rows = fr.load(ROOT / "examples" / "campaigns.csv")

    def test_metrics(self):
        form = next(r for r in self.rows if r["campaign"] == "Meta - Instant Form")
        m = fr.metrics(form)
        self.assertEqual(m["cpl"], 250)
        self.assertAlmostEqual(m["cpql"], 4166.67, places=2)

    def test_ranking_total_and_waste(self):
        text = fr.report(self.rows)
        self.assertLess(text.index("Search - Brand"), text.index("Meta - Instant Form"))
        self.assertIn("| TOTAL | 950,000 | 2,050 |", text)
        self.assertIn("no qualified leads: 80,000 (Display - Prospecting)", text)

    def load_text(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "x.csv"
            path.write_text(text, encoding="utf-8")
            return fr.load(path)

    def test_bad_input(self):
        head = "campaign,spend,leads,qualified_leads,sales\n"
        for text in ("campaign,spend\nA,1\n", head, head + "A,abc,1,1,1\n", head + "A,-5,1,1,1\n", head + "A,nan,1,1,1\n"):
            with self.assertRaises(ValueError):
                self.load_text(text)

    def test_indian_commas(self):
        row = self.load_text('campaign,spend,leads,qualified_leads,sales\nA,"\u20b91,20,000",10,5,1\n')[0]
        self.assertEqual(row["spend"], 120000)


class Agents(unittest.TestCase):
    def test_definitions(self):
        files = sorted((ROOT / "agents").glob("*.md"))
        self.assertEqual(len(files), 10)
        for path in files:
            with self.subTest(path.name):
                front = path.read_text(encoding="utf-8").split("---")[1]
                fields = dict(re.findall(r"^(\w+): (.+)$", front, re.M))
                self.assertEqual(fields["name"], path.stem)
                self.assertNotIn(": ", fields["description"])
                self.assertLessEqual(set(fields["tools"].split(", ")), KNOWN_TOOLS)

    def test_plugin_manifests(self):
        folder = ROOT / ".claude-plugin"
        plugin = json.loads((folder / "plugin.json").read_text(encoding="utf-8"))
        market = json.loads((folder / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], market["plugins"][0]["name"])


if __name__ == "__main__":
    unittest.main()
