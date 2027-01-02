"""Build a reviewable proposal without changing records or Git."""
from copy import deepcopy
import hashlib
import json
import approvals
import code_events as log
import conflicts
import records
import rules


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def snapshot(history):
    return digest([history.index, sorted(history.events, key=lambda e: e["uid"])])


def check_resources(child, parent):
    def inside(path, prefix):
        path, prefix = path.rstrip("/").casefold(), prefix.rstrip("/").casefold()
        return path == prefix or path.startswith(prefix + "/")

    limits = parent["resources"]
    for role, paths in child["resources"].items():
        if role == "excluded":
            continue
        allowed = ["owned"]
        if role != "owned":
            allowed.append("shared")
        if role == "reference":
            allowed.append("reference")
        for path in paths:
            if not any(inside(path, p) for r in allowed for p in limits[r]):
                raise ValueError(f"resource outside destination assignment: {path}")
            restricted = ["excluded"]
            if role != "reference":
                restricted.append("reference")
            if role == "owned":
                restricted.append("shared")
            if any(inside(path, p) or inside(p, path) for r in restricted for p in limits[r]):
                raise ValueError(f"resource restricted at destination: {path}")


def check_move_approvals(index, uid):
    # A Task move changes the scope of its one allowed level of Subtasks too.
    affected = {uid}
    affected.update(r["uid"] for r in index.values()
                    if r["type"] == "SUBTASK" and r["parent_uid"] == uid)
    for row in index.values():
        if row["type"] != "APPROVAL" or row["parent_uid"] not in affected:
            continue
        if approvals.effective(row) in {"APPROVED", "PENDING", "UNVERIFIED"}:
            raise ValueError(f"approval {row['uid']} requires scope review before MOVE")


def propose(history, uid, action, destination=None):
    index = history.index
    if uid not in index or uid in history.retired:
        raise ValueError("missing or retired subject")
    row = index[uid]
    old, kind, code = log.slot(row)
    target = old
    issues = conflicts.diagnose(history)
    if issues and (action != "RENUMBER" or any(i["manual"] for i in issues)):
        raise ValueError("resolve conflicts first")
    if action == "MOVE":
        parent = {"TASK": "BRANCH", "SUBTASK": "TASK"}.get(kind)
        if not parent or destination == old or destination in history.retired:
            raise ValueError("invalid move")
        dest = records.require(index, destination, {parent}, "destination")
        if log.project(dest) != log.project(row):
            raise ValueError("cross-project move")
        if kind == "SUBTASK":
            check_resources(row, dest)
        check_move_approvals(index, uid)
        target = destination
        if (target, kind, code) in history.used:
            code = history.next_code(kind, target)
    elif action == "RENUMBER":
        if issues:
            proposals = {u: c for issue in issues for u, c in issue["proposals"].items()}
            if uid not in proposals:
                raise ValueError("subject is not a proposed loser")
            code = proposals[uid]
        else:
            code = history.next_code(kind, old)
    elif action != "CONFIRM" or row["code_state"] != "provisional":
        raise ValueError("invalid confirmation")
    new = deepcopy(row)
    state = "confirmed" if action == "CONFIRM" else "provisional"
    new.update(code=code, code_state=state)
    if action == "MOVE":
        new["parent_uid"] = target
    updated = {**index, uid: new}
    records.validate(list(updated.values()), records.schemas(), diagnostic=bool(issues))
    plan = dict(schema_version=log.VERSION, project_uid=log.project(row), action=action,
                subject_uid=uid, subject_type=kind, previous_uid=history.chains[uid][-1]["uid"],
                old_code=row["code"], old_scope_uid=old, code=code, scope_uid=target, state=state,
                snapshot=snapshot(history), before=records.full_code(row, index),
                after=records.full_code(new, updated),
                review=["Check integrated history and all textual references",
                        "Recheck resources, assignment and approval in the destination",
                        "Keep dependent UIDs. Do not transfer approval."])
    if not rules.matches(plan, log.schema("CODE_PLAN")):
        raise ValueError("invalid plan schema")
    return plan, new
