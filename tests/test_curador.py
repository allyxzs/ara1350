import json
import os
import re
import sys
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from curador_danca.core import curate, score_item, validate_item, DanceError, era_note
from curador_danca.demo import run_demo, DEMO
from curador_danca.grafico import chart_svg
from curador_danca.server import Handler, PORT
from curador_danca.web import DICTIONARIES, page_html

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):
    def test_demo_programme_chronological_within_budget(self):
        r = run_demo()
        years = [it["year"] for it in r["programme"]]
        self.assertEqual(years, sorted(years))
        self.assertLessEqual(r["programmeMinutes"], r["targetMinutes"])
        self.assertEqual(r["archiveSize"], 8)
        self.assertIn("D01", r["preservation"]["urgent"])
        self.assertTrue(any("rights" in g for g in r["gaps"]))

    def test_only_cleared_rights_excludes_uncleared(self):
        r = curate({**DEMO, "onlyClearedRights": True})
        self.assertTrue(all(it["rights"] == "cleared" for it in r["programme"]))

    def test_score_breakdown_sums_and_bounds(self):
        item = validate_item(DEMO["items"][0], 0)
        score, parts = score_item(item)
        self.assertAlmostEqual(score, sum(parts.values()), places=1)
        self.assertTrue(0 <= score <= 100)
        self.assertEqual(parts["rights"], 0)  # unknown rights

    def test_validation_errors(self):
        with self.assertRaises(DanceError):
            curate({"items": []})
        with self.assertRaises(DanceError):
            curate([{"id": "x", "title": "t", "style": "ballet", "rights": "maybe"}])
        with self.assertRaises(DanceError):  # duplicate ids
            curate([DEMO["items"][0], DEMO["items"][0]])
        with self.assertRaises(DanceError):
            curate([{**DEMO["items"][0], "condition": 140}])

    def test_era_notes_and_determinism(self):
        self.assertIn("oral history", era_note(1938))
        self.assertEqual(run_demo(), run_demo())
        self.assertEqual(chart_svg(), chart_svg())
        self.assertTrue(chart_svg().startswith("<svg"))


class TestI18n(unittest.TestCase):
    def test_dictionaries_same_keys_nonempty(self):
        en = sorted(DICTIONARIES["en"])
        self.assertEqual(sorted(DICTIONARIES["pt"]), en)
        self.assertEqual(sorted(DICTIONARIES["es"]), en)
        for lang in DICTIONARIES.values():
            self.assertTrue(all(v.strip() for v in lang.values()))

    def test_html_selector_default_localstorage_no_cdn(self):
        html = page_html()
        m = re.search(r'<script id="i18n-data" type="application/json">(.*?)</script>', html, re.S)
        data = json.loads(m.group(1))
        self.assertEqual(sorted(data), ["en", "es", "pt"])
        self.assertEqual(sorted(data["pt"]), sorted(data["en"]))
        self.assertEqual(sorted(data["es"]), sorted(data["en"]))
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', html)
        self.assertIn('localStorage.getItem("ara1350-lang") || "en"', html)
        self.assertIn('localStorage.setItem("ara1350-lang"', html)
        self.assertIn('<html lang="en">', html)
        self.assertIsNone(re.search(r"https?://(?!127\.0\.0\.1)", html))

    def test_readmes_exist_link_and_document(self):
        files = ["README.md", "README.pt-BR.md", "README.es.md"]
        for f in files:
            text = open(os.path.join(ROOT, f), encoding="utf-8").read()
            for other in files:
                if other != f:
                    self.assertIn(other, text[:1200], f"{f} -> {other}")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:13500", text)


class TestServer(unittest.TestCase):
    def test_health_demo_curate_404(self):
        self.assertEqual(PORT, 13500)
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_address[1]}"
        try:
            health = json.load(urllib.request.urlopen(base + "/api/health"))
            self.assertEqual(health, {"ok": True, "agente": "ara1350", "porta": 13500})
            demo = json.load(urllib.request.urlopen(base + "/api/demo"))
            self.assertEqual(demo["archiveSize"], 8)
            req = urllib.request.Request(base + "/api/curate", method="POST",
                                         data=json.dumps(DEMO).encode(),
                                         headers={"content-type": "application/json"})
            self.assertEqual(json.load(urllib.request.urlopen(req))["programmeMinutes"], 65.0)
            with self.assertRaises(urllib.error.HTTPError) as ctx:
                urllib.request.urlopen(base + "/nope")
            self.assertEqual(ctx.exception.code, 404)
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()
