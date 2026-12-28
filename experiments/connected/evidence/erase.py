"""Use the additional erasure condition. No orientation, bit, or balance
checker is passed to the recipient. No reading on the empty word."""
from pathlib import Path
from itertools import permutations, product
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import deposit
from partial import terms, balanced, GAP

CONFLICT='!'


def steps(w,pieces):
    for x in pieces:
        for i in range(len(w)-len(x)+1):
            if w.startswith(x,i):
                yield w[:i]+w[i+len(x):]


def residue(w,pieces,reverse=False):
    # Deleting a whole gives a formal empty residue. It has no sensor port.
    while w:
        opts=steps(w,pieces)
        after=next(opts,None)
        if after is None:
            break
        if reverse:
            for after in opts:
                pass
        w=after
    return w


def clash(log,bit):
    # Look for a finite witness against that erasure value.
    # Keep all intermediate spellings, not only terminal residues.
    pieces=[w for w,c in log.items() if c==bit]
    origin={'':(bit,None)}
    for word,c in log.items():
        queue=[word]
        reached={word}
        for w in queue:
            if origin.setdefault(w,(c,word))[0]!=c:
                return dict(first=origin[w][1],second=word,through=w)
            for v in steps(w,pieces):
                if v not in reached:
                    queue.append(v)
                    reached.add(v)
    return None


class Use:
    def __init__(self,log,grant=True):
        self.log=dict(log)
        self.blocked={b:None for b in (0,1)}
        if grant:
            for b in (0,1):
                self.blocked[b]=clash(self.log,b)
        open_bits=[b for b in self.blocked if not self.blocked[b]]
        self.bit=open_bits[0] if len(open_bits)==1 else (CONFLICT if not open_bits else GAP)
        self.pieces=[w for w,c in self.log.items() if c==self.bit]
        self.others=[w for w,c in self.log.items() if c!=self.bit]

    def apply(self,parts,erase=True,attach=True,reverse=False,trace=False):
        w=''.join(parts)
        assert w
        def report(value,how,r=None,where=None):
            return dict(value=value,way=how,residue=r,via=where) if trace else value
        if self.bit==CONFLICT:
            return report(CONFLICT,'inconsistent')
        if w in self.log:
            return report(self.log[w],'recorded')
        if self.bit==GAP or not erase:
            return report(GAP,'unavailable')
        shrink=lambda u:residue(u,self.pieces,reverse)
        r=shrink(''.join(shrink(x) for x in parts))
        if not r:
            return report(self.bit,'empty remainder',r)
        if r in self.log:
            return report(self.log[r],'recorded remainder',r)
        if attach:
            for s in self.others:
                for side,candidate in (('left',s+r),('right',r+s)):
                    if shrink(candidate)==r:
                        return report(1-self.bit,'attachment',r,[s,side,candidate])
        return report(GAP,'unresolved',r)


def convert(w,mark):
    return w.translate(str.maketrans('ab',mark))


def opening(mark,invert,order):
    raw=[(convert(w,mark),b^invert) for w,b in [('a',0),('ab',1),('ba',0)]]
    return [raw[i] for i in order]


def later():
    extra=['a'*n+'b'*n for n in (17,41,128,513)]
    extra+=['b'*41+'a'*41, 'a'*127+'b'*128,'ab'*73,'a'*54+'b'*53]
    return [w for w in terms('ab',10) if w not in ('a','ab','ba')]+extra


def trial():
    before=[]
    starts=[]
    seen=later()
    for name,invert in product(('ab','ba'),(0,1)):
        inputs=[convert(w,name) for w in seen]
        # Grouping and cut controls per spelling. A separate construction
        # verifies every permutation of the original three deliveries.
        for order in permutations(range(3)):
            log=opening(name,invert,order)
            cell=Use(log)
            assert cell.bit==1-invert
            starts.append(dict(mark=name,invert=invert,log=log,blocked=cell.blocked,
                chosen=cell.bit,removed=cell.pieces,contrary=cell.others))
            panel=[]
            for w in inputs:
                assert w not in cell.log
                k=len(w)//2
                b=cell.apply((w,))
                assert b in (0,1)
                assert b==cell.apply((w[:k],w[k:]),reverse=True)
                panel.append(b)
            before.append(dict(name=name,invert=invert,order=order,bits=panel))
    deposit('15-releases.json',starts)
    deposit('15-inputs.json',seen)
    deposit('15-before.json',before)
    receipts=[balanced(w) for w in seen]
    for row in before:
        assert row['bits']==[b^row['invert'] for b in receipts]
    deposit('15-after.json',receipts)
    print('uses per release',len(seen),'total',len(seen)*len(before))


def controls():
    evidence=opening('ab',0,range(3))
    normal=Use(evidence)
    weaker=Use(evidence,False)
    less=Use(evidence[1:])
    other=Use([('a',0),('ab',0),('ba',1)])
    middle=['aabb','bbaa','aa','b','baab','abba','abab','baba','ab','a','ba']
    packet=[]
    for w in middle:
        def act(cell,**k):
            return cell.apply((w,),trace=True,**k)
        packet.append(dict(word=w,full=act(normal),no_deletion=act(normal,erase=False),
            no_attach=act(normal,attach=False),no_promise=act(weaker),no_first=act(less),
            reversed=act(other),restored=act(normal)))
    for item in packet:
        w=item['word']
        assert item['full']==item['restored']
        assert item['full']['value']==balanced(w)
        assert item['reversed']['value']==balanced(convert(w,'ba'))
    assert packet[0]['no_attach']['value']==1 and packet[1]['no_attach']['value']==GAP
    assert packet[0]['no_deletion']['value']==packet[0]['no_first']['value']==GAP
    assert packet[0]['no_promise']['value']==GAP
    deposit('15-controls.json',packet)
    # Separate run. After the three receipts, the next act is the
    # selected long one. The earlier trial is not in this receiver's log.
    extra='a'*17+'b'*17
    proposal=normal.apply((extra,),trace=True)
    deposit('15-prior.json',dict(log=evidence,act=extra,before=proposal))
    assert proposal['value']==1
    combined=Use(evidence+[(extra,0)])
    assert combined.bit==CONFLICT
    rest=Use(combined.log,grant=False)
    result={w:[combined.apply((w,)),rest.apply((w,))] for w in (extra,'ab','aabb')}
    assert result[extra]==[CONFLICT,0] and result['aabb']==[CONFLICT,GAP]
    deposit('15-conflict.json',dict(blocked=combined.blocked,raw=combined.log,ports=result))


if __name__=='__main__':
    trial()
    controls()
