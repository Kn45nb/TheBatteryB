"""Pure analysis of offline copies. No changes to either input."""
from collections import defaultdict
import code_events as log
import identity


def compare(rows, events=(), published=()):
    """Classify conflicting versions before indexing by UID. Keep both variants."""
    versions = defaultdict(list)
    output = []
    for row in rows:
        uid = row["uid"]
        identity.validate(uid)
        if row not in versions[uid]:
            versions[uid].append(row)
    slots = defaultdict(list)
    high = defaultdict(int)
    for event in events:
        key = event["scope_uid"], event["subject_type"]
        high[key] = max(high[key], identity.code_number(key[1], event["code"]))
    for uid, copies in sorted(versions.items()):
        for row in copies:
            owner, kind, code = log.slot(row)
            high[owner, kind] = max(high[owner, kind], identity.code_number(kind, code))
        if len(copies) > 1:
            output.append(dict(kind="UPDATE_CONFLICT", uid=uid, versions=copies, manual=True))
        else:
            slots[log.slot(copies[0])].append(copies[0])
    for key, group in sorted(slots.items()):
        if len(group) < 2:
            continue
        protected = [r for r in group if r["code_state"] == "confirmed" or r["uid"] in published]
        issue = dict(kind="DUPLICATE_CODE", scope_uid=key[0], code=key[2],
                     uids=[r["uid"] for r in group], manual=len(protected) > 1)
        if not issue["manual"]:
            winner = (protected or group)[0]["uid"]
            issue.update(keep=winner, proposals={})
            for row in group:
                if row["uid"] != winner:
                    high[key[:2]] += 1
                    prefix = identity.RECORD_PREFIXES[key[1]]
                    issue["proposals"][row["uid"]] = f"{prefix}-{high[key[:2]]:03d}"
        output.append(issue)
    return output


def diagnose(history):
    published = {uid for uid, chain in history.chains.items() if chain[-1]["published"]}
    issues = compare(history.index.values(), history.events, published)
    for key, owners in history.used.items():
        active = {uid for uid in owners if log.slot(history.index[uid]) == key}
        former = owners - active
        retained = {e["retained_uid"] for u in former for e in history.chains[u]
                    if "retained_uid" in e and (e["old_scope_uid"], e["subject_type"],
                                               e["old_code"]) == key}
        if active and former and not active.intersection(retained):
            issues.append(dict(kind="HISTORICAL_REUSE", slot=key, uids=sorted(owners), manual=True))
    return issues
