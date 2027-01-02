import unittest
import approvals


def sample():
    return dict(status="APPROVED", parent_uid="work", device_uid="dev", proposal="p",
                operation="UPDATE", resource="src/a.c", revision="r1", approver="reviewer",
                starts_at="2026-01-01T00:00:00Z", expires_at="2026-02-01T00:00:00Z",
                performed_at="2026-01-02T00:00:00Z", updated_at="2026-03-01T00:00:00Z",
                revoked_at="", reason="", evidence="decision")


class ApprovalTests(unittest.TestCase):
    def test_binding(self):
        row = sample()
        request = dict(subject="work", device="dev", proposal="p", operation="UPDATE",
                       resource="src/a.c", revision="r1", at=row["performed_at"])
        self.assertTrue(approvals.covers(row, **request))
        for key in ("subject", "device", "proposal", "operation", "resource", "revision"):
            self.assertFalse(approvals.covers(row, **{**request, key: "other"}))

    def test_expiry(self):
        row = sample()
        self.assertEqual(approvals.effective(row, row["expires_at"]), "EXPIRED")
        self.assertEqual(approvals.effective(row, "2025-01-01T00:00:00Z"), "PENDING")
        self.assertTrue(approvals.performed(row, "work", "r1"))
        row["performed_at"] = row["expires_at"]
        self.assertFalse(approvals.performed(row, "work", "r1"))

    def test_revoked(self):
        row = dict(sample(), status="REVOKED", revoked_at="2026-01-03T00:00:00Z", reason="stop")
        self.assertTrue(approvals.performed(row, "work", "r1"))
        self.assertEqual(approvals.effective(row, row["revoked_at"]), "REVOKED")
        row["performed_at"] = row["revoked_at"]
        self.assertFalse(approvals.performed(row, "work", "r1"))

    def test_no_self_grant(self):
        for state in ("PENDING", "REJECTED", "NOT_REQUIRED", "CUSTOM"):
            row = dict(sample(), status=state, reason="test")
            self.assertFalse(approvals.performed(row, "work", "r1"))
        for field in ("approver", "evidence"):
            with self.assertRaises(ValueError):
                approvals.validate({**sample(), field: ""})

    def test_record_is_not_authority(self):
        from test_proposals import example
        _, row, _ = example()
        self.assertEqual(approvals.effective(row), "UNVERIFIED")
