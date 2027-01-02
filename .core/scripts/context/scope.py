"""Resolve validated identities and work boundaries without guessing a Session."""
import records


def one(rows, label):
    if len(rows) != 1:
        raise ValueError("missing or ambiguous " + label + ", verify scope manually")
    return rows[0]


def applies(path, paths):
    return any(path == p or (p.endswith("/") and path.startswith(p)) for p in paths)


def select(index, history, branch, hostname, *, task=None, subtask=None, session=None,
           resource=None, resume=False):
    def live(kind):
        return [r for r in index.values() if r["type"] == kind and r["uid"] not in history.retired]

    device = one([r for r in live("DEVICE") if r["hostname"].casefold() == hostname.casefold()], "Device")
    base = one([r for r in live("BRANCH") if r["git_branch"] == branch], "Branch")
    dev = device["uid"]
    choices = [r for r in live("TASK") if r["parent_uid"] == base["uid"]]
    owner = records.scoped(index, history, task, "TASK", base["uid"]) if task else None
    child = records.scoped(index, history, subtask, "SUBTASK", owner and owner["uid"]) if subtask else None
    explicit = child or owner
    selected = records.scoped(index, history, session, "SESSION",
                              explicit and explicit["uid"]) if session else None
    if selected and not explicit:
        parent = index[selected["parent_uid"]]
        if parent["type"] == "SUBTASK":
            child = parent
        else:
            owner = parent
    if child:
        history.require_live_subject(child["uid"])
        owner = index[child["parent_uid"]]
    if resource:
        if any(p in ("", ".", "..", ".git") for p in resource.lower().split("/")) or any(
                c in resource for c in ":\\*?"):
            raise ValueError("invalid resource")
    def matches(row):
        paths = row["resources"]
        return dev in row["assignment"]["device_uids"] and (not resource or (
            applies(resource, paths["owned"] + paths["shared"] + paths["reference"])
            and not applies(resource, paths["excluded"])))

    if not owner and (resume or resource):
        candidates = [r for r in choices if matches(r) and r.get("lifecycle", {}).get("status") == "ACTIVE"]
        owner = one(candidates, "Task")
    if owner and (owner not in choices or not matches(owner) or (child and not matches(child))):
        raise ValueError("Task outside Device, Branch or resource scope")
    if owner and not child and not selected and (resume or resource):
        children = [r for r in live("SUBTASK") if r["parent_uid"] == owner["uid"]
                    and matches(r) and r.get("lifecycle", {}).get("status") == "ACTIVE"]
        if children:
            child = one(children, "Subtask")
    focus = child or owner
    if selected and selected["device_uid"] != dev:
        raise ValueError("Session belongs to another Device")
    if focus and not selected:
        sessions = [r for r in live("SESSION") if r["parent_uid"] == focus["uid"] and r["device_uid"] == dev]
        if sessions:
            latest = max(records.datetime.fromisoformat(r["updated_at"]) for r in sessions)
            selected = one([r for r in sessions if records.datetime.fromisoformat(r["updated_at"]) == latest],
                           "Session")
    result = [r for r in (base, device, owner, child, selected) if r]
    if resource and focus:
        for candidate in choices:
            paths = candidate["resources"]
            if (candidate != owner and applies(resource, paths["owned"] + paths["shared"])
                    and not applies(resource, paths["excluded"])):
                result.append(candidate)
    pending = list(result)
    seen = {r["uid"] for r in result}
    while pending:
        row = pending.pop()
        for uid in row.get("depends_on", []):
            history.require_live_subject(uid)
            if uid not in seen:
                result.append(index[uid])
                seen.add(uid)
                pending.append(index[uid])
    return result
