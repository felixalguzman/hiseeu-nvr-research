import unittest
from pathlib import Path

from coverage_report import coverage, read_intervals


class CoverageTests(unittest.TestCase):
    def test_example(self):
        path = Path(__file__).resolve().parents[1] / "examples" / "intervals.csv"
        report = coverage(read_intervals(path), 0, 300)
        self.assertEqual(report["covered_seconds"], 210)
        self.assertEqual(report["gaps_at_least_60s"], 1)

    def test_clipping_tolerance_and_duplicates(self):
        intervals = [(-10, 10), (11, 25), (11, 25), (30, 40)]
        self.assertEqual(coverage(intervals, 0, 20)["covered_seconds"], 20)
        self.assertEqual(coverage(intervals, 0, 20, 0)["covered_seconds"], 19)

    def test_empty_and_edges(self):
        self.assertEqual(coverage([], 0, 300)["largest_gap_seconds"], 300)
        self.assertEqual(coverage([(10, 20)], 0, 30)["gaps"], 2)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            coverage([(10, 9)], 0, 20)
        with self.assertRaises(ValueError):
            coverage([], 10, 10)
