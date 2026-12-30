"""Exchange P and Q around the decisive B use. Follow what can still change at A."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bench import (F,active,d,delta,emit,force,give,intercept,q,
                   total,totals,transplant)
from four import prepare,EFFECT,WHO,U,P,Q,apply,application,mixed
BALANCE=('AB',)*3+('AS',)*2+('BS',)*2+('ABC',)


def after_read(case,order,how='actual',low=False):
    state=prepare(case,low=low)[0]
    earlier,h=mixed(state,True,'ABB',EFFECT[case])
    f,g=(P,Q) if order=='P' else (Q,P)
    s=force(earlier,*f)
    assert all(b-a==1 for a,b in zip(totals(earlier),totals(s)))
    t,r=application(s,'B',how=how)
    u,_=apply(t,U['B'][1:])
    z=force(u,*g,'AB')
    # If only the decision is available, the ordinary consequence differs
    # from keeping the pulse and swapping its increases. Compare both.
    info=[totals(s),q(s,'B','S'),r,delta(s,t),d(z,'A','S'),d(z,'B','S')]
    return z,info


def extra(s,blocked=False):
    z=force(s,*BALANCE)
    for i in 'AB':
        assert d(z,i,'S')==d(s,i,'S')
        assert total(z,i)==total(s,i)+6
    assert q(z,'A','B')==q(s,'A','B')+F(7,2)
    arrival=give(z,'B')
    out=intercept(arrival,'SC','A','B','A' if blocked else '')
    assert d(arrival,'A')==total(z,'A')-3*q(z,'A','B')
    gain=q(out,'A','C')-q(z,'A','C')
    assert gain==F(active(out,'A'),2)
    return out,[total(z,'A'),q(z,'A','B'),d(arrival,'A'),active(out,'A'),gain]


def swap(s,other):
    # A response on B increasing either AC or the three pairs in ABC.
    differences=delta(s,other)
    assert set(differences)=={'AB','AC','BC'}
    original=extra(s)[1]
    alternative=extra(other)[1]
    entries={}
    for name in ('AB AC BC','AB AC','BC','AB','AC'):
        changed=transplant(s,other,name.split())
        report=extra(changed)[1]
        if 'AB AC' in name:
            assert original[0]==report[0] and report==alternative
        if name=='BC':
            assert report==original
        entries[name]=report
    return entries


def compare(case):
    native={}
    ends={}
    result={}
    for order in 'PQ':
        s,pre=after_read(case,order)
        assert after_read(case,order,low=True)==(s,pre)
        a,b=pre[2]
        assert b==(a>0)
        assert b==int(order=='Q' or 'B' in EFFECT[case])
        w,off=extra(s,True)
        z,later=extra(s)
        assert off[3:]==[0,0]
        assert extra(s)[0]==z
        # After the extra use the A condition should persist.
        effect=('A' if 'A' in EFFECT[case] else '')+('B' if b else '')
        check,h=mixed(z,True,'AB'*20,effect)
        controls={}
        for action in ('force','low','block','replace'):
            y,p=after_read(case,order,action)
            _,response=extra(y)
            assert (y==s)==(b==int(action=='force'))
            controls[action]=[p[2][1],response]
            ends[order,action]=y
        assert ends[order,'replace']==ends[order,'block']==ends[order,'low']
        result[order]=[pre,later,h[:2],h[-2:],controls]
        native[order]=s
    for action in ('force','low','block','replace'):
        assert ends['P',action]==ends['Q',action]
    row=lambda name:result[name][0]
    assert row('P')[0]==row('Q')[0] and row('P')[1]-row('Q')[1]==1
    assert row('P')[2][0]+3==row('Q')[2][0]
    if 'B' in EFFECT[case]:
        assert native['P']==native['Q']
    else:
        assert native['P']!=native['Q']
        assert totals(native['P'])[1]==totals(native['Q'])[1]
        result['exchange_to_P']=swap(native['Q'],native['P'])
        result['exchange_to_Q']=swap(native['P'],native['Q'])
    return result


def report():
    cases={case:compare(case) for case in EFFECT}
    def pair(case):
        return [cases[case][z][1] for z in 'PQ']
    assert pair('without')==[[22,7,1,1,F(1,2)],[22,F(15,2),F(-1,2),0,0]]
    assert pair('no-B')==[[24,F(15,2),F(3,2),1,F(1,2)],[24,8,0,0,0]]
    assert pair('drop-B')[0]==[24,8,0,0,0]
    for case,arrived in WHO.items():
        assert [v[3] for v in pair(case)]==[int('B' not in arrived),0]
    return cases


if __name__=='__main__':
    emit(dict(read='numerator then pulse',columns=['decisive','extra','first later AB','last of 20 AB','intervention at B'],
              decisive=['totals SABC','BS','B read','changes','ending A on S','ending B on S'],
              extra=['A total','AB','A on B numerator','A pulse','AC increase'],
              controls='B pulse under intervention then extra read',
              cases=report()))
