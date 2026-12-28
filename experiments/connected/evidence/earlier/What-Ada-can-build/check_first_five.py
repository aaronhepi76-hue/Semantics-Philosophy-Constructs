"""Read-only checks. This file imports no study program. It does not
claim to confer authorship on a function an outside examiner discovers."""
from itertools import product,combinations,permutations
from collections import Counter
from pathlib import Path
import json,gzip

if not __debug__:raise RuntimeError('Please run with assertions enabled')
DATA=Path(__file__).resolve().parent/'records'
BIT=(0,1)


def get(name):return json.loads((DATA/(name+'.json')).read_bytes())


def allrows(name):
    with gzip.open(DATA/(name+'.jsonl.gz')) as f:
        for row in f:yield json.loads(row)


def check_links():
    trials=get('01-prepared')
    ends=[trials[x]['series'][-1] for x in 'CD']
    assert all(ends[0][k]==ends[1][k] for k in ('views','memory','ordinary'))
    final=get('01-transfer')['runs']
    assert [final[k][-1]['event'][1][-1] for k in 'CD']==[1,-1]
    total=Counter()
    for (s,m,after),seq in zip(allrows('01-levels'),product('123',repeat=10),strict=True):
        assert s==''.join(seq)
        path=(0,1,2,3,2)
        by_place=[(p+3*j)%6 for p in path for j in BIT]
        a=all(s[i]==s[i%2] for i in range(10))
        b=all(s[i]==s[by_place.index(p)] for i,p in enumerate(by_place))
        assert a==('light' in m) and b==('place' in m)
        total['+'.join(m) or 'neither']+=1
    assert total==get('01-counts')['strengths']
    six=get('02-six')
    assert len({tuple(x) for x,y,z in six})==203
    for x,allowed,prev in six:
        assert prev==[max((k for k in range(i) if x[k]==v),default=None)
                      for i,v in enumerate(x)]
        all_cases=[p for p,_,_ in six if all(x[i]==x[j] or p[i]!=p[j]
                                      for i,j in combinations(range(6),2))]
        assert allowed==all_cases
    assert sum(len(y) for x,y,z in six)==2471
    assert len({tuple(t[1]) for t in allrows('02-variation')})==187
    print('01–02   Matched memory and transfer, 59049 sequences, 203 groupings.')


def check_partial():
    family=get('03-counts')['order']
    seen=0
    for s,code,pulses in allrows('03-table'):
        fits=set()
        pulse=set()
        # Direct parity constraints on each observed pair. Offsets relative
        # to the first channel enumerate both possible local conventions.
        facts=[(i,j,int(s[k+i])^int(s[k+j])) for k in (0,3,6)
               for i,j in combinations(range(3),2) if '.' not in s[k+i]+s[k+j]]
        for flip in ((0,i,j) for i,j in product(BIT,repeat=2)):
            violates=[(i,j) for i,j,a in facts if (flip[i]^flip[j])!=a]
            for ix,classes in enumerate(family):
                if any(classes[i]==classes[j] for i,j in violates):continue
                fits.add(ix)
                pulse.add(''.join(str(flip[i]) if f==classes[0] else '.'
                                  for i,f in enumerate(classes)))
        assert {i for i,ch in enumerate(code) if ch=='1'}==fits
        assert sorted(pulse)==pulses
        seen+=1
    assert seen==3**9
    for trip in get('03-delivery'):
        a,b=trip[:2]
        assert a['singles']==b['singles']
        assert a['linked'] and not b['linked']
    print('03      All 19683 incomplete records, all retained pulse possibilities.')


def moving():
    count=parts=0
    for route,actual,signs in allrows('04-routes'):
        p=[0,1]
        for a,b in zip(route,route[1:]):
            if abs(a-b)==2:p.reverse()
        assert p==actual and signs==[1-2*k for k in p]
        parts+=len(route)-1
        count+=1
    assert get('05-online')['counts']==dict(paths=count,prefixes=parts)
    count=changed=0
    for shifts,seed,retained,reread in allrows('05-prefixes'):
        bit=sum((x%4 in (1,2)) for x in shifts)%2
        assert retained==[2]*3+[2-bit]*6
        count+=1
        changed+=bool(reread)
    assert count==2048 and changed==896
    print('04–05   3276 journeys, 18045 prefixes and 2048 continuous cases.')


if __name__=='__main__':
    check_links()
    check_partial()
    moving()
