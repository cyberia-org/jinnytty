import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestSprint5LocalBuildAndNoCI(unittest.TestCase):
    def test_no_ci_workflows_present(self):
        wf_dir = ROOT / ".github" / "workflows"
        if wf_dir.exists():
            yamls = list(wf_dir.glob("*.yml")) + list(wf_dir.glob("*.yaml"))
            self.assertEqual(yamls, [], f"CI workflow files should be removed: {yamls}")

    def test_local_build_and_publish_script_exists(self):
        script = ROOT / "scripts" / "build.sh"
        self.assertTrue(script.is_file(), "scripts/build.sh local build script is missing")
        text = script.read_text(encoding="utf-8")
        for needle in (
            "tailwindcss",
            "python3 -m unittest discover -s tests -v",
            ".nojekyll",
            "gh-pages",
            "--publish",
        ):
            self.assertIn(needle, text, f"scripts/build.sh missing expected step: {needle}")

    def test_readme_documents_local_build_and_pages_url(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("https://cyberia-org.github.io/jinnytty/", readme)
        self.assertIn("./scripts/build.sh", readme)


if __name__ == "__main__":
    unittest.main()
