"""Finite structural comparisons, independent of the receiver. Run python3 -ISB structures.py.

For each n through three, try all partial maps P, W, C with unrestricted
independent bijections. A missing arrow (None) allows every completion.
Compare whole sets of W-to-P permutations, including the empty set. These
decide every demand on the old links, including joint and negative demands.
Any disagreement, or loss of a witness within a surviving type, refutes the
proposed calculation on these data. No observations from the machine enter.
"""
from itertools import combinations, permutations, product
import json
from math import factorial


# Two old pairs from the plan. Each table has its own local coordinates.
PHYSICAL, WORDS = (1, None, 2), (1, 1, None)
EDGE, DAX = (1, None, None), (0, None, None)


def rename(table, order):
    """order sends local entries to new coordinates."""
    return tuple(None if (y := table[order.index(j)]) is None else order[y]
                 for j in range(len(table)))


def classify(tables, orders):
    """Complete locally. Keep every placement into the least spelling per type."""
    placements = {}
    for table in tables:
        by_type = {}
        choices = [range(len(table)) if x is None else (x,) for x in table]
        for whole in product(*choices):
            spellings = {s: rename(whole, s) for s in orders}
            t = min(spellings.values())
            by_type.setdefault(t, set()).update(s for s in orders if spellings[s] == t)
        placements[table] = by_type
    return placements


def supports(physical, words):
    """Placements into one representative determine a relative bijection."""
    result = {}
    for t in physical.keys() & words.keys():
        for a, b in product(physical[t], words[t]):
            f = tuple(a.index(i) for i in b)
            result.setdefault(f, set()).add(t)
    return result


def join(p, other, orders):
    """Separate calculation in physical coordinates. Translate only observed arrows."""
    matches = {}
    for f in orders:
        merged = list(p)
        for i, j in enumerate(other):
            if j is None:
                continue
            if merged[f[i]] not in (None, f[j]):
                break
            merged[f[i]] = f[j]
        else:
            matches[f] = tuple(merged)
    return matches


def projections(matches, n):
    return tuple(frozenset(f[i] for f in matches) for i in range(n))


def switch_classes(different, single):
    """After enumeration, identify the old pairs up to independent renaming."""
    def orbit(p, w):
        return {(rename(p, i), rename(w, j))
                for i, j in product(permutations(range(3)), repeat=2)}

    worked = orbit(PHYSICAL, WORDS)
    reverse = orbit(WORDS, PHYSICAL)
    dax = orbit(EDGE, DAX)
    assert single == worked | reverse
    assert different == single | dax
    assert len(different) == len(worked) + len(reverse) + len(dax)
    return dict(worked=len(worked), reversed_worked=len(reverse), Dax=len(dax))


def exhaustive(n):
    orders = tuple(permutations(range(n)))
    tables = tuple(product((None, *range(n)), repeat=n))
    complete = [t for t in tables if None not in t]
    placements = classify(tables, orders)
    types = sorted(placements[(None,) * n])
    assert len(types) == (1, 3, 7)[n-1]
    subsets = [frozenset(u) for k in range(len(types)+1) for u in combinations(types, k)]
    allowed = {c: frozenset(placements[c]) for c in tables}
    # A join returns each permissible bijection together with its merged arrows.
    # C therefore needs only the merged table m left by P and W under f.
    joins = {(p, w): join(p, w, orders) for p, w in product(tables, repeat=2)}

    # Stronger than survival of f. Every old witness has a specific complete
    # physical function h. At fixed h all its old placements are untouched if
    # C can be added to h. Check this for every labelled h, including symmetries.
    for h, c in product(complete, tables):
        t, = allowed[h]
        assert bool(joins[h, c]) == (t in allowed[c])

    counts = dict(prior_conflict=0, new_conflict=0, unchanged=0, reduced=0)
    joint_only = complete_old = single_type = complete_new_unchanged = 0
    different_unique, one_total, one_incomplete, two_incomplete = set(), set(), set(), set()
    for p, w in product(tables, repeat=2):
        old = joins[p, w]
        support = supports(placements[p], placements[w])
        assert old.keys() == support.keys()
        fixed_type = len(allowed[p] & allowed[w]) == 1
        # For an arbitrary allowed set U, a direct witness uses one of its
        # complete representatives. All ways to label it occur among the g
        # tested by join. Union gives the existential answer, even for U empty.
        direct = {t: {f for f, m in old.items() if joins[m, t]} for t in types}
        expected = {}
        for u in subsets:
            answer = {f for f in support if support[f] & u}
            assert answer == set().union(*(direct[t] for t in u))
            expected[u] = answer

        old_sites = projections(old, n)
        forced = [dict() for _ in range(n)]
        for c in tables:
            actual = {f for f, m in old.items() if joins[m, c]}
            assert actual == expected[allowed[c]], (p, w, c)
            if not old:
                counts["prior_conflict"] += 1
            elif not actual:
                counts["new_conflict"] += 1
            elif actual == old.keys():
                counts["unchanged"] += 1
                complete_new_unchanged += None not in c
            else:
                counts["reduced"] += 1
                joint_only += projections(actual, n) == old_sites
            if actual:
                if None not in p or None not in w:
                    assert fixed_type
                    complete_old += 1
                if fixed_type:
                    assert actual == old.keys()
                    single_type += 1
                for i, sites in enumerate(projections(actual, n)):
                    if len(sites) == 1:
                        forced[i][c] = next(iter(sites))

        # Fix the same name and the same issued arguments for each switch.
        # Count a P,W pair once per category even if several names switch.
        switches = {(None in a, sum(x != y for x, y in zip(a, b)))
                    for out in forced for a, b in combinations(out, 2)
                    if out[a] != out[b] and
                    all((x is None) == (y is None) for x, y in zip(a, b))}
        different = any(len(set(out.values())) > 1 for out in forced)
        # Each nonempty union forcing a site has a supporting singleton type.
        assert different == any(not incomplete for incomplete, _ in switches)
        if different:
            different_unique.add((p, w))
        if (False, 1) in switches:
            one_total.add((p, w))
        if (True, 1) in switches:
            one_incomplete.add((p, w))
        if (True, 2) in switches:
            two_incomplete.add((p, w))
    assert bool(different_unique) == bool(one_total) == (n == 3)
    assert not one_incomplete and two_incomplete == different_unique
    classes = switch_classes(different_unique, one_total) if n == 3 else {}
    assert sum(counts.values()) == len(tables)**3
    return dict(n=n, tables=len(tables), total_tables=len(complete), types=len(types),
                type_sets_from_one_table=len(set(allowed.values())),
                pairs_times_all_type_sets=len(tables)**2 * len(subsets),
                triples=counts, reduced_with_all_individual_options_intact=joint_only,
                compatible_with_complete_P_or_W=complete_old,
                compatible_with_one_old_type=single_type,
                unchanged_with_complete_C=complete_new_unchanged,
                pairs_permitting_different_forced_sites=len(different_unique),
                pairs_by_renaming_class=classes,
                pairs_by_changed_returns=dict(one_on_complete_C=len(one_total),
                                              one_on_incomplete_C=len(one_incomplete),
                                              two_on_incomplete_C=len(two_incomplete)))


def matches(p, w, *added):
    orders = tuple(permutations(range(len(p))))
    options = set(join(p, w, orders).items())
    for c in added:
        options = {(f, h) for f, m in options for h in join(m, c, orders).values()}
    return {f for f, _ in options}


def show(fs):
    """Places PQR in the order of the three local names."""
    return sorted("".join("PQR"[i] for i in f) for f in fs)


def examples():
    p, w = PHYSICAL, WORDS
    a, b = (1, 1, 2), (1, 2, 2)
    blank = (None,) * 3
    cycle = (1, 2, 0)
    assert show(matches(p, w, blank)) == ["PQR", "QRP"]
    assert not matches((1, 0, 2), w, blank)
    assert not matches(p, w, cycle)
    outcomes, restricted = {}, {}
    for row in (a, b):
        for omitted in (None, 0, 1, 2):
            c = tuple(None if i == omitted else j for i, j in enumerate(row))
            key = "".join("?" if x is None else str(4+x) for x in c)
            outcomes[key] = show(matches(p, w, c))
            # A hypothetical recipient additionally knowing the instrument's family.
            restricted[key] = show(set().union(*(matches(p, w, t) for t in (a, b)
                                                 if all(x in (None, y) for x, y in zip(c, t)))))
        assert show(matches((2, None, 2), w, row)) == ["PRQ"]
        assert show(matches(p, (2, 1, None), row)) == ["PRQ"]
    assert outcomes == {"556": ["PQR"], "566": ["QRP"], "5?6": ["PQR", "QRP"],
                        "?56": ["PQR"], "?66": ["PQR", "QRP"],
                        "55?": ["PQR", "QRP"], "56?": ["QRP"]}
    assert restricted == {**outcomes, "?66": ["QRP"], "55?": ["PQR"]}

    # Dax is local index zero. Only the first name is specified.
    edge, dax = EDGE, DAX
    fan, swap = (1, None, 1), (2, None, 0)
    sites = [sorted({f[0] for f in matches(edge, dax, c)})
             for c in (blank, fan, swap)]
    assert sites == [[1, 2], [1], [2]]
    for x, y, z in ((p, w, a), (p, w, b), (edge, dax, fan), (edge, dax, swap)):
        original = matches(x, y, z)
        for i, j, k in product(permutations(range(3)), repeat=3):
            renamed = matches(rename(x, i), rename(y, j), rename(z, k))
            assert renamed == {tuple(i[f[j.index(q)]] for q in range(3)) for f in original}

    # A third table can actually shrink the old set with all marginals unchanged.
    before, after = matches(edge, edge, blank), matches(edge, edge, cycle)
    assert after < before and projections(before, 3) == projections(after, 3)
    reverse = matches(cycle, (2, 0, 1), cycle)
    assert after == matches(cycle, cycle, cycle)
    assert projections(after, 3) == projections(reverse, 3) == (set(range(3)),)*3
    assert {f[1] for f in after if f[0] == 0} == {1}
    assert {f[1] for f in reverse if f[0] == 0} == {2}

    # Two independently added partial tables. Each alone leaves every site
    # available for X. Together they require a constant function and X at Q.
    alone = [matches(edge, edge, c) for c in (fan, w)]
    both = matches(edge, edge, fan, w)
    assert all({f[1] for f in fs} == set(range(3)) for fs in alone)
    assert both == matches(edge, edge, w, fan) < (alone[0] & alone[1])
    assert show(both) == ["PQR", "RQP"]
    return dict(WXZ_by_returns=outcomes, if_two_rules_known=restricted,
                Dax_ABC=dict(zip(("initial", "fan", "swap"),
                                 ("".join("ABC"[i] for i in s) for s in sites))),
                joint_before_cycle=show(before), joint_after_cycle=show(after),
                reverse_word_cycle=show(reverse), two_additions_WXZ=show(both))


def controls():
    orders = tuple(permutations(range(2)))
    identity = orders[0]
    # Two links to one external mark. Each alone allows both old matches.
    pairs = [(f, g) for f, m in join(identity, identity, orders).items()
             for g in join(m, identity, orders)]
    first = {f for f, g in pairs if g[0] == 0}
    second = {f for f, g in pairs if f[0] == g[0]}
    both = {f for f, g in pairs if f[0] == g[0] == 0}
    assert first == second == set(orders) and both == {identity}
    # Only identity and exchange admitted. A truthful total future copy
    # distinguishes the two histories itself. Allowing a false one exposes
    # the difference between conflict and two possible matches.
    matrix = [[len(matches((y, None), (None, None), c)) for c in orders] for y in range(2)]
    assert matrix == [[2, 0], [0, 2]]
    return dict(matches_each_anchor_alone=len(first), matches_both_anchors=len(both),
                counts_by_physical_report_and_future_copy=matrix)


def negative_reports(n):
    """Each view excludes one place from carrying the sole mark.

    Fix the first map to identity to quotient out common coordinate changes.
    Check every deletion of one view, renormalizing after deletion. Smaller
    subsets follow by projection. For arbitrary n, fewer than n negatives
    leave a place free and omitted views can each avoid that place.
    """
    identity = tuple(range(n))
    orders = tuple(permutations(identity))
    histories = (identity, (*identity[:-1], 0))
    totals, same_order = [], []
    for excluded in histories:
        projected = [set() for _ in identity]
        count = 0
        for others in product(orders, repeat=n-1):
            maps = (identity, *others)
            free = len({s[j] for s, j in zip(maps, excluded)}) < n
            if maps == (identity,) * n:
                same_order.append(free)
            if not free:
                continue
            count += 1
            for i in identity:
                first, *rest = maps[:i] + maps[i+1:]
                projected[i].add(tuple(tuple(first.index(x) for x in s) for s in rest))
        assert all(len(group) == factorial(n)**(n-2) for group in projected)
        totals.append(count)
    assert same_order == [False, True]
    assert totals[0] == totals[1] < factorial(n)**(n-1)
    return dict(n=n, full_possible_each=totals[0], full_tested_each=factorial(n)**(n-1),
                possible_per_deletion=factorial(n)**(n-2), identity_possible=same_order)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    print(json.dumps(dict(exhaustive=[exhaustive(n) for n in (1, 2, 3)],
                          examples=examples(), controls=controls(),
                          negative_reports=[negative_reports(n) for n in (3, 4)]),
                     sort_keys=True, indent=2))
