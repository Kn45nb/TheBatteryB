import unittest
from reports.regions import block, refresh


class Regions(unittest.TestCase):
    def test_preserve(self):
        for nl in ("\n", "\r\n"):
            text = "User  " + nl + block("QA", "old", nl) + nl + "Cuối"
            new = refresh(text, "QA", "new")
            self.assertEqual(new, "User  " + nl + block("QA", "new", nl) + nl + "Cuối")
            self.assertEqual(refresh(new, "QA", "new"), new)

    def test_conflict(self):
        b = block("QA", "old")
        for text in ("", b + b, b.replace("old", "manual"), b.replace("END", "STOP"),
                     b.replace("old", "old\n"), b.replace("QA", "TASKS")):
            with self.assertRaises(ValueError):
                refresh(text, "QA", "new")

    def test_generated(self):
        b = block("QA", "old")
        self.assertEqual(refresh(b, "QA", "new", generated=True), block("QA", "new"))
        with self.assertRaises(ValueError):
            refresh(b + "\nnotes", "QA", "new", generated=True)
