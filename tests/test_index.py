from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
INDEX_HTML = ROOT / "index.html"
README_MD = ROOT / "README.md"


class IndexHtmlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = INDEX_HTML.read_text(encoding="utf-8")

    def test_index_html_is_non_empty_valid_document(self):
        self.assertGreater(len(self.html), 1000)
        lowered = self.html.lower()
        self.assertIn("<html", lowered)
        self.assertIn("</html>", lowered)
        self.assertIn("<head", lowered)
        self.assertIn("<body", lowered)

    def test_script_and_style_tags_are_balanced(self):
        open_scripts = len(re.findall(r"<script\b", self.html, re.IGNORECASE))
        close_scripts = len(re.findall(r"</script>", self.html, re.IGNORECASE))
        self.assertGreater(open_scripts, 0)
        self.assertEqual(open_scripts, close_scripts)

        open_styles = len(re.findall(r"<style\b", self.html, re.IGNORECASE))
        close_styles = len(re.findall(r"</style>", self.html, re.IGNORECASE))
        self.assertEqual(open_styles, close_styles)

    def test_no_git_conflict_markers(self):
        for marker in ("<<<<<<<", ">>>>>>>"):
            self.assertNotIn(marker, self.html)

    def test_readme_references_index_html(self):
        readme = README_MD.read_text(encoding="utf-8")
        self.assertIn("index.html", readme)


if __name__ == "__main__":
    unittest.main()
