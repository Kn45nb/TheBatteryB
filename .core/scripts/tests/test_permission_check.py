import unittest
import approval_evidence
import permission_check
from test_proposals import example, STAMP


class Gate(unittest.TestCase):
    def setup_gate(self, **changes):
        p, a, e = example(**changes)
        self.p, self.a = p, a
        work = dict(uid=p["parent_uid"], project_uid=p["project_uid"], type="TASK", lifecycle=dict(status="ACTIVE", conflicts=[],
                    revision="r1", approval_uids=[a["uid"]]), assignment=dict(device_uids=[p["device_uid"]]),
                    resources=dict(owned=["src/"], shared=[], excluded=[], reference=[]))
        self.index = {a["uid"]: a, work["uid"]: work, p["session_uid"]: dict(type="SESSION",
                      parent_uid=work["uid"], device_uid=p["device_uid"])}
        self.aux = dict(PROPOSAL=[p], APPROVAL_EVENT=[e])
        self.profile = dict(project_uid=p["project_uid"], compatibility="CURRENT", effective=dict(sync="BASIC"),
                            requested=dict(autonomy="ASSISTED"))
        obs = approval_evidence.observe(p, a, session_uid=p["session_uid"], device_uid=p["device_uid"],
                                        user_message=a["evidence"])
        self.args = dict(session=p["session_uid"], device=p["device_uid"], observation=obs, at=STAMP,
                         item="1", operation="ADD", resource="src/fixture.c")
        return work

    def check(self, **changes):
        return permission_check.check(self.index, self.aux, self.profile, self.a["uid"],
                                      **{**self.args, **changes})

    def test_partial(self):
        self.setup_gate()
        self.assertEqual(self.check(), "ALLOW")
        for change in (dict(item="2", resource="src/fixture.h"), dict(operation="DELETE"),
                       dict(session="new"), dict(device="new"), dict(observation=None),
                       dict(resource="src/other.c"), dict(at=self.p["expires_at"])):
            self.assertNotEqual(self.check(**change), "ALLOW")

    def test_scope(self):
        work = self.setup_gate()
        work["resources"]["excluded"] = ["src/"]
        self.assertEqual(self.check(), "OUT_OF_SCOPE")
        work["lifecycle"]["revision"] = "r2"
        self.assertEqual(self.check(), "STALE")

    def test_design(self):
        for kind in ("DESIGN", "EXCEPTION", "DELEGATION"):
            self.setup_gate(kind=kind)
            self.assertNotEqual(self.check(), "ALLOW")
        self.profile["requested"]["autonomy"] = "DELEGATED"
        self.assertEqual(self.check(), "ALLOW")
        self.assertNotEqual(self.check(item="2"), "ALLOW")
