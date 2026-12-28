"""Read the original log by saved index. Make new runs for earlier changes."""
from pathlib import Path
import sys
from itertools import permutations
from copy import deepcopy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import deposit
from receiver import Recipient, ContactError, ends
from uses import device, use


def flow(w, u, d, mode):
    original, other = device(w,u,1,d), device(w,1-u,1,d)
    r = Recipient()
    for c in w:
        r.take(c)
    op = r.activity()
    trial = next(op)
    edited = []
    probes = []
    while True:
        change = mode == "other"
        if trial == w[0]+w[2]:
            change |= mode == "all_gz" or (mode == "first_gz" and not probes)
            probes.append(len(r.log))
        if change:
            edited.append(len(r.log))
        value = (other if change else original).reply(trial)
        try:
            trial = op.send(value)
        except ContactError as err:
            state = {"detected":str(err)}
            break
        except StopIteration as finish:
            state = finish.value
            break
    return dict(mode=mode, result=state, log=r.log, indices=probes,
                delivered_from_other=edited)


def main():
    preparation = []
    for perm in permutations('ghz'):
        w = ''.join(perm)
        for d in (0,1):
            pair = [{mode: flow(w, u, d, mode) for mode in
                    ("ordinary","first_gz","all_gz","other","restore")} for u in (0,1)]
            for i in (0,1):
                row = pair[i]
                base = row['ordinary']
                assert base['log'] == row['restore']['log']
                assert base['result'] == row['restore']['result']
                assert row['other']['log'] == pair[1-i]['ordinary']['log']
                assert row['other']['result'] == pair[1-i]['ordinary']['result']
                assert base['indices'] and row['first_gz']['delivered_from_other'][0]==base['indices'][0]
                for mode, data in row.items():
                    cut = next((j for j,(l,r) in enumerate(zip(base['log'],data['log']))
                                if l[1] != r[1]),None)
                    if cut is not None:
                        data['changed_attempt'] = (cut, base['log'][cut][1], data['log'][cut][1])
                    if len(base['log']) != len(data['log']):
                        data['lengths'] = (len(base['log']), len(data['log']))
                assert row['other']['changed_attempt'][0] > base['indices'][0]
            preparation.append((w, d, pair))
    deposit('07-timing.jsonl.gz', preparation)
    tests = []
    for w, d, pair in preparation:
        ordinary = [p['ordinary'] for p in pair]
        for i, base in enumerate(ordinary):
            frozen = [ends(w, p['result']['forms'][0]) for p in ordinary]
            records = [p['log'] for p in ordinary]
            index = base['indices'][0]
            assert index == ordinary[1-i]['indices'][0]
            snapshot = records[i][index][2]
            results = {}
            for name, boundary, edit_log, edit_copy in [
                    ('unchanged',0,0,0),('stored end',1,0,0),('earlier receipt',0,1,0),
                    ('later copy',0,0,1),('restored',0,0,0)]:
                e = list(frozen[i])
                e[1] = frozen[i^boundary][1]
                log = list(records[i])
                log[index] = records[i^edit_log][index]
                a = use(w,e,log[index][2],d)
                b = use(w,e,snapshot^edit_copy,d)
                results[name] = (a['by_end'],a['by_bit'],b['by_bit'])
            assert results['unchanged'] == results['restored']
            assert len(set(tuple(s) for s in results['unchanged'])) == 1
            for j, name in enumerate(('stored end','earlier receipt','later copy')):
                actual = [u!=v for u,v in zip(results[name],results['unchanged'])]
                assert actual == [z == j for z in range(3)]
            tests.append((w,d,i,index,results))
    deposit('07-use.jsonl.gz', tests)


if __name__ == '__main__':
    main()
