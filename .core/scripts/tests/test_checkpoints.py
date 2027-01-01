import unittest
import checkpoints


class Checkpoints(unittest.TestCase):
    def test_all_missing(self):
        self.assertEqual(checkpoints.report(30, 10)["pending"], [10, 20, 30])
        self.assertEqual(checkpoints.report(31, 10, [10, 30])["pending"], [20])
        self.assertEqual(checkpoints.report(10, 10, [10])["next_checkpoint"], 20)

    def test_early_updates(self):
        result = checkpoints.report(24, 10, [10, 20, 24])
        self.assertEqual(result["next_checkpoint"], 30)
        self.assertEqual(result["last_completed"], 20)

    def test_configuration(self):
        self.assertEqual(checkpoints.report(11, 5, [5])["pending"], [10])
        for value in (0, -1, True, 1.5, "10"):
            with self.assertRaises(ValueError):
                checkpoints.report(11, value)

    def test_future_mark(self):
        with self.assertRaises(ValueError):
            checkpoints.report(9, 10, [10])
