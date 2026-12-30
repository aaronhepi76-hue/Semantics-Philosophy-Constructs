"""Run the original four sites from blank. The added operation is a gap.

Every new state is formed by the same implementation used before. A gap
multiplies the existing loads, in their original units, by a rational and
retains the previous pulses. All gap placement and withholding is external.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from functools import lru_cache
from typing import NamedTuple
from activity import INITIAL, WORDS, READS, contact
from bench import F, State, blank, d, emit, exclude, label, q


ORDER = 'AB','AC','AS','BC','BS','CS'
REACHED = ('AB','A','B','')
P,Q,H,T = F(1,5), F(3,10), F(1,2), F(10,21)
ONE = F(1)
L,V = F(9,10), Q/(1-F(9,10)*(Q-P))
W = Q/(1-V*(Q-P))


def placed(s=H,t=T):
    return (P,Q,s,t),(Q,P,t,s)


CASES = {
    'strict':placed(),
    'minimum':placed(ONE,F(10,11)),
    'two_three':((P,ONE,ONE,F(3,4)),(Q,F(2,3),F(3,4),ONE)),
    'not_permanent':((P,L,V,W,Q),(Q,L,P,V,W)),
    'not_equal':((P,Q,F(5,9)),(Q,P,F(5,9))),
    'plus':placed(t=T+F(1,10000)),
    'minus':placed(t=T-F(1,10000)),
    'late':((ONE,ONE,F(1,3),F(3,4),F(9,10)),)*2,
    'no_cross':((ONE,)*4,)*2,
    'integer_zero':tuple(tuple(H**i for i in times) for times in (
        (3,0,0,0,0,1,1,0,0,0),(3,1,0,0,0,0,0,0,1,0))),
}
CONTINUATION = (ONE,ONE,F(4,5),ONE,H,ONE,ONE,F(1,4),ONE,ONE)


def gap(state,c):
    assert 0 < c <= 1
    return State(state.pulses,tuple(tuple(v*F(c) for v in row) for row in state.loads))


def table(s):
    return tuple(q(s,*e) for e in ORDER)


def start(s):
    return d(s,'B','C'),d(s,'B','A'),d(s,'A','C')


@lru_cache(maxsize=16)
def origin(received):
    s = blank(4)
    frames = []
    for i,w in enumerate(INITIAL['same'],1):
        cut = ('S',exclude('AB',received)) if i==5 else None
        f = contact(s,w,cut)
        frames.append(f)
        if i==5:
            control = contact(s,'S'+('?' + received if received else ''))
            assert f.actual==control.actual
        s = f.after
    return tuple(frames)


class Row(NamedTuple):
    frames: tuple
    state: State

    def pulses(self):
        return tuple(label(f.actual) for f in self.frames)

    def inputs(self):
        return tuple(self.frames[i-1].values[j] for i,j in READS['same'])

    def bits(self):
        return tuple(int(self.frames[i-1].reply(j)) for i,j in READS['same'])


def round_from(s,c,change):
    actions = list(WORDS['same'])
    if change:
        assert change in (6,9) and actions[change-1]=='SAB'
        actions[change-1]='AB'
    frames=[]
    for w in actions:
        f=contact(s,w)
        frames.append(f)
        s=f.after
    return Row(tuple(frames),gap(s,c))


def run(received,factors,change=6):
    s = origin(received)[-1].after
    rounds=[]
    for j,c in enumerate(factors,1):
        r=round_from(s,c,change if j==1 else None)
        rounds.append(r)
        s=r.state
    return rounds


def word(rows,j):
    return ''.join(str(r.bits()[j]) for r in rows)


def joint(prefix,change=6,extension=CONTINUATION):
    n=len(prefix)
    factors=prefix+extension
    track={r:run(r,factors,change) for r in REACHED}
    for r,rows in track.items():
        for j,(row,c) in enumerate(zip(rows,factors),1):
            assert row.frames[1].arrival=={'B':'C'}
            assert row.frames[3].arrival=={'A':'C'}
            assert row.frames[7].arrival=={'B':'A'}
            assert row.bits()[1]==('A' in r)
            assert label(row.state)=='AC'
            if j==1 and change==6:
                assert row.inputs()[2]=={'AB':-1,'A':-3*H,'B':H,'':-3*H}[r]
                target={'AB':(-3*H,-3*H,3*H),'A':(-H,-2,3*H),
                        'B':(-H,1,-H),'':(-H,-2,-H)}[r]
                assert start(row.state)==tuple(y*c for y in target)
                if r=='AB':
                    assert table(row.state)==tuple(c*v for v in (5*H,3*H,2,5*H,1,1))
                continue
            if j>1:
                x,z,a=start(rows[j-2].state)
                b,u,g=row.bits()
                assert row.inputs()==(x,a,z+b+H)
                assert start(row.state)==(c*(x-2*b+g),c*(z+b+g),c*(a+u))
                gain=(1,1,1+u,1+b,1+g,0)
                previous=table(rows[j-2].state)
                assert table(row.state)==tuple((v+d)*c for v,d in zip(previous,gain))
    # With B's original receipt absent, A can still change its own
    # responses. Neither original receipt has to be blocked twice.
    assert [word(track['A'],j) for j in (0,2)]==[word(track[''],j) for j in (0,2)]
    return track


def projection(s):
    return {i+j:d(s,i,j) for i in 'SABC' for j in 'SABC' if i!=j}


def pulse_pattern(rows):
    return tuple(r.pulses() for r in rows)


def reached(rows):
    return {'b':word(rows,0),'u':word(rows,1),'g':word(rows,2)}


def act(a,who):
    return next((i for i,t in enumerate(a[who],1) if t=='1'),None)


def comparison(name):
    U,V=CASES[name]
    n=len(U)
    first,second=[joint(wait) for wait in (U,V)]
    a,b=first['AB'],second['AB']
    assert pulse_pattern(a)==pulse_pattern(b)
    assert len(U)==len(V)
    same=a[n-1].state==b[n-1].state
    assert same==(name not in ('not_equal','plus','minus'))
    if same:
        assert [row.state for row in a[n:]]==[row.state for row in b[n:]]
    sides=[]
    for seq,all_runs in zip((U,V),(first,second)):
        details={}
        for r,rows in all_runs.items():
            # All conditional input numbers from the start of the
            # transition onward. No strictness claim for the original cut.
            ties=[(j,t) for j,row in enumerate(rows,1)
                  for t,x in zip((2,4,8),row.inputs()) if x==0]
            if name not in ('late',):
                assert not ties
            s=rows[n-1].state
            details[r or 'neither']=dict(reached(rows),at_boundary=table(s),
                signs=start(s),zeros=ties,first_g=act(reached(rows),'g'))
        before=all_runs['AB']
        after=all_runs['A']
        changed=lambda i: ''.join(str(x.bits()[i]^y.bits()[i])
                                  for x,y in zip(before,after))
        sides.append(dict(retained=seq,received=details,b_effect=changed(0),
                          g_effect=changed(2),pulses=pulse_pattern(before[:n])))
    if name in ('strict','minimum','two_three','plus','minus','not_equal'):
        assert sides[0]['b_effect']=='1'+'0'*(len(a)-1)
        assert sides[1]['b_effect']=='10'+'1'*(len(a)-2)
        assert sides[0]['g_effect']=='0'*len(a)
        assert sides[1]['g_effect']=='01'+'0'*(len(a)-2)
    if name=='strict':
        assert [s['received']['A']['signs'][0] for s in sides]==[F(127,420),-F(113,420)]
    if name=='not_permanent':
        # My first extra assertion expected 1011 here. Round 4 has no
        # early pulse on either copy. Only g differs in rounds 2 and 3.
        assert sides[1]['b_effect']=='101'+'0'*(len(a)-3)
        assert sides[1]['g_effect']=='011'+'0'*(len(a)-3)
    return dict(name=name,states_equal=same,sides=sides)


def independently():
    from physical import physical
    counts={m:0 for m in ('6','9','None')}
    cases=tuple(row for pair in CASES.values() for row in pair)
    tests=cases+((ONE,H,H,F(2,3)),(H,ONE,F(2,3),H),
                 (F(9,10),)+CASES['strict'][0],(F(9,10),)+CASES['strict'][1])
    for seq in tests:
        for change in (6,9,None):
            tail=(ONE,F(1,7),F(1,6))
            results=joint(seq,change,tail)
            for rx,rows in results.items():
                expected=physical(rx,seq+tail,change)
                assert len(rows)==len(expected)
                for row,ref in zip(rows,expected):
                    assert (row.pulses(),table(row.state),row.inputs())==ref
                    counts[str(change)]+=1
    return dict(rounds=counts,preparation=INITIAL['same'],ordinary=WORDS['same'],
                factor_lists=len(tests),common_extension=tail)


def other_use():
    # Follow-up. Replace the start of the fifth round on fresh copies.
    result=[]
    for waits in CASES['strict']:
        values=[]
        for rx in ('AB','A'):
            s=run(rx,waits)[-1].state
            initial=d(s,'B','A')
            for word in ('BC','AB','?B'):
                frame=contact(s,word)
                s=frame.after
            assert frame.values['B']==initial-1
            values.append(frame.values['B'])
        result.append(values)
    assert result==[[F(1,420),-F(1,210)],[F(1,420),F(22,105)]]
    return dict(word=['BC','AB','?B'],order=['intact','blocked_at_B'],inputs=result)


if __name__=='__main__':
    result=[comparison(n) for n in CASES]
    emit(dict(order=ORDER,controls=independently(),continuation=CONTINUATION,
              comparisons=result,other_use=other_use()))
