"""Read-only CLI. Refresh requires a host review of one exact before/after pair."""
import argparse
import difflib
import os
import sys
import tempfile

import records
import rules
from . import documents, regions, sources
from .render import render


def preview(text, data):
    meta, head, body = documents.parse(text, data["required"])
    mode = meta["document_mode"]
    if mode == "AUTHORED":
        if "<!-- CORE:" in body:
            raise ValueError("managed markers without managed metadata")
        return meta, text
    key = meta["report"]
    updated = regions.refresh(body, key, render(key, data), generated=mode == "GENERATED")
    return meta, head + updated


def refresh(path, review):
    """Trusted host callback checks explicit per-file authority. No CLI write flag."""
    if path not in documents.inventory():
        raise ValueError("outside document inventory")
    original = path.read_bytes()
    meta, proposed = preview(original.decode(), sources.load())
    replacement = proposed.encode()
    if replacement == original:
        return False
    if review(path, original, replacement) is not True:
        raise PermissionError("document update not approved")
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temp = stream.name
            stream.write(replacement)
            stream.flush()
            os.fsync(stream.fileno())
        if (preview(original.decode(), sources.load())[1] != proposed
                or rules.checked(path).stat().st_nlink != 1 or path.read_bytes() != original):
            raise ValueError("source or document changed since review")
        os.replace(temp, path)
        temp = None
        return True
    finally:
        if temp is not None:
            os.unlink(temp)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    for name in ("status", "validate", "tasks", "qa", "approvals", "diff"):
        group.add_argument("--" + name, action="store_const", dest="mode", const=name)
    mode = parser.parse_args().mode
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        data = sources.load()
        if mode in {"tasks", "qa", "approvals"}:
            print(render(mode.upper(), data))
            return 0
        seen = set()
        stale = errors = 0
        for path in documents.inventory():
            label = path.relative_to(rules.ROOT).as_posix()
            try:
                original = path.read_bytes().decode()
                meta, updated = preview(original, data)
                if meta["id"] in seen:
                    raise ValueError("duplicate document ID")
                seen.add(meta["id"])
                changed = updated != original
                stale += changed
                if mode == "status":
                    print(meta["document_mode"], "STALE" if changed else "OK", label)
                elif changed and mode == "diff":
                    print("".join(difflib.unified_diff(original.splitlines(True),
                          updated.splitlines(True), label, label, n=0)), end="")
                elif changed:
                    print("STALE", label)
            except records.INVALID as error:
                errors += 1
                print("CONFLICT", label, error, file=sys.stderr)
        print(f"Documents: {len(seen)}, stale: {stale}, errors: {errors}")
        return 2 if errors else int(bool(stale))
    except records.INVALID as error:
        print("Report failed:", error, file=sys.stderr)
        return 2
