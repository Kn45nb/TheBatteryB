"""Read the current checkout. Only --rebuild-cache writes the local index."""
import argparse
import subprocess
import sys

import records
from . import cache, measure, resolver, sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    for name in ("status", "validate", "load", "explain", "measure", "rebuild-cache"):
        modes.add_argument("--" + name, dest="mode", action="store_const", const=name)
    for name in ("task", "subtask", "session", "resource"):
        parser.add_argument("--" + name, help="scope UID or Code" if name != "resource" else "relative resource")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--reference", action="append", default=[], help="coding, documentation, platform or ADR-NNNN")
    parser.add_argument("--history", action="append", default=[], help="progress or verification stem")
    parser.add_argument("--budget", type=int, default=65536, help="soft page target in bytes")
    parser.add_argument("--page", type=int)
    options = vars(parser.parse_args())
    mode, page = options.pop("mode"), options.pop("page")
    if page is not None and mode != "load":
        parser.error("--page requires --load")
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    try:
        if mode == "measure":
            print(sources.encode(measure.compare(resolver.resolve, options)))
            return 0
        bundle, state, catalog = resolver.resolve(**options)
        ok = bundle["status"] == "VALID"
        if mode == "rebuild-cache" and ok:
            cache.rebuild(catalog)
            state = "REBUILT"
        if mode != "load" or not ok:
            bundle["cache"] = state
            for row in bundle["sources"]:
                row.pop("content")
            if mode != "explain":
                bundle["source_count"] = len(bundle.pop("sources"))
        elif page is not None:
            if not 1 <= page <= len(bundle["pages"]):
                raise ValueError("page outside range")
            bundle["sources"] = [bundle["sources"][i] for i in bundle["pages"][page - 1]]
            bundle["page"] = page
        print(sources.encode(bundle))
        return 0 if ok else 2
    except (*records.INVALID, subprocess.SubprocessError, AttributeError, IndexError) as exc:
        message = str(exc)
        status = "CONFLICT" if "conflict" in message or "ambiguous" in message else "INVALID"
        print(sources.encode(dict(status=status, reason=message, fallback=".context/INDEX.md#extended-core",
                                  grants_issued=False)), file=sys.stderr)
        return 2
