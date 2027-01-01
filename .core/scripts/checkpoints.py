"""Compute all overdue milestones without resetting the cycle on early updates."""


def report(total, interval, completed=()):
    if type(interval) is not int or interval <= 0 or type(total) is not int or total < 0:
        raise ValueError("invalid Q&A counter or interval")
    done = set(completed)
    if any(type(n) is not int or n < 1 or n > total for n in done):
        raise ValueError("invalid completed milestone")
    pending = [n for n in range(interval, total + 1, interval) if n not in done]
    next_mark = (total // interval + 1) * interval
    return dict(total=total, interval=interval, last_completed=max(
        (n for n in done if n % interval == 0), default=0), pending=pending,
        next_checkpoint=next_mark, remaining=next_mark - total,
        review_required=bool(pending))
