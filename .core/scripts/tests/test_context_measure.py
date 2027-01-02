import unittest
from context import measure


class Measure(unittest.TestCase):
    def test_small_budget(self):
        items = [{"n": i} for i in range(5)]
        self.assertEqual(measure.pages(items, 1), [[0], [1], [2], [3], [4]])
        self.assertEqual(measure.pages(items, 500), [list(range(5))])

    def test_zero(self):
        with self.assertRaises(ValueError):
            measure.pages(["a"], 0)
