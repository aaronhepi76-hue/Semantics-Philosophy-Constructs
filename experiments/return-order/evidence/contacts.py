"""Matched receptions and interventions. Labels used only to choose and check controls."""
from fractions import Fraction as F
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from selection import film,build
from shift import bits,places,State,cut,clear,through,blocks_to_event


def steps(t,state,r=3,limit=70):
    return list(blocks_to_event(t,state,r,limit))


def visual(t,state):
    return places(t.visible(state))


def arrivals(t,state,j,receive):
    return t.amount(State(bits(t.ix[x] for x in receive),state.loads),t.V[j])


def reception(grid):
    t=build(16,grid)
    role,a,b=film(16)
    small,large=[steps(t,cut(t,a,b,k,False)) for k in (26,27)]
    assert len(small)==8 and len(large)==9
    j=t.ix['V3']
    early=small[7][1]
    pair=large[7][1]
    end=large[8][1]
    assert early.loads[j]==pair.loads[j]==end.loads[j]
    assert t.active(early)==t.active(end)=={'a','V2'}
    assert t.active(pair)=={'a','V2','V0'}
    reduced=t.visit(pair,(),t.V,omit=('V0','V3'))
    restored=t.visit(pair,(),t.V)
    assert restored==large[7][2]
    assert t.lit(reduced,'V3') and not t.lit(restored,'V3')
    assert t.lit(large[8][2],'V3') and t.lit(small[7][2],'V3')
    table={'earlier':t.amount(early,'V3'),'joint':t.amount(pair,'V3'),
           'sole':t.amount(end,'V3'),'without_o':arrivals(t,pair,3,['a','V2']),
           'without_u':arrivals(t,end,3,['a']),'without_a':arrivals(t,end,3,['V2']),
           'substitute':arrivals(t,end,3,['V0','a'])}
    assert table['earlier']==table['sole']==table['without_o']>0
    assert table['substitute']<0 and table['without_u']<=0<table['without_a']
    if not grid:
        assert table['joint']-table['sole']==-16-F(1,14)-F(8,135)
        assert table['sole']==4-F(1,7)-F(2,45)-F(1,27)
        assert table['without_u']==-F(1,45)
    return {k:str(v) for k,v in table.items()}

def partner(grid,k):
    t=build(16,grid)
    _,a,b=film(16)
    actual=cut(t,a,b,k,False)
    edited=t.change(actual,[('V0','V2',-k),('V0','L',k),('V2','L',k)])
    assert [sum(row) for row in actual.loads[:-1]]==[sum(row) for row in edited.loads[:-1]]
    p=steps(t,actual,2)
    q=steps(t,edited,2)
    assert [[z.pulses for z in line] for line in p]==[[z.pulses for z in line] for line in q]
    x=list(through(t,actual,3,8))
    y=list(through(t,edited,3,8))
    assert all(i[1].pulses==j[1].pulses for i,j in zip(x[:-1],y[:-1],strict=True))
    assert visual(t,x[-1][1])==[1]
    assert visual(t,y[-1][1])==([1] if k==234 else [1,2])
    original,changed=[t.amount(s[-1][0],'V2') for s in (x,y)]
    assert changed-original==k
    if not grid:
        assert changed==F(10*k-2341,135)
    return dict(k=k,visits_until_u=len(p)*2,untouched=str(original),moved=str(changed),
                before=visual(t,x[-1][1]),after=visual(t,y[-1][1]))

def pulse_controls(grid):
    t=build(16,grid)
    _,a,b=film(16)
    data=[]
    first=cut(t,a,b,0,False)
    for k in (0,1,24,26,27,235):
        state=cut(t,a,b,k,False)
        for length in (2,3):
            assert steps(t,state,length)==steps(t,clear(state),length)
        again=t.visit(state,(),t.V)
        stopped=t.visit(clear(state),(),t.V)
        assert again==cut(t,a,b,k+1,True)
        assert stopped==clear(state)
        extra=steps(t,again,2)
        same=steps(t,stopped,2)
        early,late=([t.visible(s).bit_count() for _,s,_ in q] for q in (same,extra))
        assert late[-1]==1 and early[-1]==int(k>0)
        assert steps(t,State(state.pulses,first.loads),2)==steps(t,first,2)
        assert t.visible(steps(t,first,2)[-1][1])==0
        if not grid and k==24:
            assert early==[15]*4+[14]*2+[1] and late==[15]*5+[14]*2+[1]
        data.append(dict(effective_k=k,cleared_before=early,intact=late))
    return data


def symmetry(grid):
    t=build(16,grid)
    _,a,b=film(16)
    receipts=[]
    for k in (1,26,27,235):
        actual=cut(t,a,b,k,True)
        clean=t.change(t.initial,[('V0','V2',k)])
        alone=State(actual.pulses,clean.loads)
        # Exchange the a-imprints using p (quiet throughout these blocks).
        shifted=t.change(actual,[('V0','a',-1),('V2','a',1),('V0','p',1),('V2','p',-1)])
        assert list(map(sum,actual.loads))==list(map(sum,shifted.loads))
        records=[]
        for state in (actual,alone,shifted):
            seq=steps(t,state,2)
            records.append(visual(t,seq[-1][1]))
        assert records==[[2],[],[0]]
        assert [s.pulses for _,s,_ in steps(t,t.change(shifted,[
            ('V0','a',1),('V2','a',-1),('V0','p',-1),('V2','p',1)]),2)]==[
                s.pulses for _,s,_ in steps(t,actual,2)]
        receipts.append(dict(k=k,ordinary_symmetrised_exchanged=records))
    return receipts

def ties(grid):
    t=build(25,grid)
    _,a,b=film(25)
    seq=steps(t,cut(t,a,b,35,False))
    assert [t.visible(line[1]).bit_count() for line in seq]==10*[24]+[1]
    for j in [0,3]:
        assert arrivals(t,seq[9][1],j,['a'])==0
    assert arrivals(t,seq[10][1],2,['a'])==0
    return 'o and x tie after 10, u after 11'


def results():
    return [dict(rounded=grid,delivery=reception(grid),partner=[partner(grid,k) for k in (234,235)],
                 clearing=pulse_controls(grid),removal=symmetry(grid),tie=ties(grid))
            for grid in (False,True)]


if __name__=='__main__':
    print(json.dumps(results(),indent=2,sort_keys=True))
