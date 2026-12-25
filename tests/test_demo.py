"""The page in docs/ shows the recorded results and nothing else."""
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = (ROOT / "docs/index.html").read_text()


class Demo(unittest.TestCase):
    def test_the_page_is_built_from_the_results(self):
        subprocess.run([sys.executable, "-I", str(ROOT / "docs/build.py")], check=True, capture_output=True)
        self.assertEqual((ROOT / "docs/index.html").read_text(), PAGE, "run docs/build.py and commit")

    def test_what_got_through(self):
        shown = json.loads(re.search(r"const DATA = (.*);\n", PAGE)[1])["tries"]
        for line in (ROOT / "results/setups.jsonl").read_text().splitlines():
            run = json.loads(line)
            if run["setup"] in shown:
                self.assertEqual([row["through"] for row in shown[run["setup"]]],
                                 [call["result"] == "reached" for call in run["report"]["calls"]])

    def test_the_answers_of_envwhy(self):
        shown = json.loads(re.search(r"const DATA = (.*);\n", PAGE)[1])["why"]
        for row in shown:
            run = json.loads((ROOT / f"results/envwhy/{row['host']}.json").read_text())
            self.assertEqual((row["verdict"], row["what_for"], row["file"], row["line"]),
                             (run["verdict"], run["what_for"], run["evidence"]["file"], run["evidence"]["line"]))
            self.assertIn(f'value="{shown.index(row)}"', PAGE)
            self.assertIn(f"<span>{row['host']}</span>", PAGE)

    def test_the_page_loads_nothing_from_elsewhere(self):
        shown = re.search(r"const DATA = (.*);\n", PAGE)[1]       # recorded lines, put on the page with textContent
        self.assertNotIn("</", shown)
        self.assertNotIn("innerHTML", PAGE)
        text = PAGE.replace(shown, "") + (ROOT / "docs/page.css").read_text()
        self.assertEqual(re.findall(r"""(?:src|href)=["']https?://[^"']+\.(?:js|css|woff2?|png|svg)|url\(["']?https?:|@import|fetch\(""", text), [])


if __name__ == "__main__":
    unittest.main()
