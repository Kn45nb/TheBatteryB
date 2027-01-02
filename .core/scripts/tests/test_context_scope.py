import unittest
from unittest.mock import Mock
import test_records
from context import scope


class Scope(unittest.TestCase):
    setUp = test_records.Records.setUp

    def select(self, **options):
        idx = {r["uid"]: r for r in self.rows}
        return scope.select(idx, Mock(retired=set()), "demo", "demo", **options)

    def test_scope(self):
        self.assertEqual(self.select(subtask=self.sub["uid"])[-1], self.session)
        self.assertNotIn(self.session, self.select(task="TSK-001"))

    def test_foreign_device(self):
        self.device["hostname"] = "other"
        with self.assertRaisesRegex(ValueError, "Device"):
            self.select()

    def test_new_branch(self):
        self.branch["git_branch"] = "other"
        with self.assertRaisesRegex(ValueError, "Branch"):
            self.select()

    def test_resume(self):
        self.task["lifecycle"] = dict(status="ACTIVE")
        self.assertIn(self.task, self.select(resume=True))
        test_records.Records.clone(self, self.task, "TSK-002")
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            self.select(resume=True)

    def test_resource(self):
        self.task["resources"].update(owned=["src/"], excluded=["src/private/"])
        self.assertIn(self.task, self.select(task="TSK-001", resource="src/a"))
        for value in ("src/private/file", "../src/a", "src2/a"):
            with self.assertRaises(ValueError):
                self.select(task="TSK-001", resource=value)
