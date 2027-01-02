"""Identity checks without persistent IDs or test fixtures."""
from pathlib import Path
import sys
import time
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import identity


class IdentityTests(unittest.TestCase):
    def test_roundtrip(self):
        value = identity.generate()
        self.assertEqual(str(identity.validate(value)), value)

    def test_wrong_variant_or_version(self):
        value = identity.generate()
        for index, digit in [(14, "4"), (19, "0"), (19, "c")]:
            with self.assertRaises(ValueError):
                identity.validate(value[:index] + digit + value[index + 1:])

    def test_malformed(self):
        text = identity.generate()
        for invalid in (None, "", text.replace("-", ""), "A" + text[1:], text + " "):
            with self.assertRaises(ValueError):
                identity.validate(invalid)

    def test_no_fallback(self):
        with patch.object(identity.uuid, "uuid7", None):
            with self.assertRaises(RuntimeError):
                identity.generate()

    def test_codes(self):
        for number in (1, 9, 10, 99, 100, 999, 1000):
            self.assertEqual(identity.rule_number(f"RUL-{number:03d}"), number)
        for bad in ("RUL-000", "RUL-1", "RUL-0001", "RUL-٠٠١", "PER-001", "rul-001"):
            with self.assertRaises(ValueError):
                identity.rule_number(bad)

    def test_scope_integrity(self):
        scope, first, second = [identity.generate() for _ in range(3)]
        rows = [dict(uid=first, code="RUL-001", key="a.one"),
                dict(uid=second, code="RUL-002", key="a.two")]
        registry = dict(uid=scope, allocations=rows, last_number=2)
        used = set()
        identity.check_scope(registry, rows, used)
        self.assertEqual(used, {scope, first, second})
        with self.assertRaises(ValueError):
            identity.check_scope(registry, rows, used)
        for change in (dict(uid=first), dict(uid=scope), dict(code="RUL-001"), dict(key="a.one")):
            modified = [rows[0], {**rows[1], **change}]
            with self.assertRaises(ValueError):
                identity.check_scope(dict(registry, allocations=modified), modified, set())

    def test_record_codes(self):
        for kind, prefix in identity.RECORD_PREFIXES.items():
            row = dict(type=kind, uid=identity.generate(), code=prefix + "-001")
            self.assertEqual(identity.record_identity(row, set()), 1)
            for invalid in ("RUL-001", prefix + "-000", prefix + "-01"):
                with self.assertRaises(ValueError):
                    identity.record_identity(dict(row, code=invalid), set())

    def test_event_identity(self):
        event = dict(uid=identity.generate(), subject_type="TASK", code="TSK-1000")
        used = set()
        identity.event_identity(event, used)
        with self.assertRaises(ValueError):
            identity.event_identity(event, used)
        with self.assertRaises(ValueError):
            identity.event_identity(dict(event, code="BR-001"), set())

    def test_sample(self):
        seen = set()
        start = time.time_ns() // 1_000_000
        for _ in range(1000):
            value = identity.generate()
            self.assertNotIn(value, seen)
            seen.add(value)
            self.assertGreaterEqual(identity.validate(value).time, start)
        self.assertLessEqual(identity.validate(max(seen)).time, time.time_ns() // 1_000_000)


    def test_profile_identity(self):
        row = dict(type="AUTONOMY_PROFILE", code="MANUAL", uid=identity.generate())
        used = set()
        identity.profile_identity(row, "autonomy", "MANUAL", used)
        with self.assertRaisesRegex(ValueError, "duplicate profile"):
            identity.profile_identity(row, "autonomy", "MANUAL", used)
        with self.assertRaisesRegex(ValueError, "mismatch"):
            identity.profile_identity(row, "management", "MANUAL", set())


    def test_decision_ids(self):
        uids = {identity.decision_uid() for _ in range(4)}
        self.assertEqual(len(uids), 4)
        self.assertTrue(all(identity.validate(u).version == 7 for u in uids))

if __name__ == "__main__":
    unittest.main()
