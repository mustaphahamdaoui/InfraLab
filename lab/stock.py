"""One order at a time. The starting implementation counts scanner retries."""


def remaining_stock(start, scans):
    """Return units left after a list of (movement_id, quantity) pairs."""
    # Exercise: make a replay safe without losing two distinct equal picks.
    for movement_id, quantity in scans:
        start -= quantity
    return start
