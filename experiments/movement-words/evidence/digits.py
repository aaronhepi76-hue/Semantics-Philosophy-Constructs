"""Replay the digit constructions. Only the constructed tables are tested here."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipient import maps


def horizon(n, d, extra):
    """Use integer capacities to avoid rounding at powers of d."""
    if n <= 2:
        return 0
    if not extra and n <= d:
        return 1
    h, capacity = (0, 1) if extra else (1, d - 1)
    while capacity < n:
        h += 1
        capacity *= d
    return h


def coloured(n, d, k):
    """Number the required chain from root to s, then add roots and children."""
    sites = [(0, (d - 1,) * i + (0,) * (k - i)) for i in range(k + 1)]
    index = {site: i for i, site in enumerate(sites)}

    def include(site):
        if len(sites) < n and site not in index:
            index[site] = len(sites)
            sites.append(site)

    for c in range(1, d - 1):
        include((c, (c,) * k))
    # Process appended children too. Only strings ending in c have children.
    for c, u in sites:
        if len(sites) == n:
            break
        if u[-1] == c:
            for b in range(d):
                include((c, (b,) + u[:-1]))
    assert len(sites) == n
    s = index[0, (d - 1,) * k]
    parents = [index[c, u[1:] + (c,)] for c, u in sites]
    tables = tuple(tuple(parent if u[0] == b else s
                         for (_, u), parent in zip(sites, parents)) for b in range(d))
    return tables, tuple(u + (c,) for c, u in sites)


def construction(n, d, extra=0):
    """Return rows of destinations and one proposed word for every start."""
    if n < 1 or d < 2 or extra < 0:
        raise ValueError("need starts, at least two commands and nonnegative extras")
    h = horizon(n, d, extra)
    if h == 0:
        return (tuple(range(n + extra)),) * d, ((),) * n
    if extra:
        # The first extra site n absorbs mismatches. Other extras stay put.
        fixed = tuple(range(n, n + extra))
        tables = tuple(tuple(x // d if x % d == b else n for x in range(n)) + fixed
                       for b in range(d))
        words = tuple(tuple(x // d**i % d for i in range(h)) for x in range(n))
        return tables, words
    if n <= d:
        rows = tuple(tuple(0 if x == b else 1 for x in range(n)) for b in range(d))
        return rows, tuple((x,) for x in range(n))
    return coloured(n, d, h - 1)


def check_words(n, d, extra):
    rows, words = construction(n, d, extra)
    h = horizon(n, d, extra)
    assert len(rows) == d and len(words) == n
    assert all(len(row) == n + extra and all(0 <= x < n + extra for x in row)
               for row in rows)
    for target, word in enumerate(words):
        assert len(word) == h
        ends = list(range(n))
        for b in word:
            ends = [rows[b][i] for i in ends]
        others = set(ends[:target] + ends[target + 1:])
        assert len(others) <= 1 and ends[target] not in others, (n, d, extra, target)

    # Independently try every shorter word on these rows, from all n starts.
    isolated = set()
    level = [tuple(range(n))]
    for length in range(h):
        for ends in level:
            if len(set(ends)) == 2:
                for x in set(ends):
                    if ends.count(x) == 1:
                        isolated.add(ends.index(x))
        if length + 1 < h:
            level = [tuple(row[i] for i in ends) for ends in level for row in rows]
    assert len(isolated) < n, (n, d, extra, h)

    if n <= 8:
        wires = maps(map(str, range(n + extra)), rows)
        full = (1 << n) - 1
        starts = range(1, full + 1)
        assert len({wires.signature(x, h) for x in starts}) == len(starts)
        if h:
            assert len({wires.signature(x, h - 1) for x in starts}) < len(starts)
        for target, word in enumerate(words):
            for mask in (full, full ^ (1 << target)):
                if not mask:
                    continue
                reader = wires.receive(wires.transmit(mask))
                sites = {i for i in range(n) if mask >> i & 1}
                for b in word:
                    reader = reader.advance(b)
                    sites = {rows[b][i] for i in sites}
                expected = ("fixed", str(next(iter(sites)))) if len(sites) == 1 else ("open",)
                assert reader.answer() == expected, (n, d, extra, word, mask)


def continuing(n):
    """For the binary construction refine on every subset before restricting."""
    rows, _ = construction(n, 2, 1)
    wires = maps(map(str, range(n + 1)), rows)
    q = 1 << n
    domain = range(2 * q)

    def move(mask, row):
        return sum(1 << x for x in {x for i, x in enumerate(row) if mask >> i & 1})

    transitions = [tuple(move(x, row) for row in rows) for x in domain]
    groups = [x if x.bit_count() <= 1 else -1 for x in domain]
    while True:
        ids = {}
        refined = []
        for x, (a, b) in enumerate(transitions):
            key = groups[x], groups[a], groups[b]
            refined.append(ids.setdefault(key, len(ids)))
        if len(ids) == len(set(groups)):
            break
        groups = refined

    # Check the entire partition, including inaccessible pairs and conflict.
    bits = [wires.signature(x) for x in domain]
    assert len(set(zip(groups, bits))) == len(set(groups)) == len(set(bits))
    for x in domain:
        reader = wires.receive(wires.transmit(x))
        assert reader.bits == bits[x]
        expected = (("conflict",) if not x else ("open",) if x.bit_count() > 1
                    else ("fixed", str(x.bit_length() - 1)))
        assert reader.answer() == expected
        for b, dest in enumerate(transitions[x]):
            assert reader.advance(b).bits == bits[dest]

    reachable = set(range(1, q))
    pending = list(reachable)
    while pending:
        for y in transitions[pending.pop()]:
            if y not in reachable:
                reachable.add(y)
                pending.append(y)
    m = (n + 1) // 2
    # All ordinary nonempty sets, plus q with any subset of the first m sites.
    assert reachable == set(range(1, q + (1 << m)))
    initial = {groups[x] for x in range(1, q)}
    ongoing = {groups[x] for x in reachable}
    assert len(initial) == q - 1 and len(ongoing) == q + m
    assert len(set(groups[1:])) == q + n
    assert groups[q] not in initial
    for i in range(n):
        pair = q | (1 << i)
        assert (pair in reachable) == (groups[pair] in ongoing) == (i < m)
        assert groups[pair] not in initial
    for x in range(1, q):
        assert (groups[x] == groups[x | q]) == (x.bit_count() >= 2)
    return dict(n=n, transfer=len(initial), reachable_subsets=len(reachable),
                continuing_classes=len(ongoing))


def verify():
    larger = [(63, 2), (64, 2), (65, 2), (257, 2), (53, 3), (54, 3),
              (55, 3), (81, 3), (82, 3), (100, 5), (101, 5), (90, 10), (91, 10)]
    pairs = [(n, d) for d in range(2, 9) for n in range(1, 33)] + larger
    extras = (0, 1, 3)
    for n, d in pairs:
        for extra in extras:
            check_words(n, d, extra)
    return dict(grid="n=1..32, d=2..8", additional_n_d=larger, extra_sites=extras,
                tables_checked=len(pairs) * len(extras),
                words_checked=sum(n for n, d in pairs) * len(extras),
                receiver_through_n=8, binary_one_extra=[continuing(n) for n in range(3, 13)])


if __name__ == "__main__":
    print(json.dumps(verify()))
