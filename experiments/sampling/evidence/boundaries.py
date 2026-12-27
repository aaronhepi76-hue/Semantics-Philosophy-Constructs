"""Repeat the supplied two-replacement sweep and test a change of address order."""
import sys
from itertools import product, combinations, permutations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reconstruct import run, PLACES


def ordinary(case, stop):
    return [(r['job'], r['activity']['move'], r['activity']['strokes'],
             r['activity']['rails'], r['activity']['heard']) for r in case[:stop]]


def forecast(case):
    move = case[-1]['activity']['move']
    assert move is not None and move['ask'] is None
    return move['forecast']


def free(case):
    return [[t, r['activity']['strokes']] for t, r in enumerate(case)
            if r['activity']['strokes'] and r['activity']['request'] is None]


def grid():
    widths = {(w, 6) for w in range(1, 16)}
    lives = {(6, n) for n in range(1, 12)}
    for (width, life), threshold, gate in product(sorted(widths | lives), range(1, 8), range(2)):
        pair = [list(run(span=width, lifetime=life, threshold=threshold, gate=gate,
                         duplicates=(d, d))) for d in (9, 10)]
        out = []
        for case in pair:
            moves = [[t - 42, ports] for t, ports in free(case) if 47 <= t < 51]
            out.append([moves, forecast(case), sum(case[49]['terms'])])
        yield dict(width=width, life=life, threshold=threshold, gate7=gate,
                   matched=ordinary(pair[0], 47) == ordinary(pair[1], 47), out=out)


def placements():
    for layout, d, bit in product(combinations(PLACES, 5), (9, 10), (0, 1)):
        case = list(run(layout=layout, duplicates=(9, d), value=bit))
        yield dict(layout=list(layout), dups=[9, d], supplied=bit, free=free(case), last=forecast(case))


def permutations_check():
    for layout in permutations(range(5)):
        pair = [list(run(layout=layout, duplicates=(9, d))) for d in (9, 10)]
        at = layout[1]
        matched = ordinary(pair[0], 49) == ordinary(pair[1], 49)
        used = [[case[t]['source'] if case[t]['activity']['request'] == at else 'other'
                 for t in (28, 37)] for case in pair]
        correct_comparison = used == [[25, 34], [25, 37]]
        acted = [at in case[49]['activity']['strokes'] for case in pair]
        yield dict(layout=list(layout), matched=matched, supplied_as_planned=correct_comparison,
                   contact=acted, answer=[forecast(case) for case in pair], used=used)


def duplicate_times():
    times = (None, 8, 9, 10, 11, 12, 13, 'direct')
    for profile, route, gate in product(('short', 'full'), ('request', 'sample'), range(2)):
        first = None
        for dups in product(times, repeat=2):
            case = list(run(profile, route, duplicates=dups, earlier_gate=gate))
            current = ordinary(case, 47)
            if first is None:
                first = current
            assert first == current
            yield dict(profile=profile, route=route, gate=gate, dups=list(dups),
                       original=case[40]['link'], before=case[46]['link'],
                       force=sum(case[49]['terms']), answer=forecast(case),
                       reached=[[t-42, ports] for t, ports in free(case) if 47 <= t < 51])


def changed_question():
    for profile, task, duplicate in product(('short', 'full'), PLACES, (9, 10)):
        case = list(run(profile, duplicates=(duplicate, duplicate), value=None,
                        alternate=task, cancel=True))
        stop = 50 if case[46]['activity']['request'] is not None else 47
        assert case[stop-1]['activity']['request'] is None
        yield dict(profile=profile, target=task, duplicate=duplicate,
                   ordinary=[row['activity']['request'] for row in case[42:stop]],
                   free=[[t-42, a] for t, a in free(case) if t >= stop])
