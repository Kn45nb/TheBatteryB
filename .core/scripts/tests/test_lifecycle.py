from copy import deepcopy
import unittest
import lifecycle
import test_approvals
import test_verification


class LifecycleTests(unittest.TestCase):
    def setUp(self):
        self.life = dict(status="ACTIVE", phase="VERIFICATION", revision="r1", reason="",
                         resume_condition="", criteria_met=True, handoff="handoff", conflicts=[],
                         required_subtask_uids=["sub"], approval_uids=["a"], verification_uids=["v"],
                         invalidated_uids=[])
        self.row = dict(uid="work", lifecycle=self.life, depends_on=["dep"])
        self.index = {"work": self.row, "a": test_approvals.sample(), "v": test_verification.sample(),
                      "sub": {"lifecycle": {"status": "COMPLETED"}},
                      "dep": {"lifecycle": {"status": "COMPLETED"}}}

    def check(self):
        return lifecycle.blockers(self.row, self.index)

    def test_independent(self):
        before = deepcopy(self.index)
        for status in ("PAUSED", "BLOCKED"):
            self.life.update(status=status, action="UPDATE", reason="wait", resume_condition="ready")
            lifecycle.transition(before["work"]["lifecycle"], self.life)
            self.assertEqual(self.life["phase"], "VERIFICATION")
            self.assertEqual(self.index["a"], before["a"])
            self.assertEqual(self.index["v"], before["v"])

    def test_pause_block(self):
        for status in ("PAUSED", "BLOCKED"):
            row = dict(self.life, action="UPDATE", status=status, reason="wait", resume_condition="ready")
            for change in (dict(reason=""), dict(resume_condition=""), dict(phase="DESIGN")):
                with self.assertRaises(ValueError):
                    lifecycle.transition(self.life, dict(row, **change))

    def test_close(self):
        self.assertFalse(self.check())
        for key, value in (("criteria_met", False), ("handoff", ""), ("conflicts", ["open"]),
                           ("approval_uids", []), ("verification_uids", []), ("invalidated_uids", ["v"])):
            old = self.life[key]
            self.life[key] = value
            self.assertTrue(self.check())
            self.life[key] = old
        for uid in ("dep", "sub"):
            self.index[uid]["lifecycle"]["status"] = "PAUSED"
            self.assertTrue(self.check())

    def test_reopen(self):
        old = dict(self.life, status="COMPLETED")
        with self.assertRaises(ValueError):
            lifecycle.transition(old, dict(self.life, action="REOPEN", reason="change"))
        self.life.update(action="REOPEN", reason="change", revision="r2")
        lifecycle.transition(old, self.life)
        self.assertIn("verification", self.check())
        self.assertIn("approval", self.check())

    def test_new_revision_requires_fresh_proof(self):
        self.life.update(revision="r2", invalidated_uids=["v"])
        self.assertIn("verification", self.check())
        self.index["a2"] = dict(self.index["a"], revision="r2")
        self.index["v2"] = dict(self.index["v"], revision="r2")
        self.life.update(approval_uids=["a", "a2"], verification_uids=["v", "v2"])
        self.assertFalse(self.check())

    def test_broken_chains(self):
        with self.assertRaises(ValueError):
            lifecycle.chains([dict(scope_uid="s", uid="a", previous_uid="b")], "scope_uid")

    def test_unverified_does_not_close(self):
        from test_proposals import example
        self.index["a"] = example()[1]
        self.assertIn("approval", self.check())
