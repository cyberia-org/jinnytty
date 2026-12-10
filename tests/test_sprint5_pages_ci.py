import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestSprint5PagesWorkflow(unittest.TestCase):
    def test_pages_workflow_runs_tdd_and_stages_direct_assets(self):
        wf_path = ROOT / ".github" / "workflows" / "pages.yml"
        self.assertTrue(wf_path.is_file(), ".github/workflows/pages.yml is missing")
        text = wf_path.read_text(encoding="utf-8")

        for required in (
            "actions/checkout@v7",
            "python3 -m unittest discover -s tests -v",
            "index.html",
            "partials",
            "assets",
            "vendor",
            ".nojekyll",
            "gh-pages",
        ):
            self.assertIn(required, text, f"pages.yml missing required step/artifact: {required}")

    def test_readme_links_live_github_pages_url(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("https://cyberia-org.github.io/jinnytty/", readme)


if __name__ == "__main__":
    unittest.main()
