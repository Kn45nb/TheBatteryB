"""Old Projects remain readable and require an explicit migration."""
from copy import deepcopy
import unittest

import profiles
import records
import rules
import test_records


class Compatibility(unittest.TestCase):
    setUp = test_records.Records.setUp

    def legacy(self):
        old = deepcopy(self.project)
        old["schema_version"] = "0.5.0"
        del old["management"], old["autonomy"]
        return old

    def test_old_schema_and_no_grants(self):
        old = self.legacy()
        records.validate([old, *self.rows[1:]], records.schemas())
        status = profiles.resolve(old, profiles.catalog(), rules.load([]))
        self.assertEqual(status["compatibility"], "LEGACY")
        self.assertTrue(status["migration_available"])
        self.assertFalse(status["grants_issued"])
        self.assertIsNone(status["requested"]["autonomy"])
        self.assertEqual(status["effective"]["autonomy"]["governance_write"], "EXPLICIT")

    def test_legacy_rejects_extra_fields(self):
        old = self.legacy()
        old["autonomy"] = self.project["autonomy"]
        with self.assertRaises(ValueError):
            records.validate([old], records.schemas())

    def test_plan_preserves_input_and_identity(self):
        old = self.legacy()
        saved = deepcopy(old)
        data = profiles.catalog()
        plan = profiles.plan(old, data, "ADVANCED", "ASSISTED")
        self.assertEqual(old, saved)
        self.assertEqual(plan["uid"], old["uid"])
        self.assertEqual(plan["management"]["profile_uid"], data["management"]["ADVANCED"]["uid"])
        self.assertEqual(profiles.plan(plan, data), plan)
        records.validate([plan, *self.rows[1:]], records.schemas())

    def test_new_template_defaults(self):
        self.assertEqual(profiles.plan(self.legacy(), profiles.catalog()), self.project)
        self.assertEqual(self.project["sync_mode"], "BASIC")

    def test_unknown_schema_is_not_legacy(self):
        self.project["schema_version"] = "9.0.0"
        with self.assertRaises(ValueError):
            records.validate(self.rows, records.schemas())
