"""One contact delivery. The same timing rule serves two ways of registering
a change of direction. No record of earlier contacts is retained.
A live row contains a strength, an indication and a current reversal in A.
B also has the preceding strength. The only persistent data are returned.
"""


def blank(width):
    return (None,) * width, None


def trend(a,b):
    if a is None:
        return 'first'
    return 'rise' if a<b else 'fall' if a>b else 'level'


def from_direction(prior,x):
    last,d=prior if prior else (None,None)
    now=trend(last,x)
    turned=(d=='rise' and now=='fall') or (d=='fall' and now=='rise')
    return x,now,turned


def from_values(prior,x):
    last,older=prior if prior else (None,None)
    turned=older is not None and (older<last>x or older>last<x)
    return x,last,trend(last,x),turned


def arrive(state,signal,update):
    rows,wait=state
    pos,x=signal
    assert 0<=pos<len(rows) and x in range(6)
    old=rows[pos]
    if x==0:
        if old is not None:
            wait=old[:2]
        here=None
    elif old is not None:
        here=update(old[:2],x)
    else:
        here=update(wait,x)
        wait=None
    return rows[:pos]+(here,)+rows[pos+1:],wait


def indications(state):
    return tuple(row[-2:] if row else None for row in state[0])
