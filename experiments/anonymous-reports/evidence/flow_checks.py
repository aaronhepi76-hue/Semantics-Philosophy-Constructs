"""Compare separate origin and value sets with physical completions.

The examiner knows every earlier value and every actual origin. Only signals,
zero quotas and anonymous (pool, bit) receipts go to solve.
"""
from collections import Counter, defaultdict
from itertools import product
import json
from pathlib import Path
from string import ascii_uppercase as ABC
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pools import solve


def completions(signals):
    by_totals = defaultdict(list)
    for bits in product((0, 1), repeat=len(signals)):
        z = Counter(k for k, v in zip(signals, bits) if v == 0)
        by_totals[tuple(z[k] for k in sorted(set(signals)))].append(bits)
    return by_totals


def direct(arrangements, slots):
    """Try each actual origin independently, dropping only reuse."""
    origins = [p for p in product(*slots) if len(set(p)) == len(p)]
    possible = {}
    histories = Counter()
    for bits in arrangements:
        for assignment in origins:
            record = tuple(bits[i] for i in assignment)
            histories[record] += 1
            if record not in possible:
                possible[record] = [0] * len(slots), [0] * len(bits)
            places, values = possible[record]
            for j, i in enumerate(assignment):
                places[j] |= 1 << i
            for i, v in enumerate(bits):
                values[i] |= 1 << v
    return {k: (tuple(p), tuple(v)) for k, (p, v) in possible.items()}, histories


def compare(signals, zeros, arrangements, slots, tally):
    # The examiner completes the entire table before the first receiver call.
    slots = [tuple(ABC.index(x) for x in pool) for pool in slots]
    possible, histories = direct(arrangements, slots)
    tally["physical_histories"] += histories.total()
    masks = [sum(1 << i for i in pool) for pool in slots]
    for bits in product((0, 1), repeat=len(slots)):
        record = tuple(zip(masks, bits))
        result = solve(signals, zeros, record)
        if result != possible.get(bits):
            raise AssertionError((signals, zeros, record, result, possible.get(bits)))
        tally["records"] += 1
        if result is None:
            tally["conflicts"] += 1
        else:
            tally["compatible"] += 1
            places, values = result
            tally["origin_sets"] += len(places)
            tally["value_sets"] += len(values)
    return possible, histories


def partitions(n, prefix=""):
    """One string per division, naming each new kind in order of appearance."""
    if len(prefix) == n:
        yield prefix
    else:
        for kind in ABC[:len(set(prefix)) + 1]:
            yield from partitions(n, prefix + kind)


def wider(left, right):
    # All lengths including omissions. Take turns while both pools report.
    schedules = []
    for a, b in product(range(len(left) + 1), range(len(right) + 1)):
        schedules.append([p for j in range(max(a, b))
                          for p, count in ((left, a), (right, b)) if j < count])
    tally = Counter()
    for signals in partitions(5):
        tally["signal_partitions"] += 1
        kinds = sorted(set(signals))
        by_totals = completions(signals)
        for quota in product(*(range(signals.count(k) + 1) for k in kinds)):
            tally["preparations"] += 1
            zeros = dict(zip(kinds, quota))
            for slots in schedules:
                compare(signals, zeros, by_totals[quota], slots, tally)
    assert tally["signal_partitions"] == 52 and tally["preparations"] == 878
    assert tally["records"] == 878 * (2**(len(left)+1)-1) * (2**(len(right)+1)-1)
    return dict(pools=[left, right], **tally)


def three_pools():
    # Every kind contains both values. Each pool has two places of one kind
    # and one of the next. Here use blocks of receipts in pool order.
    signals = "XXYYYZZZX"
    pools = ("ABC", "DEF", "GHI")
    by_totals = completions(signals)
    tally = Counter()
    for quota in product((1, 2), repeat=3):
        zeros = dict(zip("XYZ", quota))
        for lengths in product(range(4), repeat=3):
            slots = [p for p, n in zip(pools, lengths) for _ in range(n)]
            table, histories = compare(signals, zeros, by_totals[quota], slots, tally)
            if quota == (1, 1, 1) and lengths == (2, 1, 0):
                # With 00, C must supply one zero. D and E cannot supply any.
                assert table[0, 0, 0][0] == (7, 7, 32)
                assert table[0, 1, 0][0] == (7, 7, 56)
                assert histories[0, 0, 0] == 4
    assert tally["records"] == 8 * 15**3
    assert tally["physical_histories"] == 8 * 27 * 16**3
    return dict(signals=signals, pools=pools, zero_options_per_kind=[1, 2], **tally)


def three_kinds():
    signals = "XYXYXYXZYZZZ"
    zeros = dict(X=2, Y=2, Z=2)
    slots = ("AB", "AB", "CD", "EF", "GH")
    tally = Counter(conflicts=0)
    possible, histories = compare(signals, zeros, completions(signals)[2, 2, 2],
                                  slots, tally)
    record = (0,) * 5
    # Apply only the local charges for this all-zero record. Uniform reports
    # cost one each. A mixed double costs one of each kind.
    spent = Counter()
    for pool, copies in Counter(slots).items():
        x, y = (signals[ABC.index(c)] for c in pool)
        if x == y:
            spent[x] += copies
        elif copies == 2:
            spent.update((x, y))
    left = {k: n - spent[k] for k, n in zeros.items()}
    local = "".join(c for c in slots[-1] if left[signals[ABC.index(c)]] > 0)
    places, values = possible[record]
    names = ["".join(c for i, c in enumerate(ABC) if m & (1 << i)) for m in places]
    assert local == "GH" and names == ["AB", "AB", "CD", "EF", "H"]
    assert histories[record] == 12
    return dict(signals=signals, zeros=zeros, slots=slots, comparison=tally,
                five_zeros=dict(histories=histories[record], remaining_by_kind=left,
                                last_by_individual_counts=local, origins=names,
                                values=["".join(str(v) for v in (0, 1) if m & (1 << v))
                                        for m in values]))


def controls():
    assert solve("X", {"X": 1}, iter(((1, 0),))) == ((1,), (1,))
    # In the first case, sending X's zero to AB first requires undoing it.
    signals = "XYX"
    zeros = dict(X=1, Y=1)
    arrangements = completions(signals)[1, 1]
    tally = Counter()
    table, _ = compare(signals, zeros, arrangements, ("AB", "AB", "C"), tally)
    assert table[0, 1, 0] == ((2, 1, 4), (2, 1, 1))
    for slots in (("",), ("ABC",) * 4):
        table, _ = compare(signals, zeros, arrangements, slots, tally)
        assert not table
    try:
        solve(signals, zeros, ((3, 0), (6, 1)))
    except ValueError:
        pass
    else:
        raise AssertionError("overlap is outside the model")
    return dict(reassignment_empty_and_overfull=tally, partial_overlap="outside model")


def run():
    return dict(three_kinds=three_kinds(), wider=[wider("ACE", "BD"), wider("ABDE", "C")],
                three_pools=three_pools(), controls=controls())


if __name__ == "__main__":
    assert __debug__
    print(json.dumps(run(), indent=2))
