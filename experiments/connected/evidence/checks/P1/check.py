#!/usr/bin/env -S python3 -ISB
"""P1 r1. python3 -ISB check.py STUDY_ROOT. Read only. No study imports."""
import ast
from collections import Counter
import gzip
from itertools import combinations, product
import json
from pathlib import Path
import symtable
import sys

if not __debug__ or len(sys.argv) != 2:
    sys.exit("Use python3 -ISB check.py STUDY_ROOT")
root = Path(sys.argv[1])
records = root / 'records'


def data(name):
    return json.loads((records / (name + '.json')).read_text())


def lines(name):
    with gzip.open(records / (name + '.jsonl.gz'), 'rt') as f:
        return [json.loads(row) for row in f]


# Check program order and global references alongside the manual source
# inspection in note.txt. This is a check of the program, not a time stamp.
code = (root / 'one_more.py').read_text()
main = ast.parse(code).body[-1]
assert isinstance(main, ast.If)
assert [ast.unparse(s) for s in main.body] == [
    'data, reg, parts = freeze()', 'acts = assemble(data, reg, parts)',
    'uses = conclude(acts, reg)', 'audit(data, reg, uses)']


def globals_used(f):
    names = {s.get_name() for s in f.get_symbols() if s.is_global() and s.is_referenced()}
    for child in f.get_children():
        names.update(globals_used(child))
    return names


functions = {f.get_name(): f for f in symtable.symtable(code, 'one_more.py', 'exec').get_children()}
for name, args, names in [
    ('send', 'pairs report reg', 'tuple enumerate connected set sorted dict product'),
    ('connected', 'edges', 'sorted set tuple'),
    ('stage', 'saved receipt reg parts frames', 'make'),
    ('compare', 'acts device', 'any range all product'),
    ('conclude', 'acts reg', 'outside laws deposit compare'),
    ('delayed', 'reg', 'Holding laws tapes enumerate outside surround basic')
]:
    f = functions[name]
    assert f.get_parameters() == tuple(args.split()) and globals_used(f) == set(names.split()), name

# The four raw samples and the effect of each word come from 24. Recheck
# their spellings and effects without using the register or any answer in 27.
supply = data('24-supply')
assert supply['stock'] == ['aA', 'bB']
pieces = [x.replace('aA', '').replace('bB', '') for x in supply['raw']]
assert pieces == ['aaB', 'abA', 'baB', 'bbA']
codes = [list(divmod(i, 2)) for i in range(4)]
frames = supply['first'] + supply['later']
assert len(supply['first']) == 2
assert frames == [['aaaaaaaaab' + ''.join(label) + 'b', 'B'*10]
                  for label in list(product('ab', repeat=5))[:18]]
words = [[a + x + b for a, b in frames] for x in pieces]
all_words = {w for row in words for w in row}
assert len(all_words) == 72 and all(len(w) == 29 and 'aA' not in w and 'bB' not in w
                                    for w in all_words)
# Equal lengths and no short erasures make a whole-word match decisive.
settings = list(product((0, 1), repeat=4))
columns = list(zip(*codes)) + settings
positive = {words[x][h] for h, col in enumerate(columns) for x, v in enumerate(col) if v}
bits = {w: int(w in positive) for w in all_words}
old = [[bits[w] for w in seq[:2]] for seq in words]
assert old == codes
future = [seq[2:] for seq in words]
prior = data('26-prior')
assert prior['register'] == codes and prior['parts'] == pieces
assert len(prior['records']) == 64
old_uses = lines('26-uses')
saved, acts, uses, witnesses = [lines('27-' + k) for k in ('saved', 'acts', 'uses', 'witnesses')]
samples, totals = data('27-samples'), data('27-totals')
assert len(saved) == 60 and len(acts) == len(uses) == 180 and len(totals) == 4


def profile(edges):
    # Count agreeing edges at each test, independently of the built words.
    if not edges:
        return '!' * 256
    n = len(edges)
    out = []
    for u, v in product(settings, repeat=2):
        count = sum(u[x] == v[y] for x, y in edges)
        out.append('0' if count == 0 else '1' if count == n else '?')
    return ''.join(out)


def read_acts(pairs):
    if not pairs:
        return '!' * 256
    per_pair = [[int(bits[a] == bits[b]) for a in left for b in right]
                for left, right in pairs]
    return ''.join(str(min(col)) if min(col) == max(col) else '?' for col in zip(*per_pair))


truth, origins, seen_acts, seen_uses = {}, [], {}, {}
cases, witness_index = Counter(), set()
senders = dict(A='grouped', B='exact', C='filled', D='exact')
for r, report in enumerate(codes):
    failures, messages = Counter(), {method: set() for method in senders}
    a_reps, c_reps = {}, []
    # For report (a,b) the hidden old bit u and later bit v give pieces
    # 2a+u and 2v+b. The mask lists these possibilities in order 00..11.
    a, b = report
    cell = [(2*a+u, 2*v+b) for u, v in product(range(2), repeat=2)]
    for m in range(16):
        edges = [p for h, p in enumerate(cell) if m & (1 << h)]
        rule = [p for p in product(range(4), repeat=2) if p not in cell or p in edges]
        assert prior['records'][16*r + m] == dict(heard=report, mask=m,
                kept=list(map(list, edges)), rule=list(map(list, rule)))
        if not edges:
            continue
        k = 15*r + m - 1
        origins.extend([k, x, y, old[x][1]] for x, y in edges)
        rows, cols = map(set, zip(*edges))
        if len(rows) == 2:
            c_reps.append(m)
        # In a two by two cell only a three-edge graph gains a missing
        # edge by completing its components.
        enc = dict(exact=edges, grouped=cell if len(edges) == 3 else edges,
                   separate=[p for p in cell if p[0] in rows and p[1] in cols],
                   filled=[p for p in cell if p in edges or p[0] not in rows])
        assert saved[k] == dict(mask=m, report=report,
                                saved={s: list(map(list, ps)) for s, ps in enc.items()}), k
        for mode, sender in senders.items():
            messages[mode].add(tuple(enc[sender]))
        for off, t in enumerate((None, 0, 1)):
            j = 3*k + off
            allowed = [p for h, p in enumerate(cell) if p in edges and (t is None or h//2 == t)]
            correct = truth[r, m, t] = profile(allowed)
            branch = 'without' if t is None else 'accurate' if allowed else 'impossible'
            cases[branch] += 1
            if t is None:
                assert old_uses[16*r + m]['full'][1] == correct
                a_reps.setdefault(correct, m)
            made = {}
            assert set(uses[j]) == set(enc)
            for name, msg in enc.items():
                chosen = [(x, y) for x, y in msg if t is None or x % 2 == t]
                made[name] = [[future[x], future[y]] for x, y in chosen]
                found = acts[j]['acts'][name]
                assert found == seen_acts.setdefault((tuple(msg), t), found)
                reply = uses[j][name]
                assert reply == seen_uses.setdefault(json.dumps(found), reply)
                assert read_acts(found) == reply == profile(chosen), (r, m, t, name)
                if reply != correct:
                    failures[name + ' ' + branch] += 1
            assert acts[j] == dict(index=k, receipt=t, acts=made), j
            assert uses[j]['exact'] == correct
            if t is None:
                assert uses[j]['grouped'] == correct
            elif allowed:
                assert uses[j]['filled'] == correct
            else:
                assert correct == '!'*256 and not made['exact']
    groups = dict(A=list(a_reps.values()), B=range(1,16), C=c_reps, D=range(1,16))
    counts = {d: len(msgs) for d, msgs in messages.items()}
    assert counts == {d: len(g) for d, g in groups.items()} == dict(A=11, B=15, C=9, D=15)
    assert totals[r] == dict(report=report, counts=counts, failed_profiles=dict(failures))
    for demand, group in groups.items():
        witness_index.update((r, demand, x, y) for x, y in combinations(group, 2))
assert samples == origins and len(samples) == 128
assert cases == dict(without=60, accurate=96, impossible=24)
print('P1 r1. Four reports. 60 saved trials, 128 origins, 180 branches.')
print('60 absent, 96 faithful, 24 impossible. Checked all 184320 reply symbols.')
assert all(item['failed_profiles'] == totals[0]['failed_profiles'] for item in totals)
print('Failed profiles per report', totals[0]['failed_profiles'])

# Check membership before testing the two claimed answers. A missing row is
# never a reason to separate in B or C. D demands an explicit flag on it.
assert len(witness_index) == len(witnesses) == 1204
kinds = Counter()
for r, demand, x, y, t, i, j, left, right in witnesses:
    assert all(type(z) is int for z in (r, x, y)) and (t is None or type(t) is int)
    witness_index.remove((r, demand, x, y))
    assert type(i) is type(j) is int and 0 <= i < 16 and 0 <= j < 16
    common = [b for b in (0,1) if all('!' not in truth[r, m, b] for m in (x,y))]
    allowed = dict(A=[None], B=[None]+common, C=common, D=[0,1])[demand]
    assert t in allowed and left != right
    assert [left, right] == [truth[r, m, t][16*i+j] for m in (x,y)]
    first = next((b, h) for b in allowed for h in range(256)
                 if truth[r, x, b][h] != truth[r, y, b][h])
    assert (t, 16*i+j) == first
    kind = 'absent' if t is None else 'faithful' if t in common else 'flag'
    kinds[demand, kind] += 1
assert not witness_index
print('Witnesses by demand and kind', dict(sorted(kinds.items())))
print('Every pair covered once. Matching upper and lower bounds per report 11, 15, 9, 15.')
