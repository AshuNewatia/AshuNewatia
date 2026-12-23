import importlib.util
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("telemetry", ROOT / "scripts/update_analytics.py")
telemetry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(telemetry)


class TelemetryTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 11, 7, 12, tzinfo=timezone.utc)
        self.days = [
            {"date": (self.now.date() - timedelta(days=364-i)).isoformat(), "count": 0, "level": 0}
            for i in range(365)
        ]
        self.user = {"login": "AshuNewatia", "followers": 4}

    def test_summary_counts_days_and_excludes_forks(self):
        for day in self.days[-3:-1]:
            day.update(count=2, level=1)
        repos = [
            {"fork": False, "stargazers_count": 3},
            {"fork": True, "stargazers_count": 100},
        ]
        result = telemetry.summarize(self.user, repos, self.days, self.now, "test API")
        self.assertEqual(result["contributions"], 4)
        self.assertEqual(result["active_days"], 2)
        self.assertEqual(result["stars"], 3)
        self.assertEqual(result["original_repositories"], 1)

    def test_missing_day_fails_closed(self):
        with self.assertRaisesRegex(RuntimeError, "Incomplete contribution calendar"):
            telemetry.summarize(self.user, [], self.days[1:], self.now, "test API")

    def test_invalid_counts_are_rejected(self):
        self.days[0]["count"] = -1
        with self.assertRaisesRegex(RuntimeError, "Invalid contribution data"):
            telemetry.summarize(self.user, [], self.days, self.now, "test API")

    def test_markdown_contains_exact_markers(self):
        data = telemetry.summarize(self.user, [], self.days, self.now, "test API")
        rendered = telemetry.markdown(data)
        self.assertEqual(rendered.count(telemetry.START), 1)
        self.assertEqual(rendered.count(telemetry.END), 1)
        self.assertIn("0** contributions", rendered)


if __name__ == "__main__":
    unittest.main()
