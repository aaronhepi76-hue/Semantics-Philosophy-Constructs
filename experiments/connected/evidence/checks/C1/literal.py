"""C1 r1. Python 3.11+. Run with python3 literal.py. No external inputs."""
from collections import Counter
from functools import cache
from itertools import product


def whole(word, arity):
    slots = 1
    for x in word:
        if slots == 0:
            return False
        slots += arity[x] - 1
    return slots == 0


def maps(n):
    # Restricted growth words give one spelling per renaming class.
    letters = "abcd"[:n]
    for chars in product(letters, repeat=n):
        abc = "".join(dict.fromkeys(chars))
        if not letters.startswith(abc):
            continue
        for args in product(range(n), repeat=len(abc)):
            arity = dict(zip(abc, args))
            if whole(chars, arity):
                yield "".join(chars), arity


@cache
def family(abc, z, K):
    short = {x + z*j for x in abc for j in range(K+1)}
    base, triples = short | {z+z}, set()
    for root, s, k in product(abc, short, range(1, K+1)):
        for rest in product((z, s), repeat=k-1):
            for i in range(k):
                left, right = root + "".join(rest[:i]), "".join(rest[i:])
                base.update(left + u + right for u in short)
                base.add(left*2 + z + right*2)
                if len(s) == 1:
                    triples.add(left*3 + z + right*3)
    assert max(map(len, base)) <= max(2, 2*K*K+1)
    assert all(len(w) <= 3*K+1 for w in triples)
    return base, triples - base


def value(w, arity, table):
    # Only called on valid strings. Table bit j gives the output for the
    # ordered binary input tuple with index j, first child most significant.
    stack = []
    for x in reversed(w):
        j = 0
        for _ in range(arity[x]):
            j = 2*j + stack.pop()
        stack.append((table[x] >> j) & 1)
    assert len(stack) == 1
    return stack.pop()


def support(arity, table, bit):
    # Least fixed point, from no terms, of possible marks at each output.
    seen = {}
    while True:
        old = {b: set(xs) for b, xs in seen.items()}
        for x, k in arity.items():
            for args in product(old, repeat=k):
                index = sum(b << i for i, b in enumerate(reversed(args)))
                out = (table[x] >> index) & 1
                seen.setdefault(out, set()).update({x}, *(old[b] for b in args))
        if seen == old:
            return seen.get(bit, set())


def rank(rows):
    pivots = {}
    for row in rows:
        for i in range(len(row)):
            if row[i]:
                if i not in pivots:
                    pivots[i] = row
                    break
                r = pivots[i]
                row = tuple(r[i]*x - row[i]*y for x, y in zip(row, r))
    return len(pivots)


def test(n):
    stats = Counter()
    for w, a in maps(n):
        before = stats.copy()
        abc, z = "".join(a), w[-1]
        base, extra = family(abc, z, n-1)
        assert a[z] == 0 and not whole(z+z, a)
        # Every omitted invalid string gives the default. Validate the
        # concatenation itself before filtering, ignoring putative blocks.
        valid = [s for s in base if whole(s, a)]
        more = [s for s in extra if whole(s, a)]
        counts = {s: tuple(s.count(x) for x in abc) for s in valid + more}
        assert all(sum(c*a[x] for c, x in zip(row, abc)) == len(s)-1
                   for s, row in counts.items())
        anchor = tuple(int(x == z) for x in abc)
        stats["shapes"] += 1
        for ops in product(*(range(1 << (1 << k)) for k in a.values())):
            table = dict(zip(abc, ops))
            replies = {s: value(s, a, table) for s in valid}
            for d in [0, 1]:
                stats["devices"] += 1
                words = {s for s, bit in replies.items() if bit != d}
                shown = set("".join(words))
                assert shown == support(a, table, 1-d)
                rows = {counts[s] for s in words}
                assert rank(rows | {anchor}) == len(shown | {z})
                if not shown:
                    stats["empty"] += 1
                if rank(rows) < len(shown):
                    stats["raw_defect"] += 1
                    assert z in shown and rank(rows) == len(shown)-1
                    if any(guess[abc.index(z)] != 0 and
                           all(sum(c*k for c, k in zip(row, guess)) == sum(row)-1
                               for row in rows)
                           for guess in product(range(n), repeat=len(abc))):
                        stats["count_rival"] += 1
                    plus = [s for s in more if value(s, a, table) != d]
                    assert rank(rows | {counts[s] for s in plus}) == len(shown)
                    if stats["raw_defect"] == before["raw_defect"]+1:
                        remedy = min((s for s in plus if rank(rows | {counts[s]})
                                      == len(shown)), key=lambda s: (len(s), s))
                        print("  first defect", w, a, table, "d", d, "positive",
                              sorted(words), "rows", sorted(rows), "extra", remedy)
        delta = stats - before
        print(w, "".join(map(str, a.values())), "family", len(base),
              "valid", len(valid), "longest", max(map(len, base)),
              "added", len(extra), "devices", delta["devices"],
              "raw_defect", delta["raw_defect"], "count_rival", delta["count_rival"])
    print("n", n, *(f"{key}={stats[key]}" for key in
                  ("shapes", "devices", "empty", "raw_defect", "count_rival")),
          "support_miss=0 anchored_defect=0 augmented_defect=0")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not use -O")
    for length in range(1, 5):
        test(length)
