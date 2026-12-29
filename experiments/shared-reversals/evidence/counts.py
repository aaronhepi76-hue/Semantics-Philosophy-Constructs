"""Realise fixed-table families and try the separating continuations."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from families import large, short
from receiver import start, OPEN, direction
from compare import detach


def count(records, d, fixed):
    ordinary, atoms = set(), set()
    by_allocation = Counter()
    inputs = {}
    for word, r, t in records:
        states = {k: detach(start(d, k).after(word))
                  for k in ("common", "free", "install-common", "install-free")}
        parts = {k: dict(state.parts)["A"] for k, state in states.items()}
        a = parts["common"]
        assert a.table.K is not None and all(p.table == a.table for p in parts.values())
        assert a.changes == parts["free"].changes == tuple(sorted(r.items()))
        assert not parts["install-common"].changes and not parts["install-free"].changes
        assert not parts["free"].flags and not parts["install-free"].flags
        assert a.flags == parts["install-common"].flags
        assert a.flags == frozenset(k for k in t if t[k])
        # Check also the reachability of every named link carrying a bit.
        assert all((line, p) in t for line, _, links in a.table.lines
                   for p, s in links if p is not None)
        assert all(p in dict(next(row for i, _, row in a.table.lines if i == line))
                   for line, p in t)
        ordinary.add((states["common"].totals, a.table))
        by_allocation[a.changes] += 1
        atoms.add((tuple(e for e in word if e[0] == "move"),
                   tuple(e for e in word if e[0] == "read")))
        assert (a.changes, a.flags) not in inputs
        inputs[a.changes, a.flags] = word
    assert len(ordinary) == 1
    assert len({op for op, reads in atoms}) == 1
    if fixed:
        assert len(atoms) == 1
    return (dict(d=d, tables=len(ordinary), movement_sequences=1,
                 separate_stream_pairs=len(atoms), common=len(inputs),
                 free=len(by_allocation), per_allocation=sorted(by_allocation.values())),
            inputs, ordinary)


def expose(d, word, other, installed, line, p, use_unnamed=False, probes=None):
    """d available on the chosen old assignment. Opposite flags, same counts."""
    kind = "install-common" if installed else "common"
    a, b = [detach(start(d, kind).after(w)) for w in (word, other)]
    u, v = (dict(state.parts)["A"] for state in (a, b))
    assert u.table == v.table and u.changes == v.changes
    assert u.flags ^ v.flags == {(line, p)} and (line, p) in v.flags
    assert a.totals == b.totals
    c = dict(a.totals)
    bit = {i: z for i, z, row in u.table.lines}
    r = {i: 0 for i in bit}
    old = {}
    for e in word:
        if e[0] == "read":
            _, g, i, z = e
            r[i] += int(i in old and old[i] != z)
            old[i] = z
    s = dict(next(row for i, _, row in u.table.lines if i == line))[p]
    assert c[p] - r[line] == s
    spare = "spare"
    mu = {line: p}
    remaining = iter(sorted(set(c) - {p}))
    for i in bit:
        if i != line:
            mu[i] = next(remaining, "other-" + i)
    if use_unnamed:
        assert any(site not in c for site in mu.values())
    later = []

    def move(site, n):
        later.extend([("move", site)] * n)
        c[site] = c.get(site, 0) + n

    def change(g, i, n):
        for _ in range(n):
            bit[i] ^= 1
            later.append(("read", g, i, bit[i]))

    def first(g, i, f, n):
        bit[i] = f
        later.append(("read", g, i, f))
        change(g, i, n)

    def many():
        return max(c.values()) + d + 2

    def force():
        for i, site in mu.items():
            n = many()
            move(site, n)
            change("A", i, n)

    if installed:
        move(spare, d)
        first("B", "witness", 1 ^ bit[line] ^ (s % 2), d)
        force()
        n = many()
        move(p, n)
        move(spare, n)
        change("B", "witness", n)
        a, b = a.install(), b.install()
    else:
        opposite = 1 ^ bit[line] ^ (r[line] % 2)
        force()
        if d:
            n = many()
            move("extra", n-d)
            first("A", "extra", 0, n)
        n = many()
        move(p, n - c[p])
        move(spare, n)
        first("B", "witness", opposite, n)

    if probes is not None:
        probes[line, p] = tuple(later)
    outcomes = [state.after(later).possibilities() for state in (a, b)]
    key = ("B", "witness")
    assert [direction(result, key) for result in outcomes] == [OPEN, ("fixed", spare)]
    assert outcomes[0][key] == {p, spare}
    for result in outcomes:
        assert all(result["A", i] == {site} for i, site in mu.items())
    return len(later)


def checks():
    result = []
    for d, U, expected in [(0, 0, 16), (2, 2, 9), (2, 0, 16)]:
        summary, inputs, tables = count(large(2, 2, d, U), d, not U)
        assert summary["common"] == expected and summary["free"] == U + 1
        summary.update(m=2, p=2, U=U)
        if U == 0:
            summary.update(adjacent_pairs=separate(inputs, d, False))
        result.append(summary)

    a, aa, ta = count(short(), 0, False)
    b, bb, tb = count(short(True), 0, False)
    assert ta == tb and a["common"] == b["common"] == 36
    assert len(aa.keys() | bb.keys()) == 56
    fixed = [profiles(aa | bb, installed) for installed in (False, True)]
    return dict(large=result, short=dict(first=a, reverse=b, fixed_probes=fixed,
                intersection=len(aa.keys() & bb.keys()), union=56,
                first_order_one_flag=separate(aa, 0, True)))


def profiles(inputs, installed):
    # One and the same six continuations across both movement orders.
    probes = {}
    for (r, flags), first in inputs.items():
        for i in "XYZ":
            for p in "PQ":
                other = inputs.get((r, flags | {(i, p)}))
                if other and (i, p) not in flags and (i, p) not in probes:
                    expose(0, first, other, installed, i, p, True, probes)
    assert len(probes) == 6
    answers = set()
    for (r, flags), word in inputs.items():
        state = detach(start(0, "install-common" if installed else "common").after(word))
        if installed:
            state = state.install()
        bits = []
        for key, later in probes.items():
            result = direction(state.after(later).possibilities(), ("B", "witness"))
            assert result == (("fixed", "spare") if key in flags else OPEN)
            bits.append(result)
        answers.add(tuple(bits))
    assert len(answers) == 56
    return dict(installed=installed, continuations=len(probes), profiles=len(answers))


def separate(inputs, d, small):
    lengths = []
    for ((r, f), left), ((s, g), right) in combinations(inputs.items(), 2):
        if r != s or len(f ^ g) != 1:
            continue
        if not f < g:
            left, right = right, left
        (i, p), = f ^ g
        if not small:
            # The one changed delivery crosses just one operation.
            wrong = [k for k in range(len(left)) if left[k] != right[k]]
            assert len(wrong) == 2 and wrong[1] == wrong[0] + 1
            assert left[wrong[0]] == right[wrong[1]] == ("move", p)
            assert left[wrong[1]] == right[wrong[0]]
            assert left[wrong[1]][:3] == ("read", "A", i)
        for installed in (True, False):
            lengths.append(expose(d, left, right, installed, i, p, small))
    assert lengths
    if not small:
        assert len(lengths) == 64
    return dict(pairs=len(lengths)//2, both_kinds_of_access=len(lengths),
                shortest=min(lengths), longest=max(lengths))


if __name__ == "__main__":
    print(json.dumps(checks(), indent=2, sort_keys=True))
