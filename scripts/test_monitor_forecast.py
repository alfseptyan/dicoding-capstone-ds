import csv
import json
import unittest
from datetime import date
from pathlib import Path

from monitor_forecast import evaluate

BASE = Path(__file__).resolve().parents[1] / "data" / "monitoring_demo"


class ForecastTests(unittest.TestCase):
    def setUp(self):
        self.snapshot = json.loads((BASE / "forecast.json").read_text())
        with (BASE / "actual.csv").open() as f:
            self.rows = list(csv.DictReader(f))

    def run_case(self):
        return evaluate(self.snapshot, self.rows, date(2026, 11, 9))

    def test_units(self):
        result = self.run_case()
        self.assertEqual(result["scored"], 4)
        self.assertEqual(result["metrics"]["gram"]["wape_pct"], 10)
        self.assertEqual(result["metrics"]["gram"]["bias_pct"], 0)
        self.assertIsNone(result["metrics"]["piece"]["wape_pct"])
        self.assertEqual(result["metrics"]["milliliter"]["mae"], 70)

    def test_missing_day(self):
        self.rows.pop(0)
        self.assertEqual(self.run_case()["scored"], 3)

    def test_duplicate(self):
        self.rows.append(self.rows[0])
        self.assertRaises(ValueError, self.run_case)

    def test_unit(self):
        self.rows[0]["unit"] = "pcs"
        self.assertRaises(ValueError, self.run_case)

    def test_tenant(self):
        self.rows[0]["tenant_id"] = "another"
        self.assertRaises(ValueError, self.run_case)

    def test_no_leakage(self):
        self.snapshot["captured_at"] = "2026-11-01T18:00:00Z"
        self.assertRaises(ValueError, self.run_case)

    def test_incomplete_period(self):
        self.assertRaises(ValueError, evaluate, self.snapshot, self.rows, date(2026, 11, 8))

    def test_invalid_quantity(self):
        self.rows[0]["actual"] = "nan"
        self.assertRaises(ValueError, self.run_case)

