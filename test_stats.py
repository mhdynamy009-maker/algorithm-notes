import unittest
from stats_helper import mean, median, variance, std_dev, moving_average


class TestStatsHelper(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([10, 20, 30]), 20.0)
        with self.assertRaises(ValueError):
            mean([])

    def test_median(self):
        self.assertEqual(median([3, 1, 2]), 2.0)
        self.assertEqual(median([4, 1, 2, 3]), 2.5)
        with self.assertRaises(ValueError):
            median([])

    def test_variance_and_std_dev(self):
        data = [2, 4, 4, 4, 5, 5, 7, 9]
        self.assertAlmostEqual(variance(data, sample=False), 4.0)
        self.assertAlmostEqual(std_dev(data, sample=False), 2.0)
        with self.assertRaises(ValueError):
            variance([5], sample=True)

    def test_moving_average(self):
        self.assertEqual(moving_average([10, 20, 30, 40, 50], 3), [20.0, 30.0, 40.0])
        with self.assertRaises(ValueError):
            moving_average([1, 2], 3)
        with self.assertRaises(ValueError):
            moving_average([1, 2], 0)


if __name__ == "__main__":
    unittest.main()
