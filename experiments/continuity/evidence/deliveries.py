"""The examiner determines schedules. The receiver sees one contact at a time."""
from itertools import product, permutations
from pathlib import Path
from collections import defaultdict, Counter
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from first import digest
from serial import start, arrive

plan=digest('Before-separate-arrivals.txt')
assert plan=='1e7dbb397fd6f879019b8879827808ab5dfd21e521088083a942a709732cbab0'
assert digest('serial.py')=='d53eee06801a19e1fdc77916408e61a2defffaa59bd738c76ec2dd5627329908'
assert digest('receiving.py')=='827632639810541f46e4e8f92556c236b42b4d41d0d426cb09160fa300e63043'
INITIAL=((0,1),(0,1),(3,2))
SILENCE_LOW=(0,0)
SILENCE_HIGH=(3,0)
LOWER=(1,3)
HIGHER=(2,3)
CHANGES=(SILENCE_LOW,SILENCE_HIGH,LOWER,HIGHER)
FINISH=((1,2),(2,2))
SEPARATE=(SILENCE_LOW,LOWER,SILENCE_HIGH,HIGHER)
COMBINED=(SILENCE_LOW,SILENCE_HIGH,LOWER,HIGHER)


def walk(deliveries):
    state=start(4)
    rows=[]
    for place,strength in deliveries:
        seen,state=arrive(state,place,strength)
        rows.append(dict(contact=place,strength=strength,notice=seen,after=state))
    return rows


def where(log,steps):
    # Vary only one earlier contribution. Read influence on the totals
    # available at each live place and in the common store.
    deliveries=[(r['contact'],r['strength']) for r in log]
    locations=[]
    for k in steps:
        original,amount=deliveries[k]
        assert amount<3
        c=deliveries.copy()
        c[k]=(original,amount+1)
        left=log[-1]['after']
        right=walk(c)[-1]['after']
        diff=[(x[0]-y[0],x[1]-y[1]) for x,y in zip(right[0]+(right[1],),left[0]+(left[1],))]
        assert all(x==0 and y in (0,1) for x,y in diff)
        assert sum(y for x,y in diff)==1
        locations.append(('lowest','lower','higher','highest','waiting')[diff.index((0,1))])
    return locations


def ordinary(order,finish=FINISH):
    course=INITIAL+order+finish
    log=walk(course)
    perplace=tuple(tuple(x for j,x in course if j==i) for i in range(4))
    assert perplace==((1,1,0),(3,2),(3,2),(2,0))
    spots=where(log,(0,1,2))
    assert spots[0]==spots[1]
    distinct={spots[0],spots[2]}=={'lower','higher'}
    ending=dict((r['contact'],r['notice']) for r in log[-2:])
    shape=' '.join('start' if power else 'end' for place,power in order)
    assert distinct==(shape=='end start end start')
    return dict(order=order,shape=shape,low_to=spots[0],high_to=spots[2],
                separate=distinct,ending=(ending[1],ending[2]),trace=log)


def following(left,right):
    visited=0
    examples=[]
    for length in range(1,5):
        for sequence in product((1,2,3),repeat=length):
            for channel in (1,2):
                a,b=left,right
                ra,rb=[],[]
                for u in sequence:
                    v,a=arrive(a,channel,u)
                    w,b=arrive(b,channel,u)
                    ra.append(v);rb.append(w)
                visited+=1
                if ra!=rb:examples.append(dict(further=sequence,contact=channel,left=ra,right=rb))
    return dict(checked=visited,distinctions=examples)


def main():
    cases=[]
    counts=Counter()
    for sequence in permutations(CHANGES):
        standard=ordinary(sequence)
        reverse=ordinary(sequence,FINISH[::-1])
        assert standard['ending']==reverse['ending']
        assert standard['trace'][-1]['after']==reverse['trace'][-1]['after']
        cases.append(standard)
        counts[(standard['shape'],standard['separate'],standard['ending'])]+=1
    assert len(cases)==24
    assert sum(row['separate'] for row in cases)==4
    a,b=ordinary(SEPARATE),ordinary(COMBINED)
    assert a['ending']==b['ending']==('above','below')
    future=following(a['trace'][-1]['after'],b['trace'][-1]['after'])
    print(json.dumps(dict(plan=plan,all_orders=cases,common_end=FINISH,
                     summary=[dict(shape=k[0],separate=k[1],ending=k[2],orders=v)
                              for k,v in sorted(counts.items())],following=future),
                     indent=1,sort_keys=True))

if __name__=='__main__':
    main()
