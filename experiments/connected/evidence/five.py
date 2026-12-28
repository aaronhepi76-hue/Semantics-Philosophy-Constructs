"""Examiner's complete finite family for K=2. No access from more.py."""
import sys
from pathlib import Path
from itertools import product
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import deposit
from partial import terms
from more import basic, letters, match
from erase import residue

contacts=['aAaAbB','AaAabB','Bb','aB','bA']
target=(1,0,0,0,0)


def powers(items):
    for mask in product((0,1),repeat=len(items)):
        yield tuple(x for x,b in zip(items,mask) if b)


def candidates(summary):
    for singles in powers(letters):
        left=[x for x in letters if x not in singles]
        for pairs in powers([''.join(t) for t in product(left,repeat=2)]):
            summary['examined']+=1
            edges=set(pairs)
            cols={x:tuple((x+y in edges,y+x in edges) for y in left) for x in left}
            if any(cols[x]!=cols[z] for x,y in pairs for t,z in pairs if y==t):
                continue
            summary['valid']+=1
            yield singles+pairs


def value(w,stock,bit):
    return bit^int(bool(residue(w,stock)))


def enumerate_all():
    summary=Counter()
    groups=Counter()
    settings=[]
    outcomes=[]
    for stock in candidates(summary):
        for bit in (0,1):
            replies=tuple(value(w,stock,bit) for w in contacts)
            first_five=[''.join(map(str,replies)),stock,bit]
            groups[replies]+=1
            settings.append(first_five)
            if replies==target:
                outcomes.append((stock,bit))
    assert summary['examined']==67689
    assert len(outcomes)==1 and set(outcomes[0][0])==set(basic) and outcomes[0][1]==1
    cuts=[]
    for subset in powers(range(5)):
        n=sum(count for vec,count in groups.items() if all(vec[i]==target[i] for i in subset))
        cuts.append((subset,n))
        if len(subset)!=5:
            assert n>1
    deposit('17-family.jsonl.gz',settings)
    sample=['abBaAbBA','aabBAA','baAB','abAB','aA'*21,'b'*57+'a'*21+'A'*21+'B'*57]
    predictions=[(w,value(w,*outcomes[0])) for w in sample]
    assert all(w not in contacts for w in sample)
    outcome=dict(stats=summary,contacts=contacts,bits=target,cuts=cuts,
                 matches=outcomes,prepared=predictions)
    deposit('17-before.json',outcome)
    print(summary, [(i,n) for i,n in cuts if len(i)>=4])
    actual=[(w,match(w)) for w in sample]
    assert actual==predictions
    deposit('17-after.json',actual)


def rivals():
    names=['aB','bA','Aa','Bb']
    ext=Counter()
    for w in terms(letters,7):
        bit=match(w)
        assert value(w,basic,1)==bit
        vec=[value(w,basic+(p,),1) for p in names]
        assert (all(vec) if bit else sum(vec)<2)
        assert all(value(w,basic+(p,),1)==v for p,v in zip(names,vec))
        ext[('accepted' if bit else names[vec.index(1)] if any(vec) else 'all reject')]+=1
    chosen={p:[value(w,basic+(p,),1) for w in contacts] for p in names}
    assert [match(w) for w in contacts]==list(target)
    deposit('17-rivals.json',dict(categories=ext,selected=chosen))
    print(ext)


if __name__=='__main__':
    enumerate_all()
    rivals()
