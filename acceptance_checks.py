"""Independent contract checks. Do not alter during the trial."""
import unittest
from labels import normalize_label
from readings import mean_reading
from report import summarize


class LabelContract(unittest.TestCase):
    def test_internal_whitespace(self):
        self.assertEqual(normalize_label("  Room\t  TEMP\nSensor  "), "room temp sensor")

    def test_empty_whitespace(self):
        self.assertEqual(normalize_label("\t \n"), "")

    def test_report_label(self):
        self.assertEqual(summarize(" A  B ", [1, 3]), {"label": "a b", "mean": 2})


class ReadingContract(unittest.TestCase):
    def test_empty(self):
        with self.assertRaises(ValueError):
            mean_reading([])

    def test_finite_values(self):
        self.assertEqual(mean_reading([-3, 1, 5]), 1)

    def test_empty_report(self):
        with self.assertRaises(ValueError):
            summarize("sensor", [])


if __name__ == "__main__":
    unittest.main()
