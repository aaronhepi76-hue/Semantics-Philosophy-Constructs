"""Two named receipts within a recurring activity, with one possible loss.
The physical steps are evaluated first. The recurrence never decides a pulse.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contacts import State, blank, F, on, label, q, send, d, run, emit, twin

VALUES=(F(1,4),F(49,100),F(1,2),F(51,100),F(3,4),F(1))
COUNT=44
WRITE=('3',('', '1'),('3','2'))
NO_WRITE=('3',('', '1'),('','2'))


def x(s):
    return q(s,1,2)-q(s,1,3)


def y(s):
    return q(s,2,3)-q(s,1,2)


def prepared(c,case):
    history=('12',)*2+('23',)*4+('' if case=='A' else '13',)*4+('',c)
    s=twin(blank(3),history)
    assert x(s)==(2 if case=='A' else -2)*c and y(s)==2*c and not s.pulses
    return s


def receipt(s,write,action='keep'):
    z=send(s,'3')
    pulse=send(z,'','1')
    assert d(z,1)==x(z)/2 and on(pulse,1)==int(x(z)>0) and pulse.loads==s.loads
    offered=on(pulse,1)
    if action in ('supply','empty'):
        pulse=send(z,'1' if action=='supply' else '')
    elif action in ('repeat','hide'):
        pulse=send(pulse,'1' if action=='repeat' else '')
    arrival=on(pulse,1)
    assert pulse.loads==z.loads and d(pulse,2)==arrival*y(z)/2
    yes=write and action not in ('drop','restore')
    out=send(pulse,'3' if yes else '','2')
    bit=on(out,2)
    assert bit==int(d(pulse,2)>0)
    assert q(out,2,3)==q(s,2,3)+int(yes)*bit
    result=out
    if action=='undo':
        # Examiner deletion after a response with 3 present.
        assert write
        result=State(out.pulses,s.loads)
    if action=='restore':
        # Reinstate only the increase left out by dropping high 3.
        assert write
        loads=send(pulse,'3','2').loads
        result=State(out.pulses,loads)
    assert x(result)==x(s)
    gain=q(result,2,3)-q(s,2,3)
    return result,(offered,arrival,y(z),d(pulse,2),bit,int(gain),label(out))


def block(s,write=True,early='keep',late='keep'):
    before=s
    z,a=receipt(s,write,early)
    for pair in ('12','13')*(2 if write else 1):
        z=send(z,pair)
    study=z
    z,b=receipt(z,write,late)
    out=send(z,'23')
    assert x(out)==x(before)==x(study)
    assert y(out)==y(before)+a[5]+b[5]-int(write)
    assert b[2]==a[2]+a[5]-(2 if write else 1)
    return out,(a,b),study


def natural(c,case):
    s=prepared(c,case)
    a=b=s
    field=[]
    controls=[]
    native=[]
    matches=0
    for k in range(1,COUNT+1):
        start=2*c+(k-1)*(int(c>F(1,2)) if case=='A' else -1)
        assert y(a)==start and y(b)==2*c
        out,p,j=block(a)
        other,r,l=block(b,False)
        assert p[0][2]==start and p[1][2]==start-2+int(case=='A')
        assert r[0][2]==2*c and r[1][2]==2*c-1
        views=[(v[0],v[4]) for v in p]
        assert views==[(v[0],v[4]) for v in r]
        assert views==([(1,1),(1,int(c>F(1,2)))] if case=='A' else [(0,0)]*2)
        assert p[0][-1]!=r[0][-1] and p[1][-1]!=r[1][-1]
        a1=receipt(j,True,'supply')[1]
        b1=receipt(l,False,'supply')[1]
        matches+=int(a1[4]!=b1[4])
        for v,wrote in ((j,True),(l,False)):
            assert receipt(v,wrote,'empty')[1][4]==0
            assert receipt(v,wrote,'repeat')[1][3:]==receipt(v,wrote,'supply')[1][3:]
            assert receipt(v,wrote,'hide')[1][4]==0
        if k in (1,2,COUNT):
            field.append([k,*p])
            controls.append([k,*r])
            native.append([k,a1[2],a1[4],b1[2],b1[4]])
        a,b=out,other
    for test,word in [(a,WRITE+('12','13')*2+WRITE+('23',)),
                      (b,NO_WRITE+('12','13')+NO_WRITE+('23',))]:
        base=run(blank(3),('12',)*2+('23',)*4+('' if case=='A' else '13',)*4+('',))
        assert twin(base,(c,)+word*COUNT)==test
    return {'ordinary':field,'control':controls,'supplied_second_arrival':native,
            'blocks_with_different_effect_of_the_supplied_arrival':matches}


def interrupt(c,k):
    state=prepared(c,'A')
    for _ in range(k-1):
        state=block(state)[0]
    ref=block(state)
    dropped=block(state,early='drop')
    undo=block(state,early='undo')
    restored=block(state,early='restore')
    assert dropped[0]==undo[0] and dropped[2]==undo[2]
    assert restored[0]==ref[0] and restored[2]==ref[2]
    yes=ref[1][0]
    no=dropped[1][0]
    assert no[4]==yes[4]==1 and yes[5]-no[5]==1
    assert undo[1][0][-1]==yes[-1] and no[-1]!=yes[-1]
    # The second receipt has the same actual sender. Require that bit explicitly.
    assert block(state,late='supply')[0]==ref[0]
    assert block(state,early='drop',late='supply')[0]==dropped[0]
    assert y(dropped[2])==y(ref[2])-1
    base,altered=ref[0],dropped[0]
    present=[z[1][1][4] for z in (ref,dropped)]
    if k==1:
        assert present==[int(c>F(1,2)),0] and y(altered)==2*c-1
    else:
        assert present==[int(c>F(1,2))]*2
    sample=[]
    for t in range(1,COUNT+1):
        before=y(altered)
        base,u,_=block(base)
        altered,v,_=block(altered)
        assert y(altered)==before-1+int(before>0)+int(before>1)
        a=tuple(r[4] for r in u)
        b=tuple(r[4] for r in v)
        assert a==(1,int(c>F(1,2)))
        if c<=F(1,2):
            assert b==(0,0)
        elif k==1:
            assert b==(1,0)
        else:
            assert b==a
        if t in (1,COUNT):
            sample.append([t,before,a,b])
    return [k,y(state),y(ref[2]),y(dropped[2]),*present,sample]


def quiet():
    s=run(blank(3),['12','12','3'])
    values=[]
    for c in VALUES:
        g=run(s,[c])
        assert g.pulses==s.pulses
        actual=[d(z,1) for z in [g,send(g),send(g,'3'),send(g,'13')]]
        assert actual==[c,0,c,c-F(1,2)]
        values.append([c,actual])
    return values


if __name__=='__main__':
    emit({'receipt':['actual sender','arrival','y','input to 2','pulse at 2',
                     'new unit retained at 23','actual mask before examiner edits'],
          'blocks':COUNT,'supplied_order':['block','native y','pulse','control y','control pulse'],
          'sequences':{str(c):{case:natural(c,case) for case in 'AB'} for c in VALUES},
          'omission_columns':['block','entering y','intact second y','altered second y',
                              'intact second bit','altered second bit',
                              'later [distance, altered starting y, ordinary pair, altered pair]'],
          'omissions_in_A':{str(c):[interrupt(c,k) for k in (1,2,12)] for c in VALUES},
          'mask_order':['wait only','clear','singleton 3','pair 13'],
          'mask_inputs':quiet()})
