"""Offline Rule Policy 0.2.0. Read only the JSON subset of YAML 1.2."""
import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
GROUPS = ("access", "permissions", "security", "workflow", "coding", "documentation")
VERSION = "0.2.0"


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key}")
        result[key] = value
    return result


def read(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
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


def resolve(schema, layers):
    """Each layer holds (owner, source, document) triples. Peers share a base."""
    effective, errors, blocked = {}, [], set()
    for layer in layers:
        pending = {}
        seen = set()
        for owner, source, doc in sorted(layer, key=lambda item: item[1]):
            if not matches(doc, schema):
                raise ValueError(f"{source}: invalid document or policy fields")
            for row in doc["rules"]:
                key = row.get("code") or row["target"]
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
                    effective[key] = {**rule, "sources": [source]}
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
    return {"effective": effective, "errors": errors}


def checked(path):
    if not path.resolve().is_relative_to(ROOT) or any(
        p.is_symlink() or p.is_junction() for p in (path, *path.parents) if p.is_relative_to(ROOT)
    ):
        raise ValueError(f"unsafe path {path}")
    return path


def documents(owner, directory, core=False):
    checked(directory)
    if not core and not directory.exists():
        return []
    if not directory.is_dir():
        raise ValueError(f"missing rule directory {directory}")
    for item in directory.iterdir():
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
                    if core and not str(row["code"]).startswith(group + "."):
                        raise ValueError(f"{path}: wrong group")
                elif core:
                    raise ValueError(f"{path}: expected Core declaration")
        docs.append((owner, path.relative_to(ROOT).as_posix(), doc))
    return docs


def load(platforms):
    core = ROOT / ".core"
    if checked(core / "VERSION").read_text(encoding="utf-8").strip() != VERSION:
        raise ValueError("incompatible Core version")
    schema = read(checked(core / "schemas/RULES.schema.json"))
    base = documents("Core", core / "rules", True)
    peers = []
    for name in sorted(set(platforms)):
        if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", name):
            raise ValueError(f"invalid platform {name}")
        folder = ROOT / ".platform" / name
        if not checked(folder / "PLATFORM.yaml").is_file():
            raise ValueError(f"unknown platform {name}")
        peers.extend(documents(name, folder / "rules"))
    project = documents("Project", ROOT / ".context/overrides")
    return resolve(schema, [base, peers, project])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--platform", action="append", default=[])
    args = parser.parse_args()
    try:
        report = load(args.platform)
    except (ValueError, OSError, KeyError, TypeError, RecursionError) as exc:
        print(f"Invalid rule input: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    return int(bool(report["errors"]))


if __name__ == "__main__":
    sys.exit(main())
