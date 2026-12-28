"""A material record of what to do on returning to an operation.

The added commitment is to make the *next command* executable for returns
so far admitted. There is no table of which dial, reply, control, owner or
order is relevant. The address is set by public observations still possible
on return. Partial instructions at disjoint addresses can coexist.
"""
from .questions import questions
from .cascade import booking, meet


class Journal:
    def __init__(self):
        self.seen=[]

    def enter(self,act,ports,response,remaining):
        self.seen.append((act,ports,response,remaining))

    def returns(self,act,ports):
        out={}
        for i,(a,p,b,r) in enumerate(self.seen):
            if a==act and p==ports:
                out.setdefault((b,r),[]).append(i)
        return out


def project(signs,ports):
    return tuple(signs[j] for j in ports)


def imagine(book,act,answer):
    # Replay a copy of the suspended work to the boundary, never the
    # outside action. One remembered reply, no access to a possible future.
    c=booking(book)
    if next(c)!=act:
        raise RuntimeError('wrong continuation')
    return c.send(answer)


def instruction(live,act,ports,archive,predict=imagine):
    # Each occurrence supplies an observation. Keep repeated origins even
    # though the program may write the same address only once per case.
    records=archive.returns(act,ports)
    cells={}
    for response,after in records:
        for i,(book,signs) in live.items():
            addr=(response,after,project(signs,after))
            cells.setdefault(addr,{})[i]=predict(book,act,response)
    rows=[]
    for address,writes in cells.items():
        # This is the old discrimination rule, used on an attempted write.
        fields,why=questions([(move,project(live[i][1],ports))
                              for i,move in writes.items()])
        rows.append(dict(address=address,from_visits=records[address[:2]],
                         writes=list(writes.items()),status=why,
                         distinguish=tuple(ports[k] for k in fields)))
    return rows


def restrict(live,ports,read):
    if [i for i,v in read]!=list(ports):
        raise ValueError('missing physical answer')
    out={i:x for i,x in live.items() if all(x[1][j]==v for j,v in read)}
    if not out:
        raise ValueError('observations inconsistent')
    return out


def assemble(rows,indices):
    table={}
    for row in rows:
        for i,move in row['writes']:
            if i in indices:
                if table.setdefault(row['address'],move)!=move:
                    raise ValueError('two different operations left at one address')
    return table


def consult(table,response,frames):
    # Every candidate address is a conjecture. The observed signs arrive
    # only after a request. The stored instruction is the source of the act.
    rows={i:(move,address[2]) for i,(address,move) in enumerate(table.items())
          if address[:2]==(response,frames)}
    if not rows:
        raise ValueError('outside the stored rule')
    return rows


def execute(rows,frames,extra):
    """Translate requests for the visible fields to the physical readers."""
    op=meet(rows)
    msg=None
    while True:
        try:
            y=op.send(msg)
        except StopIteration as done:
            return done.value,extra
        js=y['fields']
        physical=tuple(frames[j] for j in js)
        stamp=yield dict(y,fields=physical,**extra)
        extra={}
        if stamp is None or [j for j,v in stamp]!=list(physical):
            raise ValueError('read only the available fields')
        msg=[(k,v) for k,(_,v) in zip(js,stamp,strict=True)]


def work(live,archive,predict=imagine):
    """The material offered to the next command comes from the office.
    Only the history of earlier visits is available while writing the card.
    """
    ports=tuple(range(len(next(iter(live.values()))[1])))
    moves={i:(next(booking(b)),s) for i,(b,s) in live.items()}
    which,act,why=yield from meet(moves)
    if why!='settled':
        yield dict(kind='stop',why=why,phase='start')
        return
    active={i:live[i] for i in which}
    if act[0]=='buy':
        yield dict(kind='issue',act=act,via='direct')
        return
    card=instruction(active,act,ports,archive,predict)
    info=dict(written=card,active=which)
    if any(row['status']=='inseparable' for row in card):
        yield dict(kind='stop',why='inseparable',phase='card',**info)
        return
    # Combine simultaneously applicable requests. One reason can make
    # another reading superfluous in particular cases. No price is assigned.
    take=sorted({j for row in card for j in row['distinguish']})
    if take:
        got=yield dict(kind='look',fields=take,**info)
        active=restrict(active,take,got)
        info={}
    table=assemble(card,active)
    response,frames=yield dict(kind='issue',act=act,table=list(table.items()),
                                remaining=tuple(active),**info)
    if type(response) is not bool or tuple(sorted(set(frames)))!=frames or not set(frames)<=set(ports):
        raise ValueError('invalid return')
    archived=any(a[:2]==(response,frames) for a in table)
    archive.enter(act,ports,response,frames)
    if archived:
        ready=consult(table,response,frames)
    else:
        # No card. Go on with the job as in the first comparison, given
        # the observations actually left when the worker returned.
        ready={i:(imagine(b,act,response),project(s,frames))
               for i,(b,s) in active.items()}
    via='card' if archived else 'fresh'
    (keys,move,status),rest=yield from execute(ready,frames,dict(via=via,ready=list(ready.items())))
    if status=='settled':
        yield dict(kind='issue',act=move,route=via,**rest)
    else:
        yield dict(kind='stop',why=status,phase='return',route=via,**rest)
