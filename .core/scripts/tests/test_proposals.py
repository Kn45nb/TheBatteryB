import unittest

import approval_evidence as evidence
import approval_events as events
import identity
import proposals

STAMP = "2027-01-01T00:00:00Z"


def example(**changes):
    plan = dict(type="PROPOSAL", schema_version="0.10.0", version=1, purpose="fixture",
                revision="r1", kind="EXECUTION", term="T2", created_at=STAMP, starts_at=STAMP,
                expires_at="2027-02-01T00:00:00Z", resources=[
                    dict(item="1", operation="ADD", resource="src/fixture.c"),
                    dict(item="2", operation="ADD", resource="src/fixture.h")])
    for key in ("uid", "parent_uid", "session_uid", "project_uid", "device_uid"):
        plan[key] = identity.generate()
    plan.update(changes)
    a = evidence.capture(plan, code="APR-001", items=["1"], user_message="Duyệt 1",
                         approver="fixture", timestamp=STAMP, status="APPROVED")
    return plan, a, events.append(plan, a, [], "DECIDED", "", "fixture", STAMP)


class Plans(unittest.TestCase):
    def test_digest(self):
        p, a, _ = example()
        self.assertEqual(proposals.digest(dict(reversed(list(p.items())))), a["proposal_digest"])
        with self.assertRaises(ValueError):
            proposals.bind(dict(p, version=2), a)

    def test_paths(self):
        for path in ("../a", ".git/config", "a//b", "a.", "NUL", "a:b", "x/*", "a/./b"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                proposals.exact(path)

    def test_terms(self):
        for term in ("T1", "T5"):
            with self.assertRaises(ValueError):
                example(term=term)

    def test_duplicates(self):
        p, _, _ = example()
        p["resources"] *= 2
        with self.assertRaises(ValueError):
            proposals.validate(p)
