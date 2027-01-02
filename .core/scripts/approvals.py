"""Evaluate recorded approvals. No function here grants permissions."""
from datetime import datetime


def moment(value):
    result = datetime.fromisoformat(value) if isinstance(value, str) else value
    if not isinstance(result, datetime) or result.tzinfo is None:
        raise ValueError("a timestamp with timezone is required")
    return result


def hybrid(row):
    return row.get("schema_version") == "0.10.0"


def validate(row):
    if hybrid(row):
        if (len(set(row["items"])) != len(row["items"]) or not row["items"]
                or row["created_at"] != row["updated_at"]
                or (row["status"] == "REJECTED" and not row["reason"])):
            raise ValueError("inconsistent immutable decision")
        moment(row["created_at"])
        return
    start, end = moment(row["starts_at"]), moment(row["expires_at"])
    if end <= start or (row["revoked_at"] and moment(row["revoked_at"]) < start):
        raise ValueError("invalid approval window")
    state = row["status"]
    if state in {"APPROVED", "EXPIRED", "REVOKED"} and not (row["approver"] and row["evidence"]):
        raise ValueError("missing decision evidence")
    if state in {"REVOKED", "REJECTED"} and not row["reason"]:
        raise ValueError("missing decision reason")
    if row["revoked_at"] and state != "REVOKED":
        raise ValueError("inconsistent revocation")
    if state == "REVOKED" and not row["revoked_at"]:
        raise ValueError("missing revocation time")
    if row["revoked_at"] and moment(row["revoked_at"]) > moment(row["updated_at"]):
        raise ValueError("revocation later than record")
    if state == "EXPIRED" and end > moment(row["updated_at"]):
        raise ValueError("premature expiration")
    path = row["resource"]
    if path.startswith("/") or "\\" in path or ":" in path or any(
            p in {"", ".", ".."} for p in path.split("/")):
        raise ValueError("expected exact relative resource")


def effective(row, at=None):
    validate(row)
    if hybrid(row):
        return "REJECTED" if row["status"] == "REJECTED" else "UNVERIFIED"
    when = moment(at) if at is not None else datetime.now().astimezone()
    state = row["status"]
    if state not in {"APPROVED", "REVOKED", "EXPIRED"}:
        return state
    if when < moment(row["starts_at"]):
        return "PENDING"
    if row["revoked_at"] and when >= moment(row["revoked_at"]):
        return "REVOKED"
    if when >= moment(row["expires_at"]):
        return "EXPIRED"
    return "APPROVED"


def covers(row, *, subject, device, operation, resource, proposal, revision, at=None):
    if hybrid(row) or (row.get("schema_version") == "0.7.0" and at is None):
        return False
    expected = (subject, device, operation, resource, proposal, revision)
    actual = tuple(row[key] for key in ("parent_uid", "device_uid", "operation", "resource",
                                        "proposal", "revision"))
    return actual == expected and effective(row, at) == "APPROVED"


def performed(row, subject, revision):
    if hybrid(row):
        return False  # recorded evidence cannot verify itself for closure
    at = row["performed_at"]
    return bool(at and moment(at) <= moment(row["updated_at"]) and covers(
        row, subject=subject, device=row["device_uid"], operation=row["operation"],
        resource=row["resource"], proposal=row["proposal"], revision=revision, at=at))
