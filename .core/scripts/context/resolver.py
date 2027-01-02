"""Build a fresh Context. No cached record is a policy or an authorization."""
import os

import records
import rules
from . import cache, measure, scope, sources


def check_schema(bundle):
    spec = rules.read(rules.checked(rules.ROOT / ".core/schemas/CONTEXT.schema.json"))
    if not rules.matches(bundle, spec) or bundle["grants_issued"] is not False:
        raise ValueError("invalid context schema")


def stale(old, new):
    return any(old[k] != new[k] for k in ("git", "scope", "device", "sources", "status"))


def resolve(*, task=None, subtask=None, session=None, resource=None, resume=False,
            reference=(), history=(), budget=65536, cold=False, extended=False):
    git = sources.checkout()
    index, policy, log = records.read_records(with_history=True)
    rules.context_guards(policy)
    items = scope.select(index, log, git["branch"], os.environ["COMPUTERNAME"],
                         task=task, subtask=subtask, session=session, resource=resource, resume=resume)
    catalog, state = cache.lookup(index, cold)
    paths = {e["uid"]: e["path"] for e in catalog["entries"] if e["uid"]}
    profile = policy["profile_status"]
    project = index[profile["project_uid"]]
    states, counts = policy["assessment"]
    output, issues = [], []
    for path in (*sources.L0, *sources.L1, *sources.EXTRA):
        row = project if path == ".context/PROJECT.yaml" else None
        output.append(sources.source(path, "L0" if path in sources.L0 else "L1",
                                     "mandatory", row, extended=extended))
    guards = {k: {"uid": v["uid"], "value": v["value"]} for k, v in profile["rule_sources"].items()}
    overview = dict(profile=profile["requested"], sync=profile["sync_mode"],
                    qa=counts.get(project["uid"]), guards=guards,
                    policy_revision=sources.digest(sources.encode(policy["effective"]).encode()))
    output.append(sources.source(".core/rules/RULESET.yaml", "L1", "effective policy", summary=overview))
    if "platform" in reference:
        for platform in project["platforms"]:
            output.append(sources.source(f".platform/{platform}/PLATFORM.yaml", "L3", "platform manifest"))
    if resource and sum(row["type"] == "TASK" for row in items) > 1:
        issues.append("shared resource, check Task assignments before work")
    for row in items:
        uid, kind = row["uid"], row["type"]
        summary = dict(code=records.full_code(row, index), name=row["name"])
        if kind == "DEVICE":
            output.append(sources.source(row["profile"], "L1", "current Device"))
        if uid in states:
            summary.update(states[uid])
            if row["lifecycle"]["conflicts"]:
                issues.append("work conflict " + uid)
        if kind in records.WORK:
            summary.update(resources=row["resources"], assignment=row["assignment"], depends_on=row["depends_on"])
            life = row.get("lifecycle", {})
            summary.update(revision=life.get("revision"), reason=life.get("reason"), handoff=life.get("handoff"))
            for ref in life.get("approval_uids", []) + life.get("verification_uids", []):
                evidence = index[ref]
                fields = {k: evidence[k] for k in ("code", "status", "revision", "invalidated") if k in evidence}
                output.append(sources.source(sources.record_path(evidence), "L2", "evidence only", evidence, fields))
        if kind == "SESSION":
            summary.update(handoff=row.get("handoff"), updated_at=row["updated_at"], authority=False)
        output.append(sources.source(paths[uid], "L1" if kind in ("BRANCH", "DEVICE") else "L2",
                                     kind, row, summary))
    status = "CONFLICT" if issues else "VALID"
    for path, level in sources.optional(reference, history):
        try:
            output.append(sources.source(path, level, "requested", extended=True))
        except FileNotFoundError:
            issues.append("missing requested source " + path)
            if status == "VALID":
                status = "PARTIAL"
    if git != sources.checkout() or any(sources.digest(sources.read(s["path"])) != s["revision"] for s in output):
        issues.append("checkout changed, reload")
        status = "STALE"
    bundle = dict(version="1", status=status, git=git, device=items[1]["uid"],
                  scope=[r["uid"] for r in items], sources=output, issues=issues, grants_issued=False,
                  pages=measure.pages(output, budget))
    check_schema(bundle)
    return bundle, state, catalog
