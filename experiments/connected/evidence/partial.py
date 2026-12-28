"""Recover contact status, carry a particular piece across change and
preserve dependencies between fresh uses. No inference of a source law."""
from pathlib import Path
from collections import Counter
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import deposit
from refine import Refinement, fold, output
from census import difference, external

GAP = '?'


def terms(alpha, n):
    for k in range(1,n+1):
        yield from map(''.join,product(alpha,repeat=k))


class Record:
    def __init__(self,alphabet,log):
        self.alphabet = alphabet
        self.factors = {}
        for w,bit in log.items():
            assert w and bit in (0,1)
            for i in range(len(w)):
                for j in range(i+1,len(w)+1):
                    self.factors.setdefault(w[i:j],{})[w[:i],w[j:]]=bit
        profiles={():0}
        self.reps=[None]
        self.index={}
        for w,entries in self.factors.items():
            row=tuple(sorted(entries.items()))
            if row not in profiles:
                profiles[row]=len(self.reps)
                self.reps.append(w)
            self.index[w]=profiles[row]
        self.ports=[GAP if w is None else self.factors[w].get(('',''),GAP) for w in self.reps]

    def code(self,w):
        assert w
        return self.index.get(w,0)

    def join(self,i,j):
        if i==0 or j==0:
            return 0
        return self.code(self.reps[i]+self.reps[j])

    def packet(self):
        states=range(len(self.reps))
        return dict(input={x:self.code(x) for x in self.alphabet},out=self.ports,
                    join=[[self.join(i,j) for j in states] for i in states])


def trie(alphabet,log):
    # Examiner. Reach the actual word when a logged continuation exists.
    pref=['']+sorted({w[:n] for w in log for n in range(1,len(w)+1)})
    colors=[log.get(w,GAP) for w in pref]+[GAP]
    arcs=[[pref.index(u+x) if u+x in pref else len(pref) for x in alphabet] for u in pref]
    return colors,arcs+[[len(pref)]*len(alphabet)]


def review(alpha, log):
    status=Record(alpha,log)
    table=status.packet()
    m=len(table['out'])
    colors,jump=trie(alpha,log)
    assert external(colors,jump,alpha)==m
    assert difference(table,colors,jump,alpha) is None
    j=table['join']
    assert all(j[j[i][k]][h]==j[i][j[k][h]] for i,k,h in product(range(m),repeat=3))
    assert all(status.code(x+y)==j[i][k] for x,i in status.index.items() for y,k in status.index.items())
    return status,table


def samples():
    words=list(terms('ab',2))
    saved=[]
    for vec in product((GAP,0,1),repeat=len(words)):
        log={w:c for w,c in zip(words,vec) if c!=GAP}
        r,p=review('ab',log)
        saved.append(dict(log=log,states=len(r.reps),reps=r.reps,table=p))
    deposit('14-partial.jsonl.gz',saved)
    print('partial logs',Counter(s['states'] for s in saved))
    r,t=review('ab',{'ab':1,'ba':0})
    assert len(r.reps)==5 and output(t,'ab')==1 and output(t,'ba')==0
    assert set(r.factors['a']).isdisjoint(r.factors['b'])
    # A collision by a chain of substitutions, not at a shared surroundings.
    proposed='ab','bb','ba'
    for x,y in zip(proposed,proposed[1:]):
        assert sum(k!=l for k,l in zip(x,y))==1
    assert output(t,proposed[0])!=output(t,proposed[-1])
    # Simultaneous vs pairwise. Each of three pair-mergers on its own
    # extends to a complete language. None meets both observations jointly
    # once all three letters are identified.
    rivals=[]
    for x,y in ('ab','bc','ac'):
        identify=lambda w:w.replace(y,x)
        assert identify('aa')!=identify('bc')
        rivals.append([x,y,identify('aa'),identify('bc')])
    assert set('aa'+'bc')==set('abc')
    deposit('14-chains.json',dict(table=t,path=proposed,separately=rivals,joint=['XX','XX']))


def balanced(w):
    level=0
    for x in w:
        level+=1 if x=='a' else -1
        if level<0:
            return 0
    return int(level==0)


def growing():
    model=Refinement('ab')
    events=[]
    for _ in range(14):
        ev=model.step(balanced)
        events.append(ev)
        assert ev['event']!='stable'
    deposit('14-no-release.jsonl.gz',events)
    snapshots=[]
    for depth in range(1,9):
        log={('a'*i+'b'*j):balanced('a'*i+'b'*j)
                 for i,j in product(range(1,depth+1),repeat=2)}
        record=Record('ab',log)
        ids=list(range(1,depth+1))
        before=[record.code('a'*i) for i in ids]
        after=[record.code('b'*j) for j in ids]
        panel=[[record.ports[record.join(i,j)] for j in after] for i in before]
        assert panel==[[int(i==j) for j in ids] for i in ids]
        assert len(set(before))==len(set(after))==depth
        assert record.ports[record.code('a'*(depth+1)+'b'*(depth+1))]==GAP
        # Another coverage schedule. Two truly interchangeable words
        # differ at every finite stage in their recorded availability.
        n=depth+1
        all_log={w:balanced(w) for w in terms('ab',n)}
        broad=Record('ab',all_log)
        left='a'*(n-2)
        probe=[broad.ports[broad.code(left+s)] for s in ('ab','aabb')]
        assert probe[0]!=GAP and probe[1]==GAP
        assert balanced(left+'ab')==balanced(left+'aabb')
        snapshots.append(dict(depth=depth,states=len(record.ports),panel=panel,
                              complete_through=n,coverage=probe,profiles=len(broad.ports)))
    deposit('14-stages.json',snapshots)
    print('14 bounded steps',[(e['event'],e['count']) for e in events])


def retain():
    initial={'abc':1,'bac':1}
    r,t=review('abc',initial)
    # Save only the identity of the source occurrence and a common extent,
    # plus the old status and the two identical status codes.
    past=[(j,0,2) for j in (0,1)]
    source=list(initial)
    def retrieve(link):
        k,i,j=link
        return source[k][i:j]
    old=[fold(t,retrieve(s)) for s in past]
    assert old[0]==old[1] and r.ports[old[0]]==GAP
    saved=dict(log=initial,table=t,attachments=past,codes=old)
    deposit('14-old.json',saved)
    nextlog={**initial,'ab':1}
    a,q=review('abc',nextlog)
    def apply(links):
        return [output(q,retrieve(link)) for link in links]
    same_group=apply(past)
    changes=[apply([past[k],past[1]]) for k in (0,1,0)]
    assert changes==[[1,GAP],[GAP,GAP],[1,GAP]]
    assert same_group==changes[0]
    assert a.code('ab')!=a.code('ba')
    # Old code only gives the same answer on both, whatever the choice.
    lossy=[output(q,r.reps[i]) for i in old]
    assert lossy[0]==lossy[1]
    # In a different log add b=1, both merging and splitting.
    m,t1=review('ab',{'a':1})
    n,t2=review('ab',{'a':1,'b':1})
    triples=[[fold(tab,w) for w in ('a','b','aa')] for tab in (t1,t2)]
    assert triples[0][0]!=triples[0][1]==triples[0][2]
    assert triples[1][0]==triples[1][1]!=triples[1][2]
    deposit('14-after.json',dict(log=nextlog,table=q,changes=changes,from_representative=lossy,
            merge_split=triples))


def possible(pairs,log,independent=False):
    names=[]
    ids=[]
    for i,(source,parts) in enumerate(pairs):
        text=''.join(parts)
        assert text not in log
        key=(source,text,i if independent else None)
        if key not in names:
            names.append(key)
        ids.append(names.index(key))
    routes=sorted({tuple(row[k] for k in ids) for row in product((0,1),repeat=len(names))})
    return dict(keys=names,ids=ids,possible=routes,
                difference_possible=any(a!=b for a,b in routes))


def dependencies():
    log={'ab':1,'ba':0}
    x=('s',('a','ba'))
    y=('s',('ab','a'))
    z=('s',('ab','b'))
    held=('t',('ab','a'))
    panel=[]
    for other,cut in ((y,False),(z,False),(held,False),(y,True),(y,False)):
        panel.append(dict(inlets=[x,other],cut=cut,**possible([x,other],log,cut)))
    assert [p['difference_possible'] for p in panel]==[False,True,True,True,False]
    deposit('14-unseen.json',panel)
    results=[]
    for a,b in product((0,1),repeat=2):
        # Each completion here returns zero elsewhere, and can be given
        # by the finite prefix tree in trie with missing positions set to 0.
        source={**log,'aba':a,'abb':b}
        answers=[[source['aba'],source['aba']],[source['aba'],source['abb']]]
        assert all(tuple(out) in p['possible'] for p,out in zip(panel,answers))
        results.append((source,answers))
    deposit('14-actual.json',results)


if __name__=='__main__':
    samples()
    growing()
    retain()
    dependencies()
