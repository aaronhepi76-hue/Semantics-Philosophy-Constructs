"""For a fixed finite initial history, compare what must survive a loss.
The examiner constructs the possible continuation, never the receiver."""
from pathlib import Path
from itertools import combinations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import deposit
from partial import terms
from more import basic,letters,outside,match,overlap
from erase import residue

def wraps(x,y,k):
    assert len(x)>=len(y) and x!=y and k>len(x)+2
    c='b' if x.startswith('A') else 'a'
    z='B' if x.endswith('a') else 'A'
    left='a'*k+'b'+c
    right=z+'B'*k
    extra=left+x+right
    laws=basic+(extra,)
    assert overlap(laws) is None
    assert extra.count('a'*k)==1 and extra.find('a'*k,1)<0
    assert all(p not in extra for p in basic)
    return left,right,laws


def outside_checks():
    n=4
    all_old={w:match(w) for w in terms(letters,n)}
    choices=['']+[w for w in terms(letters,3) if residue(w,basic)==w]
    assert len(choices)==67
    planned=[]
    k=max(n,max(map(len,choices))+2)+1
    for y,x in combinations(choices,2):
        left,right,laws=wraps(x,y,k)
        assert len(laws[-1])>n
        assert (left+y+right).count('A')<k
        planned.append((x,y,left,right))
    deposit('20-history.json',all_old)
    deposit('20-before.jsonl.gz',planned)
    results=[]
    for x,y,l,r in planned:
        laws=basic+(l+x+r,)
        # One and the same channel for either possible earlier private act.
        assert all(outside(w,laws)==b for w,b in all_old.items())
        ports=[]
        insertions=0
        for w in (x,y):
            desired=outside(l+w+r,laws)
            assert outside(l+w+r,basic)==0
            ports.append(desired)
            for pair in basic:
                for j in range(len(w)+1):
                    original=w[:j]+pair+w[j:]
                    saved=residue(original,basic)
                    assert saved==w
                    assert outside(l+original+r,laws)==outside(l+saved+r,laws)==desired
                    insertions+=1
        assert ports==[1,0]
        results.append((ports,insertions))
    deposit('20-after.jsonl.gz',results)
    print(len(planned),'pairs',sum(cnt for _,cnt in results),'insertions',
          len(planned)*len(all_old),'old readings checked')


def retain(w):
    return residue(w,basic)


def send(previous,left,right):
    return left+previous+right


def trial():
    # Contacted cases. Both reappeared in the same external history.
    letters_old=list(terms(letters,4))
    log=[(w,match(w)) for w in letters_old]
    # Differences in selected ports leave no other trace in the lost control.
    old=['aB','bA','aaAB','bbAA']
    pick=[letters_old.index(w) for w in old]
    carry=[retain(log[i][0]) for i in pick]
    assert all(log[i][1]==0 for i in pick)
    assert carry==['aB','bA','aB','bA']
    deposit('20-carried.json',dict(source_order=log,private_indices=pick,carried=carry))
    l,r,laws=wraps('aB','bA',6)
    # Supply fixed surroundings only now. Enough remains to submit an act,
    # but in general not to know the value in advance.
    acts={}
    for key,kept in (('normal',carry),('first_reassigned',[carry[1]]+carry[1:]),
                     ('lost',[carry[0]]*4),('restored',carry)):
        acts[key]=[send(row,l,r) for row in kept]
    assert all(w not in letters_old for panel in acts.values() for w in panel)
    deposit('20-acts.json',acts)
    readings={name:[outside(w,laws) for w in panel] for name,panel in acts.items()}
    regular={name:[match(w) for w in panel] for name,panel in acts.items()}
    assert not any(sum(regular.values(),[]))
    assert readings['restored']==readings['normal']==[1,0,1,0]
    assert readings['first_reassigned']==[0,0,1,0]
    assert readings['lost']==[1]*4
    assert [outside(l+w+r,laws) for w in old]==readings['normal']
    deposit('20-ports.json',dict(unchanged=regular,extension=readings,surroundings=[l,r]))
    # A withdrawal. Old erasure promises need not carry between sources.
    w='aab'
    pair_rules=['aa','ab','ba','bb']
    left=residue(w,pair_rules)
    right=residue(w,pair_rules,True)
    assert {left,right}=={'a','b'}
    now=lambda u:int(set(u)=={'a'})
    cross=[(s,int(len(s)%2==0),now(s)) for s in (w,left,right)]
    assert cross[0][2]==0 and any(now(x)!=now(w) for x in (left,right))
    deposit('20-withdraw.json',cross)


if __name__=='__main__':
    outside_checks()
    trial()
