import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pageviews as analysis  # noqa: E402


class AnalysisTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = analysis.load()
        cls.clean = analysis.clean(cls.raw)

    def test_the_cleaning_keeps_the_expected_number_of_days(self):
        self.assertEqual(len(self.raw), 1304)
        self.assertEqual(len(self.clean), 1238)

    def test_description_covers_the_whole_period(self):
        stats = analysis.describe(self.clean)
        self.assertEqual(stats["first_day"], "2016-05-19")
        self.assertEqual(stats["last_day"], "2019-12-03")

    def test_median_is_not_above_the_maximum(self):
        stats = analysis.describe(self.clean)
        self.assertLessEqual(stats["median"], stats["max"])
        self.assertGreaterEqual(stats["min"], 0)

    def test_monthly_mean_has_one_point_per_month(self):
        monthly = analysis.monthly_mean(self.clean)
        self.assertEqual(len(monthly), 44)

    def test_two_conclusions_are_produced(self):
        lines = analysis.conclusions(self.clean)
        self.assertEqual(len(lines), 2)
        for line in lines:
            self.assertGreater(len(line), 40)

    def test_plots_are_written(self):
        trend = analysis.plot_trend(self.clean, Path("/tmp/trend_test.png"))
        distribution = analysis.plot_distribution(self.clean, Path("/tmp/distribution_test.png"))
        self.assertTrue(trend.exists() and trend.stat().st_size > 1000)
        self.assertTrue(distribution.exists() and distribution.stat().st_size > 1000)


if __name__ == "__main__":
    unittest.main()
