"""Append-only decisions and outcomes, with no implicit approval on partial writes."""
import approval_evidence
import approvals
import proposals


def replay(plan, decision, events):
    import lifecycle
    proposals.bind(plan, decision)
    chains = lifecycle.chains(events, "approval_uid")
    if set(chains) != {decision["uid"]}:
        raise ValueError("missing or unrelated decision event")
    used, closed = set(), False
    last = approvals.moment(decision["created_at"])
    if len({e["uid"] for e in events}) != len(events):
        raise ValueError("duplicate event UID")
    for n, event in enumerate(chains[decision["uid"]]):
        proposals.schema(event, "APPROVAL_EVENT")
        action, item = event["action"], event["item"]
        when = approvals.moment(event["created_at"])
        if (closed or when < last or (action == "DECIDED") != (n == 0)
                or event["decision_digest"] != proposals.digest(decision)
                or event["project_uid"] != plan["project_uid"]):
            raise ValueError("invalid decision chain")
        last = when
        if action in {"PERFORMED", "FAILED"}:
            if (item not in decision["items"] or item in used
                    or not approvals.moment(plan["starts_at"]) <= when < approvals.moment(plan["expires_at"])
                    or plan["kind"] not in {"EXECUTION", "DELEGATION"}):
                raise ValueError("invalid execution event")
            used.add(item)
        elif item:
            raise ValueError("unexpected item")
        closed = action in {"REVOKED", "COMPLETED", "FAILED"} or decision["status"] == "REJECTED"
    return used, closed, last


def validate(index, aux):
    plans = {p["uid"]: p for p in aux.get("PROPOSAL", [])}
    for p in plans.values():
        proposals.validate(p)
        owner, session = index[p["parent_uid"]], index[p["session_uid"]]
        if (p["project_uid"] != owner["project_uid"] or owner["type"] not in {"TASK", "SUBTASK"} or session["type"] != "SESSION"
                or session["parent_uid"] != owner["uid"] or session["device_uid"] != p["device_uid"]):
            raise ValueError("proposal scope mismatch")
    groups, selected = {}, set()
    for e in aux.get("APPROVAL_EVENT", []):
        groups.setdefault(e["approval_uid"], []).append(e)
    for a in index.values():
        if a["type"] != "APPROVAL" or not approvals.hybrid(a):
            continue
        p = plans[a["proposal_uid"]]
        replay(p, a, groups.pop(a["uid"], []))
        keys = {(p["uid"], item) for item in a["items"]}
        if selected & keys:
            raise ValueError("conflicting decisions, submit a new proposal")
        selected.update(keys)
    if groups:
        raise ValueError("orphan approval events")
    for row in aux.get("HISTORICAL_ACCEPTANCE", []):
        approval_evidence.historical(row, index)


def append(plan, decision, history, action, item, detail, timestamp):
    """Build and validate the next immutable event in memory before saving it."""
    import identity
    event = dict(type="APPROVAL_EVENT", schema_version="0.10.0", uid=identity.decision_uid(),
                 project_uid=plan["project_uid"], created_at=timestamp, approval_uid=decision["uid"],
                 previous_uid=history[-1]["uid"] if history else "", action=action, item=item,
                 decision_digest=proposals.digest(decision), detail=detail)
    replay(plan, decision, [*history, event])
    return event


def status(plan, decision, events, at=None):
    from datetime import datetime
    used, closed, last = replay(plan, decision, events)
    now = approvals.moment(at) if at else datetime.now().astimezone()
    if decision["status"] == "REJECTED":
        return "REJECTED"
    if now < last:
        return "INVALID"
    if closed:
        return next(e["action"] for e in events if e["action"] in {"COMPLETED", "REVOKED", "FAILED"})
    if len(used) == len(decision["items"]):
        return "CONSUMED"
    if now >= approvals.moment(plan["expires_at"]):
        return "EXPIRED"
    if now < approvals.moment(plan["starts_at"]):
        return "PENDING"
    return "UNVERIFIED"


def record_event(plan, decision, event, reviewed_path, reviewed_digest):
    """Host-only: append a reviewed event to an already recorded decision. No upsert."""
    import json
    import lifecycle
    import records
    import rules
    import code_events
    index, report = records.read_records()
    aux = lifecycle.auxiliary(index, report, code_events.read())
    if index.get(decision["uid"]) != decision or plan not in aux["PROPOSAL"]:
        raise ValueError("stale decision or proposal")
    path = records.CONTEXT / lifecycle.AUX["APPROVAL_EVENT"] / (event["uid"] + ".yaml")
    if (event["approval_uid"] != decision["uid"] or proposals.digest(event) != reviewed_digest
            or path.relative_to(rules.ROOT).as_posix() != reviewed_path):
        raise ValueError("event outside review")
    history = [e for e in aux["APPROVAL_EVENT"] if e["approval_uid"] == decision["uid"]]
    replay(plan, decision, [*history, event])
    reserved = set(index) | set(report["effective"]) | set(report["scopes"])
    reserved.update(e["uid"] for e in code_events.read())
    reserved.update(e["uid"] for rows in aux.values() for e in rows)
    import identity
    identity.reserve_aux(event, path.stem, reserved)
    with rules.checked(path).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(event, ensure_ascii=False, indent=2) + "\n")
    records.read_records()
