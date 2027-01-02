"""All combinations describe intent only, without enabling future operations."""
import unittest
import profiles
import rules
import test_records


class ProfileMatrix(unittest.TestCase):
    setUp = test_records.Records.setUp

    def test_matrix(self):
        rows = profiles.matrix(self.project, profiles.catalog(), rules.load([]))
        combinations = {(r["management"], r["autonomy"], r["sync_mode"]) for r in rows}
        self.assertEqual(len(rows), 18)
        self.assertEqual(len(combinations), 18)

    def test_unknown_sync(self):
        self.project["sync_mode"] = "UNRESTRICTED"
        with self.assertRaises(ValueError):
            profiles.resolve(self.project, profiles.catalog(), rules.load([]))


def combination(management, autonomy, sync):
    def run(self):
        data = profiles.catalog()
        target = profiles.plan(self.project, data, management, autonomy)
        target["sync_mode"] = sync
        status = profiles.resolve(target, data, rules.load([]))
        self.assertEqual(status["requested"], dict(management=management, autonomy=autonomy))
        self.assertEqual(status["resolved"]["management"]["task_tracking"],
                         "OPTIONAL" if management == "ESSENTIAL" else "REQUIRED")
        self.assertFalse(status["grants_issued"])
        self.assertIn("RUL-005", status["rule_sources"])
        self.assertIn("RUL-028", status["restrictions"]["write_review"])
        self.assertIn("RUL-029", status["restrictions"]["write_review"])
        self.assertIn("automatic_context_generation", status["unsupported"])
        effective = status["effective"]
        self.assertEqual(set(effective["management"]), set(status["resolved"]["management"]))
        self.assertEqual(effective["management"]["approval_tracking"], "REQUIRED_FOR_CLOSURE")
        self.assertEqual(effective["management"]["verification_tracking"], "REQUIRED_FOR_CLOSURE")
        self.assertEqual(effective["autonomy"]["governance_write"], "EXPLICIT")
        self.assertEqual(effective["autonomy"]["source_code_write"],
                         "EXPLICIT" if autonomy == "MANUAL" else "FUNCTION_APPROVED")
        self.assertEqual(effective["autonomy"]["git_push"], "EXPLICIT")
        self.assertEqual(effective["autonomy"]["git_destructive"], "LOCKED")
        self.assertEqual("claim_release" in status["unsupported"], sync == "COORDINATED")
        self.assertEqual(effective["sync"], "UNSUPPORTED" if sync == "COORDINATED" else "BASIC")
    return run


for m in profiles.CODES["management"]:
    for a in profiles.CODES["autonomy"]:
        for s in profiles.SYNC:
            setattr(ProfileMatrix, f"test_{m}_{a}_{s}", combination(m, a, s))
