"""The original field on only 13 and 15, then the proposed changes in permissions."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from itertools import product
from collections import Counter
from bench import emit
from blocks import (one, begin, repeat, scaled, numbers, counts, twelve, who,
                    F, G)


# Replacements have no access to the field. The first is used before every field
# operation, the second receives one ordinary picture per step.
FIRST = {
    'initial':   {'13':(1,'ordinary'), '15':(0,'protected')},
    'ordinary':  {'13':(1,'ordinary'), '15':(0,'lost')},
    'protected': {'13':(1,'protected'), '15':(0,'protected')},
    'lost':      {'13':(0,'lost'),      '15':(0,'lost')}
}


def finite(mode, pic, age=None):
    # With an absolute age the initial choice is supplied by the first instant.
    use = 'initial' if age == 0 else mode
    return FIRST[use][pic]


def growing(memory,pic):
    waiting,n = memory
    if not waiting:
        if pic == '13':
            return 0,(False,n+1)
        return int(n==0),(True,max(0,n-1))
    return int(n==0),(True,max(0,n-1))


def response(mode, word):
    bits = ''
    for pic in word:
        p,mode = finite(mode,pic)
        bits += str(p)
    return bits


def minimal():
    from itertools import combinations
    witnesses = {}
    for f,g in combinations(FIRST,2):
        for size in range(1,4):
            word = next((w for w in product(('13','15'),repeat=size)
                         if response(f,w) != response(g,w)), None)
            if word:
                break
        assert word
        witnesses[f+' / '+g] = [' '.join(word), response(f,word), response(g,word)]
    return witnesses


def verify(s, p, t, z, earlier):
    a,b = numbers(s,t)
    first = int(p=='13' and a>=0)
    second = int(b>2*first)
    block = one(s,p)
    assert twelve(block.cue,'2') == (F(32,5)+2*z if p=='13' else -F(52,5)-2*z)
    assert scaled(block.cue,'o') == (4+2*z if p=='13' else -2*z)
    assert who(block.sent) == ('258o' if p=='13' else '58')
    if p=='13':
        assert twelve(block.sent,'4')>0
    assert block.pulses()==(first,second)
    assert scaled(block.sent,'j') == (4*(a+1) if p=='13' else 2*(a-t-14))
    assert scaled(block.group,'j') == 4*(b-2*first)
    assert numbers(block.end,t+1) == (a+first+second-1,b+1-2*first+second)
    prev = counts(s,t)
    raw = counts(block.end,t+1)
    assert raw == (prev[0]+first, prev[1]+second)
    history = earlier+str(first)+str(second)
    return block.end,history


def complete(depth=10):
    modes, levels = {'initial'}, []
    histories = [(begin(),0,'initial','ordinary',(False,0),'')]
    for t in range(depth):
        new,seen,classes = [],{},Counter()
        for s,z,first,external,memory,stream in histories:
            for p in ('13','15'):
                a,b = finite(first,p)
                x,y = finite(external,p,age=t)
                c,m = growing(memory,p)
                state,h = verify(s,p,t,z,stream)
                assert x==a and y==b and h[-2:]==str(a)+str(c)
                modes.add(b)
                total = z+int(p=='13')
                key = (h,total)
                assert seen.setdefault(key,state)==state
                new.append((state,total,b,y,m,h))
                classes[b] += 1
        if t==1:
            assert set(classes) == {'ordinary','protected','lost'}
        levels.append([t+1,len(new),len({s for s,*_ in new}),len(seen),dict(classes)])
        histories = new
    assert modes==set(FIRST)
    return levels


def unequal_futures(h):
    opening = begin()
    ages,states = [],set()
    for n in range(h,2*h):
        s = repeat(opening, '13', n)
        assert counts(s,n)==(n,0)
        s = one(s,'15').end
        s = repeat(s,'13',2*h-1-n)
        assert counts(s,2*h)==(n,0)
        states.add(s)
        arrivals = []
        for j in range(1,2*h+1):
            now = one(s,'13')
            first,second = now.pulses()
            assert not first
            if second:
                arrivals.append(j)
            s = now.end
        assert arrivals==list(range(2*n+1-2*h,2*h+1))
        ages.append(arrivals[0])
    assert len(states)==len(set(ages))==h
    return {'past_length':2*h,'future_length':2*h,'states':len(states),
            'first_positive_future_blocks':ages}


def terminal(n):
    a = repeat(begin(),'13',n)
    x,y = one(a,'13',low4=True), one(a,'13',late=True)
    assert x.pulses()==y.pulses()==(1,0) and x.end==y.end
    alt = one(a,'15')
    assert alt.pulses()==(0,0)
    lost,regular = x.end, alt.end
    changes,prev = [],None
    for t in range(n+1,3*n+7):
        records = []
        for s,single in [(lost,False),(regular,True)]:
            probe = one(s,'37')
            assert twelve(probe.cue,'2') == F(32,5)-2*t-2*single
            assert who(probe.sent)=='58o'
            d = scaled(probe.sent,'j')
            assert d == 18+3*n-2*t+3*max(0,t-2*n)
            records.append(probe.pulses()[0])
        assert records[0]==records[1]
        if records[0] != prev:
            changes.append([t,records[0]])
            prev=records[0]
        x,y = one(lost,'13'),one(regular,'13')
        assert x.pulses()==y.pulses() and not y.pulses()[0]
        lost,regular = x.end,y.end
    assert changes == ([[n+1,1]] + ([[(19+3*n)//2,0],[3*n-17,1]] if n>=18 else []))
    return changes


def modified_g(total, n):
    which = ['256789j']*(total-n)+[G]*n
    result = None
    for order in (which,which[::-1]):
        s = begin()
        for name in order:
            block=one(s,'13',group=name)
            assert block.pulses()==(1,0)
            s=block.end
        drop = one(s,'13',low4=True)
        assert drop.pulses()==(1,0)
        s=drop.end
        if result is None:
            result=s
        else:
            assert result==s
    a,b = numbers(result,total+1)
    assert a==-1 and b==2-total
    corrected = b+total-n
    s=result
    for j in range(n):
        z=one(s,'13')
        assert scaled(z.group,'j')==4*(corrected+j)
        assert z.pulses()==(0,int(j==n-1))
        s=z.end
    return [total,n,b,corrected,j+1]


if __name__=='__main__':
    emit({'finite_table':FIRST,'shortest_separating_pictures':minimal(),
          'through_ten_columns':['blocks','words','complete field states',
                                 'paired pulse histories with picture counts','first response modes'],
          'through_ten':complete(),
          'one_15_at_equal_age':[unequal_futures(h) for h in (2,3,10,50,100)],
          'terminal_37_after_low_4_and_after_15':{n:terminal(n) for n in (17,18,19,30)},
          'changed_G_columns':['intact blocks','original G pairs','b at boundary',
                               'effective b','first positive future block'],
          'changed_G':[modified_g(T,n) for T in (3,6,8,20,50) for n in range(2,T+1)]})
