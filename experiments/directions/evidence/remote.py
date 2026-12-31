"""Compare actual remote interruptions with an immediately available signal.

The examiner identifies a pair of places to manipulate. The ordinary recipient
never receives their coordinates, extent of a path or a movement list.
"""
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boards import camera, types
from witness import drawings, inputs, induced, edge, movements
from recipient import receiver, read, compare
from local import together


def distances(wires, roots):
    d = {x: 0 for x in roots}
    frontier = set(d)
    k = 0
    while frontier:
        k += 1
        frontier = {v for u in frontier for v in wires[u]} - d.keys()
        d.update({v: k for v in frontier})
    return d


def runs(drawing, which):
    name, points, a, b = inputs(drawing)
    scale = int(name.split('-')[1])
    sites, links = camera(points)
    size, K = len(sites), len(sites)//2
    marks = a if which == 'A' else b
    def wire(e):
        return links.index(tuple(sites.index(p) for p in e))
    ids = tuple(map(wire, marks))
    original = types(sites, links, 'diagonal')
    adj, actual = induced(drawing, points, 6)
    assert set(map(wire, actual)) == set(range(len(links)))
    worlds = list(movements(adj, points))
    assert len(worlds) == 8
    uses = [len(set(marks) & w) for w in worlds]
    assert [uses.count(j) for j in range(3)] == ([2, 4, 2] if which == 'A' else [4, 0, 4])
    allowed = set.union(*(set(w) for w in worlds))
    def mask(es):
        return sum(1 << wire(e) for e in es)
    opened = mask(allowed)
    # Measure the original graph distance, even over contacts no movement can use.
    d = distances(adj, [p for p, q in marks])
    assert len(d) == size
    def distance(i):
        return min(d[sites[v]] for v in links[i])

    def route(p):
        current, last = p, None
        out = []
        while True:
            exits = [r for r in adj[current] if r != last
                     and edge(current, r) in allowed-set(marks)]
            if not exits:
                assert current in {q for _, q in marks}
                return out
            r, = exits
            out.append(wire(edge(current, r)))
            assert len(out) <= size
            last, current = current, r

    paths = [route(p) for p, _ in marks]
    assert len(paths[0]) == len(paths[1]) == 16*scale - 1
    assert not set(paths[0]) & set(paths[1])
    unequal = [(i, left, right) for i, (left, right) in enumerate(zip(*paths))
               if original[left] != original[right]]
    delay, x, y = unequal[0]
    assert delay == (0 if scale == 1 else scale)
    complete = [[sorted(original[wire(edge(p, r))] for r in adj[p]) for p in e]
                for e in marks]
    if scale > 1:
        assert complete[0] == complete[1]
    else:
        assert complete[0][0] != complete[1][0]
    ranking = dict(ranker=together)
    def run(data=original, **settings):
        latch, log = receiver(size, links, data, ids, K, settings={**ranking, **settings})
        assert log['base']['permitted'] == opened
        result = []
        for entry in log['omissions']:
            removed, = [j for j in ids if not entry['initial'] >> j & 1]
            chosen = marks[ids.index(removed)]
            after = set.union(*(set(w) for w in worlds if chosen not in w))
            assert entry['permitted'] == mask(after)
            result.append(ids.index(removed))
        for signal in (False, True):
            assert read(latch, signal) == (latch[0] and signal,)*size
        # Direct ranking supplies an independent check on the local floods.
        answer, case, check = compare(size, links, data, ids, opened, size,
                                      literal=False, settings=settings)
        assert check['source_ranks'] == log['source_ranks']
        assert list(result) == ([] if answer is not None else [ids.index(j) for j in case])
        return dict(first=log['first_difference'], order=result,
                    totals=log['source_ranks'][-1], refinements=len(log['source_ranks'])-1,
                    dark=read(latch, False)[0], lit=read(latch, True)[0])
    usual = run()
    reverse = run(reverse_order=True)
    inverted = run(tuple(-k for k in original))
    assert reverse == inverted and reverse['order'] == usual['order'][::-1]
    assert usual['lit'] == reverse['lit'] == (which == 'A')
    assert usual['first'] == delay+1
    local = run(immediate=True)
    result = dict(scale=scale, film=which, size=size, K=K, marks=marks,
                  marked_neighbourhoods=complete, first_unequal_offset=delay,
                  original=usual, priority_reversed=reverse, all_signs_reversed=inverted,
                  incident_only=local)
    if scale == 1:
        assert local['order'] == usual['order'] and local['lit'] == usual['lit']
        return result
    assert local['lit'] and not local['order']
    assert distance(x) == distance(y) == scale
    assert all(min(distance(i), distance(j)) >= scale for _, i, j in unequal)
    def where(i):
        return dict(points=[sites[k] for k in links[i]], sign=original[i], nearest=distance(i))
    interrupted = [run(withheld=s) for s in ((), (x,), (y,), (x, y))]
    assert interrupted[0] == usual
    for trial in interrupted[:3]:
        assert trial['first'] == delay+1 and trial['lit'] == (which == 'A')
    assert not interrupted[3]['order'] and interrupted[3]['lit']

    def shift(pairs, side):
        new = list(original)
        for _, i, j in pairs:
            if side in ('left', 'both'):
                new[i] = original[j]
            if side in ('right', 'both'):
                new[j] = original[i]
        return run(tuple(new))

    sides = ('left', 'right', 'both')
    bend = {s: shift(unequal[:1], s) for s in sides}
    deep = {s: shift(unequal, s) for s in sides}
    for s in sides[:2]:
        assert (bend[s]['first'] or size) > delay+1
        assert not deep[s]['order'] and deep[s]['lit']
    assert deep['both']['order'] == usual['order'][::-1]
    assert deep['both']['lit'] == usual['lit']
    assert bend['both']['order'] == usual['order'][::-1]
    restored = run()
    assert restored == usual
    return dict(**result, first_contact=[where(x), where(y)],
                withheld=interrupted, bend_only=bend, whole_path=deep,
                edits_per_path=len(unequal),
                min_distance=min(distance(c) for _, i, j in unequal for c in (i, j)),
                restored=restored)


if __name__ == '__main__':
    rows = [runs(g, p) for g in drawings() if g.name.startswith('same-') for p in 'AB']
    print(json.dumps(dict(
        key='Unmodified gates at K sites per time, local set floods over the original wires '
            'for ranks. First counts comparison refinements, not ticks. Order gives indices '
            'of omitted marks in sequence. Totals are the two final ranks. Dark and lit '
            'use an absent or present fresh pulse. Withheld lists neither, first, second, '
            'both first transverse contributions removed from refinement alone. '
            'Left means overwrite the first path, right the second. Both exchanges them. '
            'Edits affect comparison only. Distances count original contacts to either source. '
            'Copying signs need not describe a legal changed drawing.',
        results=rows), indent=2))
