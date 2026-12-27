"""Examination of the two receivers with the old strengths.
A separate mathematical comparison admits the extra level 5/2."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product,combinations,permutations
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from first import digest,FIRST,SECOND
import balance as other
import serial
from deliveries import INITIAL,FINISH,CHANGES,SEPARATE,COMBINED
from receiving import blank,step,receive,contrast,add,EMPTY

plan=digest('Before-a-finer-distinction.txt')
assert plan=='b4f242fd1a7bcef0b8c9f6eb968afb2cda0d7f5357113a5649cca5314ae3e273'
assert digest('receiving.py')=='827632639810541f46e4e8f92556c236b42b4d41d0d426cb09160fa300e63043'
assert digest('serial.py')=='d53eee06801a19e1fdc77916408e61a2defffaa59bd738c76ec2dd5627329908'
HALF=F(5,2)

def reduced(q):
    n,s=q
    assert n<=s<=3*n
    return s-2*n,s>n,s<3*n

def map_single(state):
    a,q=state
    return tuple(map(reduced,a)),reduced(q)

def equations(limit):
    amounts=tuple((n,s) for n in range(limit+1) for s in range(n,3*n+1))
    for a in amounts:
        for b in amounts:
            assert reduced(add([a,b]))==other.combine(reduced(a),reduced(b))
        for x in range(4):
            view,new=receive((a,),(x,))
            assert (view[0],reduced(new[0]))==other.one(reduced(a),x)
    return amounts


def parallel(course):
    original=blank(len(course[0]))
    compact=other.empty(len(course[0]))
    for row in course:
        u,original=step(original,row)
        v,compact=other.simultaneously(compact,row)
        assert u==v and tuple(map(reduced,original))==compact
    return compact


def following(course,width=4):
    ordinary=serial.start(width)
    compact=(other.empty(width),other.OFF)
    for i,x in course:
        u,ordinary=serial.arrive(ordinary,i,x)
        v,compact=other.individually(compact,i,x)
        assert u==v and map_single(ordinary)==compact
    return ordinary,compact


def continue_in_step(a,b,tag,depth):
    if depth==0:
        return 0
    visits=0
    for i,x in product(range(4),range(4)):
        r,aa=serial.arrive(a,i,x)
        s,bb=serial.arrive(b,i,x)
        t,cc=other.individually(tag,i,x)
        assert r==s==t and map_single(aa)==map_single(bb)==cc
        visits+=1+continue_in_step(aa,bb,cc,depth-1)
    return visits


def proof_test(p,q):
    # A common suffix for two distinct, continuously active memories.
    # Same definitions of comparison and addition as in receiving.py.
    assert p!=q
    if EMPTY in (p,q):
        return (2,)
    if reduced(p)[1:]!=reduced(q)[1:]:
        x=1 if reduced(p)[1]!=reduced(q)[1] else 3
        return (x,)
    if reduced(p)[0]!=reduced(q)[0]:
        d=reduced(p)[0]
        return (1 if d>0 else 3,)*abs(d)+(2,)
    # Original input excludes this comparison. Only the final step
    # uses the enlarged set of admissible levels.
    d=2*p[1]-5*p[0]
    return (2 if d>0 else 3,)*abs(d)+(HALF,)


def different_continuations(amounts):
    counts={'old':0,'requires finer':0}
    for p,q in combinations(amounts,2):
        suffix=proof_test(p,q)
        needed=reduced(p)==reduced(q)
        assert needed==(HALF in suffix)
        a,b=p,q
        for x in suffix:
            pa,pnext=receive((a,),(x,))
            pb,qnext=receive((b,),(x,))
            if needed and x!=HALF:
                assert pa==pb
            a,b=pnext[0],qnext[0]
        assert pa!=pb
        counts['requires finer' if needed else 'old']+=1
    return counts


def main():
    amounts=equations(8)
    cov=different_continuations(amounts)
    final=[]
    for changes in (SEPARATE,COMBINED):
        full,compact=following(INITIAL+changes+FINISH)
        final.append((full,compact))
    (a,red),(b,also)=final
    assert red==also and a!=b
    futures=continue_in_step(a,b,red,4)
    assert futures==sum(16**i for i in range(1,5))
    advanced=[receive((s[0][2],),(HALF,))[0][0] for s in (a,b)]
    assert advanced==['above','equal']
    for order in permutations(CHANGES):
        following(INITIAL+order+FINISH)
    for path in [FIRST,SECOND]:
        parallel(path)
    nr=nseq=0
    for rows in product(tuple(product(range(4),repeat=2)),repeat=4):
        parallel(rows)
        nr+=1
    for course in product(tuple(product(range(2),range(4))),repeat=5):
        following(course,2)
        nseq+=1
    equal=json.loads((Path(__file__).resolve().parent/'equal.json').read_text())['named']
    targets=[x['original'][-1]['after'] for x in equal.values()]
    assert all(m==targets[0] for m in targets)
    assert len({receive((tuple(m[2]),),(HALF,))[0] for m in targets})==1
    print(json.dumps(dict(plan=plan,at_last_two=final,common_futures=futures,
                          extra_level={'at':'higher','strength':'5/2','now':advanced},
                          amounts=len(amounts),pair_tests=cov,all_two_contact_courses=
                          {'steps4':nr,'arrivals5':nseq},identical_in_equal_check=True),
                     indent=1,sort_keys=True))
if __name__=='__main__':
    main()
