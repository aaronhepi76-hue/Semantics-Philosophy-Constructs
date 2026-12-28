"""More letters under the same removal law. Use 1 as the designated bit.
Every prediction in the stream is computed before the corresponding call."""
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import deposit
from partial import terms, GAP
from erase import residue

letters='abAB'
extra='aaaBBB'
basic=('aA','bB')


def outside(w,laws):
    # Single-pass stack. Tests of the two-type language also use match().
    stack=''
    for x in w:
        stack+=x
        for p in laws:
            if stack.endswith(p):
                stack=stack[:-len(p)]
                break
    return int(not stack)


def match(w):
    stack=[]
    for t in w:
        if t in 'ab':
            stack.append(t)
        elif not stack or stack.pop()!=t.lower():
            return 0
    return int(not stack)


def overlap(laws):
    for u,v in product(laws,repeat=2):
        if u!=v and u in v:
            return (u,v)
        for i in range(1,min(len(u),len(v))):
            if u[-i:]==v[:i]:
                return (u,v)
    return None


def predict(w,pieces):
    return int(not residue(w,pieces))


class Provisional:
    def __init__(self):
        self.stock=[]
        self.log={}

    def hear(self,w,bit):
        assert w not in self.log
        self.log[w]=bit
        if predict(w,self.stock)!=bit:
            if bit==1:
                self.stock.append(w)
            else:
                raise ValueError('contradiction to erasure grant')

    def use(self,w,k=None):
        # k is an examiner's explicit additional grant, if any.
        # A gap means this procedure does not supply the bit.
        r=residue(w,self.stock)
        if not r:
            return 1
        if r in self.log:
            return self.log[r]
        if k is not None and all(x in self.log for x in terms(letters,k)):
            return 0
        return GAP


def holds(laws,w):
    assert overlap(laws) is None
    r,s=(residue(w,laws,a) for a in (False,True))
    assert r==s
    bit=outside(w,laws)
    assert int(not r)==bit
    return bit


def comparisons():
    longer='a'*13+extra+'A'*13
    future=[longer,'a'*16+'A'*16,'A'+longer,'b'+extra+'B','b'*15+'A'*15]
    saved=[]
    events=[]
    for which,laws in (('plain',basic),('extended',basic+(extra,))):
        model=Provisional()
        snapshots=[]
        last=0
        for n in range(1,7):
            for tup in product(letters,repeat=n):
                w=''.join(tup)
                prior=predict(w,model.stock)
                b=holds(laws,w)
                assert (match(w)==b)==(w!=extra or which=='plain')
                model.hear(w,b)
                events.append((which,w,prior,b,len(model.stock)))
            if n in (2,4,6):
                views=[]
                for w in future:
                    assert w not in model.log
                    now=predict(w,model.stock)
                    permitted=model.use(w,k=max(map(len,laws)))
                    # No guarantee of readiness until k has been covered.
                    unknown=model.use(w)
                    removed=[s for s in model.stock if s!=extra]
                    cut=predict(w,removed)
                    restored=predict(w,model.stock)
                    assert restored==now
                    views.append(dict(w=w,provisional=now,with_bound=permitted,simple=unknown,
                                      cut=cut,restored=restored,retained=model.log.get(extra,GAP)))
                snapshots.append(dict(through=n,receipts=len(model.log),formed=list(model.stock),
                                      granted_max=max(map(len,laws)),views=views))
        assert sorted(model.stock)==sorted(laws)
        saved.append(dict(source=which,snapshots=snapshots))
    deposit('16-stream.jsonl.gz',events)
    deposit('16-before.json',saved)
    after=[]
    for (which,laws),rec in zip((('plain',basic),('extended',basic+(extra,))),saved):
        for i,w in enumerate(future):
            actual=holds(laws,w)
            views=[s['views'][i] for s in rec['snapshots']]
            assert all(x['with_bound'] in (actual,GAP) and x['simple'] in (actual,GAP) for x in views)
            assert views[-1]['with_bound']==views[-1]['provisional']==actual
            if which=='extended' and i in (0,3):
                assert [v['provisional'] for v in views]==[0,0,1]
                assert views[-1]['cut']==0 and views[-1]['retained']==1
            else:
                assert views[-1]['cut']==actual
            after.append((which,w,actual))
    deposit('16-after.json',after)
    print('stock additions',[(s,w) for s,w,b,c,n in events if b!=c])


def optional(n):
    return 'a'+'b'*n+'A'


def independent():
    data=[]
    for mask in product((0,1),repeat=6):
        laws=basic+tuple(optional(n) for n,b in enumerate(mask,1) if b)
        panel=[]
        for n,b in enumerate(mask,1):
            s=optional(n)
            words=[s,'b'+s+'B','A'+s,'a'*3+s+'A'*3]
            assert all(holds(laws,w)==d for w,d in zip(words,(b,b,0,b)))
            panel.append([holds(laws,w) for w in words])
        data.append((mask,panel))
    assert len({tuple(x[0] for x in r) for _,r in data})==64
    deposit('16-choices.jsonl.gz',data)
    # Only these readings are delivered. An outside infinite rule permits
    # n that are positive squares. No such rule enters Provisional.
    infinite=Provisional()
    log=[]
    for w in basic+tuple(optional(n) for n in range(1,37)):
        prev=predict(w,infinite.stock)
        n=len(w)-2
        actual=int(w in basic or n in {j*j for j in range(1,n+1)})
        infinite.hear(w,actual)
        log.append((w,prev,actual,list(infinite.stock)))
    assert len(infinite.stock)==8
    deposit('16-growing.jsonl.gz',log)
    # Any pair erases in even-length parity, though remainders can differ.
    laws=[''.join(pair) for pair in product('ab',repeat=2)]
    pieces=[residue('aab',laws,rev) for rev in (False,True)]
    assert set(pieces)=={'a','b'}
    assert all(len(x)%2==1 for x in pieces)
    deposit('16-parity.json',dict(pieces=laws,original='aab',residues=pieces,output=0))


if __name__=='__main__':
    comparisons()
    independent()
