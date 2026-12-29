"""External experimenter only. Compare fixed continuations on separate copies.

The later activities receive ordinary reports. Only the examiner aligns
the controls, tries different futures and compares all of their marks.
"""
from copy import deepcopy
from itertools import combinations, product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from prepare import present, read
from one_path import cases, advance, record
from receiving import ports, Comparison, Intervals


def sources():
    histories = {}
    for h, ages, _ in cases():
        histories.setdefault(frozenset(ages), h)
    return dict(sorted(histories.items(), key=lambda item: sorted(item[0])))


def code(pair):
    return "".join(map(str, sorted(pair))) or "-"


def setup(triple, inputs):
    m, _, _ = present("JJ", (4, 5), "runs")
    previous = []
    for pair in triple:
        f, g = advance(m, inputs[pair])
        previous.append((f, g))
    return m, previous


def strip(sender):
    thin, wide = Comparison(), Intervals()
    for f, g in sender:
        thin.accept(f)
        wide.accept(g)
    return thin.repeat(), wide.repeat()


def decode(mark):
    return frozenset(i for i, bit in enumerate(mark, 1) if bit == "*")


def form(inputs):
    # All triples are formed by ordinary contacts. Group by actual retained state.
    states, inverse = {}, {}
    for x, y, z in product(inputs, repeat=3):
        m, _ = setup((x, y, z), inputs)
        count, runs = m.table.state[4]
        key = tuple(sorted(runs.items()))
        assert count == 3
        old = (x & y & z, y & z, z)
        assert inverse.setdefault(old, key) == key
        if key in states:
            assert states[key][0] == old
        else:
            states[key] = old, m
    assert len(states) == len(inverse) == 129
    return list(states.values())


def measure(states, inputs):
    # One fresh run per state and possible sequence of two examples.
    responses = {}
    for pair in product(inputs, repeat=2):
        t, u = pair
        rows = []
        for (xyz, yz, z), retained in states:
            experiment = deepcopy(retained)
            initial = ports(experiment, experiment.cycle())
            one = advance(experiment, inputs[t])
            two = advance(experiment, inputs[u])
            thin, wide = strip([initial, one, two])
            direct = (xyz, yz & t, z & t & u)
            assert tuple(map(decode, wide)) == direct
            assert thin == tuple("1" if 5 in row else "-" for row in direct)
            rows.append((thin, wide))
        responses[pair] = rows
    return responses


def witnesses(inputs, responses, states):
    rows = [("age", "common_partner", "history_one", "history_two",
             "first_pair", "admitted_one", "admitted_two", "common_before")]
    location = {old: i for i, (old, _) in enumerate(states)}
    for v in (1, 2, 3, 7, 8, 9):
        c = 4 if v < 4 else 6
        z = frozenset((v, c))
        alt = next(y for y in inputs if c in y and v not in y)
        x = next(p for p in inputs if p.isdisjoint(z | alt))
        first, second = ((x, y, z) for y in (z, alt))
        left, previous_l = setup(first, inputs)
        right, previous_r = setup(second, inputs)
        assert previous_l == previous_r
        assert set(left.table.state[4][1]) == set(right.table.state[4][1]) == set(z)
        assert left.table.state[4][1][c] == right.table.state[4][1][c] == 2
        assert (left.table.state[4][1][v], right.table.state[4][1][v]) == (2, 1)
        i = location[(frozenset(), z, z)]
        j = location[(frozenset(), frozenset((c,)), z)]
        for (t, u), resp in responses.items():
            assert (resp[i][1] != resp[j][1]) == (v in t)
            if u == t:
                l, r = resp[i][1], resp[j][1]
                rows.append((v, c, " ".join(map(code, first)), " ".join(map(code, second)),
                             code(t), code(decode(l[1])), code(decode(r[1])), code(decode(l[0]))))
    return record(rows)


def calculate():
    inputs = sources()
    assert len(inputs) == 15
    states = form(inputs)
    responses = measure(states, inputs)
    lines = [("T","U","patterns_old","patterns_age_report")]
    for (t, u), values in responses.items():
        # T,T refines T,U. Discarding ages not in U from its last reply suffices.
        for i, (thin, wide) in enumerate(values):
            fuller = responses[t, t][i]
            assert wide[:2] == fuller[1][:2] and decode(wide[2]) == (decode(fuller[1][2]) & u)
            assert thin[:2] == fuller[0][:2]
            assert thin[2] == (fuller[0][2] if 5 in u else "-")
        lines.append((code(t), code(u), len({r[0] for r in values}), len({r[1] for r in values})))
    fixed = [("copies", "first_pair_sets", "largest_pattern_count", "sets_covering_all",
              "first_example_of_largest")]
    # The bound concerns patterns over predetermined paths, not a score for Ada.
    for n in range(7):
        counts = {}
        for chosen in combinations(inputs, n):
            if n == 0:
                distinct = len({old[0] for old, _ in states})
            else:
                columns = [responses[t, t] for t in chosen]
                distinct = len({tuple(col[i][1] for col in columns) for i in range(len(states))})
            counts[chosen] = distinct
        largest = max(counts.values())
        example = next(group for group, n0 in counts.items() if n0 == largest)
        fixed.append((n, len(counts), largest, sum(x == 129 for x in counts.values()),
                      " ".join(map(code, example)) or "-"))
        assert (largest == 129) == (n == 6)
    exam = [frozenset(row) for row in ((1, 4), (2, 4), (3, 4), (5, 7), (5, 8), (6, 9))]
    assert frozenset.union(*exam) == frozenset(range(1, 10))
    reconstructed = {}
    for i, (old, _) in enumerate(states):
        observed = [responses[t, t][i][1] for t in exam]
        readback = tuple(frozenset.union(*(decode(x[step]) for x in observed)) for step in range(3))
        assert readback == old
        reconstructed[old] = readback
    # Every triple must map to its own observed current and two suffix intersections.
    for x, y, z in product(inputs, repeat=3):
        data = (x & y & z, y & z, z)
        assert reconstructed[data] == data
    thin = {tuple(resp[i][0] for resp in responses.values()) for i in range(len(states))}
    assert len(thin) == 4
    assert all(n == (4 if 5 in t and 5 in u else 3 if 5 in t else 2)
               for (t, u), (_, _, n, _) in zip(responses, lines[1:], strict=True))
    return {"paths-on-copies.csv": record(lines), "fixed.csv": record(fixed),
            "witnesses.csv": witnesses(inputs, responses, states)}


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--record"]):
        raise SystemExit("Use assertions and no arguments to check.")
    for name, data in calculate().items():
        if sys.argv[1:]:
            with (ROOT/name).open("xb") as f:
                f.write(data)
        else:
            assert data == (ROOT/name).read_bytes(), name
        print(name, len(data.splitlines()) - 1, "rows")
