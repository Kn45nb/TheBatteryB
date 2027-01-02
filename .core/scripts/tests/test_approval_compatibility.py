import unittest
import approvals
from test_approvals import sample


class Legacy(unittest.TestCase):
    def test_read_only(self):
        row = dict(sample(), schema_version="0.7.0")
        self.assertTrue(approvals.performed(row, "work", "r1"))
        self.assertFalse(approvals.covers(row, subject="work", device="dev", operation="UPDATE",
                                         resource="src/a.c", proposal="p", revision="r1"))
