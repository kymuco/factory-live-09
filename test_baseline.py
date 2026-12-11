import unittest
from labels import normalize_label
from readings import mean_reading
from report import summarize


class BaselineTests(unittest.TestCase):
    def test_label(self):
        self.assertEqual(normalize_label("  SENSOR  "), "sensor")

    def test_mean(self):
        self.assertEqual(mean_reading([1, 2, 3]), 2)

    def test_report(self):
        self.assertEqual(summarize(" A ", [2, 4]), {"label": "a", "mean": 3})


if __name__ == "__main__":
    unittest.main()
