import json
import subprocess
import sys
import unittest
from pathlib import Path
from container_image_inventory.engine import analyze


class OfflineReportTest(unittest.TestCase):
    def test_metric_counts_expected_records(self):
        result = analyze({"services":[{"name":"a","image":"redis:7"},{"name":"b","image":"redis:8"},{"name":"c","image":"alpine:3"}]})
        self.assertEqual(result["metrics"]["unpinned_images"], 2)

    def test_cli_report_contains_new_metric(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run([sys.executable, str(root / "app.py"), str(root / "examples/sample.json")],
                                cwd=root, capture_output=True, text=True, check=True)
        self.assertIn("unpinned_images", json.loads(result.stdout)["metrics"])
