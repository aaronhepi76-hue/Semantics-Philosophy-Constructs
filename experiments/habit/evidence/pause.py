"""Independent schedules for the new archive. Reuse the earlier reconstruction.

Only the ordinary openings reach the comparator. Contact positions are set
before the current marks are released. This file does not read the archive.
"""
import sys
from collections import Counter
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reconstruct import PLACES, Comparison, ContactBank
from timing import Deferred
from trials import output
from states import fields

L, R, C, D, E = 1, 2, 3, 4, 5
OFFERS = (0,1,None)
DELAYS = (0,1,2,3,4,5,6,12,30)
CELL = (E,L,2)


def written(values):
    return ''.join('.' if v is None else str(v) for v in values)


def panel(s):
    return {i:int(c) for i,c in enumerate(s) if c!='.'}


def first_rows(design):
    if design == 5:
        return [panel('0'+r+'0001') for r in '00000 01111 11111 00000 01111 11111 00000 01111'.split()]
    if design == 6:
        masks = (240,172,204,204,204,204,0,0,0,255)
        return [{j: (m >> i) & 1 for j,m in enumerate(masks)} for i in range(8)]
    raise ValueError(design)


def main_stream(d, pulse, cover, delay):
    """Table of exposures, using a silent leading contact at position zero."""
    openings = {0:C, 5:C, 11:C, 17:C, 22:R, 27:R, 32:C}
    shows = ['11.11']*10 + ['...11'] + ['.1.11']*5 + ['1..11']
    shows += ['.0.01']*5 + ['1.111']*5 + ['1.011']*5 + ['00.00']*4 + ['.0.00']
    frames = [panel('.'+s) for s in shows]
    frames[10+d][L] = 1
    if pulse is not None:
        frames[36][L] = pulse
    frames.extend({} for _ in range(delay))
    if cover is not None:
        openings[len(frames)] = cover
    frames.extend(panel('..100.') for _ in range(6))
    assert len(frames) == 43+delay
    return [(openings.get(t), frame) for t,frame in enumerate(frames)]


def busy_stream(d, captured, wait, unseen, now=None, tail=None):
    """The six-position experiment has a different history and initial table."""
    assert len(unseen)==4
    openings = {0:C, 6:C, 14:C, 24:C, 30:R, 35+wait:C}
    shows = ['011.11']*12 + ['....11','.1..11'] + ['0.1.11']*6
    shows += ['....11','.1..11','....11','.0..11'] + ['0.0.01']*6 + ['01.111']*5
    frames = list(map(panel,shows))
    assert len(frames) == 35
    frames[14+d][L] = 1
    if captured is None:
        del frames[34][E]
    else:
        frames[34][E] = captured
    frames.extend({} for _ in range(wait))
    for mark in (*unseen, now, tail):
        frame = panel('000.0.')
        if mark is not None:
            frame[E] = mark
        frames.append(frame)
    return [(openings.get(t), frame) for t,frame in enumerate(frames)]


def run(design, stream, *, mechanism=ContactBank, change=None, check=None, detail=False):
    worker = Comparison((0,1,2,3,4))
    worker.rows = first_rows(design)
    bank = mechanism(12,3,6,'sample')
    trail = []
    for t,(job,frame) in enumerate(stream):
        if change is not None:
            change(t,bank)
        if detail:
            ages = [t-bank.last[j] if j in bank.last and t-bank.last[j]<=12 else 0
                    for j in PLACES]
            before = {j:v[1] for j,v in bank.retained.items()}
        report = worker.prepare(job)
        event, terms = bank.prepare(t,report)
        selected = {k:frame[k] for k in event['strokes'] if k in frame}
        source, reply = bank.receive(t,event,selected)
        worker.register(report, reply)
        if check is not None:
            check(t,worker,bank)
        step = dict(event=event, t=t, source=source, weight=bank.weights[CELL])
        if detail:
            rows = worker.rows[8:] + ([worker.current] if worker.target is not None else [])
            pairs = sorted((*k,v) for k,v in bank.weights.items() if v)
            links = {i:[] for i in PLACES}
            for i,(time,bit,trace) in bank.retained.items():
                links[i] = [[a,b,c-1] for a,b,c in trace]
            step.update(
                book=[written(r.get(j) for j in range(6)) for r in rows],
                links=[list(pair) for pair in pairs],
                contrib=[list(pair) for pair in pairs if ages[pair[0]]==pair[2]],
                incoming=written(frame.get(i) for i in PLACES),
                prior=written(before.get(i) for i in PLACES), ages=ages,
                job=None if job is None else [job,1],
                store=written(bank.retained[i][1] if i in bank.retained else None for i in PLACES),
                life=[6-(t-bank.retained[i][0]) if i in bank.retained else 0 for i in PLACES],
                path=[links[j] for j in PLACES],
                returned=[[a,b,c-1] for a,b,c in bank.pending])
        trail.append(step)
    return trail


def moves(events):
    return [(e['move'],e['strokes'],e['request'],e['rails'],e['heard'],e['sampled']) for e in events]


def outcome(steps):
    selected = [s['event'] for s in steps[-6:]]
    jobs = [a['move'] for a in selected if a['move'] is not None]
    return dict(answers=[m['forecast'] for m in jobs],
                calls=[m['ask'] for m in jobs if m['ask'] is not None],
                decisions=[m['forecast'] for m in jobs if m['ask'] is None],
                heard=written(a['heard'] for a in selected),
                menus=[m['menu'] for m in jobs],
                moves=written(a['request'] for a in selected))


def key_result(res):
    if not res['decisions']:
        return 'no job'
    return 'open' if res['decisions'][0] is None else str(res['decisions'][0])


def compare_prefix():
    pair = [run(5, main_stream(d,1,E,1)[:36], detail=True) for d in (0,1)]
    reads = [[x for w in case for x in w['event']['sampled']] for case in pair]
    assert len(reads[0])==25 and reads[0]==reads[1]
    assert [t for t,(a,b) in enumerate(zip(*pair,strict=True))
            if a['event']['sampled']!=b['event']['sampled']]==[10,11]
    for a,b in zip(*pair,strict=True):
        for field in ('move','request','heard','rails','strokes'):
            assert a['event'][field] == b['event'][field]
        assert a['book']==b['book']
        def totals(rec):
            total = Counter()
            for j,i,lag,value in rec['links']:
                total[j,i]+=value
            return total
        assert totals(a) == totals(b)
    weights = [Counter({(s,d,t):v for s,d,t,v in case[-1]['links']}) for case in pair]
    a,b = weights
    diff = sorted(k for k in set(a)|set(b) if a[k]!=b[k])
    assert len(diff)==6 and CELL in diff
    return weights,diff


def exchanges():
    tables, different = compare_prefix()
    for d, pulse, mask in product((0,1),(0,1),range(64)):
        keys = [k for i,k in enumerate(different) if mask & (1<<i)]
        def exchange(t, bank):
            if t == 36:
                for k in keys:
                    bank.weights[k] = tables[1-d][k]
        case = run(5, main_stream(d,pulse,E,1), change=exchange)
        r = outcome(case)
        beats = [s['event'] for s in case[36:38]]
        assert (L in beats[0]['strokes']) == (bool(d) == (CELL in keys))
        yield dict(dup=d, pulse=pulse, mask=mask, swapped=[list(k) for k in keys],
                   force=[a['force'][L] for a in beats], strokes=[a['strokes'] for a in beats], **r)


def pause_rows():
    compare_prefix()
    for d,pulse,cover,wait in product((0,1), OFFERS,(E,L,None),DELAYS):
        stream = main_stream(d,pulse,cover,wait)
        record = run(5,stream)
        slow = run(5,stream,mechanism=Deferred)
        r = outcome(record)
        step = record[36]
        assert step['event']['request'] is None and step['event']['strokes']==([L] if not d else [])
        start = 37+wait
        if cover==E:
            sample = record[start]['source']
            assert sample == (36 if d==0 and pulse is not None and wait<5 else 32 if wait==0 else None)
            assert r['calls']==([L,C] if sample==36 and pulse==1 else [L,2,C])
        else:
            assert r['calls']==([] if cover is None else [2,C])
        assert step['weight']==3-d
        def view(a):
            return moves([r['event'] for r in a])
        yield dict(earlier=10+d, offer=written([pulse]), question={E:'E',L:'L',None:'none'}[cover],
                   wait=wait, motor=step['weight'], moved=int(L in step['event']['strokes']),
                   first_L_source=(record[start]['source'] if cover==E else None),
                   calls=''.join('GLRCDE'[i] for i in r['calls']), replies=r['heard'],
                   result=key_result(r), delayed_same=int(view(record)==view(slow)))


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    output(pause_rows())
