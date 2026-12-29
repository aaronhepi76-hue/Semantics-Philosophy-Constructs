"""Compare the continuing receiver with an examiner holding the raw inputs."""
from itertools import combinations, product
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from direct import answers
from receiver import Language, Receiver, Reader, OPEN, CONFLICT


def unary(xs):
    return tuple((0, (i,), int(j)) for i, j in enumerate(xs) if j != "-")


class Comparison:
    """The receiver never sees this comparison object or the examiner's data."""

    def __init__(self, language):
        self.language = language
        self.records, self.links = {}, {}
        self.r = Receiver(language)
        self.actuator = Reader()
        self.comparisons = 0
        self.cells = 0

    def check(self, output):
        expected = answers(self.language.n, self.language.arities,
                           self.records, self.links.values())
        assert self.r.handles == tuple(self.records) and self.r.points == self.links
        assert expected == output, (self.records, self.links, expected, output)
        self.actuator.install(output)
        for key, result in expected.items():
            assert self.actuator.direct(*key) == result
        self.comparisons += 1
        self.cells += len(output)
        return output

    def add(self, name, rows):
        self.records[name] = tuple(rows)
        return self.check(self.r.add(name, self.language.seal(self.records[name])))

    def drop(self, name):
        del self.records[name]
        for key, (u, _, v, _) in self.links.copy().items():
            if name in (u, v):
                del self.links[key]
        return self.check(self.r.drop(name))

    def point(self, key, *point):
        self.links[key] = point
        return self.check(self.r.point(key, *point))

    def release(self, key):
        del self.links[key]
        return self.check(self.r.release(key))


def subsets(seq):
    for k in range(len(seq) + 1):
        yield from combinations(seq, k)


def exhaustive():
    # Even contradictory local rows and incompatible points are included.
    choices = tuple(subsets(tuple((0, (i,), j) for i, j in product(range(2), repeat=2))))
    pairs = tuple(subsets(tuple(("v", i, "u", j) for i, j in product(range(2), repeat=2))))
    c = Comparison(Language(2, (1,), 4))
    counts = {}
    for left, right in product(choices, repeat=2):
        c.add("u", left)
        original = c.add("v", right)
        for links in pairs:
            result = original
            for i, link in enumerate(links):
                result = c.point(str(i), *link)
            value = str(result["v", 0, "u"])
            counts[value] = counts.get(value, 0) + 1
            for key in tuple(c.links):
                result = c.release(key)
            assert original == result
        c.drop("v")
        c.drop("u")
    return dict(cases=sum(counts.values()), one_direction=counts,
                comparisons=c.comparisons, cells=c.cells)


def relabelled(table, p):
    return tuple((f, tuple(p[i] for i in xs), p[y]) for f, xs, y in table)


def mixtures():
    """Generated complete and partial tables. Some closures include conflicts."""
    log = []
    for n, arities, capacity in [(1, (), 2), (2, (), 3), (3, (0,), 2),
                                  (2, (0, 1, 2), 3), (3, (1,), 1),
                                  (4, (1,), 3)]:
        language = Language(n, arities, capacity)
        c = Comparison(language)
        cases = 0
        for form in language.forms:
            # Generate a compatible family from an actual complete table.
            full = tuple((f, xs, y) for (f, xs), y in zip(language.cells, form))
            p = tuple(reversed(range(n)))
            q = tuple((i + 1) % n for i in range(n))
            c.add("a", full[::2])
            c.add("b", relabelled(full[1::2], p))
            c.add("c", relabelled(full, q))
            c.point("ab", "a", 0, "b", p[0])
            if capacity >= 2:
                base = c.point("bc", "b", p[0], "c", q[0])
                assert base["a", 0, "c"] == q[0]
            if capacity >= 3 and n > 1:
                conflict = c.point("ca", "c", q[0], "a", 1)
                assert set(conflict.values()) == {CONFLICT}
                assert c.release("ca") == base
                c.point("more", "a", 1, "b", p[1])
            c.drop("b")
            assert not c.links and not c.r.points
            c.add("b", relabelled(full, p))
            c.drop("a")
            c.drop("b")
            c.drop("c")
            cases += 1
        log.append(dict(n=n, arities=arities, max_points=capacity, depth=language.depth,
                        types=cases, comparisons=c.comparisons, cells=c.cells))
    return log


def orient():
    """The first length at which separate views can distinguish orientation."""
    from bounds import orientations
    cases = []
    for k in (1, 2):
        n = k + 2
        left, right = orientations(n, k)
        complete = (tuple(left.values()),)
        old = tuple((0, args, y) for args, y in left.items())
        turned = tuple((0, args, y) for args, y in right.items())
        short = Language(n, (k,), k - 1, complete)
        full = Language(n, (k,), k, complete)
        assert short.depth == k and full.depth == k + 1
        assert short.seal(old) == short.seal(turned)
        assert full.seal(old) != full.seal(turned)
        outcomes = []
        for other in old, turned:
            c = Comparison(full)
            c.add("A", old)  # this total table already fixes the only common type
            result = c.add("B", other)
            for i in range(k):
                assert result["A", k, "B"] == OPEN
                result = c.point(str(i), "A", i, "B", i)
            outcomes.append(result["A", k, "B"])
        assert outcomes == [k, k + 1]
        cases.append(dict(arity=k, types_admitted=1, identical_at=k,
                          distinct_at=k+1, points=k, final=outcomes))
    return cases


def crossing():
    """A six-entry check where a view must reconstruct a larger tuple."""
    n = 6
    # The full report of the third part fixes the type of every joint fit.
    one_mover = (1, 1, 2, 3, 4, 5)
    lang = Language(n, (1,), 4, (one_mover,))
    runs = []
    for names in ("012---", "01----"):
        w = Receiver(lang)
        w.add("places", lang.seal(unary("---345")))
        w.add("words", lang.seal(unary(names)))
        w.add("late", lang.seal(unary(one_mover)))
        out = []
        for i in (0, 1, 3, 4):
            d = w.point(str(i), "words", i, "places", i)
            out.append(d["words", 2, "places"])
        runs.append(out)
    assert runs == [[OPEN]*3 + [5], [OPEN]*4]
    return dict(n=n, depth=lang.depth, common_type_supplied=True,
                point_indices=[0, 1, 3, 4], outcomes_at_2=runs)


def types_alone():
    c = Comparison(Language(3, (1,), 1))
    c.add("places", unary("112"))
    a = c.add("words", ())
    out = {}
    for setting in ("112", "002"):
        base = c.add("later", unary(setting))
        assert base["words", 0, "places"] == OPEN
        actual = c.point("show", "words", 0, "later", 0)
        out[setting] = actual["words", 0, "places"]
        assert c.release("show") == base
        assert c.point("again", "later", 0, "words", 0) == actual
        assert c.drop("later") == a and not c.r.points
    assert out == {"112": 0, "002": 1}
    return dict(responses=out, comparisons=c.comparisons)


def boundary():
    w = Receiver(Language(2, (1,), 1))
    card = w.language.seal(())
    w.add("x", card)
    w.add("y", card)
    reference = w.point("p", "x", 0, "y", 0)
    tests = [
        lambda: w.add("x", card),
        lambda: w.add("z", Language(2, (1,), 2).seal(())),
        lambda: w.add("z", Language(3, (1,), 1).seal(())),
        lambda: w.add("z", Language(2, (0,), 1).seal(())),
        lambda: w.add("z", Language(2, (1,), 1, ((0, 1),)).seal(())),
        lambda: w.point("q", "x", 1, "y", 1),
        lambda: w.drop("z"),
        lambda: w.release("absent"),
        lambda: w.language.seal(((0, (), 0),)),
        lambda: w.language.seal(((0, (0,), 2),)),
    ]
    for test in tests:
        try:
            test()
        except ValueError:
            assert reference == w.publish()
        else:
            raise AssertionError("invalid input admitted")
    return len(tests)


if __name__ == "__main__":
    print(json.dumps(dict(exhaustive=exhaustive(), mixtures=mixtures(),
                          orientation=orient(), within_type=types_alone(),
                          crossings=crossing(), rejected=boundary()), indent=2))
