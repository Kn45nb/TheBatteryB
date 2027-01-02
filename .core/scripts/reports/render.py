"""Deterministic Markdown projections, with no clock or checkout-dependent fields."""


def render(key, data):
    work = data["work"]
    if key == "PROFILE":
        p = data["profile"]
        chosen = p["requested"]
        return (f"Core {data['core']} · {chosen['management'] or 'LEGACY'} + "
                f"{chosen['autonomy'] or 'LEGACY'} · {p['sync_mode']}")
    if key == "INDEX":
        return f"{data['records']} hồ sơ · {len(work)} Task/Subtask · {len(data['qa'])} phạm vi Q&A"
    if key == "CHECKPOINT":
        q = data["project"]
        if not q:
            return "Project chưa bật Q&A."
        return (f"Project có {q['total']} câu. Đã rà mốc {q['last_completed']}. "
                f"Mốc tiếp theo {q['next_checkpoint']}, còn {q['remaining']} câu.")
    if key == "QA":
        return "\n".join(f"- {c} · {n} câu · mốc {m}" for c, n, m in data["qa"]) or "Chưa bật Q&A."
    if key == "APPROVALS":
        return "\n".join(f"- {c} · {s}" for c, s in data["approvals"]) or "Chưa có Approval."
    if key == "TASKS":
        return "\n".join(f"- {c} · " + ("Chưa theo dõi Lifecycle" if s == "UNTRACKED" else f"{s} / {p}")
                         for c, s, p in work) or "Chưa có Task."
    work = [w for w in work if w[1] != "UNTRACKED"]
    if key == "PROGRESS":
        closed = sum(s == "COMPLETED" for _, s, _ in work)
        return f"Đã hoàn thành {closed}/{len(work)} Task/Subtask có Lifecycle."
    if key == "BACKLOG":
        work = [w for w in work if w[1] not in {"COMPLETED", "CANCELLED"}]
        return "\n".join(f"- {c} · {s} / {p}" for c, s, p in work) or "Không có mục phù hợp."
    raise ValueError("unknown report " + key)
