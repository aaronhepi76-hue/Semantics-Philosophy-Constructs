"""Plan 22. A second account of complete expressions, consuming the
received marks from the left. An inductive certificate for the
inseparable cases. No law is supplied to the earlier observers."""
import json,gzip
from itertools import product
from collections import Counter
from record import DATA,record
from silent_cases import candidates
from symbols import capture,REJECT
from still_possible import Still
from stretches import interact


def evaluate(rule,word):
    def part(i):
        if i==len(word):raise IndexError
        arity,values=rule[word[i]]
        v=0
        j=i+1
        for k in range(arity):
            y,j=part(j)
            v=v*2+y
        return values[v],j
    try:
        z,j=part(0)
        return z if j==len(word) else None
    except IndexError:
        return None


def reply(rule,word,error):
    v=evaluate(rule,word)
    return error if v is None else v


def whole(rule,word):
    v=evaluate(rule,word)
    return REJECT if v is None else ('return',v)


def try_every(obs,slots,book):
    # All settings of the two unary and one binary operation and
    # parsimony-free use of the result already seen on the final token.
    bits=(0,1)
    options=[]
    for t,k in zip(obs.tokens,slots):
        if k==0:options.append(((book[(t,)],),))
        else:options.append(tuple(product(bits,repeat=2**k)))
    for setting in product(*options):
        alternative=dict(zip(obs.tokens,zip(slots,setting)))
        for error in bits:yield alternative,error


def four(r,z,packet):
    old=Still(r)
    earlier=tuple(old.book.items())
    alternative,real=packet['stages'][1][-1]
    assert alternative==[2,1,1,0] and real==[2,2,0,0]
    after=tuple((tuple(w),v) for w,v in packet['later'])
    details=[]
    for candidate,bad in try_every(r,alternative,old.book):
        initial=next(((w,v,reply(candidate,w,bad)) for w,v in earlier
                      if reply(candidate,w,bad)!=v),None)
        additional=next(((w,v,reply(candidate,w,bad)) for w,v in after
                         if reply(candidate,w,bad)!=v),None)
        assert initial or additional
        details.append((candidate,bad,initial,additional))
    assert len(details)==512
    return details


def invariant(rule,bad):
    # The only ways to produce a mark distinct from the default.
    atoms=[]
    both=[]
    for letter,(n,values) in rule.items():
        if n==0:
            if values[0]!=bad:atoms.append(letter)
        elif any(v!=bad for v in values):
            assert n==2
            assert all((v!=bad)==(a!=bad and b!=bad)
                       for (a,b),v in zip(product((0,1),repeat=2),values))
            both.append(letter)
    return tuple(sorted(atoms)),tuple(sorted(both))


def invisible(r,z,packet):
    actual={**z.rules,'u':(0,(0,)),'v':(0,(1,))}
    mark=z.error
    certificate=invariant(actual,mark)
    chosen=[]
    old=Still(r)
    for counts,rows in packet['models']:
        if counts not in packet['stages'][-1][-1]:continue
        entries={(name,tuple(vals)):out for (name,vals),out in rows}
        rule={}
        for name,k in zip(r.tokens,counts):
            rule[name]=(k,tuple(entries[name,vals] for vals in product((0,1),repeat=k)))
        assert invariant(rule,mark)==certificate
        assert evaluate(rule,r.word) is not None
        assert all(reply(rule,w,mark)==v for w,v in old.book.items())
        assert all(reply(rule,w,mark)==v for w,v in packet['later'])
        enhanced=capture(r.word,lambda w:whole(rule,w))
        assert enhanced.ports is not None
        chosen.append((counts,rule,enhanced.ports))
    assert len(chosen)>1 and len({q[2] for q in chosen})==len(chosen)
    return dict(input=r.word,actual=actual,constant=mark,certificate=certificate,
                alternatives=chosen)


def run(save=False):
    exact=[]
    more=[]
    with gzip.open(DATA/'16-wider.jsonl.gz') as f:
        for line,(ix,r,z) in zip(f,candidates(),strict=True):
            i,answer,rules,error,case,packet=json.loads(line)
            assert i==ix
            if case=='three':
                more.append((i,four(r,z,packet)))
            if case=='open':exact.append((i,invisible(r,z,packet)))
    assert len(more)==4 and len(exact)==22
    record('17-four.jsonl.gz',more,save=save)
    record('17-induction.json',exact,save=save)
    return [(i,sum(not a for t,k,a,b in rows),sorted(set(b for t,k,a,b in rows if not a)))
            for i,rows in more],Counter(bool(s['certificate'][1]) for i,s in exact)
