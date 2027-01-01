"""Verify the bundled runtime and dispatch the four supported Core commands."""
import hashlib
import json
from pathlib import Path
import struct
import sys

HERE = Path(__file__).resolve().parent
CORE = HERE.parent
RUNTIME = CORE / "runtime"
HOME = RUNTIME / "windows-x64" / "python"


def verify():
    """Check local consistency. The manifest must come from a trusted checkout."""
    if (CORE / "VERSION").read_text(encoding="utf-8").strip() != "0.5.0":
        raise ValueError("unexpected Core version")
    manifest = json.loads((RUNTIME / "RUNTIME.yaml").read_text(encoding="utf-8"))
    if (manifest["version"] != "3.14.11" or sys.version_info[:3] != (3, 14, 11)
            or sys.platform != "win32" or struct.calcsize("P") != 8
            or manifest["platform"] != "windows-x64"
            or Path(sys.executable).resolve() != HOME / "python.exe"):
        raise ValueError("expected bundled Python 3.14.11 for Windows x64")
    if not sys.flags.isolated or not sys.dont_write_bytecode:
        raise ValueError("use core.cmd for isolated execution")
    if [Path(p).resolve() for p in sys.path] != [HOME / "python314.zip", HOME]:
        raise ValueError("unexpected import path")
    for folder in (RUNTIME, HOME.parent, HOME):
        if folder.is_symlink() or folder.is_junction():
            raise ValueError(f"linked runtime directory: {folder}")
    files = manifest["files"]
    actual = {p.name for p in HOME.iterdir()}
    if len(files) != 37 or set(files) != actual:
        raise ValueError(f"runtime inventory mismatch: {sorted(actual ^ set(files))}")
    normalized = []
    for name, record in files.items():
        path = HOME / name
        if not path.is_file() or path.is_symlink() or path.is_junction():
            raise ValueError(f"invalid runtime file: {name}")
        data = path.read_bytes()
        if len(data) == record["size"] and hashlib.sha256(data).hexdigest() == record["sha256"]:
            continue
        # Git may normalize line endings on checkout. Only two files are text.
        if name in {"LICENSE.txt", "python314._pth"}:
            lf = data.replace(b"\r\n", b"\n")
            if data == lf and hashlib.sha256(lf).hexdigest() == record["lf_sha256"]:
                normalized.append(name)
                continue
        raise ValueError(f"checksum mismatch: {name}")
    if normalized:
        print(f"LF checkout: {normalized}", file=sys.stderr)
    return len(files)


def main():
    command = sys.argv[1] if len(sys.argv) > 1 else "doctor"
    if command not in {"doctor", "identity", "rules", "records", "test"}:
        print("Usage: core.cmd doctor | identity --check | rules [--platform NAME] | records --help | test",
              file=sys.stderr)
        return 2
    try:
        count = verify()
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(f"Core check failed: {exc}", file=sys.stderr)
        return 2
    sys.argv = sys.argv[1:]
    if command in {"doctor", "test"} and len(sys.argv) > 1:
        print("Unexpected arguments", file=sys.stderr)
        return 2
    sys.path.append(str(HERE))
    if command == "doctor":
        import uuid
        if not callable(getattr(uuid, "uuid7", None)):
            print("Missing uuid7", file=sys.stderr)
            return 2
        print(f"Core 0.5.0 | Python {sys.version.split()[0]} | {count} files OK | UUIDv7 OK")
        import records
        try:
            index, report = records.read_records()
        except (OSError, ValueError, KeyError, TypeError, RecursionError) as exc:
            print(f"Records or Hybrid ID check failed: {exc}", file=sys.stderr)
            return 2
        if report["errors"]:
            print(report["errors"], file=sys.stderr)
            return 1
        print(f"Hybrid ID OK | {len(report['scopes'])} scopes | {len(report['effective'])} rules")
        print(f"Records OK | {len(index)} records")
        print(sys.executable)
        return 0
    if command == "records":
        import records
        return records.main()
    if command == "rules":
        import rules
        return rules.main()
    if command == "identity":
        import identity
        return identity.main()
    import unittest
    tests = HERE / "tests"
    suite = unittest.TestSuite()
    for name in ("test_rules.py", "test_identity.py", "test_records.py"):
        if not (tests / name).is_file():
            print(f"Missing {name}", file=sys.stderr)
            return 2
        group = unittest.TestLoader().discover(str(tests), pattern=name)
        if not group.countTestCases():
            print(f"No tests in {name}", file=sys.stderr)
            return 2
        suite.addTests(group)
    return int(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())


if __name__ == "__main__":
    sys.exit(main())
