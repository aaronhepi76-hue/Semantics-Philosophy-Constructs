"""Compare future-only access with the earlier single-omission demand."""
import csv
from itertools import product
from pathlib import Path
ROOT = Path(__file__).resolve().parent


def earlier():
    pairs = set()
    with (ROOT / "starts.csv").open() as f:
        for row in csv.DictReader(f):
            # Use the external schedule for a separate check.
            g, sender = int(row["gap"]), row["source"]
            end = int(row["d"]) + g * int(sender == "L")
            pairs.add(frozenset((end, end-g)))
    return tuple(sorted(pairs, key=sorted))


def omission(pairs):
    def probe(q, ages):
        e, l = max(q), min(q)
        return (e in ages, l in ages)
    old_to_new, new_to_old = {}, {}
    for y, z in product(pairs, repeat=2):
        old = tuple((probe(t, y & z), probe(t, z)) for t in pairs)
        # Literal first and second continuations after oldest-first expiration.
        one = tuple(y & z & t for t in pairs)
        two = tuple(z & t & u for t, u in product(pairs, repeat=2))
        new = (one, two)
        assert old_to_new.setdefault(old, new) == new
        assert new_to_old.setdefault(new, old) == old
        assert frozenset.union(*one) == y & z and frozenset.union(*two) == z
        # One can recover both sets with repetitions of a single probe pair.
        assert old == tuple((probe(t, one[i]), probe(t, two[i*len(pairs)+i]))
                            for i, t in enumerate(pairs))
    assert len(old_to_new) == len(new_to_old) == 58
    print("All", len(pairs)**2, "ordered pairs, old and new families correspond both ways.")
    print("Patterns", len(old_to_new), "with no current answer demanded.")
    a, b, c = (frozenset(s) for s in ((4,5), (5,6), (4,6)))
    assert {a,b,c}.issubset(pairs)
    assert a & a & b == {5} and c & a & b == set()
    print("If an immediate answer is required, AAB and CAB differ, with equal AB tails.")


def chain(items):
    return tuple(frozenset.intersection(*items[-i:]) for i in range(1, len(items)+1))


def windows(pairs):
    other = {i: next((q for q in pairs if not i & q), None) for i in pairs}
    assert all(other.values())
    print("Width, histories, suffix records, expression 14w^2+w")
    # Extend at the oldest end. This procedure uses only age sets and intersections.
    states = {(pair,) for pair in pairs}
    for w in range(1, 11):
        if w > 1:
            states = {s + (s[-1] & p,) for s in states for p in pairs}
        if w <= 4:
            direct = {chain(history) for history in product(pairs, repeat=w)}
            assert direct == states
        built = set()
        for last in pairs:
            for lo, hi in product(range(1, w+1), repeat=2):
                long_age = min(last) if lo > hi else max(last)
                singles = [p for p in pairs if long_age in p and p != last]
                if lo != hi and not singles:
                    continue
                begin = (other[last],) * (w-max(lo, hi))
                middle = (singles[0],)*abs(lo-hi) if lo != hi else ()
                end = (last,) * min(lo, hi)
                s = chain(begin + middle + end)
                assert (sum(min(last) in row for row in s),
                        sum(max(last) in row for row in s)) == (lo, hi)
                built.add(s)
        assert built == states and len(states) == 14*w*w+w
        print(w, len(pairs)**w, len(states), 14*w*w+w)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Leave checks on.")
    ps = earlier()
    assert len(ps) == 15
    omission(ps)
    windows(ps)
