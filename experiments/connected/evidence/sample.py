"""Series 28. Let the retained sample actually supply the later reading.
The conditions file is for the examiner. The receiver has no access to it.
All members here are indices into the same publicly calibrated parts."""
from pathlib import Path
from itertools import product,permutations
from collections import Counter,defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import deposit
from same import read,make
from more import Provisional,basic,outside
from four import tapes,codes,choices,surround,laws,Holding,build
from one_more import stage,connected,compare,expected

A,B=surround(0),surround(1)
OLD=(0,0),(1,1)
ANY=tuple(product(range(2),repeat=2))
PAIRS=tuple(product(range(4),repeat=2))
SLOT=16*5+3

# Instrument. Neither operation producing side readings takes both pieces.
def early(held,u,contact):
    return held.expose(A,contact),held.expose(B,contact) if u else 0


def later(held,v,contact):
    return held.expose(B,contact),0 if v else held.expose(A,contact)


def demonstrations(shared,contact):
    settings=OLD+OLD if shared else ANY
    return [(i,j,early(Holding(tapes[i],basic),u,contact),
                 later(Holding(tapes[j],basic),v,contact))
            for i,j in PAIRS for u,v in settings]


# Receiver. The time of the first registration precedes the second exposure.
class Register:
    __slots__=('panel','seen','initial')
    def __init__(self,panel):
        self.panel=panel

    def hear(self,first):
        self.seen=first
        self.initial=tuple((i,j,last) for i,j,old,last in self.panel if old==first)
        del self.panel

    def join(self,second):
        return tuple(sorted({(i,j) for i,j,last in self.initial if last==second}))


def hold(i,j,u,v,contact,panel,limited):
    complete=Register(panel)
    control=Register(limited)
    original=Holding(tapes[i],basic)
    sample=Holding(original.piece,basic)
    assert sample is not original and sample.piece==original.piece
    first=early(original,u,contact)
    complete.hear(first)
    control.hear(first)
    del original
    current=Holding(tapes[j],basic)
    second=later(current,v,contact)
    precise=complete.join(second)
    poorer=control.join(second)
    grouped=connected(precise)
    # The examiner prepares separate handoffs. One list per reader.
    saved=(precise,grouped,poorer,precise)
    del complete,control,panel,limited
    # Switch only what feeds the same one-bit slot, and restore.
    slots=(None,sample.expose(B,contact),current.expose(B,contact),sample.expose(B,contact))
    del sample,current
    return first,second,saved,slots


def freeze():
    archive,_=read()
    machine=Provisional()
    for w,b in archive:
        machine.hear(w,b)
    assert set(machine.stock)==set(basic)
    cal=[]; origins=[]; prior=[]; acts=[]; book={}; index={}
    # Give these frames only to the reader, after the stored grouping.
    frames=tuple(surround(k) for k in range(2,18))
    future={make(piece,f) for piece in choices for f in frames}

    def catalogue(rows):
        key=tuple((tuple(a),tuple(b)) for a,b in rows)
        if key not in index:
            k=len(index)
            index[key]=k
            book[k]=rows
        return index[key]

    for lawid,law in enumerate(permutations(codes)):
        rules=laws(law)
        def contact(w):
            assert w not in future
            return outside(w,rules)
        assert all(contact(w)==b for w,b in archive)
        parts,register=build(tapes,machine.stock,(A,B),contact)
        assert tuple(parts)==choices and tuple(register)==law
        shared=demonstrations(True,contact)
        for kind,panel in [('shared',shared),('free',demonstrations(False,contact))]:
            cal.append(dict(law=lawid,kind=kind,parts=parts,register=register,visits=panel))
            for i,j in PAIRS:
                for u,v in (OLD if kind=='shared' else ANY):
                    first,second,saved,slots=hold(i,j,u,v,contact,panel,shared)
                    # Fresh physical pass for reversal of presentation order.
                    reverse=hold(i,j,u,v,contact,panel[::-1],shared[::-1])
                    assert (first,second,saved,slots)==reverse
                    prior.append(dict(first=first,second=second,saved=saved,slots=slots))
                    origins.append([lawid,kind,i,j,u,v])
                    # No schedule identity, past visits or held source can
                    # enter stage. The catalogue stores its completed words.
                    programs=[[catalogue(stage(links,b,register,parts,frames))
                               for b in slots] for links in saved]
                    assert programs[0]==programs[-1]
                    assert all(r[1]==r[3] for r in programs)
                    acts.append(programs)
    assert len(acts)==2304
    deposit('28-calibration.jsonl.gz',cal)
    deposit('28-conditions.jsonl.gz',origins)
    deposit('28-received.jsonl.gz',prior)
    deposit('28-words.jsonl.gz',[book[k] for k in range(len(book))])
    deposit('28-acts.jsonl.gz',acts)
    return cal,origins,prior,book,acts


def finish(book,acts):
    # Every expression in book was composed before any of these returns.
    # Same laws across both switch regimes. Reuse only identical acts.
    outcomes=[]
    examples=[]
    for s,law in enumerate(permutations(codes)):
        rules=laws(law)
        memo={}
        def contact(w):
            if w not in memo:
                memo[w]=outside(w,rules)
            return memo[w]
        result={}
        for entry in acts[s*96:(s+1)*96]:
            for group in entry:
                for k in group:
                    if k not in result:
                        result[k]=compare(book[k],contact)
            outcomes.append([[result[k] for k in group] for group in entry])
        examples.append(sorted(memo.items()))
    deposit('28-contact.jsonl.gz',examples)
    deposit('28-answers.jsonl.gz',outcomes)
    return outcomes


def audit(cal,origins,prior,acts,replies):
    # Examiner reconstructs the true sets from physical test histories alone.
    groups=defaultdict(set)
    for (s,kind,i,j,u,v),row in zip(origins,prior):
        key=(s,kind,row['first'],row['second'])
        groups[key].add((i,j))
    counts=defaultdict(Counter)
    chosen=[]
    for n,((s,kind,i,j,u,v),row,out) in enumerate(zip(origins,prior,replies)):
        reg=cal[2*s]['register']
        earlier_b=int(''.join(str(r[1]) for r in reg),2)
        later_a=int(''.join(str(r[0]) for r in reg),2)
        slot=16*earlier_b+later_a
        if s==0:assert slot==SLOT
        x,y=reg[i][1],reg[j][0]
        first,second=row['first'],row['second']
        rep=(first[0],second[0])
        stat=counts[kind]
        stat['cases']+=1
        truth=tuple(sorted(groups[s,kind,first,second]))
        assert truth==row['saved'][0]
        assert row['slots']==(None,x,reg[j][1],x)
        assert (i,j) in truth
        assert out[0]==out[-1] and all(b[1]==b[3] for b in out)
        assert out[0][0]==expected(truth,reg,None)
        assert out[0][1]==expected(truth,reg,x)
        assert out[0][0]==out[1][0]
        assert out[0][2]==expected(truth,reg,reg[j][1])
        for k in (0,1):
            assert out[0][k][slot] in ('?',str(int(x==y)))
        stat['different immediate acts']+=acts[n][0][0]!=acts[n][1][0]
        stat['grouped changed late result']+=out[1][1]!=out[0][1]
        stat['grouped lost equality']+=out[1][1][slot]!=out[0][1][slot]
        for name,answer in [('new sample',out[0][2]),('limited visits',out[2][1])]:
            value=answer[slot]
            stat[name+' contradiction']+=value=='!'
            stat[name+' wrong forced equality']+=value in '01' and value!=str(int(x==y))
            stat[name+' changed profile']+=answer!=out[0][1]
        if first[1]==second[1]==0:
            options={(reg[a][1],reg[b][0]) for a,b in truth}
            assert options==set(codes[:3] if kind=='shared' else codes)
            if (x,y,u,v)==(1,0,0,0):
                assert out[0][0][slot]==out[1][1][slot]=='?'
                assert out[0][1][slot]==('0' if kind=='shared' else '?')
        if not s and ((i,j,u,v) in [(1,0,0,0),(0,1,0,0),(1,1,0,0),(1,2,0,1)]):
            chosen.append(dict(index=n,origin=origins[n],row=row,programs=acts[n],
                               equality=[''.join(v[SLOT] for v in b) for b in out]))
    # Same realised pieces and bits. Vary calibration only.
    def find(kind,i,j,u,v):
        return origins.index([0,kind,i,j,u,v])
    a,b=[find(k,1,0,0,0) for k in ('shared','free')]
    assert all(prior[a][k]==prior[b][k] for k in ('first','second','slots'))
    assert replies[a][0][1][SLOT]=='0' and replies[b][0][1][SLOT]=='?'
    assert prior[a]['saved'][1]==prior[b]['saved'][0]
    assert acts[a][1]==acts[b][0]
    # Different origin, identical usable state and signal in that slot.
    a,b=[find('shared',k,1,0,0) for k in (0,1)]
    assert all(prior[a][k]==prior[b][k] for k in ('first','second','saved'))
    assert prior[a]['slots'][2]==prior[b]['slots'][1]==1
    assert acts[a][0][2]==acts[b][0][1] and replies[a][0][2]==replies[b][0][1]
    assert replies[a][0][2][SLOT]=='0' and replies[a][0][1][SLOT]=='?'
    k=find('free',1,2,0,1)
    assert replies[k][2][1][SLOT]=='0' and replies[k][0][1][SLOT]=='?'
    deposit('28-cases.json',chosen)
    deposit('28-totals.json',counts)
    print(dict(counts))


if __name__=='__main__':
    calibration,origins,before,book,acts=freeze()
    replies=finish(book,acts)
    audit(calibration,origins,before,acts,replies)
