import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestSprint1PackagesAndCss(unittest.TestCase):
    def test_vendored_htmx_direct_package_and_checksum(self):
        htmx_js = ROOT / "vendor" / "htmx" / "htmx.min.js"
        htmx_license = ROOT / "vendor" / "htmx" / "LICENSE"
        manifest_path = ROOT / "vendor" / "packages.json"

        self.assertTrue(htmx_js.is_file(), "Direct vendor package vendor/htmx/htmx.min.js is missing")
        self.assertTrue(htmx_license.is_file(), "Upstream HTMX LICENSE is missing")
        self.assertTrue(manifest_path.is_file(), "vendor/packages.json manifest is missing")

        content = htmx_js.read_bytes()
        self.assertGreater(len(content), 30_000, "htmx.min.js looks unexpectedly small")
        text = content.decode("utf-8", errors="replace")
        self.assertIn("htmx:beforeSwap", text)
        self.assertIn("hx-trigger", text)

        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertIn("packages", manifest)
        htmx_entry = manifest["packages"]["htmx.org"]
        actual_sha = hashlib.sha256(content).hexdigest()
        self.assertEqual(actual_sha, htmx_entry["sha256"], "SHA-256 mismatch for vendor/htmx/htmx.min.js")

    def test_backup_cdn_manifest_is_valid_cold_standby(self):
        backup_path = ROOT / "vendor" / "cdn-backups.json"
        self.assertTrue(backup_path.is_file(), "vendor/cdn-backups.json is missing")
        data = json.loads(backup_path.read_text(encoding="utf-8"))
        self.assertEqual(data.get("mode"), "backup-only")
        backups = data.get("backups", {})
        self.assertIn("htmx.org", backups)
        self.assertIn("tailwindcss", backups)
        for pkg in ("htmx.org", "tailwindcss"):
            urls = backups[pkg].get("urls", [])
            self.assertGreaterEqual(len(urls), 2, f"Expected >=2 backup CDN URLs for {pkg}")
            for url in urls:
                self.assertTrue(url.startswith("https://"), f"Backup URL must be HTTPS: {url}")

    def test_tailwind_source_config_and_compiled_bundle(self):
        config_path = ROOT / "tailwind.config.js"
        input_css = ROOT / "src" / "css" / "input.css"
        compiled_css = ROOT / "assets" / "css" / "tailwind.css"

        self.assertTrue(config_path.is_file(), "tailwind.config.js is missing")
        self.assertTrue(input_css.is_file(), "src/css/input.css is missing")
        self.assertTrue(compiled_css.is_file(), "Compiled assets/css/tailwind.css is missing")

        src_text = input_css.read_text(encoding="utf-8")
        self.assertTrue(
            "@tailwind" in src_text or '@import "tailwindcss"' in src_text,
            "src/css/input.css must import/declare Tailwind CSS",
        )

        out_text = compiled_css.read_text(encoding="utf-8")
        self.assertGreater(len(out_text), 3_000, "Compiled Tailwind stylesheet appears empty or stubbed")
        self.assertIn("tailwindcss v4", out_text, "Compiled CSS does not contain Tailwind CSS v4 banner")
        self.assertIn("@layer base", out_text, "Compiled CSS does not contain Tailwind base layer")

    def test_css3_custom_design_layer(self):
        custom_css = ROOT / "assets" / "css" / "custom.css"
        self.assertTrue(custom_css.is_file(), "assets/css/custom.css is missing")
        text = custom_css.read_text(encoding="utf-8")
        for token in (
            ":root",
            "--bg-void: #140609",
            "--accent-crimson",
            "--accent-rose",
            "@keyframes",
            "backdrop-filter",
            ".htmx-indicator",
            "@media (prefers-reduced-motion: reduce)",
            "@media print",
        ):
            self.assertIn(token, text, f"Missing expected CSS3 feature {token!r} in assets/css/custom.css")


if __name__ == "__main__":
    unittest.main()
