"""A separate little vocabulary. The old Reader is a recipient of proposed tests.
Only a distinction from its own rows can issue. Do not give it the actual order."""
from pathlib import Path
from hashlib import sha256
from itertools import product,permutations,combinations
from collections import defaultdict
import sys,json
home=Path(__file__).resolve().parent
sys.path[:0]=[str(home/'earlier/filing'),str(home/'earlier')]
from machine.questions import Reader
from machine.path import ask
from sense import Receptor,PulseFile
if not __debug__:raise RuntimeError('Keep assertions enabled')
plan=sha256((home/'Before-the-symbols.txt').read_bytes()).hexdigest()
assert plan=='fb0d9751c988cb261f536e674caf251c3d9d81a4e61eef1c9178c198f9deb23a'
names='PMY'
orders=[''.join(w) for w in permutations(names)]
subset=orders[:2]
words=[''.join(x) for x in product('01',repeat=3)]
old='011'
def canonical(pair):
    return ''.join(i for i in names if i in pair)
def run(order,w):
    events=[]
    for pair in combinations(order,2):
        x,y=pair
        equal=w[names.index(x)]==w[names.index(y)]
        events.append((canonical(pair),int(equal)))
        if not equal:break
    return events
def answer(k,what):
    seq=run(k,old)
    assert seq[-1][1]==0
    if what=='first':return seq[0][0]
    if what=='settled':return seq[-1][0]
    raise ValueError(what)
def truth(record):
    return tuple(v for pair,v in record)
def second(seq):
    channel=Receptor('instant',period=2)
    assert channel.step(9) is None
    b=channel.step(9 if len(seq)>1 else 0)
    assert b==int(len(seq)>1)
    return b
def enable(seq,i):
    record=PulseFile(1)
    # Three fixed opportunities. Fill unused positions with a low.
    for j in range(3):
        high=j<len(seq) and i in seq[j][0]
        record.step(9 if high else 0)
    return record.copyout()
def observation(field,k,u,now):
    # An answer about the old occasion uses k. A later query uses now.
    if field=='middle':return u
    if field=='old trace':return truth(run(k,old))
    if field=='later trace':return truth(run(now,old))
    if field in ('given','mirror'):
        middle=u if field=='given' else 1-u
        return second(run(now,'0'+str(middle)+str(1-middle)))
    if field in words:return second(run(now,field))
    if field.startswith('old at '):return enable(run(k,old),field[-1])
    if field.startswith('copy at '):return enable(run(now,old),field[-1])
    raise ValueError(field)

def partition(rows):
    sets=defaultdict(list)
    for n,(_,signs) in enumerate(rows):sets[signs].append(n)
    return list(sets.values())
def experiment(title,family,fields,what='settled',can_change=False,reverse=False):
    world=[(k,u,x) for k in family for u in (0,1) for x in (family if can_change else [k])]
    # Enumerate alternatives once. No hidden row index is passed to Reader.
    rows=[(answer(k,what),tuple(observation(f,k,u,x) for f in fields)) for k,u,x in world]
    parts=partition(rows)
    possible=[sorted({rows[j][0] for j in g}) for g in parts]
    complete=all(len(y)==1 for y in possible)
    read=[]
    for index,actual in enumerate(world):
        r=Reader(rows)
        demand=r.consider()
        asked=[fields[i] for i in demand]
        trace=[]
        for i in (reversed(demand) if reverse else demand):
            if r.state!='waiting':break
            value=observation(fields[i],*actual)
            x=dict(field=fields[i],before=list(r.live),possible=sorted({rows[j][0] for j in r.live}),
                   anticipated=sorted({rows[j][1][i] for j in r.live}),received=value)
            r.answer({i:value})
            assert index in r.live
            x.update(after=list(r.live),action=r.action)
            trace.append(x)
        if complete:assert r.state=='settled' and r.action==rows[index][0]
        else:assert r.state=='open' and r.action is None
        read.append(dict(requested=asked,received=trace,state=r.state,issued=r.action))
    return dict(case=title,hidden_cases=world,question=what,fields=fields,table=rows,
              groups=parts,answers_by_group=possible,uniformly_possible=complete,
              recipients=read,reverse=reverse,may_change=can_change)
def comparison():
    groups={}
    for what in ['final','trace','second','sequence']:
        def visible(k,word):
            steps=run(k,word)
            if what=='final':return steps[-1][1]
            if what=='trace':return truth(steps)
            if what=='second':return second(steps)
            if what=='sequence':return tuple(steps)
        m=defaultdict(list)
        for k in orders:m[tuple(visible(k,w) for w in words)].append(k)
        groups[what]=list(m.values())
    rows=[]
    earlier=json.loads((home/'three.json').read_text())
    jobs=[r for r in earlier['tests'] if r['treatment']=='first' and r['source_row']==17]
    assert len(jobs)==6
    # The physical marks and actions below come from the earlier whole paper.
    from gzip import decompress
    pages=decompress((home/'earlier/filing/paired.jsonl.gz').read_bytes()).splitlines()
    packet=json.loads(pages[2])['days'][-1]['dialog'][0][0]
    writers={key:(tuple(v['terms']),tuple(v['properties'])) for key,v in zip('PXMY',packet['orders'])}
    for k in orders:
        tests={w:run(k,w) for w in words}
        assert all((v[-1][1]==1)==(len(set(w))==1) for w,v in tests.items())
        # Row 17 exposes its panel in the order P,Y,M.
        actual,=[r for r in jobs if k==''.join('PYM'[i] for i in r['order'])]
        cases=[(writers[q],('buy',1 if q=='P' else 17)) for q in answer(k,'settled')]
        _,_,alternatives=ask(cases,(1,3))
        field,=alternatives
        assert actual['first']==['look',list(field)]
        rows.append(dict(order=k,exercises=tests,first=answer(k,'first'),used=answer(k,'settled'),
                         hand=field[0],recorded=actual['first']))
    return groups,rows
def main():
    exp=[]
    def trial(*args,**kw):exp.append(experiment(*args,**kw))
    trial('symbol only',subset,['middle'])
    trial('activity only',subset,['old trace','given','mirror'])
    trial('together',subset,['middle','given'])
    trial('reply first',subset,['middle','given'],reverse=True)
    trial('known test',subset,['001'])
    trial('changed procedure',subset,['middle','given','old trace'],can_change=True)
    trial('literal tests for first pair',orders,words,'first')
    trial('literal tests for disagreement',orders,words)
    trial('both channels on six orders',orders,['middle','given','mirror','old trace'])
    trial('ordinary pair on six orders',orders,['middle','given','old trace'],'first')
    trial('direct contact across change',orders,words+['old trace'],can_change=True)
    for which in names:
        for earlier in (True,False):
            label=('old at ' if earlier else 'copy at ')+which
            for shift in (False,True):
                trial(label+(' with change' if shift else ''),orders,[label],can_change=shift)
    groups,rows=comparison()
    print(json.dumps(dict(plan=plan,by_information=groups,by_order=rows,experiments=exp),
          sort_keys=True,separators=(',',':')))
if __name__=='__main__':main()
