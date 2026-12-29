"""Examiner's calculation from the entire visible word.

For small tests only. Enumerate joint placements using the original prefix
inequalities. The calculation never reads or advances a recipient state.
"""

from bisect import bisect_left
from itertools import product


def _enumerate(events, d):
    if type(d) is not int or d < 0:
        raise ValueError("need a nonnegative integer allowance")

    # Record positions in the raw word, including operations before a line
    # first appears. The two vocabularies can use the same spelling.
    moves, changes, last = {}, {}, {}
    for pos, event in enumerate(events):
        match event:
            case ("move", str(p)) if p:
                moves.setdefault(p, []).append(pos)
            case ("read", str(i), bit) if i and type(bit) is int and bit in (0, 1):
                if i not in last:
                    changes[i] = []
                elif last[i] != bit:
                    changes[i].append(pos)
                last[i] = bit
            case _:
                raise ValueError(f"invalid event {event!r}")

    lines = sorted(last)
    counts = {p: len(moves[p]) for p in sorted(moves)}
    charges = {}
    for i in lines:
        # Only a changed delivery can raise r_i - c_p. At change number k,
        # count the operations strictly before that delivery by position.
        row = {None: len(changes[i])}
        for p in counts:
            deficits = (k - bisect_left(moves[p], pos)
                        for k, pos in enumerate(changes[i], 1))
            row[p] = max(0, max(deficits, default=0))
        charges[i] = row

    # Each None denotes a separate fresh site. Only named sites can clash.
    choices = [[p for p, a in charges[i].items() if a <= d] for i in lines]
    legal = {}
    for sites in product(*choices):
        named = [p for p in sites if p is not None]
        if len(set(named)) != len(named):
            continue
        spent = sum(charges[i][p] for i, p in zip(lines, sites))
        if spent <= d:
            legal[sites] = d - spent
    return legal, lines, counts, changes, last, charges


def placements(events, d):
    """Map site tuples in sorted line order to remaining allowance."""
    return _enumerate(events, d)[0]


def expected(events, d, alarms=True):
    """Project all legal placements to (K, required, free, lines), or None."""
    legal, lines, counts, changes, last, charges = _enumerate(events, d)
    if not legal:
        return None
    required = tuple(p for p in counts if all(p in sites for sites in legal))
    free = tuple((p, counts[p]) for p in counts if p not in required)
    exhausted = not any(legal.values())

    # Use the closed formula from the original counts, even for K < 0.
    K = d - sum(map(len, changes.values())) + sum(counts[p] for p in required)
    rows = []
    for n, i in enumerate(lines):
        used = {sites[n] for sites in legal}
        entries = tuple((p, counts.get(p, 0) + a - len(changes[i]))
                        for p, a in charges[i].items() if p in used)
        bit = last[i]
        # A sole fresh entry stands for many different sites. It never
        # constitutes a fixed connection, even if no allowance remains.
        if not alarms and exhausted and len(used) == 1 and None not in used:
            ((p, reserve),) = entries
            K -= reserve
            bit, entries = None, ((p, None),)
        rows.append((i, bit, entries))
    return K, required, free, tuple(rows)


def _check():
    """Check the enumeration by counting at every cut, with explicit spares."""
    from itertools import permutations

    alphabet = (("move", "P"), ("move", "Q")) + tuple(
        ("read", i, b) for i in "XY" for b in (0, 1))
    totals = [dict(d=d, words=0, conflicts=0) for d in range(3)]
    for size in range(6):
        for word in product(alphabet, repeat=size):
            lines = sorted({e[1] for e in word if e[0] == "read"})
            named = sorted({e[1] for e in word if e[0] == "move"})
            sites = named + list(range(len(lines)))
            costs = {}
            for i in lines:
                for p in sites:
                    costs[i, p] = 0
                    for end in range(size + 1):
                        prefix = word[:end]
                        bits = [e[2] for e in prefix if e[:2] == ("read", i)]
                        r = sum(x != y for x, y in zip(bits, bits[1:]))
                        c = prefix.count(("move", p))
                        costs[i, p] = max(costs[i, p], r - c)
            spent = {}
            for assignment in permutations(sites, len(lines)):
                key = tuple(p if p in named else None for p in assignment)
                spent[key] = sum(costs[i, p] for i, p in zip(lines, assignment))
            for d, tally in enumerate(totals):
                allowed = {k: d - v for k, v in spent.items() if v <= d}
                assert placements(word, d) == allowed, (word, d)
                tally["words"] += 1
                tally["conflicts"] += not allowed
    return totals


if __name__ == "__main__":
    import json
    print(json.dumps(_check(), indent=2))
