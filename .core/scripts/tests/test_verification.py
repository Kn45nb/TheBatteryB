import unittest
import verification


def sample():
    return dict(status="PASSED", parent_uid="work", revision="r1", invalidated=False,
                expected="ok", actual="ok", evidence="log", checked_at="2026-01-02T00:00:00Z",
                updated_at="2026-01-02T00:00:00Z")


class Evidence(unittest.TestCase):
    def test_version_and_scope(self):
        self.assertTrue(verification.applicable(sample(), "work", "r1"))
        self.assertFalse(verification.applicable(sample(), "other", "r1"))
        self.assertFalse(verification.applicable(sample(), "work", "r2"))

    def test_invalidated_or_incomplete(self):
        for change in (dict(invalidated=True), dict(status="PARTIAL"), dict(status="FAILED"),
                       dict(status="CUSTOM"), dict(status="NOT_STARTED")):
            self.assertFalse(verification.applicable(dict(sample(), **change), "work", "r1"))

    def test_missing_proof(self):
        for key in ("checked_at", "evidence", "expected", "actual"):
            with self.assertRaises(ValueError):
                verification.validate({**sample(), key: ""})
