import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TagCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


def parse_tags(path: Path):
    parser = TagCollector()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser.tags


class TestSprint3ContentHub(unittest.TestCase):
    def test_primary_nav_wires_all_sdd_views(self):
        tags = parse_tags(ROOT / "index.html")
        hx_gets = {a["hx-get"] for _, a in tags if "hx-get" in a}
        expected_views = {
            "./partials/overview.html",
            "./partials/videos-hub.html",
            "./partials/travel-map.html",
            "./partials/milestones.html",
            "./partials/about.html",
            "./partials/community.html",
            "./partials/press-kit.html",
        }
        self.assertTrue(
            expected_views.issubset(hx_gets),
            f"Missing primary nav HTMX views: {sorted(expected_views - hx_gets)}",
        )
        for rel in expected_views:
            self.assertTrue((ROOT / rel.lstrip("./")).is_file(), f"Missing partial file: {rel}")

    def test_videos_hub_nested_htmx_filter_contracts(self):
        hub_path = ROOT / "partials" / "videos-hub.html"
        self.assertTrue(hub_path.is_file(), "partials/videos-hub.html is missing")
        tags = parse_tags(hub_path)

        stages = [a for _, a in tags if a.get("id") == "video-grid-stage"]
        self.assertEqual(len(stages), 1, "Expected #video-grid-stage in partials/videos-hub.html")
        self.assertEqual(stages[0].get("aria-live"), "polite")

        filter_routes = {
            a["hx-get"]
            for _, a in tags
            if a.get("hx-target") == "#video-grid-stage" and "hx-get" in a
        }
        expected_filters = {
            "./partials/videos-all.html",
            "./partials/videos-irl.html",
            "./partials/videos-waddlethon.html",
            "./partials/videos-music.html",
        }
        self.assertEqual(filter_routes, expected_filters)
        for rel in expected_filters:
            self.assertTrue((ROOT / rel.lstrip("./")).is_file(), f"Missing filter partial: {rel}")

    def test_all_hx_get_routes_resolve_and_partials_have_zero_cdns(self):
        html_files = [ROOT / "index.html", *sorted((ROOT / "partials").glob("*.html"))]
        for path in html_files:
            tags = parse_tags(path)
            for tag, attrs in tags:
                if "hx-get" in attrs:
                    target = attrs["hx-get"]
                    resolved = (ROOT / target.lstrip("./")).resolve()
                    self.assertTrue(resolved.is_file(), f"{path.name}: unresolved hx-get={target}")
                if tag == "script" and attrs.get("src"):
                    src = attrs["src"]
                    self.assertFalse(
                        src.startswith(("http://", "https://", "//")),
                        f"Forbidden CDN script in {path.name}: {src}",
                    )
                if tag == "link" and attrs.get("rel") == "stylesheet":
                    href = attrs.get("href", "")
                    self.assertFalse(
                        href.startswith(("http://", "https://", "//")),
                        f"Forbidden CDN stylesheet in {path.name}: {href}",
                    )

    def test_travel_community_and_press_kit_domain_content(self):
        travel = (ROOT / "partials" / "travel-map.html").read_text(encoding="utf-8")
        for needle in ("Waddlethon", "1,076 km", "Wobblethon", "France", "Italy", "Korea", "Japan"):
            self.assertIn(needle, travel, f"Missing travel showcase term {needle!r}")

        community = (ROOT / "partials" / "community.html").read_text(encoding="utf-8")
        self.assertIn("https://youtube.com/@jinnytty_", community)
        self.assertIn("VOD", community)

        press = (ROOT / "partials" / "press-kit.html").read_text(encoding="utf-8")
        for needle in ("Best IRL Streamer", "Korean", "English", "Mandarin"):
            self.assertIn(needle, press, f"Missing press-kit term {needle!r}")


if __name__ == "__main__":
    unittest.main()
