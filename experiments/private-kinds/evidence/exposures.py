"""Source and controls. Only queues of ordinary inputs enter the receiver."""
from itertools import combinations


# Positions in genuine histories are one-based here and never delivered.
HISTORIES = {
    "first": ("tsttasta", (1, 2, 3, 5, 6, 7, 8), (2, 3, 4, 5, 7), (1, 2, 3, 4, 6, 7)),
    "second": ("tstastat", (1, 2, 3, 4, 5, 6, 7), (2, 3, 6, 7, 8), (1, 2, 3, 5, 6, 8)),
    "less": ("tsttaast", (1, 2, 3, 5, 6), (2, 3, 4, 5, 8), (1, 2, 3, 4, 7, 8)),
}
COORDS = (3, 8, 6, 12, 11, 15, 18)


def light(mark, position):
    return tuple({"t": 2, "s": 4, "a": 6}[mark] if i == position else 0 for i in range(32))


def magnitudes(case, larger=False):
    source, _, _, c = HISTORIES[case]
    return tuple((4 if i == 0 and larger else 2) if source[t-1] == "t" else 1
                 for i, t in enumerate(c))


def issue(amounts):
    """State changes on issue only. A total loss after issue is a broken grant."""
    previous = 0
    for amount in amounts:
        assert 1 <= amount <= 4
        encoded = amount - previous
        previous = amount % 2
        yield f"n({encoded})"


def ordinary(case, direction="up", larger=False, fourth=12):
    source, a, b, c = HISTORIES[case]
    for subset in (a, b, c):
        assert tuple(sorted(set(subset))) == subset and max(subset) <= len(source) == 8
        assert len(subset) < len(source)
    sites = list(COORDS if case != "less" else (*COORDS[:4], COORDS[-1]))
    sites[3] = fourth
    strips = tuple(light(source[t-1], site) for t, site in zip(a, sites, strict=True))
    words = ("please", "move", "it", direction, "now")
    assert direction in ("up", "down") and "".join(source[t-1] for t in b) == "sttat"
    amounts = magnitudes(case, larger)
    assert all(source[t-1] == ("s" if amount % 2 else "t")
               for t, amount in zip(c, amounts, strict=True))
    return {"A": strips, "B": words, "C": tuple(issue(amounts))}


def sequence(queues, mode="separate"):
    if mode in ("separate", "reverse"):
        order = "ABC" if mode == "separate" else "CBA"
        return tuple((pin, sample) for pin in order for sample in queues[pin])
    if mode == "alternate":
        return tuple((pin, queue[j]) for j in range(max(map(len, queues.values())))
                     for pin, queue in queues.items() if j < len(queue))
    raise ValueError("unknown order")


def truth(case):
    source, a, b, c = HISTORIES[case]
    return dict(source=source, registered=dict(A=a, B=b, C=c),
                physical_partner=a.index(b[3])+1, third_missed_target=source[b[3]-1] not in
                {source[t-1] for t in c})


def subsets(n):
    return (p for size in range(n+1) for p in combinations(range(n), size))
