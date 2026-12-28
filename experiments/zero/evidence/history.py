"""A retrospective comparison of the Ada object's state after a piece.
No edits to the worker, device, eligible choices, memory or requests.
Run from anywhere with python3 -ISB history.py > new-history.json
"""
from pathlib import Path
from zipfile import ZipFile
from tempfile import TemporaryDirectory
from itertools import combinations
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import gzip
import json
import sys

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / 'Ada-small-replay.zip'
DIGEST = '788c3d17810192b2cae25c9deba126a83e8161cf2c4af84ceb8ab58a73231835'


def full(record):
    """Preserve order and type, compare full state, never compare just digests."""
    if type(record) is dict:
        return ('dict', tuple((full(k), full(v)) for k, v in record.items()))
    if type(record) in (list, tuple, frozenset):
        return (type(record).__name__, tuple(map(full, record)))
    assert type(record) in (int, str, type(None))
    return (type(record).__name__, record)


def actual(w, page):
    def execute(z, n):
        if n == 0:
            return z
        prefix, op = divmod(n-1, 3)
        return w['table'][op][execute(z, prefix)]
    values = [execute(page['start'], k) % 2 ^ w['lamp_swap'] for k in w['positions'] + [0]]
    assert values[-1] == page['bare']
    for k, v in enumerate(values[:9]):
        if k == page['focus']:
            assert page['wire'][k] is None and v == page['truth']
        else:
            assert v == page['wire'][k]
    return values


def take_turn(worker, values, target):
    worker.start(target, values[-1])
    steps = []
    while True:
        assert not worker.mute and len(steps) <= 6
        act = worker.act()
        if act['ask'] is None:
            steps.append([act])
            break
        k = act['ask']
        assert 0 <= k < 9 and k != target
        steps.append([act, values[k]])
        worker.hear(values[k])
    assert worker.pend is None and worker.target is None
    return steps


def brief(target, steps, values):
    return dict(withheld=target, requests=[t[0]['ask'] for t in steps[:-1]],
                probe_forecasts=[t[0]['predict'] for t in steps[:-1]],
                replies=[v for _, v in steps[:-1]],
                target_forecasts=[t[0]['forecast'] for t in steps],
                examiner_target_value=values[target])


def discrepancy(a, b):
    common = set(a['requests']) & set(b['requests'])
    assert common == set(a['requests']) == set(b['requests'])
    def result(x, k):
        idx = x['requests'].index(k)
        return (x['probe_forecasts'][idx], x['replies'][idx])
    diff = {}
    for k in sorted(common):
        (f, v), (g, u) = result(a, k), result(b, k)
        assert u == v
        if f != g:
            diff[k] = [f, g, v]
    return diff


def collect(root):
    sys.path.insert(0, str(root/'composite'))
    from candidate import Ada
    with gzip.open(root/'results/cross-replay.jsonl.gz', 'rt') as f:
        allrows = list(map(json.loads, f))
    allrows.extend(json.loads((root/'validation/opportunity.json').read_text()))
    items = {(m['family'], m['index']): m for m in allrows}
    assert len(items) == 8
    counts = Counter()
    pairs = []
    for (family, index), item in items.items():
        w = item['device']
        original = Ada(w['public'], 'derive')
        for j, page in enumerate(w['pages'], 1):
            values = actual(w, page)
            experiments = []
            counts['openings'] += 1
            for k in range(9):
                worker = deepcopy(original)
                steps = take_turn(worker, values, k)
                state = full(vars(worker))
                counts['runs'] += 1
                if k == page['focus']:
                    assert json.loads(json.dumps([[k, values[-1]], steps])) == item['record'][1][j-1]
                    next_original = worker
                experiments.append((state, brief(k, steps, values)))
            original = next_original
            for (x, a), (y, b) in combinations(experiments, 2):
                counts['pairs'] += 1
                if x != y:
                    continue
                dif = discrepancy(a,b)
                forecasts = [a['target_forecasts'][-1], b['target_forecasts'][-1]]
                flags = dict(different_order=a['requests'] != b['requests'],
                    different_prediction_on_same_probe=bool(dif),
                    opposite_definite_predictions_on_same_probe=any(None not in z[:2] for z in dif.values()),
                    one_violated_other_not_on_same_probe=any((p is not None and p != v) !=
                        (q is not None and q != v) for p,q,v in dif.values()),
                    different_final_forecast_on_different_targets=forecasts[0] != forecasts[1],
                    opposite_definite_final_forecasts_on_different_targets=
                        set(forecasts) == {0,1},
                    one_question_is_original=page['focus'] in (a['withheld'], b['withheld']))
                counts['equal_full_state'] += 1
                counts.update({k: int(v) for k,v in flags.items()})
                pairs.append(dict(family=family, index=index, piece=j,
                                  ordinary_withheld=page['focus'], bare=values[-1],
                                  copies=[a,b], differing_probes=dif, flags=flags))
    assert counts['pairs'] == 64 * 36 and counts['runs'] == 64 * 9
    return dict(archive=DIGEST, boundary='Ada instance at end of one piece, including collection order',
                counts=dict(counts), equal_state_pairs=pairs)


if __name__ == '__main__':
    if not __debug__ or sha256(ARCHIVE.read_bytes()).hexdigest() != DIGEST:
        raise SystemExit('Use the specified archive and normal Python checks.')
    with TemporaryDirectory() as d, ZipFile(ARCHIVE) as z:
        assert z.testzip() is None
        z.extractall(d)
        report = collect(Path(d)/'Ada-small-replay')
    print(json.dumps(report, sort_keys=True, indent=2))
