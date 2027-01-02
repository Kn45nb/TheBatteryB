"""Generate and validate UUIDv7 in memory. Persistence belongs to the caller."""
import argparse
from contextvars import ContextVar
import uuid
import re


def validate(text):
    """Accept only canonical lowercase UUIDv7 with RFC variant."""
    if not isinstance(text, str):
        raise ValueError("expected UUID text")
    item = uuid.UUID(text)
    if str(item) != text or item.variant != uuid.RFC_4122 or item.version != 7:
        raise ValueError("invalid UUIDv7")
    return item


RECORD_PREFIXES = {"PROJECT": "PRJ", "BRANCH": "BR", "TASK": "TSK",
                   "SUBTASK": "SUB", "SESSION": "SES", "DEVICE": "DEV"}


WORK_RECORD_TYPES = tuple(RECORD_PREFIXES)
RECORD_PREFIXES.update(QUESTION="Q", APPROVAL="APR", VERIFICATION="VER")


# Each CLI load binds its verified catalog before processing history or new events.
_profile_uids = ContextVar("profile_uids", default=frozenset())


def bind_profile_uids(uids):
    _profile_uids.set(frozenset(uids))


def profile_identity(row, axis, code, used):
    """Verify a catalog entry without allocating a work record or a Code event."""
    uid = row["uid"]
    validate(uid)
    if row["type"] != axis.upper() + "_PROFILE" or row["code"] != code:
        raise ValueError(f"profile type or filename mismatch: {code}")
    if uid in used:
        raise ValueError(f"duplicate profile UID: {uid}")
    used.add(uid)


def decision_uid():
    """One transient UUID for a proposal, decision or event. Never a grant."""
    return generate()


def reserve_aux(row, stem, used):
    uid = row["uid"]
    validate(uid)
    if uid in used or uid in _profile_uids.get() or uid != stem:
        raise ValueError(f"duplicate or misnamed auxiliary UID: {uid}")
    used.add(uid)


def record_identity(row, used):
    """Check type and code syntax and reserve a UUID across all loaded objects."""
    uid = row["uid"]
    validate(uid)
    if uid in used:
        raise ValueError(f"duplicate UID: {uid}")
    number = code_number(row["type"], row["code"])
    used.add(uid)
    return number


def code_number(kind, code):
    prefix = RECORD_PREFIXES.get(kind)
    if not prefix or not isinstance(code, str) or not re.fullmatch(
            prefix + r"-(00[1-9]|0[1-9][0-9]|[1-9][0-9]{2,})", code):
        raise ValueError(f"invalid {kind} code: {code}")
    return int(code.split("-")[1])


def event_identity(event, used):
    uid = event["uid"]
    validate(uid)
    if uid in used or uid in _profile_uids.get():
        raise ValueError(f"duplicate event UID: {uid}")
    code_number(event["subject_type"], event["code"])
    used.add(uid)


def rule_number(code):
    """Read a canonical scope-local RUL code without accepting aliases."""
    if not isinstance(code, str) or not re.fullmatch(r"RUL-(00[1-9]|0[1-9][0-9]|[1-9][0-9]{2,})", code):
        raise ValueError(f"invalid rule code: {code}")
    return int(code[4:])


def check_scope(registry, rows, used):
    """Reserve verified IDs globally. Codes and semantic keys are local to the owner."""
    scope = registry["uid"]
    validate(scope)
    ids = {scope}
    codes, keys = set(), set()
    expected = {}
    for entry in registry["allocations"]:
        uid, code = entry["uid"], entry["code"]
        validate(uid)
        number = rule_number(code)
        if uid in ids or number in codes:
            raise ValueError(f"duplicate allocation: {uid} {code}")
        ids.add(uid)
        codes.add(number)
        expected[uid] = code
    if not codes or max(codes) > registry["last_number"]:
        raise ValueError("invalid allocation counter")
    if used.intersection(ids):
        raise ValueError("UID reused by another scope")
    for row in rows:
        uid = row["uid"]
        if expected.pop(uid, None) != row["code"]:
            raise ValueError(f"missing, duplicate or inconsistent allocation: {uid}")
        if row["key"] in keys:
            raise ValueError(f"duplicate key: {row['key']}")
        keys.add(row["key"])
    if expected:
        raise ValueError(f"missing declarations: {sorted(expected)}")
    used.update(ids)


def generate():
    """Return a transient ID. Never substitute another UUID version."""
    if not callable(getattr(uuid, "uuid7", None)):
        raise RuntimeError("uuid.uuid7 unavailable. Run core.cmd doctor")
    text = str(uuid.uuid7())
    validate(text)
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", required=True, action="store_true",
                        help="check generator without printing or storing IDs")
    parser.parse_args()
    if len({generate() for _ in range(128)}) != 128:
        raise RuntimeError("duplicate UUIDv7")
    print("UUIDv7 OK (128 transient samples)")


if __name__ == "__main__":
    main()
