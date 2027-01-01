"""Independent Q&A counters. Count conclusions by UID, not by code or Session."""
from collections import defaultdict
import checkpoints
import records
from approvals import moment

SCOPES = {"PROJECT", "BRANCH", "TASK", "SUBTASK"}
STATES = {"OPEN": "OPEN", "CONCLUDE": "CONCLUDED", "REVISE": "CONCLUDED",
          "REVIEW": "REVIEW", "MERGE": "MERGED"}


def summarize(scope, questions, interval, baseline=0, completed=()):
    questions = list(questions)
    unique = {}
    names = defaultdict(set)
    for row in questions:
        if row["parent_uid"] != scope:
            continue
        uid = row["uid"]
        if uid in unique and unique[uid] != row["state"]:
            raise ValueError(f"conflicting question state: {uid}")
        unique[uid] = row["state"]
        if row.get("name") and row["state"] in {"CONCLUDED", "REVIEW"}:
            names[" ".join(row["name"].casefold().split())].add(uid)
    for duplicates in names.values():
        if len(duplicates) > 1:
            for uid in duplicates:
                if not any(q["uid"] == uid and q.get("_reviewed") for q in questions):
                    unique[uid] = "REVIEW"
    count = sum(state == "CONCLUDED" for state in unique.values())
    review = sorted(uid for uid, state in unique.items() if state == "REVIEW")
    result = checkpoints.report(baseline + count, interval, completed)
    result.update(scope_uid=scope, baseline=baseline, conclusions=count, review_uids=review)
    result["review_required"] |= bool(review)
    return result


def session_check(row, index, owner):
    records.require(index, row["device_uid"], {"DEVICE"}, "question device")
    if row["session_uid"]:
        session = records.require(index, row["session_uid"], {"SESSION"}, "question session")
        if session["device_uid"] != row["device_uid"]:
            raise ValueError("wrong Session Device")
        cursor = index[session["parent_uid"]]
        while cursor["uid"] != owner and "parent_uid" in cursor:
            cursor = index[cursor["parent_uid"]]
        if owner != cursor["uid"]:
            raise ValueError("question outside Session lineage")


def evaluate(index, auxiliary, settings, chains):
    interval = settings["workflow.qa_interval"]
    scopes = {s.upper() for s in settings["workflow.qa_scopes"]} & SCOPES
    owners = {u for u, r in index.items() if r["type"] in scopes}
    bases, done, marked = {}, defaultdict(set), set()
    for row in auxiliary["QA_BASELINE"]:
        owner = row["scope_uid"]
        if owner not in owners or owner in bases or not row["evidence"]:
            raise ValueError("duplicate, unsupported or undocumented baseline")
        if row["last_number"] < row["count"] or any(m > row["count"] for m in row["completed"]):
            raise ValueError("invalid historical count")
        bases[owner] = row
        done[owner].update(row["completed"])
    for owner in owners:
        if index[owner].get("qa_baseline_uid") not in (None, bases.get(owner, {}).get("uid")):
            raise ValueError("missing baseline")
        if index[owner].get("qa_enabled") is False:
            raise ValueError("required Q&A scope disabled")
    for row in auxiliary["CHECKPOINT"]:
        owner, mark = row["scope_uid"], row["milestone"]
        if owner not in owners or (owner, mark) in marked:
            raise ValueError("invalid or duplicate checkpoint")
        marked.add((owner, mark))
        if row["state"] == "COMPLETED":
            if not row["evidence"]:
                raise ValueError("checkpoint has no evidence")
            done[owner].add(mark)
    questions = {u: r for u, r in index.items() if r["type"] == "QUESTION"}
    history = chains(auxiliary["QA_EVENT"], "question_uid")
    if set(history) != set(questions):
        raise ValueError("missing or extra Q&A history")
    for uid, question in questions.items():
        owner = question["parent_uid"]
        if owner not in owners:
            raise ValueError("invalid Q&A scope")
        if int(question["code"].split("-")[1]) <= bases.get(owner, {}).get("last_number", 0):
            raise ValueError("question number overlaps baseline")
        session_check(question, index, owner)
        state = None
        for event in history[uid]:
            session_check(event, index, owner)
            action = event["action"]
            if event["scope_uid"] != owner or state == "MERGED":
                raise ValueError("invalid Q&A event scope or sequence")
            if (action == "REVISE" and state != "CONCLUDED"
                    or action == "OPEN" and state is not None
                    or action == "CONCLUDE" and state == "CONCLUDED"
                    or action == "MERGE" and state != "REVIEW"):
                raise ValueError("invalid Q&A change")
            state = STATES[action]
            if state == "CONCLUDED" and not event["answer"]:
                raise ValueError("empty conclusion")
        if (state != question["state"] or event["answer"] != question["answer"]
                or event["session_uid"] != question["session_uid"]
                or event["device_uid"] != question["device_uid"]
                or moment(event["created_at"]) > moment(question["updated_at"])):
            raise ValueError("question and history disagree")
        if state == "MERGED":
            target = questions.get(question["merged_into"])
            if not target or target["parent_uid"] != owner or target["state"] != "CONCLUDED":
                raise ValueError("invalid merge target")
        elif question["merged_into"]:
            raise ValueError("unexpected merge target")
    # Explicit REVIEW followed by CONCLUDE resolves an identical-title alert.
    checked = [dict(q, _reviewed=any(e["action"] == "REVIEW" for e in history[u]))
               for u, q in questions.items()]
    return {u: dict(code=index[u]["code"], type=index[u]["type"],
                    **summarize(u, checked, interval,
                                bases.get(u, {}).get("count", 0), done[u]))
            for u in sorted(owners)}
