"""Offline Rule Policy 0.4.0. Read only the JSON subset of YAML 1.2."""
import argparse
import json
from pathlib import Path
import re
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
import identity

ROOT = Path(__file__).resolve().parents[2]
GROUPS = ("access", "permissions", "security", "workflow", "coding", "documentation")
CORE_VERSION = "0.8.0"
SCHEMA_VERSION = "0.4.0"


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key}")
        result[key] = value
    return result


from contextvars import ContextVar

read_observer = ContextVar("read_observer", default=None)


def read(path):
    try:
        raw = path.read_bytes()
        observe = read_observer.get()
        if observe:
            observe(path, raw)
        return json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    except ValueError as exc:
        raise ValueError(f"{path}: {exc}") from exc


def matches(value, spec):
    """Evaluate only the schema keywords shipped with this Core."""
    supported = {"$schema", "type", "properties", "additionalProperties", "required",
                 "items", "uniqueItems", "minItems", "minimum", "const", "pattern", "oneOf"}
    if spec.keys() - supported:
        raise ValueError("unsupported schema keyword")
    if "oneOf" in spec:
        return sum(matches(value, alt) for alt in spec["oneOf"]) == 1
    if "const" in spec:
        return value == spec["const"]
    types = {"object": dict, "array": list, "string": str, "boolean": bool, "integer": int}
    if type(value) is not types[spec["type"]]:
        return False
    if isinstance(value, dict):
        props = spec["properties"]
        return (set(spec["required"]) <= value.keys()
                and (spec["additionalProperties"] or value.keys() <= props.keys())
                and all(matches(v, props[k]) for k, v in value.items() if k in props))
    if isinstance(value, list):
        return (len(value) >= spec.get("minItems", 0)
                and all(matches(v, spec["items"]) for v in value)
                and (not spec.get("uniqueItems") or len(set(value)) == len(value)))
    if "pattern" in spec:
        return re.fullmatch(spec["pattern"], value) is not None
    return "minimum" not in spec or value >= spec["minimum"]


def validate_scopes(layers, registries):
    """Check ownership before merging. Overrides never allocate an identity."""
    used = set()
    owners = {}
    declarations = {}
    for level, layer in enumerate(layers):
        for owner, source, doc in layer:
            if owners.setdefault(owner, level) != level:
                raise ValueError(f"{owner}: repeated owner across layers")
            for row in doc["rules"]:
                if "uid" not in row:
                    if level == 0:
                        raise ValueError(f"{source}: Core requires declarations")
                    continue
                declarations.setdefault(owner, []).append(row)

    schema = read(checked(ROOT / ".core/schemas/RULESET.schema.json"))
    if schema["properties"]["schema_version"]["const"] != SCHEMA_VERSION:
        raise ValueError("incompatible RuleSet schema")
    if set(registries) != set(declarations):
        raise ValueError("missing or unused RULESET.yaml")
    for owner, rows in declarations.items():
        registry = registries[owner]
        if not matches(registry, schema):
            raise ValueError(f"{owner}: invalid RULESET.yaml")
        try:
            identity.check_scope(registry, rows, used)
        except ValueError as exc:
            raise ValueError(f"{owner}: {exc}") from exc


def resolve(schema, layers, registries):
    """Resolve UID references against earlier layers only."""
    for layer in layers:
        for owner, source, doc in layer:
            if not matches(doc, schema):
                raise ValueError(f"{source}: check schema, UID and policy fields. "
                                 "Legacy target is unsupported. Use target_uid.")
    validate_scopes(layers, registries)
    scopes = {reg["uid"]: name for name, reg in registries.items()}
    meta = {row["uid"]: (reg["uid"], name) for name, reg in registries.items()
            for row in reg["allocations"]}
    effective, errors, blocked = {}, [], set()
    for layer in layers:
        pending = {}
        seen = set()
        for owner, source, doc in sorted(layer, key=lambda item: item[1]):
            for row in doc["rules"]:
                key = row.get("uid") or row["target_uid"]
                if (owner, key) in seen:
                    raise ValueError(f"{source}: duplicate {key}")
                seen.add((owner, key))
                pending.setdefault(key, []).append((source, row))
        for key, entries in sorted(pending.items()):
            if key in blocked:
                continue
            base = effective.get(key)
            proposals = [r["value"] for _, r in entries]
            try:
                if any("code" in r for _, r in entries):
                    if base or len(entries) != 1:
                        raise ValueError("duplicate declaration or same-layer override")
                    source, rule = entries[0]
                    scope, owner = meta[key]
                    effective[key] = {**rule, "scope_uid": scope, "owner": owner,
                                      "sources": [source]}
                    continue
                if not base:
                    raise ValueError("unknown target")
                policy = base["policy"]
                old = base["value"]
                if any(type(v) is not type(old) for v in proposals):
                    raise ValueError("type mismatch")
                if policy == "LOCKED" and any(v != old for v in proposals):
                    raise ValueError("LOCKED")
                if policy == "RESTRICT_ONLY":
                    if any(not set(v) <= set(old) for v in proposals):
                        raise ValueError("RESTRICT_ONLY")
                    value = sorted(set(old).intersection(*proposals))
                elif policy == "EXTEND_ONLY":
                    if any(not set(old) <= set(v) for v in proposals):
                        raise ValueError("EXTEND_ONLY")
                    value = sorted(set(old).union(*proposals))
                elif policy in {"LOCKED", "CONFIGURABLE", "OVERRIDABLE"}:
                    value = proposals[0]
                    if any(v != value for v in proposals):
                        raise ValueError("conflicting replacements")
                else:
                    raise ValueError("unsupported policy")
                base["value"] = value
                base["sources"].extend(src for src, _ in entries)
            except ValueError as exc:
                origin = base["sources"] if base else []
                changes = [(src, r["value"]) for src, r in entries]
                errors.append(f"{key} {exc}: {origin} -> {changes}")
                blocked.add(key)
                effective.pop(key, None)
    return {"effective": effective, "errors": errors, "scopes": scopes}


def checked(path):
    if not path.resolve().is_relative_to(ROOT) or any(
        p.is_symlink() or p.is_junction() for p in (path, *path.parents) if p.is_relative_to(ROOT)
    ):
        raise ValueError(f"unsafe path {path}")
    return path


def documents(owner, directory, registries, core=False):
    checked(directory)
    if not core and not directory.exists():
        return []
    if not directory.is_dir():
        raise ValueError(f"missing rule directory {directory}")
    manifest = checked(directory / "RULESET.yaml")
    if manifest.exists():
        registries[owner] = read(manifest)
    for item in directory.iterdir():
        if item == manifest:
            continue
        if item.suffix.lower() in {".yaml", ".yml"}:
            raise ValueError(f"{item}: expected group/RULES.yaml")
    groups = {p.name for p in directory.iterdir() if checked(p).is_dir()}
    if core and groups != set(GROUPS):
        raise ValueError("incomplete or unexpected Core groups")
    docs = []
    for group in sorted(groups):
        path = checked(directory / group / "RULES.yaml")
        for item in path.parent.iterdir():
            if item.suffix.lower() in {".yaml", ".yml"} and item != path:
                raise ValueError(f"{item}: unexpected rule file")
        doc = read(path)
        if isinstance(doc, dict) and isinstance(doc.get("rules"), list):
            for row in doc["rules"]:
                if isinstance(row, dict) and "code" in row:
                    if not checked(path.with_name("GUIDE.md")).is_file():
                        raise ValueError(f"{path}: missing GUIDE.md")
                elif core:
                    raise ValueError(f"{path}: expected Core declaration")
        docs.append((owner, path.relative_to(ROOT).as_posix(), doc))
    return docs


def profile_guards(report):
    """Only effective Core declarations can supply the Profile Engine guards."""
    expected = {1: "access.verify_real_path", 2: "access.separate_external_approval",
                3: "access.automatic_read_classes", 4: "permissions.approve_operations",
                5: "permissions.governance_per_file", 6: "permissions.code_by_function",
                7: "permissions.separate_git_approval", 26: "permissions.require_valid_approval",
                27: "workflow.require_completion_checks", 28: "permissions.bind_proposal",
                29: "permissions.require_live_evidence", 30: "workflow.separate_historical_acceptance"}
    if report["errors"]:
        raise ValueError("unresolved rule policy")
    base = {r["code"]: r for r in report["effective"].values() if r["owner"] == "Core"}
    guards = {}
    for number, key in expected.items():
        code = f"RUL-{number:03}"
        row = base.get(code)
        if not row or row["key"] != key:
            raise ValueError(f"missing profile guard {code}")
        value = row["value"]
        if number == 4:
            valid = isinstance(value, list) and {"ADD", "UPDATE", "DELETE"} <= set(value)
        elif number == 3:
            valid = isinstance(value, list) and set(value) <= {"ordinary_related_in_scope"}
        else:
            valid = value is True and row["policy"] == "LOCKED"
        if not valid:
            raise ValueError(f"invalid profile guard {code}")
        guards[code] = {k: row[k] for k in ("uid", "key", "value", "sources")}
    return guards


def document_requirements(report):
    if report["errors"]:
        raise ValueError("unresolved document policy")
    core = {r["code"]: r for r in report["effective"].values() if r["owner"] == "Core"}
    for code, name in (("RUL-031", "preserve_authored"), ("RUL-032", "guard_generated")):
        row = core[code]
        if (row["key"] != "documentation." + name or row["policy"] != "LOCKED"
                or row["value"] is not True):
            raise ValueError("invalid document guard " + code)
    return set(core["RUL-020"]["value"])


def context_guards(report):
    if report["errors"]:
        raise ValueError("unresolved context policy")
    core = {r["code"]: r for r in report["effective"].values() if r["owner"] == "Core"}
    for n, key in enumerate(("context_mandatory", "context_provenance", "cache_no_authority"), 33):
        row = core[f"RUL-{n:03}"]
        if row["key"] != "workflow." + key or row["policy"] != "LOCKED" or row["value"] is not True:
            raise ValueError("invalid context guard " + key)


def load(platforms):
    core = ROOT / ".core"
    if checked(core / "VERSION").read_text(encoding="utf-8").strip() != CORE_VERSION:
        raise ValueError("incompatible Core version")
    schema = read(checked(core / "schemas/RULES.schema.json"))
    if schema["properties"]["schema_version"]["const"] != SCHEMA_VERSION:
        raise ValueError("incompatible rule schema")
    registries = {}
    base = documents("Core", core / "rules", registries, True)
    peers = []
    for name in sorted(set(platforms)):
        if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", name):
            raise ValueError(f"invalid platform {name}")
        folder = ROOT / ".platform" / name
        if not checked(folder / "PLATFORM.yaml").is_file():
            raise ValueError(f"unknown platform {name}")
        peers.extend(documents(name, folder / "rules", registries))
    project = documents("Project", ROOT / ".context/overrides", registries)
    return resolve(schema, [base, peers, project], registries)


def select(report, field, value, scope=None):
    """Resolve one exact match, listing the candidates on ambiguity."""
    found = {uid: r for uid, r in report["effective"].items()
             if r[field] == value and (scope is None or r["scope_uid"] == scope)}
    if not found:
        raise ValueError(f"no effective rule for {field}={value}")
    if len(found) > 1:
        options = [f"{r['owner']} --scope {r['scope_uid']} --uid {uid}"
                   for uid, r in sorted(found.items())]
        raise ValueError(f"ambiguous {field}={value}: " + ", ".join(options))
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--platform", action="append", default=[])
    filters = parser.add_mutually_exclusive_group()
    for field in ("uid", "code", "key"):
        filters.add_argument("--" + field)
    parser.add_argument("--scope", help="RuleSet UUIDv7 for --code or --key")
    parser.add_argument("--validate", action="store_true", help="report counts and errors only")
    args = parser.parse_args()
    if args.scope is not None and args.code is None and args.key is None:
        parser.error("--scope requires --code or --key")
    try:
        report = load(args.platform)
        if args.scope is not None:
            identity.validate(args.scope)
        for field in ("uid", "code", "key"):
            value = getattr(args, field)
            if value is not None:
                if field == "uid":
                    identity.validate(value)
                if field == "code":
                    identity.rule_number(value)
                report["effective"] = select(report, field, value, args.scope)
        if args.validate:
            report["count"] = len(report.pop("effective"))
    except (ValueError, OSError, KeyError, TypeError, RecursionError) as exc:
        print(f"Invalid rule input: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    return int(bool(report["errors"]))


if __name__ == "__main__":
    sys.exit(main())
