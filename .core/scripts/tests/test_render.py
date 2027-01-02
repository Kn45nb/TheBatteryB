import unittest
from reports.render import render


class Render(unittest.TestCase):
    def test_open_work(self):
        data = dict(work=[("A", "COMPLETED", "CLOSURE"), ("B", "ACTIVE", "TEST"),
                          ("C", "UNTRACKED", "UNTRACKED")])
        self.assertEqual(render("BACKLOG", data), "- B · ACTIVE / TEST")
        self.assertIn("1/2", render("PROGRESS", data))
        self.assertIn("C", render("TASKS", data))

    def test_empty(self):
        self.assertIn("Chưa có", render("APPROVALS", dict(work=[], approvals=[])))
        with self.assertRaises(ValueError):
            render("OTHER", dict(work=[]))
