"""Can the whole record of prior common sets and deliveries suffice?"""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from apparatus import History
from prepare import further, read, present
from follow import show


def alphabet():
    items = {x: further(4, x) for x in "ABCD"}
    for g, s, d in product((1, 2), (0, 1), (4, 5, 6)):
        t = History("01", "11", g, s, d, 4, 0)
        if read(t)[1] not in [read(y)[1] for y in items.values()]:
            items[chr(65 + len(items))] = t
    return items


def intersection(ages, letters):
    return frozenset.intersection(*(ages[c] for c in letters[-3:]))


def search(ages):
    for letters in ("ABC", "ABCD", "".join(ages)):
        for size in range(1, 7):
            seen = {}
            for tail in product(letters, repeat=size):
                history = "AB" + "".join(tail)
                past = tuple(intersection(ages, history[:i]) for i in range(2, len(history)+1))
                index = ("".join(sorted(tail)), tail[-1], past)
                for new in letters:
                    restarts = 5 in intersection(ages, history+new)
                    other = seen.get((index, new, not restarts))
                    if other is not None:
                        return letters, other, history, new
                    seen.setdefault((index, new, restarts), history)
    raise ValueError("No pair in the specified search")


def run(machine, histories, suffix, items):
    results = []
    for history in histories:
        obj, act, _ = present("JJ", (4, 5), machine)
        old = [act]
        allowed = [(5,)]
        traces = []
        counts = [2]
        for letter in history[2:] + suffix:
            register, sig = read(items[letter])
            traces.append(sig)
            obj.example(register)
            old.append(obj.cycle())
            allowed.append(tuple(sorted(obj.table.current(4))))
            if machine == "runs":
                counts.append(obj.table.state[4][1].get(5, 0))
        values = [show(v) for v in old]
        print(machine, history, "+", suffix)
        print("common", *("".join(map(str, v)) or "-" for v in allowed))
        print("deposits", *(v[2]+v[3] for v in values))
        if machine == "runs":
            print("consecutive fives", *counts)
        assert all(v[1] == "L" and v[3:] == ("1", 5, 5) for v in values)
        results.append((old, allowed, traces))
    (one, a, earlier), (two, b, later) = results
    assert one[:-1] == two[:-1] and a[:-1] == b[:-1]
    assert earlier[-2:] == later[-2:] and earlier != later
    assert Counter(earlier[:-1]) == Counter(later[:-1])
    assert {one[-1][0].deposits, two[-1][0].deposits} == {(), (1,)}
    print("Equal final old contact, prior total ticks", sum(len(sig[0]) for sig in earlier[:-1]))
    return results


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave checks on.")
    items = alphabet()
    ages = {c: frozenset(x.age for x in read(t)[0].entries) for c, t in items.items()}
    letters, left, right, suffix = search(ages)
    print("First witness using:", letters, "after original AB")
    for c in letters:
        print(c, *sorted(ages[c]), *read(items[c])[1])
    assert Counter(left) == Counter(right)
    a = run("three", (left, right), suffix, items)
    b = run("runs", (left, right), suffix, items)
    assert a == b
