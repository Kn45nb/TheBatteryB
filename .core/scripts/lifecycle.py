"""Validate the four independent axes and read immutable work histories."""
import argparse
from collections import defaultdict
import json
import sys

import approvals
import identity
import qa
import records
import rules
import verification

AUX = {"PROPOSAL": "proposals", "APPROVAL_EVENT": "events/approvals",
       "HISTORICAL_ACCEPTANCE": "verification/historical",
       "QA_BASELINE": "qa/baselines", "CHECKPOINT": "qa/checkpoints",
       "LIFECYCLE_EVENT": "events/lifecycle", "QA_EVENT": "events/qa"}


def settings(report):
    # Select policy owners by Core UID. A local key collision cannot shadow them.
    values = {r["key"]: r["value"] for r in report["effective"].values()
              if r["owner"] == "Core"}
    if not all(values.get(k) is True for k in ("permissions.require_valid_approval",
                                              "workflow.require_completion_checks")):
        raise ValueError("missing lifecycle guard")
    return values


def auxiliary(index, report, events):
    seen = set(index) | set(report["scopes"]) | set(report["effective"]) | {e["uid"] for e in events}
    project = next(u for u, r in index.items() if r["type"] == "PROJECT")
    result = {k: [] for k in AUX}
    for kind, location in AUX.items():
        folder = rules.checked(records.CONTEXT / location)
        if not folder.exists():
            continue
        spec = rules.read(rules.checked(rules.ROOT / ".core/schemas" / (kind + ".schema.json")))
        for path in sorted(folder.iterdir()):
            if not rules.checked(path).is_file() or path.suffix != ".yaml":
                raise ValueError(f"unexpected auxiliary path {path}")
            row = rules.read(path)
            if not rules.matches(row, spec) or row["project_uid"] != project:
                raise ValueError(f"invalid {kind} at {path}")
            identity.reserve_aux(row, path.stem, seen)
            approvals.moment(row["created_at"])
            result[kind].append(row)
    return result


def chains(events, field):
    pending = defaultdict(dict)
    result = {}
    for e in events:
        links = pending[e[field]]
        if e["previous_uid"] in links:
            raise ValueError("forked event chain")
        links[e["previous_uid"]] = e
    for uid, links in pending.items():
        ordered, cursor = [], ""
        while cursor in links:
            event = links.pop(cursor)
            ordered.append(event)
            cursor = event["uid"]
        if links:
            raise ValueError("broken or cyclic event chain")
        result[uid] = ordered
    return result


def transition(previous, current):
    status = current["status"]
    if status in {"PAUSED", "BLOCKED"}:
        if not current["reason"] or not current["resume_condition"]:
            raise ValueError("pause/block requires reason and resume condition")
        if previous and previous["phase"] != current["phase"]:
            raise ValueError("pause/block must retain phase")
    if status == "CANCELLED" and not current["reason"]:
        raise ValueError("cancellation requires a reason")
    if previous and previous["status"] in {"COMPLETED", "CANCELLED"}:
        if (current["action"] != "REOPEN" or not current["reason"]
                or status != "ACTIVE" or previous["revision"] == current["revision"]):
            raise ValueError("reopening requires reason, fresh revision and approval review")
    elif current.get("action") == "REOPEN":
        raise ValueError("not closed")


def blockers(row, index):
    life = row["lifecycle"]
    uid, rev = row["uid"], life["revision"]
    errors = []
    if not life["criteria_met"]:
        errors.append("criteria")
    if not life["handoff"]:
        errors.append("handoff")
    if life["conflicts"]:
        errors.append("conflicts")
    for field, refs in (("subtask", life["required_subtask_uids"]),
                        ("dependency", row.get("depends_on", []))):
        if any(index[u].get("lifecycle", {}).get("status") != "COMPLETED" for u in refs):
            errors.append(field)
    # Preserve earlier revisions for audit. A new revision needs its own evidence.
    current = [index[u] for u in life["approval_uids"] if index[u]["revision"] == rev]
    checked = [index[u] for u in life["verification_uids"] if index[u]["revision"] == rev]
    if not current or not all(approvals.performed(a, uid, rev) for a in current):
        errors.append("approval")
    if not checked or not all(verification.applicable(v, uid, rev) for v in checked):
        errors.append("verification")
    elif set(life["invalidated_uids"]).intersection(
            u for u in life["verification_uids"] if index[u]["revision"] == rev):
        errors.append("verification")
    return errors


def validate(index, aux, policy):
    import approval_events
    approval_events.validate(index, aux)
    plans = {p["uid"]: p for p in aux.get("PROPOSAL", [])}
    events = chains(aux.get("APPROVAL_EVENT", []), "approval_uid")

    def state(uid):
        row = index[uid]
        if approvals.hybrid(row):
            return approval_events.status(plans[row["proposal_uid"]], row, events[uid])
        return approvals.effective(row)

    histories = chains(aux["LIFECYCLE_EVENT"], "scope_uid")
    decisions = defaultdict(lambda: {"APPROVAL": set(), "VERIFICATION": set()})
    for uid, row in index.items():
        kind = row["type"]
        if kind == "SESSION" and row.get("qa_scope_uid", row["parent_uid"]) != row["parent_uid"]:
            raise ValueError("Session must continue its work scope")
        if kind not in ("APPROVAL", "VERIFICATION"):
            continue
        records.require(index, row["device_uid"], {"DEVICE"}, "decision Device")
        key = "permissions.approval_values" if kind == "APPROVAL" else "workflow.verification_values"
        if row["status"] not in policy[key]:
            raise ValueError("invalid decision status")
        (approvals if kind == "APPROVAL" else verification).validate(row)
        decisions[row["parent_uid"]][kind].add(uid)
    result = {}
    for uid, row in index.items():
        if "lifecycle" not in row:
            if uid in histories:
                raise ValueError("events without lifecycle")
            continue
        life = row["lifecycle"]
        history = histories.pop(uid, [])
        if row["type"] in records.WORK and not history:
            raise ValueError("missing work lifecycle history")
        prev = None
        for event in history:
            if approvals.moment(event["created_at"]) > approvals.moment(row["updated_at"]):
                raise ValueError("lifecycle event newer than record")
            if event["action"] == "REOPEN" and prev:
                stale = {u for u in life["verification_uids"]
                         if u in index and index[u].get("revision") == prev["revision"]}
                if not stale <= set(event["invalidated_uids"]):
                    raise ValueError("reopen requires invalidating earlier results")
            records.require(index, event["device_uid"], {"DEVICE"}, "event Device")
            if (prev is None) != (event["action"] == "INIT"):
                raise ValueError("invalid INIT position")
            if (event["action"] == "CANCEL") != (event["status"] == "CANCELLED"):
                raise ValueError("invalid cancellation")
            if (event["status"] not in policy["workflow.status_values"]
                    or event["phase"] not in policy["workflow.phase_values"]):
                raise ValueError("unknown lifecycle value")
            transition(prev, event)
            prev = event
        if prev and any(prev[k] != life[k] for k in ("status", "phase", "revision", "reason",
                                                       "resume_condition", "invalidated_uids")):
            raise ValueError("lifecycle differs from last event")
        if (life["status"] not in policy["workflow.status_values"]
                or life["phase"] not in policy["workflow.phase_values"]):
            raise ValueError("invalid lifecycle value")
        transition(None, life)
        for field, kind in [("approval_uids", "APPROVAL"), ("verification_uids", "VERIFICATION")]:
            if set(life[field]) != decisions[uid][kind]:
                raise ValueError(f"inconsistent {kind} references")
        for child in life["required_subtask_uids"]:
            if records.require(index, child, {"SUBTASK"}, "required child")["parent_uid"] != uid:
                raise ValueError("foreign subtask")
        if not set(life["invalidated_uids"]) <= set(life["verification_uids"]):
            raise ValueError("foreign invalidation")
        errors = blockers(row, index)
        if life["status"] == "CANCELLED":
            errors.extend("dependent:" + u for u, item in index.items()
                          if uid in item.get("depends_on", []))
        if life["status"] == "COMPLETED" and errors:
            raise ValueError(f"{uid} completion blocked: {errors}")
        result[uid] = dict(code=records.full_code(row, index), status=life["status"],
                           phase=life["phase"], completion_blockers=errors,
                           approvals={u: state(u) for u in life["approval_uids"]},
                           verifications={u: index[u]["status"] for u in life["verification_uids"]})
    if histories:
        raise ValueError("orphan lifecycle history")
    return result


def assess(index, report, events):
    config = settings(report)
    aux = auxiliary(index, report, events)
    return validate(index, aux, config), qa.evaluate(index, aux, config, chains)


def main(command):
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    options = {"lifecycle": ["status", "code", "validate"], "qa": ["status", "list", "scope", "checkpoints"],
               "approvals": ["list", "validate"], "verification": ["list", "validate"]}
    for flag in options[command]:
        group.add_argument("--" + flag, action="store" if flag in {"code", "scope"} else "store_true")
    args = parser.parse_args()
    try:
        index, report = records.read_records()
        states, counts = report["assessment"]
        if command == "qa":
            if args.list:
                data = [r for r in index.values() if r["type"] == "QUESTION"]
            elif args.scope:
                data = counts[args.scope]
            elif args.checkpoints:
                data = {u: {k: v for k, v in r.items() if k not in {"baseline", "conclusions"}}
                        for u, r in counts.items()}
            else:
                data = counts
        elif command == "lifecycle":
            data = states
            if args.code:
                row = records.lookup(index, args.code)
                data = states[row["uid"]]
        else:
            kind = "APPROVAL" if command == "approvals" else "VERIFICATION"
            data = [dict(r, effective=states[r["parent_uid"]]["approvals"][r["uid"]]
                         if approvals.hybrid(r) else "LEGACY") if kind == "APPROVAL" else
                    dict(r, applicable=(r["uid"] not in index[r["parent_uid"]].get(
                        "lifecycle", {}).get("invalidated_uids", []) and verification.applicable(
                            r, r["parent_uid"], index[r["parent_uid"]].get("lifecycle", {}).get("revision"))))
                    for r in index.values() if r["type"] == kind]
        if getattr(args, "validate", False):
            data = {"count": len(data), "errors": []}
        print(json.dumps(data, indent=2, sort_keys=True))
        return 0
    except records.INVALID as exc:
        print(f"{command} check failed: {exc}", file=sys.stderr)
        return 2
