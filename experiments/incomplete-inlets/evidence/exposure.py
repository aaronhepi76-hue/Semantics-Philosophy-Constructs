"""Only the examiner sees this event order and the sampling masks."""
from itertools import combinations


def strip(position, level):
    if not 0 <= position < 32:
        raise ValueError("position outside the rail")
    result = [0] * 32
    result[position] = level
    return tuple(result)


def material(a="aba", speech="please add now", terms=("2+1", "3-1", "3-1"),
             positions=(10, 20)):
    slots = iter(positions)
    field = tuple(strip(next(slots), 3) if mark == "a" else strip(9, 5 if mark == "b" else 7)
                  for mark in a)
    return {"A": field, "B": tuple(speech.split()), "C": tuple(terms)}


def label(pin, raw):
    """Independent check of the broad correspondence at exposure."""
    if pin == "A":
        index = max(range(len(raw)), key=raw.__getitem__)
        return "a" if raw[index] in (2, 3) else "b" if raw[index] in (4, 5) else "c"
    if pin == "B":
        return {"please": "c", "now": "c", "add": "a", "subtract": "a", "it": "b"}[raw]
    x, op, y = raw
    amount = int(x) + int(y) if op == "+" else int(x) - int(y)
    return {3: "b", 2: "c"}[amount]


def release(source, cap, samples, mask, allow_repeat=False):
    """At most cap releases. Each may leave one reading at any inlet."""
    assert len(source) <= cap and mask.keys() == samples.keys()
    for pin, indices in mask.items():
        assert all(1 <= t <= len(source) for t in indices)
        assert all(x < y or (allow_repeat and x == y)
                   for x, y in zip(indices, indices[1:]))
        assert len(indices) == len(samples[pin])
    queues = {pin: [] for pin in samples}
    for t, mark in enumerate(source, 1):
        for pin, indices in mask.items():
            for i, at in enumerate(indices):
                if t == at:
                    raw = samples[pin][i]
                    assert label(pin, raw) == mark
                    queues[pin].append(raw)
    return {pin: tuple(row) for pin, row in queues.items()}


def deliver(queues, order="AAABBBCCC"):
    incoming = {pin: iter(row) for pin, row in queues.items()}
    reports = tuple((pin, next(incoming[pin])) for pin in order)
    assert not any(tuple(rows) for rows in incoming.values())
    return reports


def orders():
    for a in combinations(range(9), 3):
        for b in combinations([k for k in range(9) if k not in a], 3):
            yield "".join("A" if k in a else "B" if k in b else "C" for k in range(9))


SOURCES = {
    "second": ("abcac", ((1, 2, 4), (3, 4, 5), (2, 3, 5))),
    "first": ("cacba", ((2, 4, 5), (1, 2, 3), (1, 3, 4))),
    "open": ("cabac", ((2, 3, 4), (1, 2, 5), (1, 3, 5))),
    "other_B": ("abacc", ((1, 2, 3), (1, 2, 4), (2, 4, 5))),
    "other_A": ("bcaca", ((1, 3, 5), (2, 3, 4), (1, 2, 4))),
    "eight": ("abcba", ((1, 2, 5), (1, 2, 3), (2, 3, 4))),
    "separate": ("abacac", ((1, 2, 3), (4, 5, 6), (2, 4, 6))),
    "copy": ("cabac", ((2, 3, 4), (1, 2, 5), (3, 5, 5))),
}


def sample(case, sign=1, positions=(10, 20), alternate=False):
    source, assignment = SOURCES[case]
    action = {1: "add", -1: "subtract"}[sign]
    speech = (action+" it now" if case in ("other_B", "eight") else "please "+action+" now")
    a = "baa" if case == "other_A" else "aba"
    b, c = ("5-2", "1+1") if alternate else ("2+1", "3-1")
    term = {"b": b, "c": c}
    inputs = material(a, speech, tuple(term[source[index-1]] for index in assignment[2]),
                      positions)
    mask = dict(zip("ABC", assignment))
    cap = 6 if case == "separate" else 5
    queues = release(source, cap, inputs, mask, case == "copy")
    assert inputs == queues
    return queues, cap
