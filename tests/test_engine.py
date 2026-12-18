import unittest
from container_image_inventory.engine import analyze
from container_image_inventory.reporting import render_html


class ImageTests(unittest.TestCase):
    def test_floating(self):
        r=analyze({"services":[{"name":"x","image":"registry.test:5000/a:latest","owner":"ops"}]})
        self.assertEqual(r["rows"][0]["image"],"registry.test:5000/a")
        self.assertIn("floating",r["rows"][0]["flags"])
    def test_bad_digest(self):
        with self.assertRaises(ValueError):analyze({"services":[{"name":"x","image":"a@sha256:bad"}]})
