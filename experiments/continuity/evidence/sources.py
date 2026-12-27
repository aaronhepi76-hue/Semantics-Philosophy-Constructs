"""The external sources are independently editable and unavailable as
identifiers to the recipient. World and delivery settings vary separately."""
from pathlib import Path
from itertools import product
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from first import digest
from twice import BASE,run
import paired
plan=digest('Before-changing-a-source.txt')
assert plan=='59ef19c4de6394776d8277538f691d497b4939d13c75bf2ac06436649e2f9242'
# At each stage the two supplies are programmed to give the same
# unaltered reading at a pitch in every outside arrangement.
LEVELS=({0:3,3:1},{1:1,2:3},{0:2,3:2})


def generator(track,control,edit):
    """An external process at one pitch in each stage, with its own control."""
    result=[]
    for when,where in enumerate(track):
        x=LEVELS[when][where]
        values=[x,x]
        if edit and edit[0]==control and edit[1]==when:
            values[edit[2]]=1 if x==2 else 2
        result.append((where,tuple(values)))
    return result


def deliver(route,first_to_end,back,edit=None):
    other=tuple(3-i for i in route)
    sources=(generator(route,0,edit),generator(other,1,edit))
    data=[dict(pairs) for pairs in zip(*sources)]
    closures=(0,3,first_to_end,3-first_to_end)
    arrivals=((1,1),(1,2),(2,3),(2,0))
    message=[(i,data[0][i]) for i in (0,3)]
    for stop,(stage,at) in zip(closures,arrivals):
        message.append((stop,(0,0)))
        message.append((at,data[stage][at]))
    return [(q,i,xs[q]) for i,xs in message for q in ((1,0) if back else (0,1))]


def play(messages):
    state=paired.blank(4)
    history=[]
    for signal in messages:
        state=paired.change(state,signal)
        history.append(state)
    return history


def effect(left,right):
    x,y=left[-1][0][1],right[-1][0][1]
    return [(i,q) for q in range(2) for i in range(4) if x[q][i]!=y[q][i]]


def test(first,back):
    references=deliver((0,1,3),first,back)
    baseline=play(references)
    assert baseline[-1]==run(BASE,(first,3-first),back=back,record=True)[1]
    rows=[]
    for middle,last in product((1,2),(3,0)):
        track=(0,middle,last)
        assert references==deliver(track,first,back)
        assert play(deliver(track,first,back))==baseline
        effects=[]
        for k,q in product((0,1),repeat=2):
            change=[]
            for t in range(3):
                altered=deliver(track,first,back,(k,t,q))
                differences=[(x,y) for x,y in zip(references,altered) if x!=y]
                assert len(differences)==1 and differences[0][0][:2]==(q,track[t] if k==0 else 3-track[t])
                seen=effect(baseline,play(altered))
                assert len(seen)==1 and seen[0][1]==q
                change.append(seen[0][0])
            target=track[2] if k==0 else 3-track[2]
            effects.append(dict(control=k,quality=q,reached=change,expected=target,
                                ends_agree=change[0]==change[2],
                                all_agree=all(i==target for i in change)))
        assert all(r['all_agree'] for r in effects)==(middle==1 and last==(3 if first==1 else 0))
        rows.append(dict(source_from_low=track,effects=effects))
    assert sum(all(r['ends_agree'] for r in x['effects']) for x in rows)==2
    assert sum(all(r['all_agree'] for r in x['effects']) for x in rows)==1
    return dict(earlier_departure=first,reverse_local=back,common_input=references,
                common_registration=baseline[-1],cases=rows)


def main():
    data=[test(first,back) for first,back in product((1,2),(False,True))]
    assert data[0]['cases']==data[1]['cases'] and data[2]['cases']==data[3]['cases']
    assert data[0]['common_registration']==data[2]['common_registration']
    print(json.dumps(dict(plan=plan,runs=data),indent=1,sort_keys=True))
if __name__=='__main__':
    main()
