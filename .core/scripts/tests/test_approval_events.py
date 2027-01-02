import unittest
import approval_events as ev
from test_proposals import example, STAMP


class Events(unittest.TestCase):
    def test_no_replay(self):
        p, a, e = example()
        for action, item in (("REVOKED", ""), ("COMPLETED", ""), ("PERFORMED", "1"), ("FAILED", "1")):
            end = ev.append(p, a, [e], action, item, "test", STAMP)
            with self.assertRaises(ValueError):
                ev.append(p, a, [e, end], "PERFORMED", "1", "test", STAMP)

    def test_incomplete(self):
        p, a, e = example()
        for chain in ([], [e, e], [dict(e, previous_uid=e["uid"])]):
            with self.assertRaises(ValueError):
                ev.replay(p, a, chain)

    def test_modified(self):
        p, a, e = example()
        with self.assertRaises(ValueError):
            ev.replay(p, dict(a, items=["2"]), [e])
