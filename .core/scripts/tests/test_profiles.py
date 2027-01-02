"""Validate real profile files and corrupted in-memory inputs."""
from copy import deepcopy
import unittest
from unittest.mock import patch

import identity
import profiles
import rules


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.data = profiles.catalog()
        self.policy = rules.load([])

    def test_six_unique(self):
        self.assertEqual(len(profiles.identifiers(self.data)), 6)

    def test_reserved_collision(self):
        with self.assertRaisesRegex(ValueError, "duplicate profile UID"):
            profiles.catalog({self.data["autonomy"]["MANUAL"]["uid"]})

    def test_incomplete_or_unknown_capability(self):
        original = rules.read
        for invalid in (None, "UNREVIEWED"):
            def read(path):
                row = original(path)
                if path.name == "ASSISTED.yaml":
                    caps = row["capabilities"]
                    if invalid is None:
                        del caps["governance_write"]
                    else:
                        caps["governance_write"] = invalid
                return row
            with self.subTest(value=invalid), patch.object(rules, "read", read):
                with self.assertRaises(ValueError):
                    profiles.catalog()

    def test_missing_guard(self):
        for row in self.policy["effective"].values():
            if row["code"] == "RUL-005":
                row["value"] = False
        with self.assertRaisesRegex(ValueError, "RUL-005"):
            rules.profile_guards(self.policy)

    def test_foreign_rule_cannot_replace_core(self):
        copy = deepcopy(self.policy)
        for row in copy["effective"].values():
            if row["code"] == "RUL-007":
                row["owner"] = "Project"
        with self.assertRaisesRegex(ValueError, "RUL-007"):
            rules.profile_guards(copy)

    def test_invalid_policy(self):
        self.policy["errors"] = ["conflict"]
        with self.assertRaises(ValueError):
            rules.profile_guards(self.policy)

    def test_persisted_catalog_reserves_event_and_auxiliary_uids(self):
        import records
        records.read_records()
        uid = self.data["management"]["STANDARD"]["uid"]
        with self.assertRaisesRegex(ValueError, "duplicate event"):
            identity.event_identity(dict(uid=uid, code="TSK-001", subject_type="TASK"), set())
        with self.assertRaisesRegex(ValueError, "duplicate or misnamed"):
            identity.reserve_aux(dict(uid=uid), uid, set())

    def test_live_evidence_guard(self):
        guards = rules.profile_guards(self.policy)
        self.assertTrue(guards["RUL-029"]["value"])
