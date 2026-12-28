"""Apply a retained directed connection in possible continuations.
The construction rule, the circumference and the two signal alphabets
are gifts. No inherited strength, state, path or trial result enters.
"""
from itertools import product
from copy import deepcopy
from association import Recent


def prepare_first(positions,local):
    stream=Recent(local)
    stream.take(tuple((j,None) for j in positions))
    return stream


def propose(stream,link):
    table=[]
    places=tuple(sorted(stream.lanes))
    open_values='rs'
    for delta in product((-1,0,1),repeat=len(places)):
        targets=tuple((j+d)%6 for j,d in zip(places,delta))
        if len(set(targets))!=len(targets):
            continue
        tmp=deepcopy(stream)
        # Only local appearances and the two ends of the held link enter.
        signals=tmp.take(tuple((j,None) for j in targets))
        allowed=[link[1] if link and x==link[0] else open_values for x,_ in signals]
        table.append((targets,tuple(x for x,_ in signals),tuple(product(*allowed))))
    return tuple(sorted(table))
