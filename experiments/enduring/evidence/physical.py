"""Outside examiner for exact contacts. Only the contacted body changes state."""

from collections import deque
from itertools import product


def histories(word):
    """All feasible assignments, numbering bodies in order of first use."""
    def extend(assignment, current):
        if len(assignment) == len(word):
            yield assignment
            return
        before, after = word[len(assignment)]
        # An old body must still be at its last return. Every first use has
        # the same single representation, a fresh body starting at 'before'.
        for body, state in enumerate(current + (before,)):
            if state == before:
                changed = current[:body] + (after,) + current[body + 1:]
                yield from extend(assignment + (body,), changed)

    return tuple(extend((), ()))


def _step(possible, edge, record):
    """Try every labelled body. Save its name only during the prefix."""
    before, after = edge
    following = set()
    for original, current in possible:
        for body, state in enumerate(current):
            if state == before:
                moved = list(current)
                moved[body] = after
                prefix = original + (body,) if record else original
                following.add((prefix, tuple(moved)))
    return frozenset(following)


def _pattern(assignment):
    names = {}
    return tuple(names.setdefault(body, len(names)) for body in assignment)


def futures(word, edges, states, k):
    """Yield a shortest witness and surviving prefix patterns per reachable set.

    The labelled prefix and current states suffice for all future choices.
    Thus equal sets have equal successors on every edge. There are finitely
    many such sets, even with loops. Only the output drops the body names.
    """
    edges = sorted(set(edges))
    # Unselected bodies stay idle, so this also covers fewer than k bodies.
    initial = frozenset(((), config) for config in product(states, repeat=k))
    for edge in word:
        if edge not in edges:
            return
        initial = _step(initial, edge, record=True)
    if not initial:
        return

    seen = {initial}
    queue = deque([((), initial)])
    while queue:
        suffix, possible = queue.popleft()
        yield suffix, frozenset(_pattern(prefix) for prefix, _ in possible)
        for edge in edges:
            following = _step(possible, edge, record=False)
            if following and following not in seen:
                seen.add(following)
                queue.append((suffix + (edge,), following))


def self_check():
    a, b = (0, 1), (1, 0)
    switches = (a, b)
    assert histories(()) == ((),)
    assert histories((a,) * 4) == ((0, 1, 2, 3),)
    assert not list(futures((a,) * 4, switches, (0, 1), 3))
    assert len(histories(((0, 0),) * 8)) == 4140  # All partitions of eight.

    word = (a, b, a)
    same, first, last = (0, 0, 0), (0, 0, 1), (0, 1, 1)
    assert set(histories(word)) == {same, first, last, (0, 1, 2)}
    reachable = dict(futures(word, switches, (0, 1), 2))
    assert reachable[()] == {same, first, last}
    assert reachable[(a,)] == {same, first}
    assert reachable[(b, b)] == {same, last}
    assert all(same in patterns and len(patterns) >= 2
               for patterns in reachable.values())
