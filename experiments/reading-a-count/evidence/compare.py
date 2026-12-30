"""Examiner checks on actual fields. No planning from any of the outcomes."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fractions import Fraction
from itertools import combinations
from bench import actors, active, q, label, d, give, mask, scale
from field import State
from schedule import J, prefix, perform, future, ListOfContacts
from separate import walk


def z(state, i=J):
    value = d(state,i,'S') + Fraction(1,len(actors(state))-2)
    assert value.denominator == 1
    return int(value)


def histories(sites, values):
    """Realise the counts twice, varying grouping, order, past successes and offers."""
    recipients = sites[1:-1]
    m = len(recipients)
    assert set(values) <= set(recipients)
    dense = [(''.join(i for i in recipients if values.get(i,0)>j), '')
             for j in range(max(values.values()))] or [('', '')]
    loose = [(recipients,recipients[::-1]+recipients)]
    loose += [(i,'') for i in recipients[::-1] for _ in range(values.get(i,0))]
    loose += [('', '')]
    states = tuple(prefix(m, seq) for seq in (dense,loose))
    assert states[0] != states[1]
    for s in states:
        assert all(z(s,i)==values.get(i,0) for i in recipients)
    return states


def loads(state):
    return {(a,b):q(state,a,b) for a,b in combinations(actors(state),2)}


def replay(state, plan, omit=None):
    """Every step from Q and means and also from scaled integer rows."""
    sites = actors(state)
    n = len(sites)
    levels = loads(state)
    missed = None
    if omit is not None:
        tag, sender = omit
        [(i, middle)] = [(i,c.middle) for i,c in enumerate(plan.contacts,1) if c.key==tag]
        missed = (i,sender,middle)
    independent = walk(sites,label(state),levels,plan.contacts,miss=missed)
    for tick,(expected, (high,middle,key)) in enumerate(zip(independent,plan.contacts,strict=True),1):
        if missed and tick==missed[0]:
            state = State(state.pulses & ~mask(n,missed[1]),state.loads)
        state = give(state,high,middle)
        assert expected == label(state), (tick,key)
        for (a,b),actual in levels.items():
            assert actual*scale(n) == state.loads[sites.index(a)][sites.index(b)], (tick,a,b)
    return state


def at(plan, tag='read'):
    [i] = [i for i,c in enumerate(plan.contacts,1) if c.key==tag]
    return i


def checked(old,plan,answer,miss=None,second=False):
    changes = {miss[0]:('drop',miss[1])} if miss else None
    run = perform(old,plan,changes)
    assert active(run.reads['read'].after,J)==int(answer)
    future(old,run.final,plan.gain)
    if second:
        assert replay(old, plan, miss) == run.final
    return run


def fixed(builder, sj, jc):
    builder.count('S'+J,sj)
    builder.count('C'+J,jc)
    return builder.finish()


def no_completion(contacts):
    return ListOfContacts(contacts, 0, len(contacts))
