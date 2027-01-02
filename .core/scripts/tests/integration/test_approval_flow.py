import fixtures
import records
import codes
import approval_events
import approval_evidence
import permission_check
from test_proposals import STAMP


class ApprovalFlow(fixtures.Case):
    def test_01(self):
        p, a, e = self.hybrid()
        self.seed()
        index, policy = records.read_records()
        args = (index, dict(PROPOSAL=[p], APPROVAL_EVENT=[e]), policy["profile_status"],
                a["uid"], "1", "ADD", "src/fixture.c")
        scope = dict(session=self.session["uid"], device=self.device["uid"], at=STAMP)
        self.assertEqual(permission_check.check(*args, **scope), "UNVERIFIED")
        live = approval_evidence.observe(p, a, session_uid=scope["session"],
                                         device_uid=scope["device"], user_message=a["evidence"])
        self.assertEqual(permission_check.check(*args, observation=live, **scope), "ALLOW")
        done = approval_events.append(p, a, [e], "PERFORMED", "1", "ok", STAMP)
        args[1]["APPROVAL_EVENT"].append(done)
        self.assertEqual(permission_check.check(*args, observation=live, **scope), "INACTIVE")

    def test_02(self):
        self.hybrid()
        self.extra.pop()
        self.seed()
        for read in (self.load, codes.load):
            with self.assertRaisesRegex(ValueError, "missing or unrelated"):
                read()

    def test_03(self):
        p, a, e = self.hybrid()
        p["resources"][0]["resource"] = "different.c"
        self.seed()
        with self.assertRaisesRegex(ValueError, "does not match"):
            self.load()

    def test_04(self):
        p, a, e = self.hybrid()
        revoked = approval_events.append(p, a, [e], "REVOKED", "", "stop", STAMP)
        self.seed()
        path = ".context/events/approvals/" + revoked["uid"] + ".yaml"
        import proposals
        with self.assertRaises(ValueError):
            approval_events.record_event(p, a, revoked, path, "wrong")
        approval_events.record_event(p, a, revoked, path, proposals.digest(revoked))
        _, report = records.read_records()
        self.assertEqual(report["assessment"][0][self.sub["uid"]]["approvals"][a["uid"]], "REVOKED")
        with self.assertRaises(ValueError):
            approval_events.append(p, a, [e, revoked], "PERFORMED", "1", "late", STAMP)
