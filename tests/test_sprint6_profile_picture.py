import functools
import hashlib
import http.server
import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.request
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
if str(TESTS_DIR) not in sys.path:
    sys.path.insert(0, str(TESTS_DIR))

from test_sprint4_a11y_chromium import (
    MinimalCDPClient,
    ROOT,
    SilentHandler,
    find_free_port,
    parse_tags,
)


def parse_jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Parse width and height from a JPEG binary buffer using stdlib only."""
    if len(data) < 4 or data[:3] != b"\xff\xd8\xff":
        raise AssertionError("Invalid JPEG SOI header")
    i = 2
    n = len(data)
    while i < n:
        while i < n and data[i] == 0xFF:
            i += 1
        if i >= n:
            break
        marker = data[i]
        i += 1
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7 or marker == 0x01:
            continue
        if i + 2 > n:
            break
        seg_len = int.from_bytes(data[i : i + 2], "big")
        if marker in (0xC0, 0xC1, 0xC2):
            if i + 7 > n:
                break
            height = int.from_bytes(data[i + 3 : i + 5], "big")
            width = int.from_bytes(data[i + 5 : i + 7], "big")
            return width, height
        i += seg_len
    raise AssertionError("Could not find JPEG SOF frame dimensions")


class TestSprint6ProfilePictureStaticAndBinary(unittest.TestCase):
    def test_profile_picture_asset_binary_dimensions_and_checksum(self):
        img_path = ROOT / "assets" / "img" / "jinnytty-profile.jpg"
        self.assertTrue(img_path.is_file(), "Vendored profile picture assets/img/jinnytty-profile.jpg is missing")

        data = img_path.read_bytes()
        self.assertGreater(len(data), 10_000, "Profile picture JPEG is unexpectedly small")
        self.assertEqual(data[:3], b"\xff\xd8\xff", "Missing JPEG SOI header (ff d8 ff)")
        self.assertEqual(data[-2:], b"\xff\xd9", "Missing JPEG EOI trailer (ff d9)")

        width, height = parse_jpeg_dimensions(data)
        self.assertGreaterEqual(width, 256, f"Profile picture width too small: {width}")
        self.assertGreaterEqual(height, 256, f"Profile picture height too small: {height}")
        self.assertEqual(width, height, f"Profile picture must be square, got {width}x{height}")
        self.assertEqual((width, height), (900, 900), f"Expected 900x900 official portrait, got {width}x{height}")

        actual_sha = hashlib.sha256(data).hexdigest()

        packages = json.loads((ROOT / "vendor" / "packages.json").read_text(encoding="utf-8"))
        asset_entry = packages.get("assets", {}).get("jinnytty-profile")
        self.assertIsNotNone(asset_entry, "vendor/packages.json missing assets['jinnytty-profile']")
        self.assertEqual(asset_entry.get("sha256"), actual_sha, "SHA-256 mismatch in vendor/packages.json")

        backups = json.loads((ROOT / "vendor" / "cdn-backups.json").read_text(encoding="utf-8"))
        backup_entry = backups.get("backups", {}).get("jinnytty-profile")
        self.assertIsNotNone(backup_entry, "vendor/cdn-backups.json missing backups['jinnytty-profile']")
        self.assertEqual(backup_entry.get("sha256"), actual_sha, "SHA-256 mismatch in vendor/cdn-backups.json")

    def test_index_and_partials_valid_local_profile_picture_and_live_handles(self):
        index_path = ROOT / "index.html"
        index_html = index_path.read_text(encoding="utf-8")
        tags = parse_tags(index_path)

        imgs = [a for t, a in tags if t == "img" and a.get("id") == "creator-profile-picture"]
        self.assertEqual(len(imgs), 1, "index.html must contain <img id='creator-profile-picture'>")
        pfp = imgs[0]
        self.assertEqual(pfp.get("src"), "./assets/img/jinnytty-profile.jpg")
        self.assertIn("Jinnytty", pfp.get("alt", ""))
        self.assertEqual(pfp.get("width"), "96")
        self.assertEqual(pfp.get("height"), "96")
        self.assertTrue(pfp.get("data-cdn-backup", "").startswith("https://"))

        icons = [
            a
            for t, a in tags
            if t == "link" and a.get("rel") == "icon" and a.get("type") == "image/jpeg"
        ]
        self.assertEqual(len(icons), 1, "index.html missing <link rel='icon' type='image/jpeg'>")
        self.assertEqual(icons[0].get("href"), "./assets/img/jinnytty-profile.jpg")

        og_imgs = [
            a for t, a in tags if t == "meta" and a.get("property") == "og:image"
        ]
        self.assertEqual(len(og_imgs), 1, "index.html missing <meta property='og:image'>")
        self.assertEqual(og_imgs[0].get("content"), "./assets/img/jinnytty-profile.jpg")

        avatar_block = re.search(
            r'<div class="aurora-avatar[^>]*>(.*?)</div>\s*<div class="space-y-2">',
            index_html,
            re.DOTALL,
        )
        self.assertIsNotNone(avatar_block, "Could not locate .aurora-avatar header container")
        self.assertNotIn(">JT<", avatar_block.group(1), "JT placeholder must be removed from .aurora-avatar")
        self.assertNotRegex(
            avatar_block.group(1),
            r">\s*JT\s*<",
            "JT monogram placeholder must not remain inside .aurora-avatar",
        )

        # Audit all <img> tags across index.html and partials/*.html
        html_files = [index_path, *sorted((ROOT / "partials").glob("*.html"))]
        dead_handle_re = re.compile(r"youtube\.com/@jinnytty(?:[\"/?<]|$)")
        for html_file in html_files:
            content = html_file.read_text(encoding="utf-8")
            self.assertIsNone(
                dead_handle_re.search(content),
                f"{html_file.name} still contains dead 404 youtube.com/@jinnytty handle",
            )
            for tag, attrs in parse_tags(html_file):
                if tag == "img":
                    src = attrs.get("src", "")
                    self.assertFalse(
                        src.startswith(("http://", "https://", "//")),
                        f"{html_file.name}: external hotlink forbidden in <img src='{src}'>",
                    )
                    resolved = (ROOT / src.lstrip("./")).resolve()
                    self.assertTrue(resolved.is_file(), f"{html_file.name}: missing local image {src}")
                    self.assertGreater(resolved.stat().st_size, 0, f"{html_file.name}: empty image {src}")

        custom_css = (ROOT / "assets" / "css" / "custom.css").read_text(encoding="utf-8")
        self.assertIn(".aurora-avatar::before", custom_css, "custom.css must isolate ring gradient on ::before")
        avatar_rule = re.search(r"\.aurora-avatar\s*\{([^}]*)\}", custom_css)
        self.assertIsNotNone(avatar_rule, "Missing .aurora-avatar rule in assets/css/custom.css")
        self.assertNotIn(
            "animation: aurora-drift",
            avatar_rule.group(1),
            ".aurora-avatar itself must not animate hue-rotate directly onto child <img>",
        )


class TestSprint6ProfilePictureHeadlessChromium(unittest.TestCase):
    def test_headless_chromium_profile_picture_decode_pixels_viewports_and_htmx(self):
        chromium = (
            shutil.which("google-chrome")
            or shutil.which("google-chrome-stable")
            or shutil.which("chromium")
            or shutil.which("chromium-browser")
        )
        self.assertIsNotNone(chromium, "Headless Chromium binary not found in PATH")

        http_port = find_free_port()
        cdp_port = find_free_port()
        handler = functools.partial(SilentHandler, directory=str(ROOT))
        httpd = http.server.ThreadingHTTPServer(("127.0.0.1", http_port), handler)
        server_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        server_thread.start()

        user_data_dir = tempfile.mkdtemp(prefix="jinnytty-pfp-chrome-")
        stderr_log = Path(user_data_dir) / "chrome-stderr.log"
        stderr_fh = stderr_log.open("wb")
        chrome_proc = subprocess.Popen(
            [
                chromium,
                "--headless=new",
                "--no-sandbox",
                "--disable-gpu",
                "--disable-dev-shm-usage",
                "--no-first-run",
                "--no-default-browser-check",
                "--remote-debugging-address=127.0.0.1",
                f"--remote-debugging-port={cdp_port}",
                "--remote-allow-origins=*",
                f"--user-data-dir={user_data_dir}",
                "about:blank",
            ],
            stdout=subprocess.DEVNULL,
            stderr=stderr_fh,
        )

        cdp = None
        try:
            # 1. Direct HTTP 200 + Content-Type check on image endpoint
            with urllib.request.urlopen(
                f"http://127.0.0.1:{http_port}/assets/img/jinnytty-profile.jpg", timeout=5
            ) as resp:
                self.assertEqual(resp.status, 200)
                ctype = resp.headers.get("Content-Type", "")
                self.assertTrue(
                    ctype.startswith("image/jpeg"),
                    f"Expected image/jpeg Content-Type, got {ctype!r}",
                )

            # 2. Connect to Chromium CDP
            ws_url = None
            deadline = time.monotonic() + 15.0
            while time.monotonic() < deadline:
                try:
                    with urllib.request.urlopen(f"http://127.0.0.1:{cdp_port}/json", timeout=2) as r:
                        targets = json.loads(r.read().decode("utf-8"))
                        page = next((t for t in targets if t.get("type") == "page"), None)
                        if page and page.get("webSocketDebuggerUrl"):
                            ws_url = page["webSocketDebuggerUrl"]
                            break
                except Exception:
                    time.sleep(0.2)
            if ws_url is None:
                stderr_fh.flush()
                err_tail = stderr_log.read_text(encoding="utf-8", errors="replace")[-1200:]
                self.fail(f"Failed to connect to Headless Chromium CDP ({chromium}): {err_tail}")

            cdp = MinimalCDPClient(ws_url)
            cdp.send("Page.enable")
            cdp.send("Runtime.enable")
            cdp.send("Network.enable")
            cdp.send(
                "Emulation.setDeviceMetricsOverride",
                {"width": 1280, "height": 900, "deviceScaleFactor": 1, "mobile": False},
            )

            cdp.send("Page.navigate", {"url": f"http://127.0.0.1:{http_port}/index.html"})
            cdp.wait_for(
                "document.readyState === 'complete' && typeof window.htmx === 'object' "
                "&& document.getElementById('creator-profile-picture')?.complete === true"
            )

            # 3. Verify CDP network response for profile image, zero failures, zero external requests
            img_responses = [
                e.get("params", {}).get("response", {})
                for e in cdp.events
                if e.get("method") == "Network.responseReceived"
                and e.get("params", {}).get("response", {}).get("url", "").endswith("/assets/img/jinnytty-profile.jpg")
            ]
            self.assertGreaterEqual(len(img_responses), 1, "CDP did not record network response for profile image")
            self.assertEqual(img_responses[0].get("status"), 200)
            self.assertEqual(img_responses[0].get("mimeType"), "image/jpeg")

            failed_loads = [e for e in cdp.events if e.get("method") == "Network.loadingFailed"]
            self.assertEqual(failed_loads, [], f"Network loading failures: {failed_loads}")

            # 4. DOM decode, styling & filter isolation assertions
            pfp_state = cdp.eval_js(
                """(() => {
                    const img = document.getElementById('creator-profile-picture');
                    if (!img) return null;
                    const cs = getComputedStyle(img);
                    const pcs = getComputedStyle(img.parentElement);
                    const rect = img.getBoundingClientRect();
                    return {
                        complete: img.complete,
                        naturalWidth: img.naturalWidth,
                        naturalHeight: img.naturalHeight,
                        currentSrc: img.currentSrc,
                        objectFit: cs.objectFit,
                        visibility: cs.visibility,
                        opacity: cs.opacity,
                        filter: cs.filter,
                        parentFilter: pcs.filter,
                        borderTopLeftRadius: parseFloat(cs.borderTopLeftRadius),
                        width: rect.width,
                        height: rect.height
                    };
                })()"""
            )
            self.assertIsNotNone(pfp_state, "#creator-profile-picture missing in DOM")
            self.assertTrue(pfp_state["complete"])
            self.assertEqual(pfp_state["naturalWidth"], 900)
            self.assertEqual(pfp_state["naturalHeight"], 900)
            self.assertTrue(pfp_state["currentSrc"].endswith("/assets/img/jinnytty-profile.jpg"))
            self.assertEqual(pfp_state["objectFit"], "cover")
            self.assertEqual(pfp_state["visibility"], "visible")
            self.assertEqual(pfp_state["opacity"], "1")
            self.assertEqual(pfp_state["filter"], "none")
            self.assertEqual(pfp_state["parentFilter"], "none")
            self.assertGreaterEqual(pfp_state["borderTopLeftRadius"], 40.0)
            self.assertGreaterEqual(pfp_state["width"], 90.0)
            self.assertLessEqual(abs(pfp_state["width"] - pfp_state["height"]), 1.0)

            # 5. Canvas pixel-readback check (proves real decoded non-blank image pixels)
            pixel_stats = cdp.eval_js(
                """(() => {
                    const img = document.getElementById('creator-profile-picture');
                    const c = document.createElement('canvas');
                    c.width = 64; c.height = 64;
                    const ctx = c.getContext('2d');
                    ctx.drawImage(img, 0, 0, 64, 64);
                    const d = ctx.getImageData(0, 0, 64, 64).data;
                    let minAlpha = 255, rMin = 255, rMax = 0, gMin = 255, gMax = 0, bMin = 255, bMax = 0;
                    for (let i = 0; i < d.length; i += 4) {
                        if (d[i+3] < minAlpha) minAlpha = d[i+3];
                        if (d[i] < rMin) rMin = d[i]; if (d[i] > rMax) rMax = d[i];
                        if (d[i+1] < gMin) gMin = d[i+1]; if (d[i+1] > gMax) gMax = d[i+1];
                        if (d[i+2] < bMin) bMin = d[i+2]; if (d[i+2] > bMax) bMax = d[i+2];
                    }
                    return { minAlpha, rSpan: rMax - rMin, gSpan: gMax - gMin, bSpan: bMax - bMin };
                })()"""
            )
            self.assertGreaterEqual(pixel_stats["minAlpha"], 250)
            self.assertGreater(pixel_stats["rSpan"], 40)
            self.assertGreater(pixel_stats["gSpan"], 40)
            self.assertGreater(pixel_stats["bSpan"], 40)

            # 6. Mobile responsive viewport check (375x812)
            cdp.send(
                "Emulation.setDeviceMetricsOverride",
                {"width": 375, "height": 812, "deviceScaleFactor": 2, "mobile": True},
            )
            mobile_state = cdp.eval_js(
                """(() => {
                    const img = document.getElementById('creator-profile-picture');
                    const rect = img.getBoundingClientRect();
                    return {
                        width: rect.width,
                        height: rect.height,
                        scrollWidth: document.documentElement.scrollWidth
                    };
                })()"""
            )
            self.assertGreaterEqual(mobile_state["width"], 76.0)
            self.assertLessEqual(abs(mobile_state["width"] - mobile_state["height"]), 1.0)
            self.assertLessEqual(mobile_state["scrollWidth"], 375)

            # 7. Switch back to desktop and assert persistence across HTMX tab swaps
            cdp.send(
                "Emulation.setDeviceMetricsOverride",
                {"width": 1280, "height": 900, "deviceScaleFactor": 1, "mobile": False},
            )
            for nav_id, view in (
                ("nav-videos", "videos-hub"),
                ("nav-about", "about"),
                ("nav-press", "press-kit"),
            ):
                cdp.eval_js(f"document.getElementById('{nav_id}').click()")
                cdp.wait_for(f"document.querySelector('#portfolio-stage [data-view=\"{view}\"]') !== null")
                persisted = cdp.eval_js(
                    "(() => { const i = document.getElementById('creator-profile-picture'); return i && i.complete && i.naturalWidth === 900; })()"
                )
                self.assertTrue(persisted, f"Profile picture lost after HTMX swap to {view}")

            exceptions = [e for e in cdp.events if e.get("method") == "Runtime.exceptionThrown"]
            self.assertEqual(exceptions, [], f"Browser JS exceptions encountered: {exceptions}")

            external_requests = []
            for ev in cdp.events:
                if ev.get("method") == "Network.requestWillBeSent":
                    url = ev.get("params", {}).get("request", {}).get("url", "")
                    if url.startswith(("http://", "https://")) and not url.startswith(f"http://127.0.0.1:{http_port}"):
                        external_requests.append(url)
            self.assertEqual(external_requests, [], f"Forbidden external requests: {external_requests}")
        finally:
            if cdp is not None:
                cdp.close()
            chrome_proc.terminate()
            try:
                chrome_proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                chrome_proc.kill()
            httpd.shutdown()
            httpd.server_close()
            stderr_fh.close()
            shutil.rmtree(user_data_dir, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
