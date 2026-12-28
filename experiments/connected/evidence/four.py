"""Ongoing effect and crossed histories. The private register's only public
influence after setting is a reply on a frame. All orders and frames are
investigator supplies. The two processes have separate storage."""
from pathlib import Path
from itertools import permutations,product
from collections import Counter,defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import deposit
from more import Provisional,basic,overlap,outside
from same import make,read
from erase import residue
from live import permitted

choices=('aaB','abA','baB','bbA')
tapes=tuple('aA'+x[:1]+'bB'+x[1:]+'aA' for x in choices)
codes=tuple(product((0,1),repeat=2))
targets=tuple(product((0,1),repeat=4))


def surround(i):
    label=format(i,'05b').replace('0','a').replace('1','b')
    return ('a'*9+'b'+label+'b','B'*10)


def laws(assignment):
    columns=list(zip(*assignment))+list(targets)
    special=tuple(make(x,surround(i)) for i,col in enumerate(columns)
                  for x,positive in zip(choices,col) if positive)
    stock=basic+special
    assert overlap(stock) is None
    return stock


class Holding:
    __slots__=('piece',)
    def __init__(self,word,stock):
        self.piece=residue(word,stock)

    def expose(self,frame,take):
        return take(make(self.piece,frame))


def test(work,used,calibration,mask=(True,True)):
    # No access to actual origin, instrument or future labels here.
    return tuple(x for x,record in zip(work,calibration)
                 if all(not enabled or y==v for enabled,y,v in zip(mask,record,used)))


def uses(members,frames):
    return [[make(x,f) for x in members] for f in frames]


def build(operands,stock,columns,contact):
    # The four known candidates can be applied in the same two frames.
    work=[residue(w,stock) for w in operands]
    replies=[tuple(contact(make(x,f)) for f in columns) for x in work]
    return work,replies


def comparisons(work,report,panel,future):
    principal=test(work,report,panel)
    assert len(principal)==1
    omit_second=test(work,report,panel,(True,False))
    omit_first=test(work,report,panel,(False,True))
    none=test(work,report,panel,(False,False))
    switched=tuple(work[(work.index(x)+1)%4] for x in principal)
    changed=[panel[(i-1)%4] for i in range(4)]
    # Only changed attachment to the calibration readings.
    altered=test(work,report,changed)
    assert altered==switched
    restored=test(work,report,panel)
    assert principal==restored
    # A later change of the old panel cannot affect a use of a kept reference.
    del panel,changed
    chosen=dict(fixed=principal,first=omit_second,second=omit_first,none=none,
                switch=switched,early_switch=altered,restored=restored)
    return dict(members=chosen,acts={k:uses(refs,future) for k,refs in chosen.items()})


def setup():
    archive,_=read()
    m=Provisional()
    for w,b in archive:
        m.hear(w,b)
    assert set(m.stock)==set(basic)
    columns=[surround(i) for i in (0,1)]
    future=[surround(i) for i in range(2,18)]
    before=[]
    audit=[]
    for schedule in permutations(codes):
        rules=laws(schedule)
        contact_log={}
        def contact(s):
            if s not in contact_log:
                contact_log[s]=outside(s,rules)
            return contact_log[s]
        assert all(contact(w)==b for w,b in archive)
        for reversed_order in (False,True):
            known=tapes[::-1] if reversed_order else tapes
            work,panel=build(known,m.stock,columns,contact)
            for i,j in product(range(4),repeat=2):
                register=Holding(tapes[i],m.stock)
                assert register.expose(('',''),contact)==0
                first=register.expose(columns[0],contact)
                if i!=j:
                    register=Holding(tapes[j],m.stock)
                second=register.expose(columns[1],contact)
                del register
                report=(first,second)
                batch=comparisons(work,report,panel,future)
                assert all(w not in contact_log for rows in batch['acts'].values()
                           for acts in rows for w in acts)
                assert choices[i] in batch['members']['first']
                assert choices[j] in batch['members']['second']
                before.append(dict(known=known,report=report,calibration=panel,**batch))
                audit.append((schedule,i,j))
    deposit('24-supply.json',dict(raw=tapes,stock=m.stock,first=columns,later=future))
    deposit('24-conditions.jsonl.gz',audit)
    deposit('24-formed.jsonl.gz',before)
    return before,audit


def finish(before,audit):
    after=[]
    stats=Counter()
    contrasts=defaultdict(set)
    available=defaultdict(set)
    # Every staged act is fixed before the first return for the new frames.
    cache={}
    for ix,(row,(s,i,j)) in enumerate(zip(before,audit)):
        seen=cache.setdefault(s,{})
        rules=laws(s)
        def supply(w):
            if w not in seen:
                seen[w]=outside(w,rules)
            return seen[w]
        bits={k:[permitted([supply(w) for w in acts]) for acts in rows]
              for k,rows in row['acts'].items()}
        selected=choices.index(row['members']['fixed'][0])
        expected=[p[i] for p in targets]
        if i==j:
            assert bits['fixed']==expected and selected==i
            available[row['report']].add(choices[i])
            for h,b in enumerate(bits['fixed']):
                contrasts[(row['report'],h)].add(b)
        assert all(b in ('?',t) for b,t in zip(bits['first'],expected))
        assert bits['fixed']==bits['restored']==[p[selected] for p in targets]
        assert bits['switch']==bits['early_switch']
        distance=lambda a,b:sum(x!=y for x,y in zip(a,b))
        assert distance(bits['fixed'],bits['switch'])==8
        assert distance(bits['fixed'],expected)==(0 if selected==i else 8)
        assert [bits[k].count('?') for k in ('first','second','none')]==[8,8,14]
        status='unchanged' if i==j else ('old' if selected==i else 'current' if selected==j else 'neither')
        stats[status]+=1
        after.append(dict(index=ix,selected=selected,expected=expected,outlets=bits,status=status))
    assert all(len(x)==4 for x in available.values())
    assert all(len(v)==(1 if f in (0,15) else 2) for (rep,f),v in contrasts.items())
    deposit('24-after.jsonl.gz',after)
    deposit('24-totals.json',dict(changes=stats,per_report=[
        [list(r),sorted(available[r]),[sorted(contrasts[r,k]) for k in range(16)]]
        for r in codes]))
    print(stats)


if __name__=='__main__':
    finish(*setup())
