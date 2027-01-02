"""Canonical scope of a review. A digest binds content, never authority."""
import hashlib
import json
import os
import re

import approvals
import rules


def digest(value):
    data = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def schema(row, kind):
    spec = rules.read(rules.checked(rules.ROOT / ".core/schemas" / (kind + ".schema.json")))
    if not rules.matches(row, spec):
        raise ValueError("invalid " + kind)


def exact(path):
    for part in path.split("/"):
        if (not part or part != part.strip() or part.endswith(".") or os.path.isreserved(part)
                or re.search(r'[~*?<>:"|\\]', part) or part.casefold() == ".git"):
            raise ValueError("unsafe resource")
    target = rules.checked(rules.ROOT / path)
    if str(target.resolve()) != str(target) or target.is_dir() or (
            target.exists() and target.stat().st_nlink != 1):
        raise ValueError("resource must be an exact file")
    return target


def validate(plan):
    schema(plan, "PROPOSAL")
    if not (approvals.moment(plan["created_at"]) <= approvals.moment(plan["starts_at"])
            < approvals.moment(plan["expires_at"])):
        raise ValueError("invalid proposal window")
    items, seen = {}, set()
    for entry in plan["resources"]:
        key = entry["operation"], entry["resource"].casefold()
        exact(entry["resource"])
        if key in seen or entry["item"] in items:
            raise ValueError("duplicate operation or item")
        seen.add(key)
        items[entry["item"]] = entry
    if plan["term"] == "T1" and len(items) != 1:
        raise ValueError("T1 requires one operation")
    if plan["term"] == "T5" and any(k[0] != "READ" for k in seen):
        raise ValueError("standing writes forbidden")
    return items


def bind(plan, decision):
    items = validate(plan)
    schema(decision, "APPROVAL")
    approvals.validate(decision)
    if (decision["proposal_uid"] != plan["uid"] or decision["proposal_digest"] != digest(plan)
            or any(plan[k] != decision[k] for k in
                   ("project_uid", "parent_uid", "revision", "device_uid", "session_uid"))
            or approvals.moment(decision["created_at"]) < approvals.moment(plan["created_at"])
            or not set(decision["items"]) <= items.keys()):
        raise ValueError("decision does not match proposal")
    return items
