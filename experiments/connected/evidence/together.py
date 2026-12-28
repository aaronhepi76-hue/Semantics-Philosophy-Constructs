"""Keep two conditional consequences apart. No bit value for 'a' is
supplied until the independent continuations at the end."""
from pathlib import Path
from itertools import product
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cases import deposit
from partial import GAP,balanced
from erase import Use,convert,later


def conditional(log,b):
    c=Use(log)
    assert not c.blocked[b]
    # The same reduction and contrary test run within each dependency.
    c.bit=b
    c.pieces=[w for w,t in c.log.items() if t==b]
    c.others=[w for w,t in c.log.items() if t!=b]
    return c


def shared(bits):
    return bits[0] if len(set(bits))==1 else GAP


def relation(x,y,links):
    return shared([int(x[i]==y[j]) for i,j in links])


def initial():
    old=later()
    fresh=['a'*23+'b'*23, 'b'*99+'a'*99, 'ab'*17+'ba'*11, 'b'*25, 'a'*35+'b'*36]
    inputs=old+fresh
    assert len(set(inputs))==len(inputs)
    settings=[]
    summary=[]
    for inv,rev in product((0,1),repeat=2):
        starts=[('ab',1-inv),('ba',inv)][::(-1 if rev else 1)]
        plain=Use(starts)
        packets=[conditional(starts,b) for b in (0,1)]
        panel=[]
        for w in inputs:
            old_out=plain.apply((w,))
            bits=[u.apply((w,)) for u in packets]
            assert GAP not in bits and old_out==GAP
            combined=shared(bits)
            # Replacement of the second conditional branch by a duplicate
            # of the first. The shared outlet can no longer detect differences.
            same=shared([bits[0],bits[0]])
            restored=shared(bits)
            assert combined==restored
            panel.append([w,old_out,bits,combined,same,restored])
        counts=Counter(x[3] for x in panel[:len(old)])
        summary.append([inv,rev,sorted([(str(i),n) for i,n in counts.items()])])
        settings.append(dict(start=starts,inv=inv,rev=rev,panel=panel))
    deposit('19-before.jsonl.gz',settings)
    deposit('19-split.json',summary)
    print(summary)
    return settings


def compare(settings):
    standard=settings[0]
    # Include 'a' as another unresolved use. It has not been observed.
    cells=[conditional(standard['start'],i) for i in (0,1)]
    words=['a','b','b'*25,'a'*35+'b'*36,'ab'*17+'ba'*11]
    data=[tuple(c.apply((w,)) for c in cells) for w in words]
    routes=[[(0,0),(1,1)],list(product((0,1),repeat=2)),[(0,1),(1,0)],[(0,0),(1,1)]]
    assigned=[]
    for i,x in enumerate(data):
        for j,y in enumerate(data):
            if i>=j:
                continue
            assert shared(x)==GAP==shared(y)
            outputs=[relation(x,y,path) for path in routes]
            assert outputs==[1,GAP,0,1]
            assigned.append(dict(terms=[words[i],words[j]],possibilities=[x,y],effects=outputs))
    deposit('19-joint.json',dict(links=routes,results=assigned))


def supply(settings):
    actual=[]
    for s in settings:
        for first in (0,1):
            full=Use(s['start']+[('a',first)])
            pole=full.bit
            assert pole in (0,1)
            answers=[]
            for w,empty,bits,together,cut,restored in s['panel']:
                # The two outside examiners are independent instances.
                role='ab' if pole==1-s['inv'] else 'ba'
                reply=balanced(convert(w,role))^(1-pole)
                v=full.apply((w,))
                assert v==reply==bits[pole] and together in (reply,GAP)
                answers.append(reply)
            actual.append((s['inv'],s['rev'],first,pole,answers))
    deposit('19-after.jsonl.gz',actual)
    # A stronger control. Both settings of 'a' still yield the same
    # relation between any two of the genuinely open cases.
    for a,b in zip(actual[::2],actual[1::2]):
        assert sum(x!=y for x,y in zip(a[-1],b[-1]))>0


if __name__=='__main__':
    prepared=initial()
    compare(prepared)
    supply(prepared)
