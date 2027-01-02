import unittest
from context import sources


class SourceTests(unittest.TestCase):
    def test_optional(self):
        self.assertEqual(len(sources.optional(["coding", "documentation", "ADR-0026"], ["progress"])), 6)
        for p in ("../a", "token.env", ".git/config"):
            with self.assertRaises(ValueError):
                sources.optional([p], [])

    def test_mandatory(self):
        self.assertEqual(len(set(sources.L0 + sources.L1)), 16)
        for path in sources.L0:
            self.assertEqual(sources.section("full", path), "full")

    def test_no_silent_fallback(self):
        with self.assertRaises(ValueError):
            sources.section("broken", ".context/knowledge/MEMORY.md")
