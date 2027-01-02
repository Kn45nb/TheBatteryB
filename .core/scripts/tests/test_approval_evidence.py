import unittest
import approval_evidence as ev
from test_proposals import example


class Evidence(unittest.TestCase):
    def test_untrusted(self):
        p, a, _ = example()
        for source in ("USER_CONFIRMATION", "CONVERSATION", "HISTORICAL_IMPORT", "EXTERNAL_AUTHORITY"):
            self.assertEqual(ev.classify(p, dict(a, source=source)), "UNVERIFIED")
        self.assertEqual(ev.classify(p, dict(a, verified=True)), "INVALID")
        self.assertEqual(ev.classify(p, a, conflict=True), "CONFLICT")

    def test_message(self):
        p, a, _ = example()
        with self.assertRaises(ValueError):
            ev.observe(p, a, session_uid=p["session_uid"], device_uid=p["device_uid"],
                       user_message="Chỉ thảo luận")
