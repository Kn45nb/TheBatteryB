import unittest
import approval_evidence
import identity
from test_proposals import example, STAMP


class History(unittest.TestCase):
    def test_acceptance_is_not_permission(self):
        p, _, _ = example()
        v = identity.generate()
        h = dict(type="HISTORICAL_ACCEPTANCE", schema_version="0.10.0", uid=identity.generate(),
                 project_uid=p["project_uid"], parent_uid=p["parent_uid"], revision="r1",
                 verification_uid=v, accepted_by="fixture", evidence="test", created_at=STAMP,
                 source="USER_CONFIRMATION")
        index = {p["parent_uid"]: dict(type="TASK", uid=p["parent_uid"], project_uid=p["project_uid"],
                 lifecycle=dict(verification_uids=[v], invalidated_uids=[])),
                 v: dict(type="VERIFICATION", parent_uid=p["parent_uid"], uid=v,
                         revision="r1", status="PASSED")}
        self.assertEqual(approval_evidence.historical(h, index), "UNVERIFIED")
        with self.assertRaises(ValueError):
            approval_evidence.historical(dict(h, revision="r2"), index)
