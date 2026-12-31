"""No later sender. Intervene during an earlier write or just before final use."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from field import State
from histories import bits, films
from twelve import build


def gains(t, state):
    return tuple(F(sum(row)-sum(t.initial.loads[i]),t.scale)
                 for i,row in enumerate(state.loads[:t.n]))


def move(t, state, changes, redirect):
    effect = []
    for x,y,value in changes:
        effect.append((x,y,-value))
        if redirect:
            effect += [(x,'L',value),(y,'L',value)]
    result = t.change(state,effect)
    if redirect:
        assert gains(t,result) == gains(t,state)
    return result


def run(t, a, b, early=(), how='erase', late=(), redirect=False):
    state = t.initial
    record, edits, intermediate = [], {}, {}
    for i,(high,mid) in enumerate(t.prefix(a,b)+t.suffix(None),1):
        if i == 28 and late:
            state = move(t,state,[c for k in late for c in edits[k]],redirect)
            record[-1] = state
        if i in (14,28):
            intermediate[i] = tuple(t.amount(state,j) for j in t.V)
        before = state
        state = t.visit(state,high,mid)
        if i in (9,15):
            x = sorted(t.active(state))
            changes = [(u,v,t.strength(state,u,v)-t.strength(before,u,v))
                       for u,v in combinations(x,2)]
            edits[i] = changes
            if i in early:
                if how == 'erase':
                    state = State(state.pulses,before.loads)
                elif how == 'redirect':
                    state = move(t,state,changes,True)
                elif how == 'one':
                    assert len(x) <= 2
                    state = t.visit(before,high,mid,skip=x[-1] if len(x)==2 else None)
                else:
                    raise ValueError(how)
        record.append(state)
    return record,intermediate


def mask(t, x):
    return ''.join(str(i) for i in range(t.n) if x & (1<<i))


def named(t):
    data = []
    for a in (3,65):
        for visits in [(),(9,),(15,),(9,15)]:
            first = a if 9 not in visits else 0
            second = 3 if 15 not in visits else 0
            expect = 3 & (first | second)
            base,dr = run(t,a,3)
            states,test = run(t,a,3,visits)
            assert all(u.pulses==v.pulses for u,v in zip(base[:-1],states[:-1]))
            assert t.visible(states[-1]) == expect
            for j in range(t.n):
                missing = int(9 in visits and bool(a>>j & 1)) + int(15 in visits and j<2)
                assert test[28][j] == dr[28][j] - 3*missing*t.t
            ordinary,_ = run(t,a,3,visits,'one')
            assert t.visible(ordinary[-1]) == expect
            assert all(u.pulses == v.pulses for i,(u,v) in enumerate(zip(states,ordinary),1)
                       if i not in visits)
            moved,_ = run(t,a,3,visits,'redirect')
            last,_ = run(t,a,3,late=visits)
            end,_ = run(t,a,3,late=visits,redirect=True)
            assert t.visible(last[-1])==expect
            assert t.visible(moved[-1])==t.visible(end[-1])==3
            data.append(dict(first=mask(t,a),omitted=visits,
                             output=mask(t,expect),drive=[str(v) for v in test[28][:2]]))
    return data


def touching(n,pair):
    i,j = [x for x in range(n) if pair & (1 << x)]
    return j-i in (1,n-1)


def survey(n,rounded):
    t=build(n,rounded)
    counts=Counter()
    first_exception=None
    for a,b,_ in films(n,2):
        old,new = touching(n,a),touching(n,b)
        hypoth = b & ((a if old else 0) | (b if new else 0))
        states,dr = run(t,a,b)
        result = t.visible(states[-1])
        counts['trials'] += 1
        counts['nonempty'] += bool(result)
        counts['recall_changed'] += t.visible(states[13])!=b
        counts['conflicts'] += hypoth != result
        if hypoth != result and not first_exception:
            first_exception=[a,b,hypoth,result]
        if n<=15:
            assert result==hypoth,(n,a,b,hypoth,result)
            assert t.visible(states[13])==b
            assert all(t.visible(states[i-1])==0 for i in (25,26))
            if not rounded:
                for j in range(n):
                    writes = int(old and bool(a>>j & 1))+int(new and bool(b>>j & 1))
                    truth=(3*writes-F(5,2))*t.t-2*F(1,n-2)*int(not b>>j & 1)
                    assert truth == dr[28][j]
    return dict(n=n,rounded=rounded,counts=counts,first_exception=first_exception)


def transition(n,rounded):
    t=build(n,rounded)
    x,d=run(t,3,6)
    early,_=run(t,3,6,(9,))
    ordinary,_=run(t,3,6,(9,),'one')
    redirect,_=run(t,3,6,(9,),'redirect')
    late,_=run(t,3,6,late=(9,))
    if not rounded:
        assert d[14][0]==2*t.t-F(1,n-2)
    assert t.visible(x[13]) == (6 if n<=15 else 7)
    assert t.visible(x[14]) == (6 if n<=15 else 2)
    assert t.visible(early[13])==t.visible(early[14])==6
    assert t.visible(early[27])==t.visible(ordinary[27])==6
    assert t.visible(x[27])==t.visible(redirect[27])==(6 if n<=15 else 2)
    assert t.visible(late[27])==(6 if n<=15 else 0)
    return dict(n=n,rounded=rounded,drive_at_14=str(d[14][0]),
                recall=mask(t,t.visible(x[13])),then=mask(t,t.visible(x[14])),
                intact=mask(t,t.visible(x[27])),early=mask(t,t.visible(early[27])),
                late=mask(t,t.visible(late[27])),drive_at_28=list(map(str,d[28][:3])))


if __name__ == '__main__':
    cases = [named(build(7,r)) for r in (False,True)]
    changes = [transition(n,r) for n in range(7,26) for r in (False,True)]
    totals = [survey(n,r) for n in range(7,18) for r in (False,True)]
    print(json.dumps(dict(named=cases,transition=changes,sweep=totals),indent=2,sort_keys=True))
