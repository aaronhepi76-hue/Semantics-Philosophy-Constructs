"""Supplied contacts on the ordinary field. Each edit happens on a diagnostic copy."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from typing import NamedTuple
from bench import (State, F, active, actors, blank, d, delta, exclude, force, give,
                   intercept, label, mask, q, scale, totals)


class Frame(NamedTuple):
    before: State
    action: str
    arrival: dict
    values: dict
    actual: State
    after: State

    def reply(self,i):
        return active(self.actual,i)


def change(s,amounts):
    """Post-pulse additive intervention. Values are in ordinary units."""
    a=actors(s)
    table=list(map(list,s.loads))
    for pair,v in amounts.items():
        i,j=map(a.index,pair)
        qty=F(v)*scale(len(a))
        assert i!=j and qty.denominator==1
        table[i][j]+=int(qty)
        assert table[i][j]>=0
        table[j][i]=table[i][j]
    return State(s.pulses,tuple(map(tuple,table)))


def contact(s,action,cut=None,edits=None):
    hi,_,mid=action.partition('?')
    source,targets=cut or ('','')
    assert not targets or (source in label(s) and len(source)==1)
    arrival={i:exclude(label(s),i+(source if i in targets else '')) for i in mid}
    values={i:d(s,i,g) for i,g in arrival.items()}
    u=intercept(s,hi,mid,source,targets)
    # These checks are made after the field produces the pulses.
    assert all(active(u,i)==(v>0) for i,v in values.items())
    fired=label(u)
    if len(fired)<2:
        assert s.loads==u.loads
    else:
        for i in actors(s):
            for j in actors(s):
                add=F(int(i!=j and i in fired and j in fired),len(fired)-1)
                assert q(u,i,j)==q(s,i,j)+add
    v=change(u,edits) if edits else u
    return Frame(s,action,arrival,values,u,v)


INITIAL={
    'same':('ABC','SC','A','?S','S?AB'),
    'change':('BC','BD','AC','AC','AC','AD','SC','CD','CD'),
}
INITIAL['number']=INITIAL['same']
WORDS={
    'same':'C C?B C S?A BC SAB A S?B SAB AC',
    'change':'D ?S C?AB D S?A D DS?C C?B D?S',
    'number':'C S?A ACS C S?A AC C C?A AS AS AS C S?A ACS ACS ACS C C?A AS C CS?A C S?B'
}
WORDS={k:tuple(s.split()) for k,s in WORDS.items()}
READS={k:[(j,i) for j,w in enumerate(words,1) for i in w.partition('?')[2]]
       for k,words in WORDS.items()}
PROBE={'same':(2,'B'),'change':(8,'B'),'number':(2,'A')}
HELD={'same':(4,'A'),'change':(5,'A'),'number':(23,'B')}
RECEIPT={'same':(0,5),'change':(1,3),'number':(0,5)}
for k in WORDS:
    assert PROBE[k] in READS[k] and HELD[k] in READS[k]


def trace(shape,case='AB',blocks=21,method='intercept',*,cuts=None,edits=None,alternate=None):
    """Index cycles and steps from 1. Preparation occupies cycle zero."""
    assert case in ('AB','A','B','','absent')
    assert method in ('intercept','low')
    actions=list(INITIAL[shape])
    if case=='absent':
        actions[actions.index('SC')]=''
    altered=dict(alternate or {})
    blocked=dict(cuts or {})
    when=RECEIPT[shape]
    if case not in ('AB','absent'):
        if method=='intercept':
            blocked[when]=('S',exclude('AB',case))
        else:
            altered[when]=('C' if shape=='change' else 'S')+('?' + case if case else '')
    log={}
    s=blank(5 if shape=='change' else 4)
    for t in range(blocks+1):
        frames=actions if t==0 else WORDS[shape]
        for j,w in enumerate(frames,1):
            k=t,j
            log[k]=contact(s,altered.get(k,w),blocked.get(k),(edits or {}).get(k))
            s=log[k].after
    assert set(altered)|set(blocked)|set(edits or {}) <= set(log)
    assert set(label(log[when].actual)) & set('AB') == (set() if case=='absent' else set(case))
    return log


def read(log,t,key):
    j,i=key
    f=log[t,j]
    return f.values[i],f.reply(i)


def line(log,key,n=12):
    return ''.join(str(read(log,t,key)[1]) for t in range(1,n+1))


def same_from(x,y,k):
    assert x[k].after==y[k].after
    assert all(x[t]==y[t] for t in x if t>k)


def ends(log,t,shape):
    return log[t,len(WORDS[shape])].after
