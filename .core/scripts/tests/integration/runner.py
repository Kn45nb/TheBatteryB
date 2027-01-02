"""Run V04-V07 in fresh sibling folders, keeping evidence for explicit cleanup."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import unittest

import records
import rules

COUNTS = {"V04": 10, "V05": 10, "V06": 12, "V07": 14, "ApprovalFlow": 4, "SSOT": 4, "Context": 5}


def inputs(root):
    files = [root / "core.cmd", root / ".context/PROJECT.yaml"]
    from context import sources
    files.extend(root / path for path in (*sources.L0, *sources.L1, *sources.EXTRA))
    for name in (".core", ".context/records", ".context/events", ".context/devices",
                 ".context/qa", ".context/overrides", ".context/proposals", ".context/verification/historical"):
        folder = root / name
        if folder.exists():
            files.extend(folder.rglob("*"))
    for platform in rules.read(root / ".context/PROJECT.yaml")["platforms"]:
        folder = root / ".platform" / platform
        files.append(folder / "PLATFORM.yaml")
        if (folder / "rules").exists():
            files.extend((folder / "rules").rglob("*"))
    result = {}
    for path in sorted(set(files)):
        if path.resolve() != path or not path.is_relative_to(root):
            raise ValueError(f"unsafe input {path}")
        if path.is_file():
            result[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


class Result(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.cases = {}

    def addSuccess(self, test):
        super().addSuccess(test)
        self.cases[test.id()] = "PASSED"

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.cases[test.id()] = "FAILED"

    def addError(self, test, err):
        super().addError(test, err)
        self.cases[test.id()] = "ERROR"


def run(group):
    import fixtures
    root = rules.ROOT
    folder = root.with_name(root.name + "-P5-verify")
    if folder.exists() or folder.is_symlink() or folder.is_junction() or folder.resolve() != folder:
        raise ValueError(f"test destination already exists or is linked: {folder}")
    fixtures.ORIGINAL = records.read_records()
    before = inputs(root)
    folder.mkdir()
    fixtures.WORK = folder
    logs = folder / "Results"
    logs.mkdir()
    for name in ("Baseline", "Device-A", "Device-B", "Integrated"):
        copy = folder / name
        for relative in before:
            path = copy / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / relative, path)
        if inputs(copy) != before:
            raise ValueError(f"copy differs: {name}")
    suite = unittest.TestSuite()
    expected = 0
    for scenario, count in COUNTS.items():
        if group not in (None, scenario):
            continue
        module = __import__("test_approval_flow" if scenario == "ApprovalFlow" else "test_" + scenario.lower())
        tests = unittest.TestLoader().loadTestsFromTestCase(getattr(module, scenario))
        if tests.countTestCases() != count:
            raise ValueError(f"incomplete {scenario}")
        suite.addTests(tests)
        expected += count
    with (logs / "tests.txt").open("x", encoding="utf-8") as stream:
        result = unittest.TextTestRunner(stream=stream, verbosity=2, resultclass=Result).run(suite)
    intact = inputs(root) == before == inputs(folder / "Baseline")
    passed = sum(s == "PASSED" for s in result.cases.values())
    info = dict(expected=expected, passed=passed, intact=intact, cases=result.cases, files=before)
    (logs / "report.json").write_text(json.dumps(info, indent=2), encoding="utf-8")
    print(f"Integration: {passed}/{expected}, inputs unchanged: {intact}, results: {logs}")
    for test, trace in result.failures + result.errors:
        print(test.id(), trace, file=sys.stderr)
    return int(not (intact and result.wasSuccessful() and passed == expected))


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--integration", nargs="?", choices=list(COUNTS), default=False)
    mode.add_argument("--all", action="store_true")
    args = parser.parse_args(argv)
    try:
        return run(None if args.all else args.integration)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Integration failed: {exc}", file=sys.stderr)
        return 2
