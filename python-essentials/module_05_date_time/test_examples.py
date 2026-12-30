import unittest
from datetime import datetime, timezone

from module_05_date_time.examples import to_offset


class DateTimeTests(unittest.TestCase):
    def test_offset_conversion_preserves_instant(self):
        instant = datetime(2026, 1, 1, 2, 0, tzinfo=timezone.utc)
        converted = to_offset(instant, -4)
        # Conversion crosses the date boundary but represents the same instant.
        self.assertEqual(converted.isoformat(), "2025-12-31T22:00:00-04:00")
        self.assertEqual(converted, instant)

    def test_naive_datetime_is_rejected(self):
        with self.assertRaises(ValueError):
            to_offset(datetime(2026, 1, 1), -4)
