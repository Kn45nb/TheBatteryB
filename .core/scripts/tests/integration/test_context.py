"""Use only disposable integration checkouts. Never create a Git repository."""
import unittest
from unittest.mock import patch
import fixtures
import rules
from context import cache, resolver, sources


class Context(unittest.TestCase):
    def setUp(self):
        self.enterContext(fixtures.checkout(fixtures.WORK / "Device-A"))
        index, _ = fixtures.ORIGINAL
        branch = next(r for r in index.values() if r["type"] == "BRANCH")
        device = next(r for r in index.values() if r["type"] == "DEVICE")
        self.enterContext(patch.dict("os.environ", COMPUTERNAME=device["hostname"]))
        self.git = dict(branch=branch["git_branch"], head="aa", dirty=False, revision="0" * 64)
        self.mock = self.enterContext(patch.object(sources, "checkout", return_value=self.git))

    def test_01(self):
        cold, state, data = resolver.resolve(budget=1)
        self.assertEqual(state, "MISSING")
        self.assertEqual(len(cold["sources"]), len(cold["pages"]))
        cache.rebuild(data)
        warm, state, _ = resolver.resolve(budget=1)
        self.assertEqual(state, "HIT")
        self.assertEqual(warm, cold)

    def test_02(self):
        path = cache.location()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"{")
        bundle, state, data = resolver.resolve()
        self.assertEqual(state, "INVALID")
        self.assertEqual(bundle["status"], "VALID")
        cache.rebuild(data)
        self.assertEqual(resolver.resolve()[1], "HIT")

    def test_03(self):
        self.mock.side_effect = [self.git, dict(self.git, head="bb", dirty=True)]
        self.assertEqual(resolver.resolve()[0]["status"], "STALE")

    def test_04(self):
        src = rules.ROOT / ".context/HANDOFF.md"
        before = src.read_bytes()
        try:
            old = resolver.resolve()[0]
            src.write_bytes(before + b"\nlocal change")
            self.assertTrue(resolver.stale(old, resolver.resolve()[0]))
        finally:
            src.write_bytes(before)

    def test_05(self):
        with patch.object(sources, "read", side_effect=FileNotFoundError("policy")):
            with self.assertRaises(FileNotFoundError):
                resolver.resolve()
        bundle, _, _ = resolver.resolve(history=["UNKNOWN_TEST_DOCUMENT"])
        self.assertEqual(bundle["status"], "PARTIAL")
        self.assertFalse(bundle["grants_issued"])
