"""Disposable local index. No document bodies, decisions, authority or Git state."""
import json
import os
import tempfile

import rules
from . import sources


def location():
    path = rules.ROOT / ".local/context/index.json"
    rules.checked(path)
    if path.exists() and (not path.is_file() or path.stat().st_nlink != 1):
        raise ValueError("unsafe cache")
    return path


def validate(data):
    spec = rules.read(rules.checked(rules.ROOT / ".core/schemas/CONTEXT_CACHE.schema.json"))
    if not rules.matches(data, spec):
        raise ValueError("bad cache schema")


def inventory(index):
    entries = []
    for uid, row in sorted(index.items()):
        if row["type"] in {"PROJECT", "BRANCH", "DEVICE", "TASK", "SUBTASK", "SESSION"}:
            entries.append(dict(uid=uid, parent=row.get("parent_uid", ""), code=row["code"],
                                path=sources.record_path(row)))
    for name in ("decisions", "verification", "architecture"):
        for path in sorted(rules.checked(rules.ROOT / ".context" / name).glob("*.md")):
            entries.append(dict(path=path.relative_to(rules.ROOT).as_posix(), uid="", parent="", code=path.stem))
    return entries


def build(entries, fingerprint):
    data = dict(version="1", fingerprint=fingerprint, entries=entries)
    validate(data)
    return data


def lookup(index, cold=False):
    entries = inventory(index)
    fingerprint = sources.digest(sources.encode(entries).encode())
    if cold:
        return build(entries, fingerprint), "COLD"
    try:
        path = location()
        if not path.exists():
            return build(entries, fingerprint), "MISSING"
        if path.stat().st_size > 16_777_216:
            raise ValueError("oversized cache")
        saved = rules.read(path)
        validate(saved)
        if saved["fingerprint"] == fingerprint and saved["entries"] == entries:
            return saved, "HIT"
        return build(entries, fingerprint), "STALE"
    except (OSError, ValueError, TypeError, KeyError, RecursionError):
        return build(entries, fingerprint), "INVALID"


def rebuild(data):
    validate(data)
    path = location()
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = (sources.encode(data) + "\n").encode()
    if path.exists() and path.read_bytes() == raw:
        return
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            tmp = stream.name
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, location())
        tmp = None
    finally:
        if tmp:
            os.unlink(tmp)
