import unittest
from context import resolver


class ContextResolver(unittest.TestCase):
    def test_invalidation(self):
        before = dict(git="a", scope=["work"], device="dev", sources=["revision"], status="VALID")
        self.assertFalse(resolver.stale(before, before.copy()))
        for k in before:
            self.assertTrue(resolver.stale(before, {**before, k: "changed"}))

    def test_invalid_bundle(self):
        with self.assertRaises(ValueError):
            resolver.check_schema({"grants_issued": True})

    def test_approval_expiry(self):
        from test_proposals import example
        import approval_events
        plan, decision, event = example()
        self.assertEqual(approval_events.status(plan, decision, [event], plan["expires_at"]), "EXPIRED")
