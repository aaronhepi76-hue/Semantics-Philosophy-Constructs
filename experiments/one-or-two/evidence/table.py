"""Checks of the further deduction in retaining.md, plan revisions 6 and 7.

Keep three roles separate. 'encode' sees the sites, 'read' sees only the
retained rows and the supplied activation, 'possible' is the investigator's
independent reconstruction. All primary reports are present, all sites fixed.
"""
from itertools import combinations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reconstruct import primary, possible, RULES


def subsets(items):
    for k in range(len(items)+1):
        yield from combinations(items, k)


def closure(sites, reports):
    """Rebuild the whole site relation by fresh searches."""
    adj = {u: set() for u in sites}
    for u, v in reports:
        adj[u].add(v)
    out = {}
    for u in sites:
        seen, stack = {u}, [u]
        while stack:
            for v in adj[stack.pop()] - seen:
                stack.append(v)
                seen.add(v)
        out[u] = frozenset(seen)
    assert all(u not in out[v] for u, v in reports)
    return out


def insert(old, u, v):
    """Update from reachability alone. No record of individual reports."""
    if u in old[v]:
        raise ValueError("inconsistent report")
    return {s: earlier | old[v] if u in earlier else earlier
            for s, earlier in old.items()}


def encode(line, reach, rule):
    k = len(line) - 1
    def mark(i, j):
        x, y = line[i-1][1], line[i][0]
        a, b = line[j-1][1], line[j][0]
        if rule == "pulse":
            return j == i+1 or line[j-1][0] in reach[line[i][1]]
        if rule == "close" or (rule == "shortcut" and i != j):
            return a in reach[y]
        assert rule in ("share", "shortcut")
        return any(v != u and v in reach[u] for u in (x,y) for v in (a,b))
    return tuple(sum(1 << (j-1) for j in range(1,k+1) if mark(i,j))
                 for i in range(1,k+1))


def read(rows, selected):
    """Every selected connection must be usable in the same history."""
    active = sum(1 << (i-1) for i in selected)
    while active:
        incoming = 0
        for i, bits in enumerate(rows):
            if active & (1 << i):
                incoming |= bits
        smaller = active & incoming
        if smaller == active:
            return False
        active = smaller
    return True


def prepared(line, extra):
    edges = set(line) | set(extra)
    paths = closure(sorted({v for e in edges for v in e}), edges)
    return edges, {r: encode(line, paths, r) for r in (*RULES, "shortcut")}


def test_case(line, edges, rows, selected, rule):
    actual = read(rows, selected)
    expected = possible(line, edges, selected, rule)
    assert actual == expected, (edges, selected, rule, rows, actual)
    return actual


def stretches(k):
    return [tuple(range(i, j+1)) for i in range(1,k+1) for j in range(i,k+1)]


def backgrounds(k):
    if k == 3:
        yield from subsets(sorted(set(product(("Y1","Y2","Y3"), ("X1","X2","X3")))
                                  - set(primary(3))))
    else:
        assert k == 4
        options = [((), ((f"X{i}", f"Y{i}"),), ((f"Y{i}", f"X{i}"),))
                   for i in range(1,5)]
        for choices in product(*options):
            for extra in subsets((("Y2","X1"), ("Y3","X2"), ("Y4","X3"))):
                yield sum(choices, ()) + extra


def family(k):
    line = primary(k)
    groups = list(subsets(range(1,k+1)))
    count = skipped = missed = 0
    measurements = {}
    for r in RULES:
        measurements[r] = dict(checked=0, allowed=0, pair_test_misses=0)
    for extra in backgrounds(k):
        if not possible(line, set(line) | set(extra), (), "close"):
            skipped += 1
            continue
        count += 1
        edges, rows = prepared(line, extra)
        for r, stats in measurements.items():
            answers = {s: test_case(line, edges, rows[r], s, r) for s in groups}
            stats["checked"] += len(answers)
            stats["allowed"] += sum(answers.values())
            stats["pair_test_misses"] += sum(
                not answers[s] and all(answers[t] for t in combinations(s,2))
                for s in groups if len(s) >= 3)
            if r == "share":
                missed += sum(v != read(rows["shortcut"], sel) for sel, v in answers.items())
    assert count+skipped == {3:128, 4:648}[k]
    return dict(accepted=count, inconsistent=skipped, all_subsets=len(groups),
                sharing_shortcut_misses=missed, rules=measurements)


def challenging():
    line, sel = primary(3), (1,3)
    data = []
    for extra in [(("X3","X1"),),
                  (("X3","X1"), ("Y1","Y3")),
                  (("X1","Y3"), ("X3","Y1"))]:
        edges, rows = prepared(line, extra)
        singles = [test_case(line, edges, rows["share"], (i,), "share") for i in sel]
        assert all(singles)
        data.append(dict(extra=extra, rows=rows,
                         share_stretches=[test_case(line, edges, rows["share"], s, "share")
                                          for s in stretches(3)],
                         actual=test_case(line, edges, rows["share"], sel, "share"),
                         shortcut=read(rows["shortcut"], sel)))
    assert data[0]["rows"]["close"] == data[1]["rows"]["close"]
    assert data[0]["share_stretches"] == data[1]["share_stretches"]
    assert [x["actual"] for x in data] == [True,False,False]
    assert all(x["shortcut"] for x in data)
    pulses = []
    for k, extra, first in [(3, (("R","L"),), (1,2,3)),
                            (4, (("R","L"),), (1,2,3,4)),
                            (4, (("R","L"),("X3","Y3")), (1,2,4))]:
        line = primary(k)
        edges, rows = prepared(line, extra)
        answers = {s: test_case(line, edges, rows["pulse"], s, "pulse")
                   for s in subsets(range(1,k+1))}
        assert all(ok == (not set(first) <= set(s)) for s, ok in answers.items())
        no_identity = tuple(bits & ~(1 << (i+1)) for i,bits in enumerate(rows["pulse"]))
        assert read(no_identity, first)
        pulses.append(dict(k=k, extra=extra, rows=rows["pulse"], minimal_failure=first,
                           all_pairs=all(answers[s] for s in combinations(first,2)),
                           omitting_identity=read(no_identity, first)))
    return dict(share_13=data, pulse=pulses)


def odds(m):
    k = 2*m - 1
    line = primary(k)
    pairs = list(combinations(range(1,k+1,2), 2))
    def mark(i,j):
        return line[i][1], line[j-1][0]
    fixed = [mark(i,j) for i,j in pairs] + [mark(j,i) for i,j in pairs if j-i == 2]
    varying = [mark(j,i) for i,j in pairs if j-i > 2]
    patterns, intervals = set(), set()
    tried = 0
    for more in subsets(varying):
        edges, rows = prepared(line, fixed+list(more))
        assert possible(line, edges, (), "pulse")
        def checked(s):
            nonlocal tried
            tried += 1
            return test_case(line, edges, rows["pulse"], s, "pulse")
        intervals.add(tuple(checked(s) for s in stretches(k)))
        values = tuple(checked(s) for s in pairs)
        assert values == tuple(mark(j,i) not in edges for i,j in pairs)
        patterns.add(values)
    assert len(intervals) == 1 and len(patterns) == 2**((m-1)*(m-2)//2)
    return dict(k=k, odd_indices=m, variable_arrows=len(varying),
                odd_pair_patterns=len(patterns), uninterrupted_patterns=len(intervals),
                checked=tried)


def growing():
    line = primary(1)
    a = ("A1","A2","A3")
    b = ("B1","B2","B3")
    old = list(product(a,b))
    sites = ("L","R","X1","Y1")+a+b
    inserts = 0
    def extend(paths, history, report):
        nonlocal inserts
        paths = insert(paths, *report)
        history = history | {report}
        assert paths == closure(sites, history)
        inserts += 1
        return paths, history
    before = {r:set() for r in RULES}
    patterns = {r:set() for r in RULES}
    paths_seen = set()
    for subset in subsets(old):
        paths, hist = closure(sites, ()), set()
        for edge in line + subset:
            paths, hist = extend(paths, hist, edge)
        paths_seen.add(tuple(paths[u] for u in sites))
        for rule in RULES:
            rows = encode(line, paths, rule)
            before[rule].add(rows)
            assert test_case(line, hist, rows, (1,), rule)
            start,end = ("R","L") if rule=="pulse" else ("Y1","X1")
            result = []
            for u,v in old:
                # Each branch starts from a fresh view of the same prefix.
                later, h = paths, hist
                for edge in ((start,u),(v,end)):
                    later, h = extend(later, h, edge)
                    permitted = test_case(line,h,encode(line,later,rule),(1,),rule)
                    if edge[0] == start:
                        assert permitted
                assert permitted == ((u,v) not in subset)
                result.append(permitted)
            patterns[rule].add(tuple(result))
    assert len(paths_seen) == 512
    assert all(before[r] == {(0,)} and len(patterns[r]) == 512 for r in RULES)
    # Two separated chains. The new arrow connects all three sources
    # to all three destinations. Redundancy and contradiction differ.
    paths, hist = closure(sites, ()), set()
    for edge in (line + (("A1","A2"),("A2","A3"),("B1","B2"),("B2","B3"))):
        paths, hist = extend(paths, hist, edge)
    new, hist = extend(paths, hist, ("A3","B1"))
    gained = sorted((u,v) for u in sites for v in new[u]-paths[u])
    assert gained == old
    unchanged, hist = extend(new, hist, ("A1","B3"))
    assert new == unchanged
    try:
        insert(unchanged.copy(), "B3","A1")
    except ValueError:
        assert not possible(line, hist | {("B3","A1")}, (), "close")
    else:
        raise AssertionError("accepted contradiction")
    return dict(full_relations=len(paths_seen),
                candidate_tables={r:sorted(before[r]) for r in RULES},
                later_patterns={r:len(patterns[r]) for r in RULES},
                insertions_compared=inserts, new_paths=gained,
                redundant_unchanged=True, conflicting_rejected=True)


if __name__ == "__main__":
    print(json.dumps(dict(backgrounds=[family(3), family(4)], controls=challenging(),
                          odd_pairs=[odds(m) for m in range(3,7)],
                          later=growing(), row_bit="column j is bit j-1 counted from right"),
                     indent=2, sort_keys=True))
