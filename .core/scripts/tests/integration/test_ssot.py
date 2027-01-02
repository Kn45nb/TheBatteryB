import unittest
from unittest.mock import patch
import fixtures
from reports import commands, regions
from test_documents import HEAD


class SSOT(unittest.TestCase):
    def setUp(self):
        root = fixtures.WORK / "Integrated"
        self.enterContext(fixtures.checkout(root))
        self.path = root / (self._testMethodName + ".md")
        self.text = HEAD + "document_mode: HYBRID\nreport: QA\n---\nUser\n" + regions.block("QA", "old") + "\n"
        self.path.write_bytes(self.text.encode())

    def test_01(self):
        self.assertTrue(commands.refresh(self.path, lambda *_: True))
        result = self.path.read_bytes()
        self.assertIn(b"User", result)
        self.assertNotIn(b"\nold\n", result)
        self.assertFalse(commands.refresh(self.path, lambda *_: self.fail()))
        self.assertEqual(result, self.path.read_bytes())

    def test_02(self):
        with self.assertRaises(PermissionError):
            commands.refresh(self.path, lambda *_: False)
        with patch.object(commands.os, "replace", side_effect=OSError("interrupted")):
            with self.assertRaises(OSError):
                commands.refresh(self.path, lambda *_: True)
        self.assertEqual(self.text.encode(), self.path.read_bytes())

    def test_03(self):
        def concurrent(*args):
            self.path.write_bytes(b"changed by User")
            return True
        with self.assertRaisesRegex(ValueError, "changed"):
            commands.refresh(self.path, concurrent)
        self.assertEqual(self.path.read_bytes(), b"changed by User")

    def test_04(self):
        changed = self.text.replace("old", "manual").encode()
        self.path.write_bytes(changed)
        with self.assertRaisesRegex(ValueError, "manual edit"):
            commands.refresh(self.path, lambda *_: True)
        self.assertEqual(changed, self.path.read_bytes())
