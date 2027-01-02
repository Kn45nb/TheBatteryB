"""Use Core's validated records, history and effective policy, never a Markdown cache."""
import records
import rules


def load():
    index, policy = records.read_records()
    required = rules.document_requirements(policy)
    profile = policy["profile_status"]
    states, counts = policy["assessment"]
    project = profile["project_uid"]
    work = []
    decisions = []
    for uid, state in states.items():
        row = index[uid]
        code = records.full_code(row, index)
        if row["type"] in records.WORK:
            if row["lifecycle"]["conflicts"]:
                raise ValueError("unresolved work conflict " + code)
            work.append((code, state["status"], state["phase"]))
        for key, value in state["approvals"].items():
            decisions.append((records.full_code(index[key], index), value))
    for row in index.values():
        if row["type"] in records.WORK and row["uid"] not in states:
            work.append((records.full_code(row, index), "UNTRACKED", "UNTRACKED"))
        if row["type"] == "APPROVAL" and row["parent_uid"] not in states:
            decisions.append((records.full_code(row, index), "LEGACY"))
    qa = sorted((records.full_code(index[u], index), c["total"], c["next_checkpoint"])
                for u, c in counts.items())
    return dict(required=required, profile=profile, work=sorted(work), approvals=sorted(decisions),
                qa=qa, project=counts.get(project), records=len(index), core=rules.CORE_VERSION)
