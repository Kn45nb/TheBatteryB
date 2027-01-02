"""In-memory records only. Never modify a real Project to exercise failures."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import identity
import records
import rules


class Records(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.specs = records.schemas()

    def setUp(self):
        folder = rules.ROOT / ".core/templates/records"
        self.rows = []
        for kind in identity.WORK_RECORD_TYPES:
            prefix = identity.RECORD_PREFIXES[kind]
            row = rules.read(folder / (kind + ".yaml"))
            row.update(uid=identity.generate(), code=prefix + "-001", name=kind,
                       created_at="2027-01-01T00:00:00Z", updated_at="2027-01-01T00:01:00Z")
            self.rows.append(row)
        self.project, self.branch, self.task, self.sub, self.session, self.device = self.rows
        for row in self.rows[1:]:
            row["project_uid"] = self.project["uid"]
        for row, parent in zip(self.rows[1:5], self.rows):
            row["parent_uid"] = parent["uid"]
        self.branch["git_branch"] = "demo"
        self.device.update(hostname="demo", profile=".context/devices/demo.md")
        self.session["device_uid"] = self.device["uid"]
        for work in (self.task, self.sub):
            work["assignment"] = dict(mode="EXCLUSIVE", device_uids=[self.device["uid"]])

    def verify(self):
        return records.validate(self.rows, self.specs)

    def clone(self, row, code):
        copy = deepcopy(row)
        copy.update(uid=identity.generate(), code=code)
        self.rows.append(copy)
        return copy

    def test_diagnostic_preserves_colliding_rows(self):
        self.clone(self.task, "TSK-001")
        self.assertEqual(len(records.validate(self.rows, self.specs, diagnostic=True)), 7)
        with self.assertRaises(ValueError):
            self.verify()

    def test_templates_and_required_fields(self):
        self.assertEqual(len(self.verify()), 6)
        for row in self.rows:
            for field in list(row):
                with self.subTest(kind=row["type"], field=field):
                    value = row.pop(field)
                    with self.assertRaises(ValueError):
                        self.verify()
                    row[field] = value

    def test_clock(self):
        for text in ("2027-01-01T00:00:00", "2027-02-30T00:00:00Z", "2020-01-01T00:00:00Z"):
            self.task["updated_at"] = text
            with self.assertRaises(ValueError):
                self.verify()

    def test_session_counter_link(self):
        import lifecycle
        self.session["qa_scope_uid"] = self.task["uid"]
        with self.assertRaisesRegex(ValueError, "Session must"):
            lifecycle.validate(self.verify(), {"LIFECYCLE_EVENT": []}, {})

    def test_single_root(self):
        self.clone(self.project, "PRJ-002")
        with self.assertRaisesRegex(ValueError, "one Project"):
            self.verify()

    def test_uid_collision(self):
        with self.assertRaisesRegex(ValueError, "duplicate UID"):
            records.validate(self.rows, self.specs, [self.task["uid"]])
        self.device["uid"] = self.task["uid"]
        with self.assertRaisesRegex(ValueError, "duplicate UID"):
            self.verify()

    def test_foreign_project(self):
        self.branch["project_uid"] = identity.generate()
        with self.assertRaisesRegex(ValueError, "foreign"):
            self.verify()

    def test_bad_parent(self):
        other = self.clone(self.sub, "SUB-002")
        for uid in (identity.generate(), self.branch["uid"], self.sub["uid"]):
            other["parent_uid"] = uid
            with self.assertRaisesRegex(ValueError, "parent"):
                self.verify()

    def test_parent_cycle(self):
        self.task["parent_uid"] = self.sub["uid"]
        with self.assertRaisesRegex(ValueError, "parent cycle"):
            self.verify()

    def test_dependencies(self):
        second = self.clone(self.task, "TSK-002")
        self.task["depends_on"] = [second["uid"]]
        self.verify()
        second["depends_on"] = [self.task["uid"]]
        with self.assertRaisesRegex(ValueError, "dependency cycle"):
            self.verify()
        for uid in (self.device["uid"], identity.generate()):
            second["depends_on"] = [uid]
            with self.assertRaisesRegex(ValueError, "dependency"):
                self.verify()

    def test_same_device_multiple_tasks_and_subtasks(self):
        other = self.clone(self.task, "TSK-002")
        child = self.clone(self.sub, "SUB-001")
        child["parent_uid"] = other["uid"]
        index = self.verify()
        path = "PRJ-001/BR-001/TSK-002/SUB-001"
        self.assertEqual(records.lookup(index, path), child)
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            records.lookup(index, "SUB-001")
        child["parent_uid"] = self.task["uid"]
        with self.assertRaisesRegex(ValueError, "duplicate scoped"):
            self.verify()

    def test_session(self):
        self.session["parent_uid"] = self.task["uid"]
        self.verify()
        self.session["parent_uid"] = self.branch["uid"]
        with self.assertRaisesRegex(ValueError, "parent"):
            self.verify()
        self.session["parent_uid"] = self.sub["uid"]
        for uid in (self.branch["uid"], identity.generate()):
            self.session["device_uid"] = uid
            with self.assertRaisesRegex(ValueError, "session device"):
                self.verify()

    def test_two_devices_one_branch(self):
        other = self.clone(self.device, "DEV-002")
        other.update(hostname="other", profile=".context/devices/other.md")
        task = self.clone(self.task, "TSK-002")
        self.task["resources"]["owned"] = ["one/"]
        task["resources"]["owned"] = ["two/"]
        task["assignment"]["device_uids"] = [other["uid"]]
        session = self.clone(self.session, "SES-001")
        session.update(parent_uid=task["uid"], device_uid=other["uid"])
        self.assertIn("DEV-002", "\n".join(records.render(self.verify())))
        session["device_uid"] = self.device["uid"]
        with self.assertRaisesRegex(ValueError, "not assigned"):
            self.verify()
        task["assignment"]["device_uids"].append(self.device["uid"])
        with self.assertRaisesRegex(ValueError, "assignment"):
            self.verify()
        task["assignment"]["mode"] = "COLLABORATIVE"
        self.verify()

    def test_unassigned(self):
        self.sub["assignment"] = dict(mode="UNASSIGNED", device_uids=[])
        with self.assertRaisesRegex(ValueError, "not assigned"):
            self.verify()
        self.rows.remove(self.session)
        self.verify()

    def test_parent_limits(self):
        other = self.clone(self.device, "DEV-002")
        self.sub["assignment"]["device_uids"] = [other["uid"]]
        with self.assertRaisesRegex(ValueError, "exceeds parent"):
            self.verify()

    def test_resources(self):
        for path in ("../outside", "/absolute", "C:/external"):
            self.task["resources"]["owned"] = [path]
            with self.assertRaisesRegex(ValueError, "relative"):
                self.verify()


    def test_wrong_axis(self):
        self.project["management"] = self.project["autonomy"]
        with self.assertRaisesRegex(ValueError, "wrong management"):
            self.verify()

    def test_unregistered_profile(self):
        self.project["autonomy"]["profile_uid"] = identity.generate()
        with self.assertRaisesRegex(ValueError, "wrong autonomy"):
            self.verify()

    def test_profile_uid_reserved_across_records(self):
        self.session["uid"] = self.project["management"]["profile_uid"]
        with self.assertRaisesRegex(ValueError, "duplicate UID"):
            self.verify()


    def test_no_schema_downgrade(self):
        from test_proposals import example
        a = example()[1]
        with self.assertRaises(ValueError):
            records.check_fields(dict(a, schema_version="0.7.0"), self.specs["APPROVAL"])

    def test_scope_rejects_foreign_parent(self):
        from unittest.mock import Mock
        with self.assertRaises(ValueError):
            records.scoped(self.verify(), Mock(), self.sub["uid"], "SUBTASK", self.branch["uid"])


if __name__ == "__main__":
    unittest.main()
