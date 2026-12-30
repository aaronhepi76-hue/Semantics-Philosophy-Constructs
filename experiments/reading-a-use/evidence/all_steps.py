"""Reconcile every displayed state and the two complete four-site history sets."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter
from bench import active, d, emit, entries, exclude, give, label
from agreement import read
from consequence import panel, visible
from destination import build
from schedule import J, count, prefix, short, State, mask


def q2(s):
    values=[2*e for e in entries(s)]
    assert all(v.denominator==1 for v in values)
    return list(map(int,values))


def check(record):
    original=prefix(2,panel(2,record['x'],record['P']))
    assert q2(original)==record['start']['q2']
    assert visible(label(original))==record['start']['pulses']
    for key in ['intact','single']:
        state=original
        for item,step in zip(record[key],build(2).contacts,strict=True):
            high,mid,tag=step
            before=state
            assert visible(label(state))==item['previous']
            if key=='single' and item['n']==record['cut']:
                assert tag==record['part'] and mid=='S' and active(state,'A')
                state=State(state.pulses & ~mask(4,'A'),state.loads)
            if mid:
                assert 2*d(state,mid)==item['input2']
                assert visible(exclude(label(state),mid))==item['seen']
            else:
                assert item['input2'] is None
            state=give(state,high,mid)
            assert visible(label(state))==item['pulses']
            assert q2(state)==item['q2']
            assert [t-s for t,s in zip(q2(state),q2(before))]==item['gain2']
            assert 2*d(state,J,'S')==item['jS2']


def main():
    record=read('tiny')
    for example in record['examples']:
        check(example)
    history=record['coverage']['histories']
    site={k:set() for k in history}
    for k in (1,2,3):
        for steps,s in short(2,k):
            if count(s,J):
                continue
            code=str(int(count(s)>0))+str(int(d(s,'S','A')>0))
            word=' '.join(visible(u or '-')+'/'+visible(v or '-') for u,v in steps)
            site[code].add(word)
    assert all(len(history[a])==len(site[a]) and set(history[a])==site[a] for a in site)
    totals=Counter()
    for i in read('destination')['short']:
        totals.update(i['cuts'])
    assert totals=={p:len(history[c]) for p,c in zip(['I','II','III','IV'],['01','11','10','00'])}
    return dict(agreed_rows=sum(len(e['intact'])+len(e['single']) for e in record['examples']),
                histories={k:len(s) for k,s in sorted(site.items())},cuts=dict(totals))


if __name__=='__main__':
    emit(main())
