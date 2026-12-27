"""Read a few further claims directly from regenerated files in the original records folder."""
import gzip
import json
import sys
from collections import Counter
from pathlib import Path


def inspect(folder):
    def read(name):
        with gzip.open(folder / (name + '.jsonl.gz'), 'rt', encoding='utf-8') as f:
            yield from map(json.loads, f)

    pasts = list(read('pasts'))
    assert len({r['gates'] for r in pasts}) == 255
    witnesses = ('0010011', '0001011')
    duration = {x: {r['age']: r['consequences'] for r in read('duration')
                    if r['gates'] == x and r['age'] in (3, 4, 5)} for x in witnesses}
    carriers = [row for row in read('carrier') if row['placement'] == 'back' and row['v'] == [0, 1]]
    assert len(carriers) == 2

    def public(history):
        return [[step['public'] for step in job if step['public']] for job in history['past']]

    assert public(carriers[0])[-5:] == public(carriers[1])[-5:]
    assert public(carriers[0])[:2] != public(carriers[1])[:2]
    survival = []
    for r in carriers:
        a = r['test']
        trace = a['trace']
        assert trace[0]['marks'][1:3] == trace[0]['values'][1:3] == '01'
        assert trace[8]['start'] == [3, 1]
        assert [trace[i]['public'][1] for i in (9, 10)] == [1, 2]
        left, right = trace[0]['q'][1:3]
        replies = [0 if left > 9 else None, 1 if right > 10 else None]
        assert replies == a['replies']
        survival.append(dict(changed_early_left=bool(r['flip']), lifetime=[left, right],
                             inputs=[0, 1], request_at=[9, 10], replies=replies, answer=a['answer']))

    omissions = Counter()
    for row in read('necessity'):
        trials = row['alternatives']
        full = trials['None']
        for i, key in enumerate(('1', '2', '4')):
            change = full['rails'][i+1] != full['rails'][i+2]
            assert int(change) == full['activity'][i]
            matters = trials[key]['result'] != full['result']
            omissions[f'support_changed={change}, final_changed={matters}'] += 1
    assert sum(omissions.values()) == 48
    empty = {}
    for row in read('empty-hand'):
        if row['kind'] == 'replace' and row['right'] == 1:
            left, right = (step['activity'] for step in row['record'][-2:])
            assert left['sampled'] == []
            empty[row['treatment']] = dict(moved_left=1 in left['strokes'],
                                           right_collected=right['sampled'], result=row['result'])
    dependence = Counter((r['intact'], r['suppress_earlier']) for r in read('coupling'))
    return dict(history_count=len(pasts),
                unequal_lifetimes=sum(r['gain'][1] != r['gain'][2] for r in pasts),
                duration=duration, common_last_five=True, passive=survival,
                omissions=omissions, empty_movement=empty,
                timing_variations={f'right={a}, without_left={b}': n
                                   for (a, b), n in dependence.items()},
                later_comparison=json.loads((folder/'transfer.json').read_text(encoding='utf-8')))


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        sys.exit('Use python3 -ISB other.py PATH/TO/records')
    print(json.dumps(inspect(Path(sys.argv[1])), sort_keys=True, indent=2))
