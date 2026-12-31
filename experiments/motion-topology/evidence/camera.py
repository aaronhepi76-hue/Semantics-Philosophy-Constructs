"""All legal films of two touching unit squares, with both times at every place.

A bit in a column names a test case. None of the sites can access identifiers,
counts of cases, reference movements or another case's behaviour.
"""
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from groups import Record
from physical import Board, SQUARES


def cases():
    places = sorted(SQUARES)
    choices = defaultdict(set)
    total = Counter()

    def extend(i, path, free):
        if i == len(places):
            key = tuple(x for x, y in path), tuple(sorted(SQUARES-free))
            total[key] += 1
            choices[key].update(path)
            return
        extend(i+1, path, free)
        x, y = a = places[i]
        for z in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
            if z in free:
                extend(i+1, path + [(a, z)], free - {z})
    extend(0, [], SQUARES)
    inputs, live, delivered, outputs = (defaultdict(int) for _ in range(4))
    examples = []
    crossing = ((0, 0), (1, 0))
    for early, late in sorted(choices):
        for n in range(len(early)+1):
            for red in combinations(early, n):
                bit = 1 << len(examples)
                examples.append((early, late, red))
                for x in early:
                    inputs['S', (0, *x), 'r' if x in red else 'b'] |= bit
                for x in late:
                    inputs['X', (1, *x)] |= bit
                for a, b in choices[early, late]:
                    e = (0, *a), (1, *b)
                    c = 'r' if a in red else 'b'
                    live[e] |= bit
                    delivered['D', e, c] |= bit
                    outputs['Y', e[1], c] |= bit
    assert len(total) == 2025 and len(examples) == 47961 and total.total() == 3364
    reverse = (crossing[1],), (crossing[0],), (crossing[1],)
    both = crossing, crossing, (crossing[0],)
    every = tuple(places), tuple(places), crossing
    probes = {name: (examples.index(row), row) for name, row in
              [('empty', ((), (), ())), ('reverse', reverse), ('swap', both), ('full', every)]}
    return (dict(inputs), dict(live), dict(delivered), dict(outputs), len(examples),
            probes, {'pictures': len(total), 'movements': total.total(),
                     'colourings': len(examples)})


class Columns:
    """Exact sign computation. A prior coincidence would invalidate the shortcut."""
    def __init__(self, b, size):
        self.b = b
        self.all = (1 << size)-1
        self.rows = defaultdict(list)
        for (i, j), w in b.offset.items():
            x, y = b.labels[i], b.labels[j]
            self.rows[x].append((y, w))
            self.rows[y].append((x, w))
        self.earlier = defaultdict(int)
        self.active_visits = defaultdict(int)
        self.history = []
        self.tests = 0

    def positive(self, x, prev):
        totals = {0: self.all}
        for y, delta in self.rows[x]:
            used = prev.get(y, 0)
            if not used:
                continue
            update = defaultdict(int)
            for value, mask in totals.items():
                hit = mask & used
                if hit:
                    update[value+delta] |= hit
                if hit != mask:
                    update[value] |= mask ^ hit
            totals = update
        mask = 0
        for value, ways in totals.items():
            if value > 0:
                mask |= ways
        return mask

    def visit(self, high=None, allow=(), contacts=None):
        prev = self.history[-1] if self.history else {}
        now = {(high,): self.all} if high is not None else {}
        if contacts:
            now.update(contacts)
        prior_coactivity = 0
        for y in prev:
            prior_coactivity |= self.active_visits[y]
        recall = ('alone',) in prev
        if recall:
            assert len(prev) == 1 and not self.rows['alone',]
        for x in allow:
            assert x not in prev and x not in now
            # No possible previous input ever fired with this recipient.
            assert not (self.active_visits[x] & prior_coactivity)
            if recall:
                result = self.earlier[x]  # offset zero, positive iff any gain
            else:
                result = self.positive(x, prev)
                # The positive average term cannot reverse a threshold here.
                # If an old row gained anything, the offset alone already fires.
                assert self.earlier[x] & ~result == 0
            self.tests += 1
            if result:
                now[x] = result
        seen = repeated = 0
        for values in now.values():
            repeated |= seen & values
            seen |= values
        transfer = 1 << len(self.history)
        for x, values in now.items():
            self.earlier[x] |= values & repeated
            if values & repeated:
                self.active_visits[x] |= transfer
        self.history.append(now)

    def recall(self, roles, bias='bias'):
        self.visit('alone')
        self.visit(bias, roles)

    def play(self, inputs):
        b = self.b
        for name in ('S', 'X'):
            self.visit('helper', contacts={k: inputs[k] for k in b.group[name,]})
        self.recall(b.group['S',] + b.group['X',])
        self.visit('helper', b.group['B', 0])
        self.recall(b.group['B', 0])
        self.visit('helper', b.group['F', 1]+b.group['G', 1])
        relays = b.group['Q', 1]
        for op in range(1, len(b.V)+1):
            side = b.L if op % 2 else b.E
            incoming = ([g for g in b.group['G', 1] if g[2] in side] +
                        [q for q in relays if q[4] not in side])
            self.recall(incoming, 'late' if op % 2 else 'early')
            self.visit('helper', [q for q in relays if q[4] in side])
        self.recall(b.group['B', 0] + b.group['F', 1] + relays)
        self.visit('helper', b.group['B', 1])
        self.recall(b.group['B', 1] + b.group['S',])
        self.visit('helper', b.group['D',])
        self.visit(None, b.group['Y',])
        return self.history


def test(separate, facts):
    inputs, live, delivered, outputs, size, probes, counts = facts
    b = Board(SQUARES, parity=None, separate=separate)
    assert b.n == (550 if separate else 982)
    batch = Columns(b, size)
    record = batch.play(inputs)
    for e in b.edges:
        assert record[-5].get(('B', 1, e), 0) == batch.all ^ live[e]
    assert {x: v for x, v in record[-2].items() if x[0] == 'D'} == delivered
    assert record[-1] == outputs
    full = []
    for name, (k, (early, late, red)) in probes.items():
        r = Record(b).form({(0, *x) for x in red}, {(0, *x) for x in early if x not in red},
                           {(1, *x) for x in late}).read()
        for visit, active in zip(record, r.history, strict=True):
            assert {b.index[x] for x, values in visit.items() if values >> k & 1} == active
        full.append({'name': name, 'early': early, 'late': late, 'red': red,
                     'active_receivers': sorted(r.answer), 'visits': r.ticks})
    return record, {'sites': b.n, 'complete_array_trials': full,
                    'intermediate_sites_over_visits': batch.tests, **counts}


if __name__ == '__main__':
    info = cases()
    all_groups, all_rows = test(False, info)
    reduced_groups, reduced_rows = test(True, info)
    assert all_groups == reduced_groups
    print(json.dumps({'all_active_groups_agree': True, 'all': all_rows,
                      'separate': reduced_rows}, sort_keys=True, indent=2))
