"""Finite checks of the two indispensable-inlet constructions.

Run with python3 -ISB blocks.py.  Each inlet places its own marks in strictly
increasing order.  Independent inlets can use the same position.  The source
words and placements here belong to the examiner.
"""

from collections import Counter
from itertools import permutations, product
import json


def place(record, source):
    """Earliest positions, or None. Taking an earlier match keeps every suffix."""
    positions = []
    start = 0
    for mark in record:
        position = source.find(mark, start)
        if position < 0:
            return None
        positions.append(position)
        start = position + 1
    return positions


def check_targets(source, targets, separate):
    """Place both final marks explicitly. Two earliest matches could coincide."""
    mark = targets[0][-1]
    assert source.count(mark) == (2 if separate else 1)
    slots = (source.index(mark), source.rindex(mark))
    for record, slot in zip(targets, slots, strict=True):
        assert record[-1] == source[slot]
        assert place(record[:-1], source[:slot]) is not None
    return [slot + 1 for slot in slots]


def missing(records, source):
    return {record for record in records if place(record, source) is None}


def least_lengths(records):
    """Minimum non-target length for every subset of the b,c records.

    Fix the total b count. Each record uses just one c, so a c covers exactly
    the inlets that fit with that c alone in its gap. A second c in the same
    gap adds nothing. Combine all choices of gaps, retaining the shortest
    length for each covered set. This search does not assume the spacing rule.
    """
    b_count = records[0].count("b")
    for record in records:
        assert record.count("b") == b_count and record.count("c") == 1
        assert len(record) == b_count + 1
    # Every nonempty subset needs b_count b's. Inserting a c per record
    # among those b's suffices, so no larger b count than limit - 1 matters.
    limit = b_count + len(records)
    least = [limit + 1] * (1 << len(records))
    least[0] = 0
    for total in range(b_count, limit):
        costs = [limit + 1] * len(least)
        costs[0] = total
        for gap in range(total + 1):
            single = "b" * gap + "c" + "b" * (total - gap)
            cover = sum(1 << i for i, record in enumerate(records)
                        if place(record, single) is not None)
            for mask, length in enumerate(costs.copy()):
                costs[mask | cover] = min(costs[mask | cover], length + 1)
        least = list(map(min, least, costs))
    # Inlets outside the requested subset can be ignored.
    for i in range(len(records)):
        for mask in range(len(least)):
            least[mask] = min(least[mask], least[mask | (1 << i)])
    return least


def check_spaced_records():
    rows = []
    for h in range(2, 11):
        distance = h - 1
        width = (h - 1) * distance
        cap = width + h + 1
        records = ["b" * i + "c" + "b" * (width - i)
                   for i in range(0, width + 1, distance)]
        assert len(records) == h
        least = least_lengths(records)
        assert least[0] == 0 and least[-1] == cap - 1
        for mask in range(1, len(least)):
            assert least[mask] == width + mask.bit_count()

        skeleton = "c" + ("b" * distance + "c") * (h - 1)
        assert len(skeleton) + 1 == cap
        for gap in range(cap):
            full = skeleton[:gap] + "a" + skeleton[gap:]
            check_targets(full, ("a", "a"), separate=False)
            assert not missing(records, full)
        for i, omitted in enumerate(records):
            pos = i * (distance + 1)
            assert skeleton[pos] == "c"
            split = "a" + skeleton[:pos] + "a" + skeleton[pos + 1:]
            assert len(split) == cap
            check_targets(split, ("a", "a"), separate=True)
            assert missing(records, split) == {omitted}
        rows.append({"h": h, "K": cap, "subsets": len(least),
                     "minimum_without_a": least[-1],
                     "shared_positions": cap, "single_omissions": h})
    return rows


def fixed_records(m, pad=0):
    return ["d" * pad + "cd".join([part] * m)
            for part in ("aa", "bb", "cab", "cba")]


def binary_records(m):
    return {"".join(bits): "".join(letter + "c" for letter in bits)
            for bits in product("ab", repeat=m)}


def check_blocks(m):
    """Enumerate every projection with x erased, conditional on forced counts.

    All four fixed records use every d. Hence each block has at least two
    a's and two b's, and two c's (one c in the last block). These minima
    exhaust the totals. No further ordering constraint is assumed here.
    """
    fixed = fixed_records(m)
    binary = binary_records(m)
    counts = {mark: max(record.count(mark) for record in fixed)
              for mark in "abcd"}
    assert sum(counts.values()) + 2 == 7 * m
    assert Counter("aabbccd" * (m - 1) + "aabbc") == Counter(counts)
    middle = sorted({"".join(p) for p in permutations("aabbcc")})
    last = sorted({"".join(p) for p in permutations("aabbc")})
    tried = 0
    failures = Counter()
    single = Counter()
    for blocks in product(*([middle] * (m - 1) + [last])):
        tried += 1
        word = "d".join(blocks)
        if any(place(record, word) is None for record in fixed):
            continue
        absent = missing(binary.values(), word)
        failures[len(absent)] += 1
        assert absent, word
        if len(absent) == 1:
            single.update(absent)
        # Compare the actual failures with all choices missing a letter
        # before the first c in every block.
        choices = []
        for i, block in enumerate(blocks):
            before, after = block.split("c", 1)
            assert len(before) <= 1
            if i < m - 1:
                assert after.endswith("c")
            tail = after.split("c", 1)[0]
            assert not missing(("ab", "ba"), tail)
            choices.append([letter for letter in "ab" if letter not in before])
        assert absent == {binary["".join(bits)] for bits in product(*choices)}
    assert single == Counter(binary.values())
    return {"m": m, "projections": tried, "fitting_fixed": failures.total(),
            "fitting_all": failures[0], "missing_binary_histogram": dict(failures)}


def check_witnesses():
    rows = []
    other = {"a": "b", "b": "a"}
    for m in range(1, 6):
        targets = ["a" * (2 * m) + "x", "b" * (2 * m) + "x"]
        binary = binary_records(m)
        assert len(set(binary.values())) == 2 ** m
        for pad in range(7):
            cap = 7 * m + pad
            fixed = fixed_records(m, pad)
            auxiliary = fixed + list(binary.values())
            assert all(len(record) < cap for record in targets + auxiliary)
            for z, omitted in binary.items():
                stem = "d" * pad + "cd".join(
                    other[t] + "c" + t + other[t] + t for t in z)
                full, split = stem + "cx", stem + "xx"
                assert len(full) == len(split) == cap
                shared = check_targets(full, targets, separate=False)
                separate = check_targets(split, targets, separate=True)
                assert not missing(auxiliary, full)
                assert missing(auxiliary, split) == {omitted}
                if m == 2 and pad == 0 and z == "ab":
                    example = {"K": cap, "targets": targets, "fixed": fixed,
                               "binary": list(binary.values()), "omitted": omitted,
                               "full": full, "full_x_one_based": shared,
                               "split": split, "split_x_one_based": separate}
        rows.append({"m": m, "K": [7 * m + pad for pad in range(7)],
                     "full_per_cap": len(binary), "single_omissions_per_cap": len(binary)})
    return rows, example


if __name__ == "__main__":
    spaced = check_spaced_records()
    blocks = [check_blocks(m) for m in range(1, 4)]
    witnesses, case = check_witnesses()
    print(json.dumps({"spaced": spaced, "blocks": blocks,
                      "witnesses": witnesses, "example": case}, sort_keys=True))
