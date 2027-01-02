"""Inspect local Code history. Only an explicitly approved plan can write files."""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile

import code_events as log
import conflicts
import identity
import moves
import records
import rules


def load():
    index, policy = records.read_records(diagnostic=True)
    if policy["errors"]:
        raise ValueError("invalid rule policy")
    reserved = set(policy["scopes"]) | set(policy["effective"])
    import lifecycle
    history = log.History(index, log.read(), reserved)
    auxiliary = lifecycle.auxiliary(index, policy, history.events)
    import approval_events
    approval_events.validate(index, auxiliary)
    for row in auxiliary["PROPOSAL"]:
        history.require_live_subject(row["parent_uid"])
    history.include_baselines(auxiliary["QA_BASELINE"])
    reserved.update(row["uid"] for group in auxiliary.values() for row in group)
    return history, reserved


def record_path(row):
    if row["type"] == "PROJECT":
        return records.CONTEXT / "PROJECT.yaml"
    folder = next(f for f, kind in records.FOLDERS.items() if kind == row["type"])
    return records.CONTEXT / "records" / folder / (row["uid"] + ".yaml")


def request(history, action, uid, target, event_uid, device, approver, reason):
    plan, row = moves.propose(history, uid, action, target)
    identity.validate(event_uid)
    records.require(history.index, device, {"DEVICE"}, "approval device")
    if not approver.strip() or not reason.strip():
        raise ValueError("approval and reason required")
    return dict(plan=plan, event_uid=event_uid, device_uid=device,
                approved_by=approver, reason=reason,
                files=[str(record_path(row).relative_to(rules.ROOT)),
                       str((log.DIRECTORY / (event_uid + ".yaml")).relative_to(rules.ROOT))])


def apply(history, reserved, proposal, approved_digest, write):
    """Re-derive from a fresh snapshot. The digest ties review to content, not authority."""
    if moves.digest(proposal) != approved_digest:
        raise ValueError("unapproved or stale plan")
    plan = proposal["plan"]
    uid = plan["subject_uid"]
    target = plan["scope_uid"] if plan["action"] == "MOVE" else None
    expected = request(history, plan["action"], uid, target, proposal["event_uid"],
                       proposal["device_uid"], proposal["approved_by"], proposal["reason"])
    if expected != proposal:
        raise ValueError("stale plan or changed inputs")
    _, row = moves.propose(history, uid, plan["action"], target)
    previous = history.chains[uid][-1]
    event = log.make(row, plan["action"], previous, proposal["device_uid"],
                     proposal["approved_by"], proposal["reason"],
                     published=previous["published"] and plan["action"] == "CONFIRM",
                     event_uid=proposal["event_uid"])
    for issue in conflicts.diagnose(history):
        if uid in issue.get("proposals", {}):
            event["retained_uid"] = issue["keep"]
    row["updated_at"] = event["created_at"]
    index = {**history.index, uid: row}
    records.validate(list(index.values()), records.schemas(), reserved, diagnostic=True)
    trial = log.History(index, history.events + [event], reserved)
    if any(i["manual"] for i in conflicts.diagnose(trial)):
        raise ValueError("manual review required")
    write(history, row, event)
    return trial


def persist(history, row, event):
    """Exclusive event creation precedes atomic record replacement. Never erase history."""
    import lifecycle
    # Recheck downstream Session, approval and Q&A links before touching the disk.
    _, policy = records.read_records(diagnostic=True)
    lifecycle.assess({**history.index, row["uid"]: row}, policy, history.events + [event])
    path = rules.checked(record_path(row))
    dest = rules.checked(log.DIRECTORY / (event["uid"] + ".yaml"))
    if dest.exists() or path.stat().st_nlink != 1:
        raise ValueError("event exists or unsafe record")
    raw = path.read_bytes()
    if rules.read(path) != history.index[row["uid"]]:
        raise ValueError("concurrent edit")
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=records.CONTEXT,
                                         suffix=".pending", delete=False) as stream:
            tmp = Path(stream.name)
            json.dump(row, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        current, _ = load()
        if moves.snapshot(current) != moves.snapshot(history) or raw != path.read_bytes():
            raise ValueError("snapshot changed")
        with dest.open("x", encoding="utf-8") as stream:
            json.dump(event, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        if path.read_bytes() != raw:
            raise ValueError("partial update: event saved, record changed")
        os.replace(tmp, path)
        tmp = None
        current, _ = load()
        if current.index[row["uid"]] != row or current.chains[row["uid"]][-1] != event:
            raise ValueError("post-write mismatch")
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)


def command(args):
    history, reserved = load()
    owner = args.scope
    if owner is not None and args.history is None and args.next is None:
        raise ValueError("--scope requires --next or --history")
    issues = conflicts.diagnose(history)
    if args.compare_stdin:
        other = json.load(sys.stdin, object_pairs_hook=rules.unique)
        if not isinstance(other, list):
            raise ValueError("expected a JSON array of records")
        specs = records.schemas()
        project_uid = next(r["uid"] for r in history.index.values() if r["type"] == "PROJECT")
        for row in other:
            records.check_fields(row, specs[row["type"]])
            if log.project(row) != project_uid:
                raise ValueError("foreign project")
        issues = conflicts.compare([*history.index.values(), *other], history.events,
                                   {u for u, c in history.chains.items() if c[-1]["published"]})
        return {"conflicts": issues}, bool(issues)
    if args.conflicts or args.validate:
        return {"records": len(history.index), "events": len(history.events),
                "conflicts": issues}, bool(issues)
    if args.list:
        return [{"uid": uid, "code": r["code"], "scope_uid": log.scope(r),
                 "state": r["code_state"], "retired": uid in history.retired}
                for uid, r in sorted(history.index.items())], bool(issues)
    if args.history is not None:
        return history.history(args.history, owner), bool(issues)
    if args.next:
        if issues or not owner:
            raise ValueError("resolve conflicts and specify --scope")
        return {"suggestion": history.next_code(args.next, owner)}, False
    action = "MOVE" if args.plan_move else "RENUMBER" if args.plan_renumber else "CONFIRM"
    uid = args.plan_move or args.plan_renumber or args.plan_confirm
    if (action == "MOVE") != (args.to is not None):
        raise ValueError("--to is required only for MOVE")
    if not (args.prepare or args.apply):
        return moves.propose(history, uid, action, args.to)[0], False
    if not all((args.device, args.approved_by, args.reason)):
        raise ValueError("specify --device, --approved-by and --reason")
    if args.apply and not args.event_uid:
        raise ValueError("missing reviewed --event-uid")
    envelope = request(history, action, uid, args.to, args.event_uid or identity.generate(),
                       args.device, args.approved_by, args.reason)
    if args.prepare:
        return {"request": envelope, "digest": moves.digest(envelope)}, False
    # A request digest alone supplies no independent decision evidence.
    raise ValueError("CLI apply requires live User evidence, use --prepare for review")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    opts = parser.add_mutually_exclusive_group(required=True)
    for flag in ("validate", "list", "conflicts", "compare-stdin"):
        opts.add_argument("--" + flag, action="store_true")
    for flag in ("history", "next", "plan-move", "plan-renumber", "plan-confirm"):
        opts.add_argument("--" + flag)
    for flag in ("scope", "to", "event-uid", "device", "approved-by", "reason"):
        parser.add_argument("--" + flag)
    write = parser.add_mutually_exclusive_group()
    write.add_argument("--prepare", action="store_true")
    write.add_argument("--apply", metavar="APPROVED_DIGEST")
    args = parser.parse_args()
    if (args.apply is not None or args.prepare or args.to is not None) and not (
            args.plan_move or args.plan_renumber or args.plan_confirm):
        parser.error("select a plan first")
    try:
        result, failed = command(args)
        print(json.dumps(result, indent=2, sort_keys=True))
        return int(failed)
    except records.INVALID as exc:
        print(f"Code check failed: {exc}", file=sys.stderr)
        return 2
