"""Read and validate work records. No allocation, synchronization or file writes."""
import argparse
from datetime import datetime
from graphlib import CycleError, TopologicalSorter
import json
from pathlib import Path
import sys

import identity
import profiles
import rules

CONTEXT = rules.ROOT / ".context"
FOLDERS = {"branches": "BRANCH", "tasks": "TASK", "subtasks": "SUBTASK",
           "sessions": "SESSION", "devices": "DEVICE", "questions": "QUESTION",
           "approvals": "APPROVAL", "verifications": "VERIFICATION"}
PARENTS = {"BRANCH": {"PROJECT"}, "TASK": {"BRANCH"}, "SUBTASK": {"TASK"},
           "SESSION": {"TASK", "SUBTASK"}, "VERIFICATION": {"TASK", "SUBTASK"},
           "QUESTION": {"PROJECT", "BRANCH", "TASK", "SUBTASK"},
           "APPROVAL": {"PROJECT", "BRANCH", "TASK", "SUBTASK"}}
WORK = {"TASK", "SUBTASK"}
INVALID = (ValueError, OSError, KeyError, TypeError, RecursionError)


def schemas():
    return {kind: rules.read(rules.checked(rules.ROOT / ".core/schemas" / (kind + ".schema.json")))
            for kind in identity.RECORD_PREFIXES}


def check_fields(row, spec):
    if row.get("type") == "APPROVAL" and row.get("schema_version") == "0.7.0":
        spec = rules.read(rules.checked(rules.ROOT / ".core/schemas/APPROVAL_0_7.schema.json"))
    if row.get("type") == "PROJECT" and row.get("schema_version") == profiles.LEGACY:
        spec = rules.read(rules.checked(rules.ROOT / ".core/schemas/PROJECT_0_5.schema.json"))
    if not rules.matches(row, spec):
        raise ValueError(f"invalid record schema: {spec['properties']['type']['const']}")
    created, updated = (datetime.fromisoformat(row[k]) for k in ("created_at", "updated_at"))
    if not created.tzinfo or not updated.tzinfo or updated < created:
        raise ValueError(f"invalid timestamps: {row['uid']}")


def require(index, uid, kinds, label):
    target = index.get(uid)
    if not target or target["type"] not in kinds:
        raise ValueError(f"{label}: missing or wrong type for {uid}")
    return target


def acyclic(edges, label):
    try:
        TopologicalSorter(edges).prepare()
    except CycleError as exc:
        raise ValueError(f"{label} cycle: {exc.args[1]}") from exc


def check_work(row, index):
    assignment = row["assignment"]
    devices = assignment["device_uids"]
    mode = assignment["mode"]
    if ((mode == "UNASSIGNED" and devices) or (mode == "EXCLUSIVE" and len(devices) != 1)
            or (mode == "COLLABORATIVE" and len(devices) < 2)):
        raise ValueError(f"invalid assignment: {row['code']}")
    for uid in devices:
        require(index, uid, {"DEVICE"}, "assignment")
    if row["type"] == "SUBTASK":
        allowed = index[row["parent_uid"]]["assignment"]["device_uids"]
        if not set(devices) <= set(allowed):
            raise ValueError("subtask assignment exceeds parent")
    for paths in row["resources"].values():
        for path in paths:
            if (":" in path or "\\" in path or path.startswith("/")
                    or any(p in {"", ".", ".."} for p in path.removesuffix("/").split("/"))):
                raise ValueError(f"invalid relative resource: {path}")
    for uid in row["depends_on"]:
        require(index, uid, WORK, "dependency")


def validate(rows, specs, reserved=(), *, diagnostic=False, catalog=None):
    """Return an index only after schema, scope and reference checks pass."""
    if catalog is None:
        catalog = profiles.catalog(reserved)
    used = set(reserved) | profiles.identifiers(catalog)
    index = {}
    for row in rows:
        if not isinstance(row, dict) or row.get("type") not in specs:
            raise ValueError("unknown record type")
        check_fields(row, specs[row["type"]])
        identity.record_identity(row, used)
        index[row["uid"]] = row
    projects = [r for r in rows if r["type"] == "PROJECT"]
    if len(projects) != 1:
        raise ValueError("expected one Project")
    profiles.selected(projects[0], catalog)
    project = projects[0]["uid"]
    parents = {r["uid"]: [r["parent_uid"]] for r in rows if "parent_uid" in r}
    acyclic(parents, "parent")
    codes = set()
    for row in rows:
        kind = row["type"]
        if kind != "PROJECT" and row["project_uid"] != project:
            raise ValueError(f"foreign project: {row['uid']}")
        scope = row.get("parent_uid", project)
        if kind in PARENTS:
            require(index, scope, PARENTS[kind], "parent")
        key = (scope, kind, row["code"])
        if key in codes and not diagnostic:
            raise ValueError(f"duplicate scoped code: {key}")
        codes.add(key)
    dependencies = {}
    for uid, row in index.items():
        if row["type"] in WORK:
            check_work(row, index)
            dependencies[uid] = row["depends_on"]
        elif row["type"] == "SESSION":
            device = row["device_uid"]
            require(index, device, {"DEVICE"}, "session device")
            if device not in index[row["parent_uid"]]["assignment"]["device_uids"]:
                raise ValueError(f"session device not assigned: {device}")
    acyclic(dependencies, "dependency")
    return index


def read_records(*, diagnostic=False, with_history=False):
    specs = schemas()
    project = rules.read(rules.checked(CONTEXT / "PROJECT.yaml"))
    check_fields(project, specs["PROJECT"])
    rows = [project]
    base = rules.checked(CONTEXT / "records")
    if base.exists():
        for folder in sorted(base.iterdir()):
            if not rules.checked(folder).is_dir() or folder.name not in FOLDERS:
                raise ValueError(f"unexpected record directory: {folder}")
            for path in sorted(folder.iterdir()):
                if not rules.checked(path).is_file() or path.suffix != ".yaml":
                    raise ValueError(f"unexpected record path: {path}")
                identity.validate(path.stem)
                row = rules.read(path)
                if (not isinstance(row, dict) or row.get("type") != FOLDERS[folder.name]
                        or row.get("uid") != path.stem):
                    raise ValueError(f"record path mismatch: {path}")
                rows.append(row)
    policy = rules.load(project["platforms"])
    if policy["errors"]:
        raise ValueError(f"invalid policies: {policy['errors']}")
    reserved = set(policy["scopes"]) | set(policy["effective"])
    catalog = profiles.catalog(reserved)
    index = validate(rows, specs, reserved, diagnostic=diagnostic, catalog=catalog)
    policy["profile_catalog"] = catalog
    policy["profile_status"] = profiles.resolve(project, catalog, policy)
    identity.bind_profile_uids(profiles.identifiers(catalog))
    reserved.update(profiles.identifiers(catalog))
    for row in rows:
        if row["type"] == "DEVICE":
            profile = rules.checked(rules.ROOT / row["profile"])
            if not profile.is_file():
                raise ValueError(f"missing device profile: {profile}")
    if not diagnostic:
        import code_events
        import conflicts
        history = code_events.History(index, code_events.read(), reserved)
        for row in index.values():
            if row["type"] == "APPROVAL" and row.get("proposal_uid"):
                history.require_live_subject(row["uid"])
        issues = conflicts.diagnose(history)
        if issues:
            raise ValueError(f"code conflicts: {issues}")
        import lifecycle
        policy["assessment"] = lifecycle.assess(index, policy, history.events)
        history.include_baselines(lifecycle.auxiliary(index, policy, history.events)["QA_BASELINE"])
    if with_history:
        if diagnostic:
            raise ValueError("context requires verified history")
        return index, policy, history
    return index, policy


def scoped(index, history, key, kind, parent=None):
    if key in index:
        row = require(index, key, {kind}, "context scope")
    else:
        found = [r for r in index.values() if r["type"] == kind
                 and (parent is None or r.get("parent_uid") == parent)
                 and key in (r["code"], full_code(r, index))]
        if len(found) != 1:
            raise ValueError("ambiguous or missing scope, specify UID")
        row = found[0]
        history.check_lookup(row, full="/" in key)
    if parent is not None and row.get("parent_uid") != parent:
        raise ValueError("foreign parent")
    history.require_live_subject(row["uid"])
    return row


def full_code(row, index):
    parts = [row["code"]]
    while "parent_uid" in row:
        row = index[row["parent_uid"]]
        parts.append(row["code"])
    if row["type"] == "DEVICE":
        parts.append(index[row["project_uid"]]["code"])
    return "/".join(reversed(parts))


def lookup(index, code):
    found = [r for r in index.values() if code in (r["code"], full_code(r, index))]
    if not found:
        raise ValueError(f"unknown code: {code}")
    if len(found) > 1:
        raise ValueError("ambiguous: " + ", ".join(sorted(full_code(r, index) for r in found)))
    return found[0]


def render(index):
    children = {}
    for row in index.values():
        children.setdefault(row.get("parent_uid"), []).append(row)

    def visit(row, depth):
        device = " [" + index[row["device_uid"]]["code"] + "]" if "device_uid" in row else ""
        yield f"{'  ' * depth}{row['code']}  {row['name']}{device}"
        for child in sorted(children.get(row["uid"], []), key=order):
            yield from visit(child, depth + 1)

    def order(row):
        return row["type"], int(row["code"].split("-")[1])

    yield from visit(next(r for r in children[None] if r["type"] == "PROJECT"), 0)
    yield "Devices"
    for row in sorted(children[None], key=order):
        if row["type"] == "DEVICE":
            yield from visit(row, 1)


def main():
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group(required=True)
    for flag in ("validate", "tree", "devices"):
        options.add_argument("--" + flag, action="store_true")
    options.add_argument("--code")
    options.add_argument("--uid")
    args = parser.parse_args()
    try:
        index, policy = read_records()
        if args.tree:
            print("\n".join(render(index)))
            return 0
        if args.devices:
            data = [r for r in index.values() if r["type"] == "DEVICE"]
        elif args.validate:
            data = {"records": len(index), "rules": len(policy["effective"]),
                    "rule_sets": len(policy["scopes"]), "errors": []}
        else:
            if args.uid is not None:
                identity.validate(args.uid)
                row = require(index, args.uid, set(identity.RECORD_PREFIXES), "lookup")
            else:
                row = lookup(index, args.code)
                import code_events
                history = code_events.History(index, code_events.read())
                history.check_lookup(row, full="/" in args.code)
            data = {**row, "full_code": full_code(row, index)}
        print(json.dumps(data, indent=2, sort_keys=True))
        return 0
    except INVALID as exc:
        print(f"Records check failed: {exc}", file=sys.stderr)
        return 2
