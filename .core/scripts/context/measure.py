"""Report actual UTF-8 payload, logical source count and elapsed time separately."""
from time import perf_counter
from . import sources


def pages(items, budget):
    if budget <= 0:
        raise ValueError("budget must be positive")
    groups, size = [], 0
    for n, item in enumerate(items):
        cost = len(sources.encode(item).encode())
        if not groups or size + cost > budget:
            groups.append([])
            size = 0
        groups[-1].append(n)
        size += cost
    return groups


def compare(resolve, options):
    result = {}
    for name, cold, extended in (("extended", True, True), ("cold", True, False), ("warm", False, False)):
        start = perf_counter()
        reads = []
        token = sources.rules.read_observer.set(lambda p, raw: reads.append((p, len(raw))))
        try:
            bundle, state, _ = resolve(**options, cold=cold, extended=extended)
        finally:
            sources.rules.read_observer.reset(token)
        if bundle["status"] != "VALID":
            raise ValueError("cannot compare incomplete inputs")
        paths = {s["path"] for s in bundle["sources"]}
        result[name] = dict(cache=state, sources=len(paths), read_files=len({p for p, _ in reads}),
                            read_bytes=sum(n for _, n in reads),
                            source_bytes=sum((sources.rules.ROOT / p).stat().st_size for p in paths),
                            payload_bytes=len(sources.encode(bundle).encode()) + 1,
                            milliseconds=round(1000 * (perf_counter() - start), 2))
        signature = (bundle["git"], [(s["path"], s["revision"]) for s in bundle["sources"]])
        if name == "extended":
            baseline = signature
        elif baseline != signature:
            raise ValueError("source changed during comparison")
    return result
