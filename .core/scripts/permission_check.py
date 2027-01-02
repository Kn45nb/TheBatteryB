"""Evaluate one operation. No stored document or CLI flag is a live observation."""
import argparse
from datetime import datetime
import json
import sys

import approval_evidence
import approval_events
import approvals
import proposals
import records
import rules


def within(resource, paths):
    return any(resource == p or (p.endswith("/") and resource.startswith(p)) for p in paths)


def check(index, aux, profile, uid, item, operation, resource, *, device, session,
          observation=None, at=None):
    """Host supplies the current validated checkout, session and direct User response."""
    try:
        approval_events.validate(index, aux)
        a = index[uid]
        plan = next(p for p in aux["PROPOSAL"] if p["uid"] == a["proposal_uid"])
        evidence = approval_evidence.classify(plan, a, observation)
        if evidence != "OBSERVED":
            return evidence
        events = [e for e in aux["APPROVAL_EVENT"] if e["approval_uid"] == uid]
        used, closed, last = approval_events.replay(plan, a, events)
        now = approvals.moment(at) if at is not None else datetime.now().astimezone()
        if closed or item in used or item not in a["items"]:
            return "INACTIVE"
        if now < max(last, approvals.moment(plan["starts_at"])) or now >= approvals.moment(plan["expires_at"]):
            return "OUTSIDE_WINDOW"
        if session != a["session_uid"] or device != a["device_uid"]:
            return "SESSION_CHANGED"
        if proposals.bind(plan, a)[item] != dict(item=item, operation=operation, resource=resource):
            return "OUT_OF_SCOPE"
        if (profile["project_uid"] != a["project_uid"] or profile["compatibility"] != "CURRENT"
                or profile["effective"]["sync"] != "BASIC" or plan["term"] == "T5"
                or plan["kind"] not in {"EXECUTION", "DELEGATION"}):
            return "REVIEW_REQUIRED"
        if plan["kind"] == "DELEGATION" and profile["requested"]["autonomy"] != "DELEGATED":
            return "NOT_DELEGATED"
        work = index[a["parent_uid"]]
        if work["lifecycle"]["revision"] != a["revision"] or uid not in work["lifecycle"]["approval_uids"]:
            return "STALE"
        for scope in ([work, index[work["parent_uid"]]] if work["type"] == "SUBTASK" else [work]):
            paths = scope["resources"]
            if (scope["lifecycle"]["status"] != "ACTIVE" or scope["lifecycle"]["conflicts"]
                    or device not in scope["assignment"]["device_uids"]
                    or within(resource.casefold(), [p.casefold() for p in paths["excluded"]])
                    or not within(resource, paths["owned"] + paths["shared"]
                                  + (paths["reference"] if operation == "READ" else []))):
                return "OUT_OF_SCOPE"
        # This narrow gate cannot authorize external effects, privileged edits or secrets.
        parts = resource.casefold().split("/")
        if operation != "READ" and parts[-1].endswith(".md"):
            return "SEPARATE_REVIEW"  # Report metadata never grants a write.
        if (operation not in {"READ", "ADD", "UPDATE"}
                or any(p.startswith(".") or p in {"agents.md", "sdk", "firmware", "secrets", "lib", "thebatteryb.c"}
                       for p in parts) or parts[-1].endswith((".pem", ".key", ".env"))):
            return "SEPARATE_REVIEW"
        if proposals.exact(resource).exists() == (operation == "ADD"):
            return "FILE_STATE_CHANGED"
        return "ALLOW"
    except (*records.INVALID, StopIteration, AttributeError):
        return "INVALID"


def main():
    import code_events
    import lifecycle
    parser = argparse.ArgumentParser(description=__doc__, epilog="Also: --list or --validate")
    flags = parser.add_mutually_exclusive_group(required=True)
    for mode in ("status", "effective", "capture", "history", "historical", "review", "plan", "explain", "check"):
        flags.add_argument("--" + mode, action="store_true")
    args = parser.parse_args()
    try:
        index, policy = records.read_records()
        aux = lifecycle.auxiliary(index, policy, code_events.read())
        approval_events.validate(index, aux)
        plans = {p["uid"]: p for p in aux["PROPOSAL"]}
        history = lifecycle.chains(aux["APPROVAL_EVENT"], "approval_uid")
        data = dict(proposals=len(aux["PROPOSAL"]), events=len(aux["APPROVAL_EVENT"]),
                    grants_issued=False, decisions={u: approval_events.status(
                        plans[r["proposal_uid"]], r, history[u]) if approvals.hybrid(r)
                    else "LEGACY" for u, r in index.items() if r["type"] == "APPROVAL"})
        if args.plan:
            plan = json.load(sys.stdin, object_pairs_hook=rules.unique)
            data = dict(items=list(proposals.validate(plan)), digest=proposals.digest(plan))
        elif args.capture:
            request = json.load(sys.stdin, object_pairs_hook=rules.unique)
            if not isinstance(request, dict):
                raise ValueError("expected a proposal and decision fields")
            decision = approval_evidence.capture(**request)
            event = approval_events.append(request["plan"], decision, [], "DECIDED", "",
                                           "transcribed", decision["created_at"])
            data = dict(decision=decision, event=event, evidence_state="UNVERIFIED", grants_issued=False)
        elif args.history:
            data = history
        elif args.historical:
            data = {r["uid"]: approval_evidence.historical(r, index) for r in aux["HISTORICAL_ACCEPTANCE"]}
        elif args.review:
            data = aux["PROPOSAL"]
        elif args.check or args.explain:
            data["reason"] = "CLI has no live User evidence"
            data["allowed"] = False
        print(json.dumps(data, indent=2, sort_keys=True))
        return 1 if args.check else 0
    except records.INVALID as exc:
        print(f"approval check failed: {exc}", file=sys.stderr)
        return 2
