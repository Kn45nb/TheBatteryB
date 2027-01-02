"""Flat YAML Front Matter used by Template documents."""
from datetime import datetime
import json
import re

import rules


def parse(text, required=()):
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].rstrip("\r\n") != "---":
        raise ValueError("missing front matter")
    meta = {}
    for n, line in enumerate(lines[1:], 1):
        if line.rstrip("\r\n") == "---":
            break
        key, sep, raw = line.rstrip("\r\n").partition(": ")
        if not sep or not re.fullmatch(r"[a-z][a-z0-9_]*", key) or key in meta:
            raise ValueError("invalid or duplicate metadata key " + key)
        meta[key] = json.loads(raw) if raw.startswith('"') else raw
    else:
        raise ValueError("unterminated front matter")
    spec = rules.read(rules.checked(rules.ROOT / ".core/schemas/DOCUMENT.schema.json"))
    if not rules.matches(meta, spec) or set(required) - meta.keys():
        raise ValueError("missing or invalid document metadata")
    if not datetime.fromisoformat(meta["updated_at"]).tzinfo:
        raise ValueError("timestamp requires timezone")
    mode = meta.setdefault("document_mode", "AUTHORED")
    if (mode == "AUTHORED") == ("report" in meta):
        raise ValueError("only managed documents require a report")
    return meta, "".join(lines[:n + 1]), "".join(lines[n + 1:])


def inventory():
    # Platform tools and SDK documents are outside the Template document set.
    paths = list(rules.ROOT.glob("*.md"))
    for name in (".core", ".context"):
        folder = rules.checked(rules.ROOT / name)
        paths.extend(folder.rglob("*.md"))
    for path in sorted(paths):
        rules.checked(path)
        if path.resolve() != path or path.stat().st_nlink != 1:
            raise ValueError("aliased document " + str(path))
        yield path
