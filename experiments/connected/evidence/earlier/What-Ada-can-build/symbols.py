"""Plan 18. Outside devices and follow-up uses."""
from itertools import product,permutations
from collections import Counter
from record import record
from stretches import Stretches,interact
from functools import lru_cache

ALPHABET=tuple("qruv")
TEXT=tuple('qruuv')
LAWS=((2,2),(1,3),(3,1))
REJECT=('reject',)


class Effect:
    """This outside device consumes a completed word from right to left.
    It emits no parse trace, argument count or position."""
    def __init__(self,counts,letters=ALPHABET,mode='ordinary'):
        self.ops=dict(zip(letters[:2],counts,strict=True))
        self.constants=dict(zip(letters[2:],(0,1),strict=True))
        self.mode=mode

    def __call__(self,word):
        def return_value():
            stack=[]
            for token in reversed(word):
                if token in self.constants:stack.append(self.constants[token])
                else:
                    arity=self.ops[token]
                    if len(stack)<arity:return REJECT
                    v=sum(stack.pop() for _ in range(arity))%2
                    stack.append(v)
            return ('return',stack[0]) if len(stack)==1 else REJECT
        contact=return_value()
        if self.mode=='flat' and contact!=REJECT:return ('return',0)
        if self.mode=='combined':return ('return',0)
        return contact


def capture(word,effect,bound=None):
    s=Stretches(len(word) if bound is None else bound)
    for mark in word:s.take(mark)
    interact(s.activity(),effect)
    return s


def log(s):
    return dict(read=s.sequence,attempts=s.tried,active=tuple(s.returns.items()),
                absent=s.unread,state=s.state,ports=s.ports)


def original(save):
    recipients=[]
    records=[]
    for law in LAWS:
        response=Effect(law)
        base=capture(TEXT,response)
        assert base.state=='organised'
        assert tuple(len(a) for e,a in base.ports)==law+(0,0,0)
        assert base.ports[1][0]==law[1]+2
        recipients.append(base)
        values=[(end,response(TEXT[:2]+end)) for end in product('uv',repeat=3)]
        single=[response((m,)) for m in TEXT]
        lost=TEXT[1:base.ports[1][0]]
        gap=capture(TEXT,lambda word:None if word==lost else response(word))
        limited=capture(TEXT,response,4)
        assert gap.ports is None and gap.unread==[(1,len(lost)+1)]
        assert limited.ports is None
        flat=capture(TEXT,Effect(law,mode='flat'))
        combined=capture(TEXT,Effect(law,mode='combined'))
        assert flat.ports==base.ports and combined.ports is None
        records.append(dict(law=law,whole=values,individual=single,
          state=log(base),gap=log(gap),short=log(limited),flat=log(flat),
          combined=log(combined),prepared=list(base.place())))
    for key in ('whole','individual','combined'):
        assert all(row[key]==records[0][key] for row in records)
    record('14-prior.json',records,save=save)
    return recipients


def follow(recipients,save):
    rows=[]
    for u,s in enumerate(recipients):
        effect=Effect(LAWS[u])
        original=interact(s.again(),effect)
        assert len(original)==15 and all(row[-1]!=REJECT for row in original)
        assert all(len(row[3])==len(TEXT)-(row[1]-row[0])+1 for row in original)
        exchanges=[]
        for v,t in enumerate(recipients):
            changed=interact(s.again(t.ports),effect)
            restored=interact(s.again(),effect)
            assert restored==original
            replies=[(i,j,out) for i,end,j,word,out in changed if out==REJECT]
            assert len(replies)==(0 if u==v else 3) and all(i==1 for i,j,out in replies)
            # Private feedback is held fixed, external law varied.
            external=Effect(LAWS[v])
            test=capture(TEXT,effect)
            own=interact(test.again(),effect)
            remote=interact(test.again(),external)
            assert own==original
            assert (own==remote)==(u==v)
            exchanges.append(dict(ports_from=v,exchanged=changed,restored=restored,
                                  identical_private=own,external=remote))
        rows.append(dict(ordinary=original,swaps=exchanges))
    record('14-second.json',rows,save=save)
    return [next(w for w in r['ordinary'] if w[0]==1 and w[2]==2) for r in rows]


def renamings(recipients,save):
    cases=[]
    for law,ref in zip(LAWS,recipients):
        for letters in permutations('2345'):
            translation=dict(zip(ALPHABET,letters))
            z=Effect(law,letters)
            s=capture(tuple(translation[c] for c in TEXT),z)
            assert s.ports==ref.ports
            later=interact(s.again(),z)
            assert [(i,e,j,o) for i,e,j,t,o in later]==[
                (i,e,j,o) for i,e,j,t,o in interact(ref.again(),Effect(law))]
            cases.append((law,letters,s.sequence,s.ports,later))
    record('14-new-marks.jsonl.gz',cases,save=save)


@lru_cache(None)
def grow(law,n):
    # Separate generation from the leaves, recording the actual roles
    # before converting the result into a one-way stream.
    if n==1:return tuple(((c,),((1,()),)) for c in 'uv')
    trees=[]
    for root,k in zip('qr',law):
        for split in product(range(1,n),repeat=k):
            if sum(split)!=n-1:continue
            for children in product(*(grow(law,d) for d in split)):
                text=(root,)
                branches=[]
                ports=[]
                for seq,rows in children:
                    at=len(text)
                    ports.append(at)
                    text+=seq
                    branches.extend((at+end,tuple(at+i for i in line)) for end,line in rows)
                trees.append((text,((n,tuple(ports)),*branches)))
    return tuple(trees)


def broad(save):
    checks=[]
    totals={}
    for law in product((1,2,3),repeat=2):
        effect=Effect(law)
        number=Counter()
        for n in range(1,8):
            trees=grow(law,n)
            assert len(set(w for w,t in trees))==len(trees)
            assert set(w for w,t in trees)=={w for w in product(ALPHABET,repeat=n)
                                                if effect(w)!=REJECT}
            for seq,truth in trees:
                r=capture(seq,effect)
                assert r.ports==truth
                received=interact(r.again(),effect)
                assert all(w[-1]!=REJECT for w in received)
                number[n]+=1
                checks.append((law,seq,truth,len(r.tried),len(received)))
        totals[str(law)]=dict(number)
    extra=capture(tuple('uv'),lambda seq:('return',0) if ''.join(seq) in ('u','v','uv') else REJECT)
    assert extra.state=='several ends' and extra.ports is None
    record('14-trees.jsonl.gz',checks,save=save)
    record('14-range.json',dict(counts=totals,other_convention=log(extra)),save=save)
    return len(checks),totals


def run(save=False):
    s=original(save)
    result=follow(s,save)
    renamings(s,save)
    return result,broad(save)
