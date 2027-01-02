"""Source selection. Only managed documents are eligible for optional reads."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

import records
import rules

L0 = ("AGENTS.md", ".context/INDEX.md", ".context/governance/PERMISSIONS.md",
      ".core/rules/permissions/GUIDE.md", ".context/governance/ACCESS_POLICY.md",
      ".core/rules/access/GUIDE.md", ".context/governance/SECURITY.md", ".core/rules/security/GUIDE.md")
L1 = (".context/PROJECT.md", ".context/PROJECT.yaml", ".context/conventions/WORKFLOW.md",
      ".core/rules/workflow/GUIDE.md", ".context/management/PROGRESS.md", ".context/HANDOFF.md",
      ".context/knowledge/MEMORY.md", ".context/devices/INDEX.md")
EXTRA = (".core/VERSION", ".core/CHANGELOG.md")
PAIRS = {"coding": (".context/conventions/CODING.md", ".core/rules/coding/GUIDE.md"),
         "documentation": (".context/conventions/DOCUMENTATION.md", ".core/rules/documentation/GUIDE.md"),
         "platform": ("PLATFORM_MANIFEST.md",)}
FOLDERS = {v: k for k, v in records.FOLDERS.items()}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def checkout():
    git = shutil.which("git", path=os.environ.get("PATH", ""))
    if not git or Path(git).resolve().is_relative_to(rules.ROOT):
        raise ValueError("Git unavailable")
    def run(*args):
        return subprocess.check_output([git, "--no-optional-locks", "-c", "core.fsmonitor=false", *args],
                                       cwd=rules.ROOT, stderr=subprocess.PIPE, timeout=30).strip()
    if Path(run("rev-parse", "--show-toplevel").decode()).resolve() != rules.ROOT:
        raise ValueError("wrong checkout")
    head = run("rev-parse", "HEAD").decode()
    branch = run("branch", "--show-current").decode()
    status = run("status", "--porcelain", "-z", "-uall")
    return dict(head=head, branch=branch, dirty=bool(status), revision=digest(status))


def record_path(row):
    if row["type"] == "PROJECT":
        return ".context/PROJECT.yaml"
    return f".context/records/{FOLDERS[row['type']]}/{row['uid']}.yaml"


def read(path):
    target = rules.checked(rules.ROOT / path)
    if target.stat().st_nlink != 1 or not target.is_file():
        raise ValueError("unsafe source " + path)
    raw = target.read_bytes()
    observe = rules.read_observer.get()
    if observe:
        observe(target, raw)
    return raw


def section(text, path):
    if path.endswith("/MEMORY.md"):
        if "\n## Cách trao đổi\n" not in text:
            raise ValueError("missing communication policy")
        return "## Cách trao đổi\n" + text.split("\n## Cách trao đổi\n", 1)[1].split("\n## ", 1)[0]
    if path.endswith("/PROGRESS.md"):
        parts = text.split("\n## ", 2)
        if len(parts) < 2:
            raise ValueError("missing progress")
        return "## " + parts[1]
    return text


def source(path, level, reason, row=None, summary=None, extended=False):
    raw = read(path)
    text = raw.decode("utf-8").replace("\r\n", "\n")
    if not text.strip() or re.search(r"^(?:<{7} |={7}$|>{7} )", text, re.M):
        raise ValueError("empty source or conflict " + path)
    if row is not None:
        if json.loads(text, object_pairs_hook=rules.unique) != row:
            raise ValueError("source changed while loading " + path)
        uid = row["uid"]
    else:
        match = re.search(r"^id: (.+)$", text, re.M)
        if path.endswith(".md") and not match:
            raise ValueError("missing document identity " + path)
        uid = match[1] if match else ""
    content = encode(summary) if summary is not None else text if extended else section(text, path)
    return dict(path=path, level=level, reason=reason, uid=uid, revision=digest(raw), content=content)


def optional(reference, history):
    result = []
    for name in reference:
        if name in PAIRS:
            result.extend((path, "L3") for path in PAIRS[name])
        elif re.fullmatch("ADR-[0-9]{4}", name):
            result.append((".context/decisions/" + name + ".md", "L3"))
        else:
            raise ValueError("use coding, documentation, platform or ADR-NNNN")
    for name in history:
        if name == "progress":
            result.append((".context/management/PROGRESS.md", "L4"))
        elif re.fullmatch(r"[A-Z0-9_]+", name):
            result.append((".context/verification/" + name + ".md", "L4"))
        else:
            raise ValueError("use progress or a verification document stem")
    return result
