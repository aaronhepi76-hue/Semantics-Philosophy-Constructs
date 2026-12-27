"""Produce the public reconstruction tables. No archive input or saved results required."""
import csv
import json
import sys
from hashlib import sha256
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reconstruct import run, histories, L
from boundaries import ordinary, forecast, permutations_check
from compare import canonical, OTHER_RECORDS


PASTS = {'saved-saved': (9, 9), 'saved-fresh': (9, 10),
         'fresh-saved': (10, 9), 'fresh-fresh': (10, 10)}
CONTROLS = {
    'unchanged': {}, 'no signal at 49': {'value': None}, 'zero at 49': {'value': 0},
    'cancel job': {'cancel': True}, 'use request connections at 37': {'credit37': 'request'},
    'all requests': {'route': 'request'}, 'no change from step 38': {'freeze_at': 38},
    'prevent movement at 49': {'forced': ()}, 'make contact at 49': {'forced': (L,)},
    'erase new sample': {'discard49': True}, 'read at 54': {'delay': 2}, 'read at 55': {'delay': 3},
    'fresh zero at 52': {'replacement': 0}, 'fresh one at 52': {'replacement': 1},
    'long setting': {'profile': 'full'}
}


def shown(value, missing='none'):
    return missing if value is None else str(value)


def traces():
    for label, duplicates in PASTS.items():
        for t, row in enumerate(run(duplicates=duplicates)):
            a = row['activity']
            m = a['move']
            yield dict(history=label, step=t, display=row['input'], new_target=(row['job'] or ['-'])[0],
                       request=shown(a['request']), moved=' '.join(map(str, a['strokes'])) or '-',
                       L_sample=shown(dict(a['sampled']).get(L)), L_remaining=row['q'][L],
                       reply=shown(a['heard']), sampled_at=shown(row['source']), D_to_L_4=row['link'],
                       L_input=a['force'][L], support=''.join(map(str, a['rails'])),
                       forecast='-' if m is None else shown(m['forecast'], 'open'))


def controls():
    baseline = list(run())
    for name, params in CONTROLS.items():
        a, b = [list(run(duplicates=(9, d), **params)) for d in (9, 10)]
        assert ordinary(a, 49) == ordinary(b, 49)
        if name == 'use request connections at 37':
            assert [r['input'] for r in a] == [r['input'] for r in baseline]
            assert ordinary(a, 49) == ordinary(baseline, 49)
            assert [r['activity']['sampled'] for r in a[:49]] == [
                r['activity']['sampled'] for r in baseline[:49]]
        if name in ('cancel job', 'no signal at 49', 'zero at 49'):
            assert a[49]['activity']['strokes'] == baseline[49]['activity']['strokes']
            assert b[49]['activity']['strokes'] == []
        if name == 'cancel job':
            assert a[:51] == baseline[:51]
            assert all(r['activity']['move'] is None for r in a[47:] + b[47:])
        for label, case in zip(('saved-saved', 'saved-fresh'), (a, b), strict=True):
            event = case[49]['activity']
            t = 52 + params.get('delay', 0)
            assert event['move'] is None
            yield dict(condition=name, history=label, link=case[49]['link'], L_input=event['force'][L],
                       moved_L=L in event['strokes'], new_L=shown(dict(event['sampled']).get(L)),
                       request_at='-' if params.get('cancel') else t,
                       read=shown(case[t]['activity']['heard']), source=shown(case[t]['source']),
                       forecast='cancelled' if params.get('cancel') else shown(forecast(case), 'open'))


def orders():
    for case in permutations_check():
        yield dict(GLRCD=' '.join(map(str, case['layout'])), matched=case['matched'],
                   as_planned=case['supplied_as_planned'],
                   sources_a=' '.join(map(str, case['used'][0])),
                   sources_b=' '.join(map(str, case['used'][1])),
                   L_a=case['contact'][0], L_b=case['contact'][1],
                   final_a=shown(case['answer'][0], 'open'), final_b=shown(case['answer'][1], 'open'))


def summary():
    digest = sha256()
    n = steps = 0
    for key in histories():
        events = list(run(*key))
        digest.update(json.dumps([key, events], sort_keys=True, separators=(',', ':')).encode())
        n += 1
        steps += len(events)
    result = dict(histories=n, steps=steps, reconstruction_sha256=digest.hexdigest())
    assert n == 288 and steps == 16128
    for title, generate in OTHER_RECORDS.items():
        cases = list(generate())
        packed = '\n'.join(canonical(cases)).encode()
        result[title] = dict(rows=len(cases), sorted_rows_sha256=sha256(packed).hexdigest())
        if title == 'source-times':
            matched = [c['out'] for c in cases if c['matched']]
            assert all(a[2] != b[2] for a, b in matched)
            assert all((a[1] != b[1]) == (a[0] != b[0]) for a, b in matched)
            result[title].update(matched=len(matched), unequal_forecasts=sum(a[1] != b[1] for a,b in matched))
        if title == 'source-layouts':
            assert all((r['last'] == r['supplied'] if r['dups'][1] == 9 else r['last'] is None)
                       for r in cases)
    reordered = list(orders())
    usable = [c for c in reordered if c['as_planned'] and c['matched']]
    result['changed_order'] = dict(orders=len(reordered), matched_with_planned_sources=len(usable),
                                   different_contact=sum(c['L_a'] != c['L_b'] for c in usable))
    return result


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Assertions must be enabled.')
    if len(sys.argv) == 1:
        print(json.dumps(summary(), indent=2, sort_keys=True))
    else:
        table = {'--steps': traces, '--controls': controls, '--orders': orders}.get(sys.argv[1])
        if table is None or len(sys.argv) != 2:
            sys.exit('Use audit.py [--steps|--controls|--orders]')
        rows = list(table())
        writer = csv.DictWriter(sys.stdout, rows[0].keys(), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
