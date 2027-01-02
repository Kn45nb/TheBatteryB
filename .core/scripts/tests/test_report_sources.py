import unittest
from unittest.mock import patch
from reports import sources


class Sources(unittest.TestCase):
    def test_invalid_input(self):
        with patch.object(sources.records, "read_records", side_effect=ValueError("invalid revision")):
            with self.assertRaises(ValueError):
                sources.load()

    def test_conflict(self):
        index = {"u": dict(type="TASK", lifecycle=dict(conflicts=["merge"]))}
        policy = dict(profile_status=dict(project_uid="p"), assessment=({"u": {}}, {}))
        with patch.object(sources.records, "read_records", return_value=(index, policy)), \
                patch.object(sources.records, "full_code", return_value="TSK-001"), \
                patch.object(sources.rules, "document_requirements", return_value=set()):
            with self.assertRaisesRegex(ValueError, "conflict"):
                sources.load()
