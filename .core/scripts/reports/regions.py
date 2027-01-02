"""One named region per managed document. All other bytes belong to the author."""
import hashlib
import re


def block(key, content, newline="\n"):
    if not re.fullmatch("[A-Z][A-Z_]*", key) or "CORE:" in content or "\r" in content:
        raise ValueError("unsafe report content")
    payload = content.rstrip("\n") + "\n"
    checksum = hashlib.sha256((key + "\n" + payload).encode()).hexdigest()
    text = f"<!-- CORE:BEGIN {key} sha256={checksum} -->\n{payload}<!-- CORE:END {key} -->"
    return text.replace("\n", newline)


def refresh(body, key, content, *, generated=False):
    if body.count("CORE:") != 2:
        raise ValueError("missing or duplicate region")
    match = re.search(r"^<!-- CORE:BEGIN ([A-Z_]+) sha256=[a-f0-9]{64} -->(\r?\n)"
                      r"(.*?)^<!-- CORE:END \1 -->(?=\r?$)", body, re.M | re.S)
    if not match or match[1] != key:
        raise ValueError("invalid region boundaries")
    previous = match[3].replace("\r\n", "\n")
    if match[0] != block(key, previous, match[2]):
        raise ValueError("manual edit inside " + key)
    before, after = body[:match.start()], body[match.end():]
    if generated and (before or after not in ("", "\n", "\r\n")):
        raise ValueError("unexpected text in generated body")
    return before + block(key, content, match[2]) + after
