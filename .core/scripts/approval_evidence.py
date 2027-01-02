"""Evidence is observed by the caller in a live session, never loaded as trust."""
from dataclasses import dataclass
import proposals


@dataclass(frozen=True)
class Observation:
    session_uid: str
    device_uid: str
    decision_digest: str


def observe(plan, decision, *, session_uid, device_uid, user_message):
    """Host boundary. Call only for a direct User response to this exact review."""
    proposals.bind(plan, decision)
    if (decision["source"] != "CONVERSATION" or not user_message.strip()
            or user_message != decision["evidence"] or decision["session_uid"] != session_uid
            or decision["device_uid"] != device_uid):
        raise ValueError("missing direct response in current session")
    return Observation(session_uid, device_uid, proposals.digest(decision))


def classify(plan, decision, observation=None, *, conflict=False):
    try:
        proposals.bind(plan, decision)
    except (KeyError, TypeError, ValueError, OSError):
        return "INVALID"
    if conflict:
        return "CONFLICT"
    if observation is None or decision["source"] != "CONVERSATION":
        return "UNVERIFIED"
    expected = Observation(plan["session_uid"], plan["device_uid"], proposals.digest(decision))
    return "OBSERVED" if observation == expected else "CONFLICT"


def historical(row, index):
    """Review only. No independent verifier is installed in this version."""
    proposals.schema(row, "HISTORICAL_ACCEPTANCE")
    subject, check = index[row["parent_uid"]], index[row["verification_uid"]]
    if (check.get("invalidated") or subject["type"] not in {"TASK", "SUBTASK"} or check["type"] != "VERIFICATION"
            or check["parent_uid"] != subject["uid"] or row["project_uid"] != subject["project_uid"]
            or check["revision"] != row["revision"] or check["status"] != "PASSED"
            or check["uid"] not in subject["lifecycle"]["verification_uids"]
            or check["uid"] in subject["lifecycle"]["invalidated_uids"]):
        raise ValueError("historical verification mismatch")
    return "UNVERIFIED"


def capture(plan, *, code, items, user_message, approver, timestamp, status, reason=""):
    """Transcribe a reviewed selection. User identity and intent remain host inputs."""
    import identity
    row = dict(type="APPROVAL", schema_version="0.10.0", uid=identity.decision_uid(),
               code=code, code_state="provisional", name=plan["purpose"], items=list(items),
               created_at=timestamp, updated_at=timestamp, proposal_uid=plan["uid"],
               proposal_digest=proposals.digest(plan), status=status, approver=approver,
               evidence=user_message, reason=reason, source="CONVERSATION")
    for key in ("parent_uid", "device_uid", "session_uid", "project_uid", "revision"):
        row[key] = plan[key]
    proposals.bind(plan, row)
    return row
