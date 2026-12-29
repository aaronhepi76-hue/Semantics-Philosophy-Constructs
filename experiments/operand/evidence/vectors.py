"""Static check 3 of act-on-the-result-test.md. All parts are supplied.

Compare visible rows with the targets in making-a-relation-available.md.
Any missing row or extra row refutes that particular proposed wiring.
The calculations concern legal fillings only. They model no act of reading.
"""
import json
from collections import Counter
from itertools import permutations, product
from math import prod

LETTERS = "abc"
TABLE = dict(zip(LETTERS, ("aac", "aaa", "aaa")))
GRAPH = {(x, t): answer for x in LETTERS
         for t, answer in zip(LETTERS, TABLE[x])}
BITS = (0, 1)
EVEN = {r for r in product(BITS, repeat=4) if sum(r) % 2 == 0}


def words(rows):
    return sorted("".join(map(str, row)) for row in rows)


def replies():
    pairs = list(product(LETTERS, repeat=2))
    target = {(x, y) for x, y in pairs if TABLE[x] == TABLE[y]}
    cases = {}
    for pin in (None, "c"):
        # Exact bounds on the visible vector construction for five rows.
        # Lower bound: project onto any row then apply a preserving map.
        images = set()
        maps = []
        for values in product(LETTERS, repeat=3):
            h = dict(zip(LETTERS, values))
            if pin and h[pin] != pin:
                continue
            if all(h[z] == GRAPH[h[x], h[t]] for (x, t), z in GRAPH.items()):
                maps.append("".join(values))
                images.update((h[x], h[y]) for x, y in target)
        # Upper bound: each equality holds on the target, so its two
        # graph instances share an answer vector. Every filling obeys it.
        if pin:
            bound = {(x, y) for x, y in pairs if GRAPH[x, pin] == GRAPH[y, pin]}
            assert bound == target
        else:
            bound = {(x, y) for x, y in pairs if GRAPH[x, y] == GRAPH[y, x]}
            assert bound - target == {("a", "b"), ("b", "a")}
            assert "aba" in maps and ("c", "b") in target
        assert target <= bound and images == bound
        cases[pin or "free"] = dict(unary_images_of_abc=maps,
                                    visible=words(images), extra=words(images - target))
    return dict(replies=TABLE, same_list=words(target), pin=cases)


def columns(rows):
    # Index a place by its vector as a binary integer.
    return tuple(sum(b << i for i, b in enumerate(col)) for col in zip(*rows))


def four_bits():
    # All 2^16 fillings of the four-row construction for a named bit.
    # Enumerate even-relation instances from the actual rows, including
    # repeated vectors. Equality already uses the same place twice.
    instances = [columns(rows) for rows in product(sorted(EVEN), repeat=4)]
    preserving = [h for h in product(BITS, repeat=16)
                  if all((h[a], h[b], h[c], h[d]) in EVEN
                         for a, b, c, d in instances)]
    assert len(preserving) == 32
    forms = {}
    for x, y in product(BITS, repeat=2):
        pairs = {(r, s) for a, b, r, s in EVEN if (x, y) == (a, b)}
        assert pairs == {(r, s) for r, s in product(BITS, repeat=2)
                         if (x == y) == (r == s)}
        assert all(set(col) == set(BITS) for col in zip(*pairs))
        forms[f"{x}{y}"] = words(pairs)
    signals = {}
    for reference in BITS:
        # 0 names agreement by 0, 1 names agreement by 1.
        target = {(x, y, reference ^ x ^ y) for x, y in product(BITS, repeat=2)}
        wired = {(x, y, s) for x, y, r, s in EVEN if r == reference}
        assert wired == target
        a, b, c = columns(sorted(target))
        fixed = [h for h in preserving if h[15 * reference] == reference]
        assert len(fixed) == 16
        free_rows = {(h[a], h[b], h[c]) for h in preserving}
        pinned_rows = {(h[a], h[b], h[c]) for h in fixed}
        assert pinned_rows == wired and free_rows == set(product(BITS, repeat=3))
        signals[str(reference)] = dict(
            wired=words(wired), free_extra=words(free_rows - target),
            pinned_fillings=len(fixed), pinned_extra=words(pinned_rows - target))
    return dict(forms=forms, instances=len(instances), candidates=2**16,
                free_fillings=len(preserving),
                agreement_letter_and_matching_pin=signals)


def comparison(q):
    marks = range(q)
    triples = list(product(marks, repeat=3))
    rows = list(product(marks, repeat=4))
    # Step 1. Count fillings from just the edges, before checking the law.
    first = Counter()
    for x, y, z in triples:
        for aux in product(marks, repeat=q - 1):
            if (len(set(aux)) == q - 1 and z not in aux
                    and aux[0] != y and x not in aux[1:]):
                first[x, y, z] += 1
    assert set(first) == {t for t in triples if t[0] != t[1] or t[2] == t[0]}

    # Step 2. Fix a full list and y,u,v. Index i shares no further
    # variables with other indices. Sum over a_i,w_i locally, multiplying
    # counts for the two disjoint sets of auxiliary places. Multiply across
    # indices, then sum over lists with the same p[0]. This counts all
    # fillings without generating their Cartesian product.
    def allowed(p, y, i, a):
        if i == 0:
            return a == y
        return a != y and a not in p[1:i] + p[i + 1:]

    second = Counter()
    for p in permutations(marks):
        for y, u, v in triples:
            count = prod(sum(first[u, p[i], w] * first[w, a, v]
                             for a in marks if allowed(p, y, i, a) for w in marks)
                         for i in marks)
            if count:
                second[p[0], y, u, v] += count
    assert set(second) == {r for r in rows if r[0] != r[1] or r[2] == r[3]}
    # Step 3. Fresh hidden places for the reverse implication.
    both = {r for r in second if r[2:] + r[:2] in second}
    assert both == {r for r in rows if (r[0] == r[1]) == (r[2] == r[3])}
    # One cyclic renaming preserves every edge yet breaks every proposed
    # native code. The two-outlet relation survives the same renaming.
    def move(x):
        return (x + 1) % q

    pairs = list(product(marks, repeat=2))
    for x, y in pairs:
        forms = {r[2:] for r in both if r[:2] == (x, y)}
        assert all(set(col) == set(marks) for col in zip(*forms))
    assert all((x != y) == (move(x) != move(y)) for x, y in pairs)
    assert all(tuple(map(move, r)) in both for r in both)
    codes = 0
    for same, different in permutations(marks, 2):
        graph = {(x, y, same if x == y else different) for x, y in pairs}
        assert all(tuple(map(move, r)) not in graph for r in graph)
        codes += 1
    return dict(q=q, first_rows=len(first), first_fillings=first.total(),
                implication_rows=len(second), implication_fillings=second.total(),
                comparison_rows=len(both), native_codes_ruled_out=codes)


def binary_obstruction():
    def majority(rows):
        return tuple(int(sum(col) >= 2) for col in zip(*rows))

    edges = {(0, 1), (1, 0)}
    assert all(majority(rows) in edges for rows in product(edges, repeat=3))
    rows = [(0, 0, 0, 0), (0, 0, 1, 1), (0, 1, 0, 1)]
    assert set(rows) <= EVEN and majority(rows) not in EVEN
    return dict(comparisons=words(rows), outside=words([majority(rows)])[0])


def empty_target():
    # One constant per type, shared across every occurrence and every
    # condition. Any surviving choice satisfies every diagram by uniform
    # substitution. If none survives, the collapsed diagram itself fails.
    def constants(domain, *relations):
        return [v for v in domain if all(any(all(x == v for x in row)
                                              for row in rel) for rel in relations)]

    graph = {(x, t, z) for (x, t), z in GRAPH.items()}
    zero, one = {(0,)}, {(1,)}
    cases = dict(reply=constants(LETTERS, graph),
                 reply_pin_c=constants(LETTERS, graph, {("c",)}),
                 even=constants(BITS, EVEN), even_pin_zero=constants(BITS, EVEN, zero),
                 incompatible_pins=constants(BITS, zero, one),
                 different=constants(LETTERS, set(permutations(LETTERS, 2))))
    assert cases == dict(reply=["a"], reply_pin_c=[], even=[0, 1], even_pin_zero=[0],
                         incompatible_pins=[], different=[])
    return dict(uniform_choices=cases,
                empty_expressible=[name for name, choices in cases.items() if not choices])


if __name__ == "__main__":
    print(json.dumps(dict(three_letters=replies(), four_bits=four_bits(),
                          difference_only=[comparison(q) for q in (3, 4)],
                          two_marks=binary_obstruction(), empty_target=empty_target()),
                     indent=2))
