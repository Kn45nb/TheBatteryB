"""Read-only Profile Engine. A selected profile never grants authority."""
import argparse
from copy import deepcopy
import itertools
import json
import sys

import identity
import rules

VERSION = "0.9.0"
LEGACY = "0.5.0"
CODES = {"management": ("ESSENTIAL", "STANDARD", "ADVANCED"),
         "autonomy": ("MANUAL", "ASSISTED", "DELEGATED")}
SYNC = ("BASIC", "COORDINATED")


def document(path, schema):
    data = rules.read(rules.checked(path))
    if not rules.matches(data, schema):
        raise ValueError(f"invalid profile data: {path}")
    return data


def catalog(reserved=()):
    """Load from the current checkout, including isolated test replicas."""
    base = rules.ROOT / ".core"
    folder = rules.checked(base / "profiles")
    schema = rules.read(rules.checked(base / "schemas/PROFILE.schema.json"))
    caps = document(folder / "CAPABILITIES.yaml",
                    rules.read(rules.checked(base / "schemas/CAPABILITIES.schema.json")))
    used = set(reserved)
    result = {}
    for axis, codes in CODES.items():
        directory = rules.checked(folder / axis)
        if {p.name for p in directory.iterdir()} != {c + ".yaml" for c in codes}:
            raise ValueError(f"unexpected or missing {axis} profile")
        items = result[axis] = {}
        for code in codes:
            row = document(directory / (code + ".yaml"), schema)
            identity.profile_identity(row, axis, code, used)
            items[code] = row
        keys = caps[axis]
        if any(set(r["capabilities"]) != set(keys) for r in items.values()):
            raise ValueError(f"capability keys disagree: {axis}")
        for key, allowed in keys.items():
            if set(allowed) != {r["capabilities"][key] for r in items.values()}:
                raise ValueError(f"capability values disagree: {key}")
    return result


def identifiers(data):
    return {p["uid"] for group in data.values() for p in group.values()}


def selected(project, data):
    version = project["schema_version"]
    if project["sync_mode"] not in SYNC:
        raise ValueError("unknown sync mode")
    if version == LEGACY:
        if any(k in project for k in CODES):
            raise ValueError("legacy project cannot select profiles")
        return None
    if version != VERSION:
        raise ValueError("unsupported Project schema")
    result = {}
    for axis in CODES:
        uid = project[axis]["profile_uid"]
        row = next((r for r in data[axis].values() if r["uid"] == uid), None)
        if row is None:
            raise ValueError(f"missing or wrong {axis} profile: {uid}")
        result[axis] = row
    return result


def plan(project, data, management=None, autonomy=None):
    """Preview only. Never change the checkout, timestamps or access rights."""
    current = selected(project, data)
    target = deepcopy(project)
    target["schema_version"] = VERSION
    for axis, code in (("management", management), ("autonomy", autonomy)):
        default = current[axis]["code"] if current else CODES[axis][1]
        row = data[axis][code or default]
        target[axis] = {"profile_uid": row["uid"]}
    return target


def resolve(project, data, report):
    guards = rules.profile_guards(report)
    chosen = selected(project, data)
    sync = project["sync_mode"]
    # Execution remains subject to current per-file and functional review.
    tracking = dict(task_tracking="RECORD_VALIDATION", subtask_tracking="OPTIONAL_ONE_LEVEL",
                    session_tracking="RECORD_VALIDATION", device_tracking="ASSIGNMENT_CHECKS",
                    lifecycle_tracking="CURRENT_CORE_CHECKS", approval_tracking="REQUIRED_FOR_CLOSURE",
                    verification_tracking="REQUIRED_FOR_CLOSURE", event_tracking="CODE_LIFECYCLE_QA",
                    qa_tracking="ENABLED", checkpoint_tracking="ENABLED",
                    handoff_tracking="REQUIRED_FOR_CLOSURE", audit_tracking="EXISTING_EVENTS_ONLY")
    effective = dict(data["autonomy"]["MANUAL"]["capabilities"])
    for op in effective:
        effective[op] = "AUTO" if op in ("read_allowed", "analyze") else "EXPLICIT"
    effective["git_destructive"] = "LOCKED"
    if chosen and chosen["autonomy"]["capabilities"]["source_code_write"] != "EXPLICIT":
        effective["source_code_write"] = "FUNCTION_APPROVED"
    if "ordinary_related_in_scope" not in guards["RUL-003"]["value"]:
        effective["read_allowed"] = "EXPLICIT"
    unsupported = ["management_automation", "delegated_grants", "automatic_session_creation",
                   "automatic_context_generation"]
    if sync == "COORDINATED":
        unsupported.append("claim_release")
    requested = {axis: chosen[axis]["code"] if chosen else None for axis in CODES}
    capabilities = {axis: dict(chosen[axis]["capabilities"]) if chosen else {} for axis in CODES}
    limits = {
        "allowed_reads_only": ["RUL-001", "RUL-002", "RUL-003"],
        "write_review": ["RUL-004", "RUL-026", "RUL-028", "RUL-029"],
        "historical_review": ["RUL-030"],
        "governance_per_file": ["RUL-005"],
        "source_code_by_function": ["RUL-006"],
        "separate_git_approval": ["RUL-007"],
        "completion_checks": ["RUL-027"],
    }
    return dict(project_uid=project["uid"], schema_version=project["schema_version"],
                compatibility="CURRENT" if chosen else "LEGACY", migration_available=not chosen,
                requested=requested, sync_mode=sync, resolved=capabilities,
                effective=dict(management=tracking, autonomy=effective,
                               sync="BASIC" if sync == "BASIC" else "UNSUPPORTED"),
                restrictions=limits, rule_sources=guards, unsupported=unsupported,
                grants_issued=False)


def matrix(project, data, report):
    result = []
    for m, a, mode in itertools.product(*CODES.values(), SYNC):
        target = plan(project, data, m, a)
        target["sync_mode"] = mode
        status = resolve(target, data, report)
        result.append(dict(management=m, autonomy=a, sync_mode=mode,
                           effective=status["effective"], unsupported=status["unsupported"]))
    return result


def main():
    import records
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    commands = parser.add_mutually_exclusive_group(required=True)
    for name in ("list", "status", "effective", "validate", "matrix", "explain", "plan-migration"):
        commands.add_argument("--" + name, action="store_true")
    for axis, choices in CODES.items():
        parser.add_argument("--" + axis, choices=choices)
    args = parser.parse_args()
    if not args.plan_migration and (args.management or args.autonomy):
        parser.error("profile choices require --plan-migration")
    try:
        index, report = records.read_records()
        project = next(row for row in index.values() if row["type"] == "PROJECT")
        data = report["profile_catalog"]
        status = report["profile_status"]
        output = status
        if args.list:
            output = data
        elif args.validate:
            output = dict(valid=True, profiles=len(identifiers(data)), project=project["uid"],
                          compatibility=status["compatibility"], unsupported=status["unsupported"])
        elif args.matrix:
            output = matrix(project, data, report)
        elif args.plan_migration:
            target = plan(project, data, args.management, args.autonomy)
            records.check_fields(target, records.schemas()["PROJECT"])
            output = dict(preview_only=True, before=project, after=target,
                          analysis=resolve(target, data, report))
        elif args.status:
            output = {k: status[k] for k in ("schema_version", "compatibility", "requested",
                                              "sync_mode", "migration_available", "unsupported")}
        elif args.effective:
            output = {k: status[k] for k in ("effective", "restrictions", "unsupported", "grants_issued")}
        print(json.dumps(output, indent=2))
        return 0
    except records.INVALID as exc:
        print(f"Profile check failed: {exc}", file=sys.stderr)
        return 2
