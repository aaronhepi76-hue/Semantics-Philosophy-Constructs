"""Predict the first loss of alternation. Compare against the original field.

Step numbers start at 1. A dash is a dark opportunity. The field receives
only the contacts in the film.
"""
from collections import Counter
from itertools import product, islice, cycle, chain
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from alternate import prepared
from ring import signal, contact, on, drive, scale


def turns(n,word,start='B',dark_counts=False):
    """Both next drives times 3D, in A B order, conditional on no loss yet."""
    totals = [0,0]
    marks = [[0]*n for _ in (0,1)]
    base = 2*n,n+2
    D = n+7
    sender = 'AB'.index(start)
    for k,x in enumerate(word,1):
        h,g = 1-sender,sender
        if x is not None:
            totals[h] += 1
            marks[h][x] += 1
            z = [3*(s+v) for s,v in zip(base,totals)]
            z[g] *= 2
            z[0] -= D*(4+3*marks[0][x])
            z[1] -= D*(3+3*marks[1][x])
        else:
            z = [0,0]
            if dark_counts:
                totals[h] += 1
            z[g] = 3*(base[g]+totals[g])
        yield k,h,z
        sender = h


def mask(z):
    return ''.join(s for s,v in zip('AB',z) if v>0) or '-'


def finite(n,word,start='B',dark_counts=False):
    # Last picture has no successor.
    for k,h,z in turns(n,word[:-1],start,dark_counts):
        if z[h] > 0 or z[1-h] <= 0:
            return k+1,mask(z)
    return None


def repeat(n,period,start='B',pre=(),skip_entry=False,double=True):
    """First incorrect set on pre + period forever, or no such set.

    At each phase, solve two integer inequalities for the earliest
    number of whole periods that would cause a departure.
    """
    assert period
    if double and len(period)%2:
        period *= 2
    D = n+7
    per = [Counter(),Counter()]
    for j,x in enumerate(period,len(pre)):
        if x is not None:
            per[(j+int(start=='A'))%2][x] += 1
    failures = []
    for k,h,z in turns(n,pre+period,start):
        g = 1-h
        if k<=len(pre):
            if not (skip_entry and k==len(pre)) and (z[h]>0 or z[g]<=0):
                return k+1,mask(z)
            continue
        x = period[k-1-len(pre)]
        if x is None:
            continue
        drift = [3*((1 if i==h else 2)*per[i].total()-D*per[i][x]) for i in (0,1)]
        lapse = []
        if z[h]>0 or z[g]<=0:
            lapse.append(0)
        if drift[h]>0:
            lapse.append(max(0,1+(-z[h])//drift[h]))
        if drift[g]<0:
            lapse.append(max(0,(z[g]-drift[g]-1)//(-drift[g])))
        if lapse:
            j = min(lapse)
            out = mask([v+j*d for v,d in zip(z,drift)])
            assert out != 'AB'[g]
            failures.append((k+1+j*len(period),out))
    return min(failures,default=None)


def activate(n,start):
    return contact(prepared(n),('AB'.index(start)+n,))


def update(n,s,x):
    return contact(s, () if x is None else (x,), (n,n+1))


def fired(n,s):
    return ''.join(name for i,name in enumerate('AB',n) if s.pulses >> i & 1) or '-'


def observe(n,word,start='B'):
    s = activate(n,start)
    h = 1-'AB'.index(start)
    for k,x in enumerate(word,1):
        s = update(n,s,x)
        name = fired(n,s)
        if name != 'AB'[h]:
            return k,name
        h = 1-h
    return None


def complete(n,word,start='B'):
    s = activate(n,start)
    out = []
    for x in word:
        s = update(n,s,x)
        out.append(fired(n,s))
    return out


def exhaustive(n,length):
    counts=Counter()
    inputs = (None,)+tuple(range(n))
    def visit(s,w,start,first):
        for x in inputs:
            v = w+(x,)
            actual = first
            if actual is None:
                z = update(n,s,x)
                name = fired(n,z)
                intended = 'AB'[(int(start=='A')+len(w))%2]
                if name != intended:
                    actual = (len(v),name)
                else:
                    k,h,drives = list(turns(n,v,start))[-1]
                    for i,val in enumerate(drives,n):
                        assert val * scale(n+8) == 3 * drive(z,i)
                    counts['signed_drives'] += 2
            # A failed prefix needs no later transitions for a first failure.
            predicted = finite(n,v,start)
            assert predicted == actual, (v,start,predicted,actual)
            counts['finite_words'] += 1
            counts['losses'] += int(actual is not None)
            if len(v)<length:
                visit(z if actual is None else None,v,start,actual)
    for start in 'AB':
        visit(activate(n,start),(),start,None)
    assert counts['finite_words'] == 2*sum((n+1)**k for k in range(1,length+1))
    return dict(n=n,length=length,**counts)


def periodic(n,periods,preludes):
    counts=Counter()
    late=Counter()
    for p,pre,start in product(periods,preludes,'AB'):
        t=repeat(n,p,start,pre)
        length=len(pre)+6*len(p)
        if t:
            length=max(length,t[0])
        w=tuple(islice(chain(pre,cycle(p)),length))
        actual=observe(n,w,start)
        assert t==actual,(n,p,pre,start,t,actual)
        counts['repeating_words']+=1
        counts['predicted_forever']+=int(t is None)
        counts['observed_first_loss']+=int(t is not None)
        if t and t[0] > len(pre)+(2 if len(p)%2 else 1)*len(p)+1:
            late[t[1]]+=1
        # Permute arbitrary visual labels, not just rotations.
        def switch(v):
            return tuple(2 if a==1 else 1 if a==2 else a for a in v)
        assert complete(n,w,start)==complete(n,switch(w),start)
    return dict(n=n,late_losses=dict(sorted(late.items())),**counts)


def boundaries():
    assert repeat(5,(1,2),pre=(0,0)) == (3,'-')
    assert repeat(5,(1,2),pre=(3,0)) is None
    assert repeat(5,(1,2),pre=(0,0),skip_entry=True) is None
    for a in (0,3):
        t=repeat(5,(1,2),pre=(a,0))
        assert observe(5,(a,0)+(1,2)*6) == t
    assert finite(5,(0,0)) is None and finite(5,(0,0,None)) == (3,'-')
    assert observe(5,(0,0)) is None and observe(5,(0,0,None)) == (3,'-')
    assert repeat(5,(0,))==(3,'-') and repeat(5,(0,),double=False) is None
    w=(None,None,0,0,None)
    assert observe(8,w)==finite(8,w)==(5,'-') and finite(8,w,dark_counts=True) is None
    p=(0,0,2,1,2,1,2,1,2,1)
    assert repeat(9,p)==observe(9,p*2)==(12,'-')
    assert list(turns(9,p+(0,)))[-1][2][1] == 0

    w=(0,1)*17+(0,0,None)
    assert finite(5,w)==observe(5,w)==(37,'B')
    assert list(turns(5,w[:-1]))[-1][2] == [-528,3]
    m=[]
    for r,x in product((17,18),(1,2)):
        w=(0,1)*r+(x,3)
        z=list(turns(5,w[:-1]))[-1][2]
        assert z==[3*(r-17),3*(2+2*r-12*r*(x==1))]
        assert finite(5,w)==observe(5,w)
        assert complete(5,w)[-1]==complete(5,w[:-1]+(None,))[-1]==mask(z)
        m.append(dict(r=r,x=x,drives_times_D=[v//3 for v in z],response=mask(z)))
    assert {p['response'] for p in m} == {'A','B','AB','-'}
    return dict(four_cases=m,only_B_repeats_at=37,period_entry_loss=3,
                delayed_B_tie=12,wrong_single_period_misses=3,
                dark_as_lit_misses=5,missing_entry_misses=3)


def larger():
    result=Counter()
    for n in range(5,103):
        for p in ((None,), (0,1), (0,None)):
            assert repeat(n,p) is None and observe(n,p*8) is None
        assert repeat(n,(0,)) == observe(n,(0,)*5) == (3 if n<=8 else 4,'-')
        s=activate(n,'B')
        assert fired(n,update(n,contact(s),0))=='-'
        for x in (0,1,1,2):
            s=update(n,s,x)
        assert fired(n,s)=='-' and on(s)==(2,)
        assert 3*(n+7)*signal(s,n) == 2*n-22 and (n+7)*signal(s,n+1) == -4
        if n<=11:
            assert all(fired(n,update(n,s,x))=='-' for x in (None,)+tuple(range(n)))
        else:
            for _ in range(4):
                s=update(n,s,None)
                assert fired(n,s)=='A'
                s=update(n,s,None)
                assert fired(n,s)=='B'
        for r in ((n+49)//3-1,(n+49)//3):
            w=(0,1)*r+(2,3)
            expected=(len(w),'AB') if 3*(r+1)>n+49 else None
            assert observe(n,w)==finite(n,w)==expected
            result['departures']+=1
        period=tuple(range(n))
        t=repeat(n,period)
        ok=n<=98 if n%2==0 else 11<=n<=23
        assert (t is None) == ok
        assert observe(n,period*4)==t
        result['circuits']+=1
        result['predicted_forever']+=ok
        result['finite_loss']+=not ok
    return result


def repeat_examples():
    # Compare the separate helper-row examples using the complete field.
    rows=[]
    for n,r,darks in ((9,4,0),(25,14,0),(102,53,0),(102,53,2),(102,54,0)):
        period=(0,0)+(2,1)*r+(None,)*darks
        first=repeat(n,period)
        reached=observe(n,period*100)
        assert reached==first
        rows.append(dict(n=n,pairs=r,dark=darks,period=len(period),loss=first))
    assert [row['loss'] for row in rows]==[(12,'-'),(332,'-'),(10694,'-'),(10892,'-'),None]
    for r,t in ((11,None),(12,(182,'AB'))):
        p=(0,1)*r+(2,1)
        assert repeat(5,p)==t==observe(5,p*16)
    return rows


def run():
    words=[exhaustive(n,k) for n,k in ((5,6),(6,5),(7,5))]
    periods=[p for k in range(1,5) for p in product((None,0,1,2),repeat=k)]
    periodic_words=[periodic(n,periods,[(),(0,),(0,0),(3,0)]) for n in (5,9,13)]
    return dict(boundaries=boundaries(),words=words,periods=periodic_words,
                sizes_5_through_102=larger(),shared_position=repeat_examples())


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
