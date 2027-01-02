"""Append-only code history. Replay follows predecessor IDs, never wall clocks."""
from collections import defaultdict
from datetime import datetime
import identity
import records
import rules

DIRECTORY = records.CONTEXT / "events/codes"
VERSION = "0.6.0"
PARENTS = {**records.PARENTS, "PROJECT": {"PROJECT"}, "DEVICE": {"PROJECT"}}


def schema(name):
    return rules.read(rules.checked(rules.ROOT / ".core/schemas" / (name + ".schema.json")))


def scope(row):
    return row.get("parent_uid", row.get("project_uid", row["uid"]))


def project(row):
    return row.get("project_uid", row["uid"])


def slot(row):
    return scope(row), row["type"], row["code"]


def make(row, action, previous, device, approver, reason, *, published=False, event_uid=None):
    return dict(schema_version=VERSION, uid=event_uid or identity.generate(), action=action,
                subject_uid=row["uid"], subject_type=row["type"], project_uid=project(row),
                scope_uid=scope(row), code=row["code"], state=row["code_state"],
                previous_uid=previous.get("uid", ""), old_scope_uid=previous.get("scope_uid", ""),
                old_code=previous.get("code", ""), reason=reason, device_uid=device,
                approved_by=approver, published=published,
                created_at=datetime.now().astimezone().isoformat(timespec="seconds"))


def read():
    folder = rules.checked(DIRECTORY)
    events = []
    for path in sorted(folder.iterdir()):
        if not rules.checked(path).is_file() or path.suffix != ".yaml":
            raise ValueError(f"unexpected event file: {path}")
        event = rules.read(path)
        if not isinstance(event, dict) or event.get("uid") != path.stem:
            raise ValueError(f"event filename mismatch: {path}")
        events.append(event)
    return events


def transition(event, prior):
    action = event["action"]
    if not prior:
        if action not in {"BASELINE", "ALLOCATE"} or event["old_code"] or event["old_scope_uid"]:
            raise ValueError("invalid initial event")
        if action == "ALLOCATE" and event["state"] != "provisional":
            raise ValueError("allocation requires provisional state")
        return
    if prior["action"] == "RETIRE" or event["old_code"] != prior["code"] or (
            event["old_scope_uid"] != prior["scope_uid"]):
        raise ValueError("invalid predecessor or retired code")
    moved = event["scope_uid"] != prior["scope_uid"]
    changed = event["code"] != prior["code"]
    if action == "MOVE":
        valid = moved and event["subject_type"] in records.WORK and event["state"] == "provisional"
    elif action == "RENUMBER":
        valid = not moved and changed and event["state"] == "provisional"
    elif action == "CONFIRM":
        valid = not moved and not changed and prior["state"] == "provisional" and event["state"] == "confirmed"
    elif action == "RETIRE":
        valid = not moved and not changed and event["state"] == prior["state"]
    else:
        valid = False
    if not valid:
        raise ValueError(f"invalid transition {action}")


class History:
    def __init__(self, index, events, reserved=()):
        self.index = index
        self.events = events
        self.chains = {}
        self.used = defaultdict(set)
        self.high = defaultdict(int)
        self.retired = set()
        ids = set(index) | set(reserved)
        spec = schema("CODE_EVENT")
        groups = defaultdict(dict)
        for event in events:
            if not rules.matches(event, spec):
                raise ValueError("invalid CODE_EVENT schema")
            identity.event_identity(event, ids)
            if not datetime.fromisoformat(event["created_at"]).tzinfo:
                raise ValueError("missing event timezone")
            uid = event["subject_uid"]
            row = records.require(index, uid, {event["subject_type"]}, "event subject")
            if project(row) != event["project_uid"]:
                raise ValueError("foreign event project")
            records.require(index, event["device_uid"], {"DEVICE"}, "event device")
            records.require(index, event["scope_uid"], PARENTS[row["type"]], "event scope")
            if "retained_uid" in event:
                winner = event["retained_uid"]
                records.require(index, winner, {row["type"]}, "retained UID")
                if winner == uid or event["action"] != "RENUMBER":
                    raise ValueError("invalid retained UID")
            parent = event["previous_uid"]
            if parent in groups[uid]:
                raise ValueError(f"forked history for {uid} at {parent}")
            groups[uid][parent] = event

        for uid, row in index.items():
            pending = groups[uid]
            chain = []
            cursor = ""
            while cursor in pending:
                event = pending.pop(cursor)
                transition(event, chain[-1] if chain else None)
                key = event["scope_uid"], row["type"], event["code"]
                if event["action"] in {"MOVE", "RENUMBER"} and uid in self.used[key]:
                    raise ValueError("reused historical code")
                self.used[key].add(uid)
                self.high[key[:2]] = max(self.high[key[:2]], identity.code_number(*key[1:]))
                chain.append(event)
                cursor = event["uid"]
            if pending or not chain:
                raise ValueError(f"missing or cyclic history: {uid}")
            last = chain[-1]
            if (last["scope_uid"], last["code"], last["state"]) != (
                    scope(row), row["code"], row["code_state"]):
                raise ValueError(f"partial update or history mismatch: {uid}")
            if last["action"] == "RETIRE":
                self.retired.add(uid)
            self.chains[uid] = chain

        for chain in self.chains.values():
            for event in chain:
                if "retained_uid" in event:
                    old = event["old_scope_uid"], event["subject_type"], event["old_code"]
                    if event["retained_uid"] not in self.used[old]:
                        raise ValueError("retained UID has no history in that scope")

    def check_lookup(self, row, full=False):
        """A historical collision must be disambiguated with a UID."""
        while True:
            if len(self.used[slot(row)]) > 1:
                raise ValueError(f"historically ambiguous {row['code']}: use --uid")
            if not full or "parent_uid" not in row:
                break
            row = self.index[row["parent_uid"]]

    def include_baselines(self, baselines):
        for baseline in baselines:
            scope_uid = baseline["scope_uid"]
            floor = baseline["last_number"]
            for (owner, kind, code) in self.used:
                if owner == scope_uid and kind == "QUESTION" and identity.code_number(kind, code) <= floor:
                    raise ValueError("question history reuses a baseline number")
            key = (scope_uid, "QUESTION")
            self.high[key] = max(self.high[key], floor)

    def require_live_subject(self, uid):
        if uid in self.retired or uid not in self.index:
            raise ValueError("retired or missing subject")

    def next_code(self, kind, owner):
        if kind not in PARENTS:
            raise ValueError("unknown object type")
        records.require(self.index, owner, PARENTS[kind], "code scope")
        if owner in self.retired:
            raise ValueError("retired scope")
        return f"{identity.RECORD_PREFIXES[kind]}-{self.high.get((owner, kind), 0) + 1:03d}"

    def history(self, query, owner=None):
        if query in self.chains:
            return self.chains[query]
        found = {uid for (scope_uid, _, code), uids in self.used.items()
                 if query == code and owner in (None, scope_uid) for uid in uids}
        if len(found) != 1:
            raise ValueError(f"unknown or ambiguous history, specify UID: {sorted(found)}")
        return self.chains[found.pop()]
