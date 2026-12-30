import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Tests(unittest.TestCase):
    def run_file(self, data, expected, ext="csv", options=()):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / ("sample input." + ext)
            path.write_text(data, encoding="utf8")
            out = Path(tmp) / "outputs"
            result = subprocess.run(
                [sys.executable, str(ROOT / "check.py"), *options, str(path)],
                check=False,
                capture_output=True,
                text=True,
                env={**os.environ, "GITHUB_OUTPUT": str(out)},
            )
            if "62000" in data:
                self.assertIn("potential surplus 12000.00", result.stdout)
            self.assertEqual(
                result.returncode, int(bool(expected)), result.stdout + result.stderr
            )
            self.assertEqual(out.read_text().strip(), f"errors={expected}")

    def test_valid(self):
        self.run_file((ROOT / "tests/sample.csv").read_text(), 0)

    def test_empty(self):
        self.run_file("", 1)

    def test_date(self):
        self.run_file(
            "sale_date,judgment,opening_bid,sale_price\n2026-02-29,3,2,", 1, options=[]
        )

    def test_bid(self):
        self.run_file(
            "sale_date,judgment,opening_bid,sale_price\n2024-02-29,2,3,", 1, options=[]
        )

    def test_price(self):
        self.run_file(
            "sale_date,judgment,opening_bid,sale_price\n2026-01-02,3,2,-1",
            1,
            options=[],
        )

    def test_fallback(self):
        self.run_file(
            "sale_date,judgment,opening_bid,sale_price\n2026-01-01,3,2,", 0, options=[]
        )

    def test_columns(self):
        self.run_file("sale_date,bid\n1,2", 1, options=[])
