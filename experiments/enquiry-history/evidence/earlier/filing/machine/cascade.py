"""Continue ordinary work on all surviving ledgers.

All new machinery is here or in the adapter, not in the old worker. A
downstream step is entered by resuming a suspended computation. The only
information from the other office after placement is its ordinary reply.
"""
from .desk import opening, closing, order
from .questions import Reader


def booking(terms):
    prepared,focus,tapes,aim,line=opening(terms)
    if line<0:
        yield ('buy',closing(terms,line)[0])
    else:
        answer=yield ('dial',line)
        yield ('buy',order(terms,line,answer))


def survivors(shelves,slip):
    live={}
    objections=[]
    for i,paper in enumerate(slip['orders']):
        found=None
        if paper['neighbours'] is not None:
            earlier=any(a and not b for a,b in paper['cover'])
            found=shelves.objection(paper['neighbours'],slip['stamp'],earlier)
        objections.append(found)
        if found is None:
            live[i]=(tuple(paper['terms']),tuple(paper['properties']))
    if not live:
        raise ValueError('empty offer')
    if len(set(len(x[1]) for x in live.values()))!=1:
        raise ValueError('misaligned fields')
    return live,objections


def meet(rows):
    """One existing selector for the outward operation that is ready now."""
    keys=tuple(rows)
    r=Reader([rows[i] for i in keys])
    ask=r.consider()
    variants=[[i,rows[i][0]] for i in keys]
    while True:
        if r.state=='waiting':
            response=yield dict(kind='look',fields=ask,proposals=variants)
            if response is None:
                return keys,None,'unavailable'
            if [key for key,value in response]!=list(ask):
                raise ValueError('one complete batch required')
            r.answer(dict(response))
            if r.pending:
                raise ValueError('incomplete reading')
            continue
        if r.state=='settled':
            return tuple(keys[j] for j in r.live),r.action,'settled'
        return tuple(keys[j] for j in r.live),None,r.state


def run(live,step=booking):
    iters={i:step(book) for i,(book,marks) in live.items()}
    reply=None
    while True:
        moves={i:it.send(reply) for i,it in iters.items()}
        rows={i:(m,live[i][1]) for i,m in moves.items()}
        keys,act,state=yield from meet(rows)
        if state!='settled':
            yield dict(kind='stop',why=state,live=keys,
                       proposals=list(moves.items()))
            return
        iters={i:iters[i] for i in keys}
        reply=yield dict(kind='issue',act=act,live=keys,
                         proposals=list(moves.items()))
        if act[0]=='buy':
            return
