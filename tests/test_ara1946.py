import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from amazon_explorer.core import explore, demo_input, chart_data, CATALOG
from amazon_explorer.grafico import grafico_svg
from amazon_explorer.web import PAGE
from amazon_explorer.server import make_server

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_fruit_march(self):
        r = explore(**demo_input())
        self.assertEqual(r["in_season_count"], 5)
        self.assertEqual(len(r["finds"]), 5)
        self.assertTrue(all(f["in_season"] for f in r["finds"]))
        self.assertIn("perishable", r["warnings"])  # fresh acai: 1 day

    def test_peak_month_and_chart(self):
        r = explore("all", 3, 12)
        self.assertEqual(r["peak_month"], 1)
        self.assertEqual(chart_data()[2]["value"], 9)
        self.assertEqual(len(CATALOG), 12)

    def test_fish_defeso_warning(self):
        r = explore("fish", 7, 5)
        self.assertIn("check_defeso", r["warnings"])
        self.assertTrue(all(f["category"] == "fish" for f in r["finds"]))

    def test_off_season_ranked_last(self):
        r = explore("fruit", 6, 6)
        self.assertIn("off_season", r["warnings"])
        self.assertFalse(r["finds"][-1]["in_season"])

    def test_validation(self):
        for bad in [("meat", 3, 5), ("fruit", 13, 5), ("fruit", 3, 0)]:
            with self.assertRaises(ValueError):
                explore(*bad)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("Mar", grafico_svg())


class I18nTest(unittest.TestCase):
    def test_page_parity_selector_localstorage(self):
        raw = PAGE.split("var I18N=")[1].split(";\nvar FIELDS")[0]
        i18n = json.loads(raw)
        self.assertEqual(sorted(i18n), ["en", "es", "pt"])
        keys = sorted(i18n["en"])
        self.assertGreaterEqual(len(keys), 20)
        self.assertEqual(sorted(i18n["pt"]), keys)
        self.assertEqual(sorted(i18n["es"]), keys)
        self.assertIn("localStorage", PAGE)
        for lab in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(lab, PAGE)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)
            self.assertIn("assets/demo.gif", text)


class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server(0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, r.read().decode("utf-8")

    def test_health_demo_page(self):
        status, body = self.get("/api/health")
        self.assertEqual(status, 200)
        health = json.loads(body)
        self.assertTrue(health["ok"])
        self.assertEqual(health["agente"], "ara1946")
        _, demo = self.get("/api/demo")
        self.assertIn("finds", json.loads(demo))
        _, page = self.get("/")
        self.assertIn('data-lang="es"', page)

    def test_post_and_errors(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/explore",
            data=json.dumps(demo_input()).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            self.assertEqual(r.status, 200)
        bad = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/explore",
            data=b"{\"category\": \"meat\"}",
            headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(bad)
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
