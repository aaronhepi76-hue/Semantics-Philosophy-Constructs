"""Check access to the next inputs, inference and a missed write."""
from copy import deepcopy
from itertools import product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from cut import MEMORY, TAILS, before, state
from one_path import advance, cases
from prepare import present, read, further
from receiving import ports
from apparatus import History


def symbol(ages):
    return "".join(map(str, sorted(ages))) or "-"


def frame(m, old, extra, event):
    f, g = advance(m, event)
    return old.accept(f), extra.accept(g)


def target_writes(schedule):
    trials = 0
    for kind, t, u in product(MEMORY, schedule, schedule):
        emit, actual, omitted, stores = [], [], [], []
        for tail in TAILS:
            m, old, ages, _ = before(tail, kind)
            base = deepcopy((m, old, ages))
            expected = [frame(*base, event) for event in (t, u)]
            old.keep = ages.keep = False
            a = frame(m, old, ages, t)
            old.keep = ages.keep = True
            b = frame(m, old, ages, u)
            assert [a, b] == expected
            for line, written in zip((old, ages), base[1:], strict=True):
                assert line.repeat() == written.repeat()[:5] + written.repeat()[6:]
                assert len(line.repeat()) == 6
            omitted.append((old.repeat(), ages.repeat()))
            emit.append(advance(before(tail, kind)[0], t))
            actual.append(a)
            stores.append(before(tail, kind)[1:3])
        assert omitted[0] == omitted[1]
        for port in (0, 1):
            swap = deepcopy(stores)
            for i in (0, 1):
                for k in (0, 1):
                    source = 1-i if k == port else i
                    assert swap[i][k].accept(emit[source][k]) == actual[source][k]
        trials += 1
    print("Blocked just the T write, then restored recording. Matched both histories in",
          trials, "cases. Also crossed each port separately.")


def unknown(additions):
    # Different T. The examiner alone sees the differing additions.
    for kind, u in product(MEMORY, ("68", "69")):
        subjects = []
        for tail, t in zip(TAILS, ("56", "46"), strict=True):
            m, c, a, _ = before(tail, kind)
            for code in (t, u):
                assert frame(m, c, a, additions[code]) == ("-", ".........")
            subjects.append((m, c.repeat(), a.repeat()))
        left, right = subjects
        assert left[1:] == right[1:]
        same = state(left[0]) == state(right[0])
        assert same == (kind == "runs")
        for v, event in additions.items():
            one, two = deepcopy((left[0], right[0]))
            assert advance(one, event) == advance(two, event) == ((), (6,) if "6" in v else ())
            # The rolling table still differs by T, now its oldest row.
            for event2 in additions.values():
                x, y = deepcopy((one, two))
                assert advance(x, event2) == advance(y, event2)
                assert state(x) == state(y)
        print("Different T 56 vs 46. U", u, kind, "same table at U", same,
              "identical marks and all 225 common extensions converge.")


def inference(alphabet):
    # Include all possible X, Y, Z, regardless of which truth released a late value.
    patterns = {(x & y & z, y & z, z) for x,y,z in product(alphabet, repeat=3)}
    for path, expected, target in (("14", ("7","-","4"), "47"),
                                   ("25", ("-","-","2"), "24")):
        known, any_path, previous = set(), set(), set()
        for now, last_two, last in patterns:
            if symbol(now) != expected[0]:
                continue
            previous.add(symbol(last))
            for t, u in product(alphabet, repeat=2):
                if (symbol(last_two & t), symbol(last & t & u)) != expected[1:]:
                    continue
                any_path.add(symbol(last))
                if symbol(t) == symbol(u) == path:
                    known.add(symbol(last))
        assert known == {target}
        assert any_path == ({"47"} if path == "14" else {"24","25"})
        print("Reports", *expected, "possible last pairs at start", sorted(previous))
        print("With repeated", path, sorted(known), "without path labels", sorted(any_path))


def hidden():
    grouped = {}
    for h, pair, trace in cases():
        grouped.setdefault(symbol(pair), []).append((h, trace))
    duplicates = sorted(x for x in grouped if len(grouped[x]) > 1)
    assert duplicates == ["45", "46", "56"]
    for x in duplicates:
        assert {h.source for h, _ in grouped[x]} == {0, 1}
        assert len({trace for _, trace in grouped[x]}) == 1
    # In the focal two swapped episodes, keep the same E and transit six.
    observations = []
    for tail in TAILS:
        m, first, _ = present("JJ", (4, 5), "three")
        reports = [ports(m, first)]
        for ch in tail:
            regular = further(4, ch)
            event = (History("01","11", 1 if ch == "B" else 2, 0, 6, 4, 0)
                     if ch in "BC" else regular)
            assert read(event)[1] == read(regular)[1]
            reports.append(advance(m, event))
        new = advance(m, further(4,"A"))
        observations.append((reports, new))
    assert observations[0][0] == observations[1][0]
    assert observations[0][1] == ((), (4,)) and observations[1][1] == ((1,), (5,))
    print("Same trace under opposite hidden senders", duplicates)
    print("With E and six held fixed across B and C, the same spacing difference suffices.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep checks on.")
    rows = cases()
    inputs = {symbol(pair): h for h, pair, _ in rows}
    assert len(inputs) == 15
    target_writes([row[0] for row in rows])
    unknown(inputs)
    inference([frozenset(map(int, key)) for key in inputs])
    hidden()
