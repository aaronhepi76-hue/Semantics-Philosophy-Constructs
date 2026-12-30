"""A sender and m recipients, without a separate partner. Test all subsets."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collections import defaultdict
from bench import (F,actors,active,blank,emit,exclude,force,give,groups,d,
                   intercept,label,relative)


def ask(s,b):
    replies=[]
    sites=actors(s)[1:]
    for i in sites:
        s=give(give(s,i),'','S')
        replies.append(active(s,'S'))
    y=force(s,*(['SA']*b),'S')
    u=give(y,'','A')
    return ''.join(map(str,replies+[active(u,'A')])),d(y,'A')


def compare(m,kind):
    s=blank(m+1)
    sites=actors(s)[1:]
    b=m+2
    start=force(s,*([sites]*((m-1)*b)),'S')
    high='' if kind=='low' else 'S'
    records=defaultdict(list)
    reports=defaultdict(list)
    for g in groups(sites):
        s=give(start,high,g)
        control=intercept(start,high,sites,'S',exclude(sites,g))
        assert s==control
        if kind=='extra':
            s=give(s,'',sites)
        # Identical pulse set replaces the old one, adding no edge.
        t=give(s,'S')
        records[relative(t)].append(g)
        message,num=ask(t,b)
        reports[message].append(g)
        if kind=='extra':
            if len(g) in (0,m):
                assert message[:m]=='0'*m
                assert num==int(not g)
            else:
                assert message[:-1]==''.join(str(int(i not in g)) for i in sites)
                assert all(d(t,'S',i)==(1-F(m,len(g)) if i in g else 1)
                           for i in sites)
    assert len(records)==(2**m-{'low':m,'high':1,'extra':0}[kind])
    if kind=='extra':
        assert len(reports)==len(records)
    # Any equal relative tables with an equal mask give the same later answers.
    for group in records.values():
        assert any(set(group)<=set(v) for v in reports.values())
    return dict(recipients=sites,classes=len(records),collisions=[v for v in records.values() if len(v)>1],
                different_replies=len(reports),
                replies={g or '-':word for word,gs in reports.items() for g in gs} if m<=5 else {})


if __name__=='__main__':
    emit({m:{kind:compare(m,kind) for kind in ('low','high','extra')} for m in range(2,8)})
