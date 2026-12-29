"""Outside check of missing and altered returns, agenda point 2.

Fixed pairs, stable marks and one law. Position i is bit i, including when
two positions name the same pair. A '-' is a known erasure. The altered
positions are hidden. No result of this examination goes to the receiver.
"""

from collections import Counter
from itertools import combinations, product
import json
from string import ascii_uppercase


def record(pairs, marks, p):
    return sum((p ^ (marks[a] != marks[b])) << i
               for i, (a, b) in enumerate(pairs))


def show(pairs, word, erased=0):
    return "".join("-" if erased & (1 << i) else str((word >> i) & 1)
                   for i in range(len(pairs)))


def colourable_deletions(pairs, colours):
    """Try every deletion and test the surviving edges for a proper colouring."""
    for mask in range(1 << len(pairs)):
        kept = [pair for i, pair in enumerate(pairs) if not mask & (1 << i)]
        if any(all(c[a] != c[b] for a, b in kept) for c in colours):
            yield mask


def damage(sent, erased, changes):
    """Generate the actual receipts. Keep the least changes reaching each."""
    projected = {word & ~erased for word in sent}
    reached = {}
    for flip in sorted(changes, key=int.bit_count):
        for word in projected:
            reached.setdefault(word ^ flip, flip.bit_count())
    return reached


def examine(sites, pairs, q, totals, differences):
    m = len(pairs)
    masks = range(1 << m)
    assignments = [dict(zip(sites, values, strict=True))
                   for values in product(range(q), repeat=len(sites))]
    sent = [{record(pairs, marks, p) for marks in assignments} for p in (0, 1)]
    distance = min((x ^ y).bit_count() for x in sent[0] for y in sent[1])
    deletions = list(colourable_deletions(pairs, assignments))
    D = min(mask.bit_count() for mask in deletions)

    def check(test, actual, predicted, **where):
        if actual != predicted:
            differences.append(dict(test=test, sites=sites, pairs=" ".join(pairs),
                                    q=q, actual=actual, predicted=predicted, **where))

    totals["diagrams"] += 1
    totals["opposite_record_pairs"] += len(sent[0]) * len(sent[1])
    check("opposite distance", distance, D)
    # A receipt enters the intersection once both laws can produce it.
    # Count it once, irrespective of the number of assignments or changes.
    common = Counter()
    for erased in masks:
        lost = erased.bit_count()
        changes = [f for f in masks if not f & erased]
        left, right = [damage(words, erased, changes) for words in sent]
        totals["erasure_patterns"] += 1
        totals["received_words"] += len(changes)
        for p, costs in enumerate((left, right)):
            # Check the proposed test for an individual receipt separately.
            # All visible bit patterns occur when changes are unrestricted.
            for word in changes:
                nearest = min(((word ^ original) & ~erased).bit_count()
                              for original in sent[p])
                if costs.get(word) != nearest:
                    check("required changes", costs.get(word), nearest, p=p,
                          receipt=show(pairs, word, erased))

        needs = Counter(max(left[w], right[w]) for w in left.keys() & right.keys())
        for t, count in needs.items():
            common[lost, t] += count
        # Also check each specific erasure pattern. Only further deletions
        # beyond those already erased count towards the residual distance.
        residual = min((d ^ erased).bit_count() for d in deletions
                       if d & erased == erased)
        for t in range(m - lost + 1):
            totals["fixed_pattern_tests"] += 1
            check("fixed erasures", any(k <= t for k in needs), residual <= 2 * t,
                  erased=show(pairs, erased), t=t)

    overlaps = {}
    for s, t in product(range(m + 1), repeat=2):
        both = sum(count for (lost, needed), count in common.items()
                   if lost <= s and needed <= t)
        totals["budget_tests"] += 1
        check("some common receipt", both > 0, D <= s + 2 * t, s=s, t=t)
        if s <= 1 and t <= 1:
            overlaps[f"s{s}_t{t}"] = both
    check("all ternary receipts", sum(common.values()), 3 ** m)
    return dict(pairs=" ".join(pairs), q=q, D=D, opposite_distance=distance,
                common_receipts_up_to=overlaps)


def missing_relation(pairs, differences):
    """K5 with three kinds. Inspect all explanations of a specific loss."""
    sites = "ABCDE"
    hole = 1 << pairs.index("AB")
    original = record(pairs, dict(zip(sites, "abccc")), 0)
    received = show(pairs, original, hole)
    possible = set()
    for values in product("abc", repeat=5):
        marks = dict(zip(sites, values))
        for p in (0, 1):
            word = record(pairs, marks, p)
            if show(pairs, word, hole) == received:
                possible.add((p, marks["A"] == marks["B"], show(pairs, word)))
    if {(p, same) for p, same, _ in possible} != {(0, True), (0, False)}:
        differences.append(dict(test="known law, open AB", actual=sorted(possible)))
    return dict(pairs=" ".join(pairs), q=3, t=0, received=received,
                possibilities=[dict(p=p, AB_equal=same, complete=word)
                               for p, same, word in sorted(possible)])


def complete_pairs(sites):
    return ["".join(pair) for pair in combinations(sites, 2)]


def run():
    differences = []
    simple = {}
    totals = Counter()
    for q in (2, 3):
        for n in range(5):
            sites = ascii_uppercase[:n]
            edges = complete_pairs(sites)
            histogram = Counter()
            for size in range(len(edges) + 1):
                for pairs in combinations(edges, size):
                    result = examine(sites, pairs, q, totals, differences)
                    histogram[result["D"]] += 1
            simple[f"q{q}_n{n}"] = histogram

    k5 = complete_pairs("ABCDE")
    triangle = ["AB", "BC", "CA"]
    cases = {
        "K5_four_kinds": (4, k5),
        "K5_three_kinds": (3, k5),
        "three_disjoint_triangles": (2, "AB BC CA DE EF FD GH HI IG".split()),
        "three_triangles_common_base": (2, "AB BC CA BD DA BE EA".split()),
        "one_pair_twice": (2, ["AB", "AB"]),
        "last_pair_twice": (2, triangle + ["CA"]),
        "each_pair_twice": (2, triangle * 2),
        "each_pair_thrice": (2, triangle * 3),
    }
    extra = {}
    for name, (q, pairs) in cases.items():
        sites = "".join(sorted(set("".join(pairs))))
        extra[name] = examine(sites, pairs, q, totals, differences)
    example = missing_relation(k5, differences)
    return dict(simple_diagrams_by_D=simple, additional_diagrams=extra,
                missing_relation=example, totals=totals, discrepancies=differences)


if __name__ == "__main__":
    results = run()
    print(json.dumps(results, indent=2, sort_keys=True))
    if results["discrepancies"]:
        raise SystemExit("See discrepancies in the output.")
