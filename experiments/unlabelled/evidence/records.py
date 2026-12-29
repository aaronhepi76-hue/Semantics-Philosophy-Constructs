"""Exact records under both laws. Run with python3 -ISB records.py.

These are outside calculations. No receiver, alterations or damage budget enter.
An edge is an unordered pair. A word has one position per occurrence, in order.
"""
import json
from collections import Counter
from functools import cache
from itertools import combinations, product


BITS = "01"
FLIP = str.maketrans("01", "10")
TRIANGLE = ("AB", "BC", "CA")
SQUARE = ("AB", "BC", "CD", "DA")
CYCLE = ("AB", "BC", "CD", "DE", "EA")


def flip(word):
    return word.translate(FLIP)


def words(size):
    return map("".join, product(BITS, repeat=size))


def pairs(sites):
    return tuple(map("".join, combinations(sites, 2)))


@cache
def assignments(sites, q):
    return tuple(dict(zip(sites, values)) for values in product(range(q), repeat=len(sites)))


def records(sites, q, edges):
    """Generate reports from every naming, retaining the actual assignments."""
    table = {}
    for marks in assignments(sites, q):
        zero = "".join("0" if marks[a] == marks[b] else "1" for a, b in edges)
        for p, word in (("0", zero), ("1", flip(zero))):
            table.setdefault(word, {}).setdefault(p, []).append(marks)
    assert sum(len(ms) for row in table.values() for ms in row.values()) == 2 * q**len(sites)
    return table


@cache
def colourable(q, join, apart):
    """Contract agreement chains, then colour the remaining difference graph."""
    group = {v: v for edge in join | apart for v in edge}
    for a, b in join:
        old, new = group[a], group[b]
        for v in group:
            if group[v] == old:
                group[v] = new
    neighbours = {v: set() for v in group.values()}
    for a, b in apart:
        x, y = group[a], group[b]
        if x == y:
            return False
        neighbours[x].add(y)
        neighbours[y].add(x)
    order = sorted(neighbours, key=lambda x: -len(neighbours[x]))
    colours = {}

    def extend(i):
        if i == len(order):
            return True
        v = order[i]
        for c in range(q):
            if all(colours.get(w) != c for w in neighbours[v]):
                colours[v] = c
                if extend(i + 1):
                    return True
                del colours[v]
        return False

    return extend(0)


def by_contraction(q, zeros, ones):
    if zeros & ones:
        return ""
    return ("0" if colourable(q, zeros, ones) else "") + (
        "1" if colourable(q, ones, zeros) else "")


def split(edges, word):
    assert len(edges) == len(word)
    return tuple(frozenset(edge for edge, bit in zip(edges, word) if bit == r) for r in BITS)


def laws(row):
    return "".join(sorted(row))


def prospect(row, pair):
    """Project actual survivors onto a physical relation and each next return."""
    assert row
    a, b = pair
    relations = set()
    after = {"0": "", "1": ""}
    for p in sorted(row):
        differences = {marks[a] != marks[b] for marks in row[p]}
        relations.update(differences)
        for d in differences:
            after[str(int(p) ^ d)] += p
    if len(relations) == 2:
        return "open", after
    return ("different" if True in relations else "same"), after


def check_next(q, zeros, ones, row, edge, counts):
    relation, after = prospect(row, edge)
    assert after["0"] == by_contraction(q, zeros | {edge}, ones)
    assert after["1"] == by_contraction(q, zeros, ones | {edge})
    repeat = edge in zeros or edge in ones
    counts["repeated" if repeat else "unmeasured"] += 1
    if repeat:
        assert (relation == "open") == (len(row) == 2)
        assert sorted(after.values()) == ["", laws(row)]
    if len(row) == 1:
        counts["already_settled"] += 1
        return

    # Both p remain. Count only possible branches when asking if all settle p.
    possible = [s for s in after.values() if s]
    decisive = sum(len(s) == 1 for s in possible)
    if relation == "open":
        assert BITS in possible, (q, zeros, ones, edge, after)
        counts["open_one_settles" if decisive else "open_none_settle"] += 1
    else:
        assert sorted(possible) == ["0", "1"]
        counts["forced_both_settle"] += 1
    if q == 2:
        # The first odd cycle closes exactly on such a forced comparison.
        assert (relation == "open") == colourable(q, frozenset(), zeros | ones | {edge})


def complete_rule(sites, word):
    """On a valid complete record with more sites than kinds, use mixed triangles."""
    bits = dict(zip(pairs(sites), word))
    answers = set()
    for triple in combinations(sites, 3):
        triangle = [bits[edge] for edge in pairs(triple)]
        answers.update(bit for bit in BITS if triangle.count(bit) == 1)
    if answers:
        answer, = answers
        return answer
    assert len(set(word)) == 1
    return word[0]


def survey(sites, q, allowed):
    """Each subset with its edge labels represents all orderings of that prefix."""
    complete = pairs(sites)
    counts, status, serial = Counter(), Counter(), Counter()
    full = Counter()
    for size in range(len(allowed) + 1):
        for edges in combinations(allowed, size):
            table = records(sites, q, edges)
            proper = any(all(m[a] != m[b] for a, b in edges) for m in assignments(sites, q))
            assert proper == colourable(q, frozenset(), frozenset(edges))
            assert proper == any(len(row) == 2 for row in table.values())
            assert laws(table["0" * size]) == (BITS if proper else "0")
            if not proper:
                assert len(sites) > q and size >= q * (q + 1) // 2
            counts["diagrams"] += 1
            counts["guarantee"] += int(not proper)
            for word in words(size):
                row = table.get(word, {})
                zeros, ones = split(edges, word)
                assert laws(row) == by_contraction(q, zeros, ones), (q, edges, word)
                label = laws(row) or "neither"
                status[label] += 1
                if edges == allowed:
                    full[label] += 1
                if not row:
                    continue
                counts["feasible_prefixes"] += 1
                if edges == complete and len(sites) > q:
                    assert laws(row) == complete_rule(sites, word)
                if q == 2 and proper:
                    assert len(row) == 2
                if len(row) == 2:
                    # One opposite pair of actual witnesses for each ambiguous word.
                    left, right = row["0"][0], row["1"][0]
                    colour = {v: (left[v] + right[v]) % q for v in sites}
                    assert all(colour[a] != colour[b] for a, b in edges)
                for edge in complete:
                    check_next(q, zeros, ones, row, edge, serial)
    assert counts["diagrams"] == 2**len(allowed)
    assert status.total() == 3**len(allowed)
    total = len(complete) * counts["feasible_prefixes"]
    assert serial["repeated"] + serial["unmeasured"] == total
    assert serial["already_settled"] + len(complete) * status[BITS] == total
    assert serial.total() == 2 * total
    colourable.cache_clear()
    return dict(q=q, sites=sites, allowed=allowed, **counts, words=status.total(),
                all_subsets=status, full_diagram=full, next_pair=serial)


def read(sites, q, edges, word):
    row = records(sites, q, edges).get(word, {})
    assert laws(row) == by_contraction(q, *split(edges, word))
    return row


def paths_and_cycles():
    out = {}
    for q in (2, 3):
        path, triangle, closing, square = {}, {}, {}, {}
        for word in words(3):
            path[word] = laws(read("ABCD", q, ("AB", "BC", "CD"), word))
            assert path[word] == BITS
            row = read("ABC", q, TRIANGLE, word)
            triangle[word] = laws(row)
            if len(set(word)) == 1:
                assert laws(row) == (word[0] if q == 2 else BITS)
            else:
                singleton, = (r for r in BITS if word.count(r) == 1)
                assert laws(row) == singleton
        for word in words(2):
            row = read("ABC", q, TRIANGLE[:2], word)
            assert laws(row) == BITS
            assert all(prospect(row, e)[0] == "open" for e in TRIANGLE[:2])
            relation, after = prospect(row, "AC")
            assert relation == ("different" if word[0] != word[1] else
                                "same" if q == 2 else "open")
            assert after == {r: triangle[word + r] for r in BITS}
            closing[word] = dict(p=laws(row), AC=relation, p_after_CA=after)
        for word in ("0111", "1000"):
            row = read("ABCD", q, SQUARE, word)
            assert laws(row) == (word[0] if q == 3 else "")
            square[word] = laws(row) or "neither"
        out[f"q={q}"] = dict(AB_BC_CD=path, AB_BC_CA=triangle,
                             before_CA=closing, AB_BC_CD_DA=square)

    row = read("ABC", 3, TRIANGLE, "001")
    assert laws(row) == "1" and len(row["1"]) == 6
    assert all(m["A"] == m["C"] != m["B"] for m in row["1"])
    out["q=3"]["namings_of_AC_together_B_apart_on_001"] = len(row["1"])
    for word in words(4):
        row = read("ABCDE", 2, CYCLE[:-1], word)
        relation, after = prospect(row, "EA")
        assert laws(row) == BITS
        assert relation == ("different" if word.count("1") % 2 else "same")
        for r in BITS:
            assert laws(read("ABCDE", 2, CYCLE, word + r)) == after[r] == str((word + r).count("1") % 2)
    return out


def binary_triangle():
    """One loss before use and outside withdrawal after completion are separate."""
    identity, withdrawal = {}, {}
    targets = supports = 0
    for word in words(3):
        row = read("ABC", 2, TRIANGLE, word)
        p = int(laws(row))
        assert p == word.count("1") % 2
        differences = []
        for i, edge in enumerate(TRIANGLE):
            others = word[:i] + word[i + 1:]
            d = int(word[i]) ^ p
            assert d == int(others[0]) ^ int(others[1])
            assert prospect(row, edge)[0] == ("different" if d else "same")
            differences.append(str(d))
        missing = {}
        for i, absent in enumerate(TRIANGLE):
            edges = TRIANGLE[:i] + TRIANGLE[i + 1:]
            remaining = read("ABC", 2, edges, word[:i] + word[i + 1:])
            assert laws(remaining) == BITS
            for target in TRIANGLE:
                relation, after = prospect(remaining, target)
                if target == absent:
                    assert relation == prospect(row, target)[0]
                    assert all(after.values())  # neither raw bit is determined
                    targets += 1
                else:
                    assert relation == "open"
                    supports += 1
                if target == "AB":
                    missing[absent] = relation
        identity[word] = dict(p=str(p), differences="".join(differences), AB_without=missing)

        once = TRIANGLE
        twice = TRIANGLE + ("CA",)
        repeated = word + word[-1]
        both = read("ABC", 2, twice, repeated)
        assert row == both
        assert not read("ABC", 2, twice, word + flip(word[-1]))
        after_one = read("ABC", 2, once[:2], word[:2])
        after_two = read("ABC", 2, twice[:2] + twice[3:], repeated[:2] + repeated[3:])
        assert laws(after_one) == BITS and after_two == row
        withdrawal[word] = dict(before=laws(row), single=laws(after_one), duplicate=laws(after_two))
    return dict(identity=identity, target_missing=targets, support_missing=supports,
                withdraw_third=withdrawal)


def independent_pair():
    counts = Counter()
    for q in (2, 3):
        for length in (2, 3):
            edges = TRIANGLE[:length]
            before = records("ABCDE", q, edges)
            extended = records("ABCDE", q, edges + ("DE",))
            for word, row in before.items():
                relation, after = prospect(row, "DE")
                assert relation == "open"
                for bit in BITS:
                    new = extended[word + bit]
                    assert laws(new) == after[bit] == laws(row)
                    assert laws(new) == by_contraction(q, *split(edges + ("DE",), word + bit))
                    directed = prospect(new, "DE")[0]
                    assert directed == ("open" if len(row) == 2 else
                                        "same" if bit == laws(row) else "different")
                    counts[directed] += 1
    return counts


def orders():
    out = []
    for q, base, schedules in (
        (2, "0011", (("AB BC CA AD", 3, "1"), ("AD BC CA AB", 4, "0"))),
        (3, "110001", (("AE AF AB BC CD DA", 6, "1"), ("AB BC CD AE AF DA", 6, "0"))),
    ):
        assert sorted(schedules[0][0].split()) == sorted(schedules[1][0].split())
        for schedule, when, p in schedules:
            edges = tuple(schedule.split())
            sites = "".join(sorted(set("".join(edges))))
            original = []
            for word, wanted in ((base, p), (flip(base), flip(p))):
                history = []
                for i in range(len(edges) + 1):
                    row = read(sites, q, edges[:i], word[:i])
                    assert laws(row) == (BITS if i < when else wanted)
                    if word == base:
                        original.append(row)
                    else:
                        assert row == {flip(law): ms for law, ms in original[i].items()}
                    history.append(laws(row))
                    if i + 1 == when:
                        relation, _ = prospect(row, edges[i])
                        assert (relation == "open") == (q == 3)
                out.append(dict(q=q, order=schedule, word=word, p_from_start=history,
                                decisive_position=when, relation_before=relation))
    return out


def withdraw_known():
    """The reduced graph and original summaries are all the rule may read."""
    count = Counter()

    def summary(row):
        return (laws(row), prospect(row, "AC")[0])

    for sites in ("ABC", "ABCD", "ABCDE"):
        edges = pairs(sites)
        subs = {}
        for mask in product((0, 1), repeat=len(edges)):
            kept = tuple(e for e, bit in zip(edges, mask) if bit)
            subs[kept] = records(sites, 2, kept)
        for full, table in subs.items():
            for mask in product((0, 1), repeat=len(full)):
                kept = tuple(e for e, bit in zip(full, mask) if bit)
                two_sides = colourable(2, frozenset(), frozenset(kept))
                reach = {"A": 0}
                for _ in sites:
                    for a, b in kept:
                        if a in reach and b not in reach:
                            reach[b] = 1 - reach[a]
                        if b in reach and a not in reach:
                            reach[a] = 1 - reach[b]
                fixed = "C" in reach and (not two_sides or reach["C"] == 0)
                for word, row in table.items():
                    p, ac = summary(row)
                    rule = ("01" if two_sides else p, ac if fixed else "open")
                    reduced = "".join(x for x, bit in zip(word, mask) if bit)
                    assert rule == summary(subs[kept][reduced])
                    count[sites] += 1
    example = {}
    order = ("AB", "BC", "CA", "BD", "DA")
    for word in ("01111", "01100"):
        original = summary(read("ABCD", 3, order, word))
        later = summary(read("ABCD", 3, order[:2] + order[3:], word[:2] + word[3:]))
        assert original == ("0", "different")
        assert later == ("0" if word == "01111" else "01", "different")
        example[word] = dict(before=original, after=later)
    return dict(binary_valid_reductions=count, q3_order=order, withdraw_CA=example)


def main():
    for q in (2, 3):
        assert laws(read("", q, (), "")) == BITS
    simple = [survey(sites, q, pairs(sites)) for q in (2, 3)
              for sites in ("A", "AB", "ABC", "ABCD")]
    extra = [survey("ABCDE", 2, ("AB", "BC", "CD", "DE", "AE")),
             survey("ABCDE", 4, pairs("ABCDE")),
             survey("ABCDEF", 3, ("AB", "BC", "CD", "AD", "AE", "AF"))]
    print(json.dumps(dict(
        key="01 means both conventions. Missing count categories are zero.",
        scope="One prefix per subset and word. Next pairs include every repeat and every unused pair.",
        simple=simple, additional_families=extra, examples=paths_and_cycles(),
        binary_triangle=binary_triangle(), DE_after_AB_BC_with_or_without_CA=independent_pair(),
        withdrawal=withdraw_known(),
        orders=orders()), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
