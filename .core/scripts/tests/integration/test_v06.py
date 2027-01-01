import approvals
import fixtures
import lifecycle
import records
import verification


class V06(fixtures.Case):
    def test_01(self):
        self.clone(self.sub, "SUB-002")["parent_uid"] = self.sub["uid"]
        self.seed()
        with self.assertRaisesRegex(ValueError, "parent"):
            self.load()

    def test_02(self):
        self.session["parent_uid"] = self.project["uid"]
        self.seed()
        with self.assertRaisesRegex(ValueError, "parent"):
            self.load()

    def test_03(self):
        self.session["device_uid"] = self.other["uid"]
        self.seed()
        with self.assertRaisesRegex(ValueError, "not assigned"):
            self.load()

    def check_decision(self, overrides, **changes):
        row = self.approval(**changes)
        self.seed()
        entry = self.load()[row["uid"]]
        request = dict(subject=self.task["uid"], device=self.device["uid"], operation="UPDATE",
                       resource="src/a.c", proposal="design", revision="r1", at="2025-01-02T00:00:00Z")
        self.assertTrue(approvals.covers(entry, **request))
        self.assertFalse(approvals.covers(entry, **{**request, **overrides}))
        return entry

    def test_04(self):
        end = "2025-01-03T00:00:00Z"
        a = self.check_decision({"at": end}, expires_at=end)
        self.assertEqual(approvals.effective(a, end), "EXPIRED")

    def test_05(self):
        stop = "2025-01-03T00:00:00Z"
        a = self.check_decision({"at": stop}, revoked_at=stop, updated_at=stop,
                                status="REVOKED", reason="withdrawn")
        self.assertEqual(approvals.effective(a, stop), "REVOKED")

    def test_06(self):
        self.check_decision({"device": self.other["uid"]})

    def test_07(self):
        self.check_decision({"resource": "src/b.c"})

    def test_08(self):
        self.check_decision({"proposal": "implementation"})

    def test_09(self):
        v = self.linked("VERIFICATION", "VER-001", self.task, status="PASSED", revision="r0",
                        method="UNIT", expected="ok", actual="ok", evidence="fixture",
                        checked_at=fixtures.STAMP, invalidated=False)
        self.track(self.task, verification_uids=[v["uid"]])
        self.seed()
        index = self.load()
        self.assertTrue(verification.applicable(index[v["uid"]], self.task["uid"], "r0"))
        self.assertIn("verification", lifecycle.blockers(self.task, index))

    def test_10(self):
        self.track(self.task, status="COMPLETED", required_subtask_uids=[self.sub["uid"]])
        self.seed()
        with self.assertRaisesRegex(ValueError, "completion blocked.*subtask.*approval.*verification"):
            self.load()

    def test_11(self):
        self.track(self.task, status="COMPLETED", phase="CLOSURE")
        previous = self.extra[-1][1]
        current = dict(self.task["lifecycle"], status="ACTIVE", phase="DESIGN",
                       revision="r2", reason="changed requirement")
        self.task["lifecycle"] = current
        self.auxiliary("events/lifecycle", "LIFECYCLE_EVENT", self.task,
                       previous_uid=previous["uid"], device_uid=self.device["uid"],
                       action="REOPEN", status="ACTIVE", phase="DESIGN", revision="r2",
                       reason=current["reason"], resume_condition="", invalidated_uids=[])
        self.seed()
        index = self.load()
        self.assertIn("approval", lifecycle.blockers(self.task, index))
        self.assertIn("verification", lifecycle.blockers(self.task, index))
        self.assertEqual(len(list((records.CONTEXT / "events/lifecycle").glob("*.yaml"))), 2)

    def test_12(self):
        self.track(self.task, status="SELF_APPROVED")
        self.seed()
        with self.assertRaisesRegex(ValueError, "lifecycle value"):
            self.load()
