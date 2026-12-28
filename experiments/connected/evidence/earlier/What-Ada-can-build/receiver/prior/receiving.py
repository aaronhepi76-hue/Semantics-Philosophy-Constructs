"""One step of the receiver. There is no record of the sequence in here.
The examiner bounds the number of steps and has sole access to future input.
One number from 0 to 3 per contact, with 0 meaning quiet. A live contact
retains a pair (number of contributions, total strength).
"""
EMPTY = (0, 0)


def blank(width):
    return (EMPTY,) * width


def add(pairs):
    n = total = 0
    for a, b in pairs:
        n += a
        total += b
    return n, total


def carry(previous, levels):
    """Release by all falling contacts, sampled by all rising contacts."""
    assert len(previous) == len(levels)
    assert all(x in (0, 1, 2, 3) for x in levels)
    released = add(old for old, x in zip(previous, levels) if not x)
    return tuple(EMPTY if not x else old if old[0] else released
                 for old, x in zip(previous, levels))


def contrast(x, pair):
    if not x:
        return 'quiet'
    n, total = pair
    if not n:
        return 'first'
    difference = x * n - total
    return 'above' if difference > 0 else 'below' if difference < 0 else 'equal'


def receive(prior, levels):
    """The comparison is made on every exposure, before the state is renewed."""
    view = tuple(contrast(x, pair) for x, pair in zip(levels, prior))
    after = tuple((n+1, total+x) if x else EMPTY
                  for x, (n,total) in zip(levels, prior))
    return view, after


def step(previous, levels):
    return receive(carry(previous, levels), levels)
