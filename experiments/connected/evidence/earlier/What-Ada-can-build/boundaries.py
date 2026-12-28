"""Plans 19 and 20. All invalid attempts receive one ordinary value,
except in the separate trial marked broken. No success bit."""
from collections import Counter
from itertools import product
from expressions import TABLES
from record import record
from symbols import LAWS,TEXT,Effect,REJECT
from stretches import interact
from last_mark import LastMark


class Raw:
    def __init__(self,rules,error=0,reverse=False,blank=(),broken=False):
        self.rules=rules
        self.error=error
        self.reverse=reverse
        self.blank=set(blank)
        self.broken=broken

    def evaluate(self,text):
        stack=[]
        for x in reversed(text):
            if x in 'uv':stack.append(int(x=='v'))
            else:
                k,values=self.rules[x]
                if len(stack)<k:return None
                index=0
                for i in range(k):index=2*index+stack.pop()
                stack.append(values[index])
        return stack[0] if len(stack)==1 else None

    def __call__(self,text):
        if text in self.blank:return None
        result=self.evaluate(text)
        if result is None:
            result=int(text[-1]=='v') if self.broken else self.error
        return result^int(self.reverse)


def parity(law,**options):
    return Raw({t:(k,tuple(sum(v)%2 for v in product((0,1),repeat=k)))
        for t,k in zip('qr',law)},**options)


def hidden(second,**options):
    size=4 if second else 2
    return Raw({'q':(size,(0,1)*(2**(size-1))),
                'r':(0,(0,)) if second else (2,(0,0,0,0))},**options)


def make(contact,word=TEXT):
    m=LastMark()
    for token in word:m.take(token)
    interact(m.activity(),contact)
    return m


def truth(r,z):
    required={t:k for t,(k,_) in z.rules.items()}
    counts=tuple(required.get(x,0) for x in r.tokens)
    ends=[]
    for i in range(len(r.word)):
        matches=[k for k in range(i+1,len(r.word)+1) if z.evaluate(r.word[i:k]) is not None]
        assert len(matches)==1
        ends.extend(matches)
    return counts,tuple(ends)


def verify(r,z):
    actual=truth(r,z)
    assert all(actual in s[-1] for s in r.stages)
    assert all(lo<=end<=hi for (lo,hi),end in zip(r.bounds,actual[1]))
    assert all(t in 'uv' or z.rules[t][0]==0 for t in r.ends)
    assert all(all(lo<=e<=hi for (lo,hi),e in zip(r.bounds,shape)) for c,shape in r.choices)
    return actual


def special(save):
    contacts={f'parity-{i}-{error}':parity(law,error=error)
              for i,law in enumerate(LAWS) for error in (0,1)}
    contacts.update(hidden1=hidden(False),hidden2=hidden(True),
        missing=hidden(False,blank=(tuple('quv'),tuple('qvv'))),
        flat=Raw({'q':(2,(0,)*4),'r':(2,(0,)*4)},blank=()),
        broken=hidden(False,broken=True))
    packets={}
    readers={}
    for name,z in contacts.items():
        r=make(z)
        readers[name]=r
        actual=truth(r,z) if name=='broken' else verify(r,z)
        if name.startswith('parity'):
            assert r.low==actual[1] and len(r.choices)==1
        if name=='broken':assert actual not in r.choices
        if name!='broken':
            old=z.reverse
            z.reverse=not old
            duplicate=make(z)
            z.reverse=old
            assert r.packet()==duplicate.packet()
        packets[name]=dict(made=r.packet(True),outside=actual)
    total=make(lambda w:0)
    silent=make(lambda w:None)
    assert total.packet()==silent.packet() and total.trials!=silent.trials
    assert total.choices==total.stages[0][-1]
    packets['all_constant']=dict(made=total.packet(True))
    packets['no_communication']=dict(made=silent.packet(True))
    a,b=(readers[i] for i in ('hidden1','hidden2'))
    assert a.low==b.low and a.low==truth(b,contacts['hidden2'])[1]
    assert a.early[0]=='organised'
    assert a.low!=truth(a,contacts['hidden1'])[1]
    assert a.trials[:15]==b.trials[:15]
    assert a.stages[1]==b.stages[1]
    assert a.choices!=b.choices and len(a.choices)==len(b.choices)==1
    record('15-prior.json',packets,save=save)
    use=[]
    for n,r in readers.items():
        if n=='broken':continue
        z=contacts[n]
        for c,words in zip(r.choices,r.replacements):
            observed=tuple(z(w) for w in words)
            granted=tuple(z.evaluate(w) is not None for w in words)
            if c==truth(r,z):assert all(granted)
            use.append((n,c,words,observed,granted))
    record('15-new.json',use,save=save)
    return {name:(r.bounds,[len(w[-1]) for w in r.stages]) for name,r in readers.items()}


def many(save):
    totals=Counter()
    cases=[]
    for x,y,leaves,error in product(TABLES,TABLES,product('uv',repeat=3),(0,1)):
        if len(set(leaves))<2:continue
        z=Raw({'q':(2,x),'r':(2,y)},error)
        w=tuple('qr')+leaves
        r=make(z,w)
        real=verify(r,z)
        signed='correct' if r.low==real[1] else (
            'wrong' if r.early[0]=='organised' else 'incomplete')
        totals[signed]+=1
        counts=[len(t[-1]) for t in r.stages]
        for t in (1,2,3):
            if counts[t]==1:totals['single '+str(t)]+=1
        if all(lo==hi for lo,hi in r.bounds):totals['joined bounds']+=1
        cases.append((x,y,leaves,error,signed,r.bounds,counts,r.choices,
                      ''.join('1' if row[-1] else '0' for row in r.trials)))
    record('15-tables.jsonl.gz',cases,save=save)
    record('15-summary.json',dict(totals),save=save)
    return totals


def run(save=False):
    a=special(save)
    return a,many(save)
