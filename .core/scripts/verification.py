"""Evidence applies only to the checked version and scope."""
from approvals import moment


def validate(row):
    if row["status"] in {"PASSED", "FAILED", "PARTIAL"}:
        if not all(row[key] for key in ("expected", "actual", "checked_at", "evidence")):
            raise ValueError("missing verification evidence")
    if row["checked_at"] and moment(row["checked_at"]) > moment(row["updated_at"]):
        raise ValueError("check later than record")


def applicable(row, subject, revision):
    validate(row)
    return (row["parent_uid"] == subject and row["revision"] == revision
            and not row["invalidated"] and row["status"] == "PASSED")
