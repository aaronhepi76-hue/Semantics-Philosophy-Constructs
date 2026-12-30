"""Run the specified contacts on the original exact thirteen-site field.
All extra book-keeping and interventions belong to the investigator.
"""
from dataclasses import dataclass
from paths import (State, active, base, F, G, ix, mask, put, q, send, twelve,
                   unit, who)
from study import intercept, NAMES


def begin():
    return base(2, 0)


@dataclass(frozen=True, slots=True)
class Block:
    cue: State
    sent: State
    picture: State
    group: State
    second: State
    seen: State
    receipt: State
    returned: State
    fixed: State
    first_g: State
    end: State

    def pulses(self):
        return active(self.picture, 'j'), active(self.second, 'j')

    def upstream(self):
        return (self.cue, self.sent, self.picture, self.group, self.second,
                self.fixed, self.first_g, self.end)


def one(s, pic, *, low4=False, arm='h', group=G, late=False,
        recipient=None, cut=False, before=None, omit=False):
    """recipient=None omits the optional contact. '' gives a high 6 only.
    before=None means no extra 6. True inserts it before receipt, False after.
    Only late, cut and omit edit state directly.
    """
    assert arm in ('h','l') and group in (G,'256789j')
    assert recipient in (None,'','h','l')
    assert not (recipient is None and (before is not None or cut or omit))
    cue = send(s, pic)
    sent = send(cue, '58', '2o')
    picture = send(sent, '', 'j' if low4 else '4j')
    signals = send(picture, '134'+arm)
    second = send(signals, '6', 'j')
    seen = send(second, '6') if before is True else second
    if cut:
        seen = intercept(seen, 'j')
    receipt = seen if recipient is None else send(seen, '6', recipient)
    returned = receipt
    if omit:
        edge = '6'+recipient
        returned = put(returned, edge, q(seen,edge))
    if before is False:
        returned = send(returned, '6')
    if late:
        returned = put(returned, '4j', q(s, '4j'))
    fixed = send(returned, '456')
    first_g = send(fixed, group)
    end = send(first_g, group)
    return Block(cue,sent,picture,signals,second,seen,receipt,returned,
                 fixed,first_g,end)


def counts(s,t):
    """Inspection after t blocks. Never used for the next field update."""
    r = q(s,'4j')-5
    m = q(s,'6j')-6-F(t,3)
    assert r.denominator == m.denominator == 1 and 0 <= min(r,m) <= max(r,m) <= t
    return int(r),int(m)


def numbers(s,t):
    r,m = counts(s,t)
    return r+m-t,1+t-2*r+m


def history(word, s=None):
    if s is None:
        s = begin()
    for p in word:
        s = one(s,p).end
    return s


def repeat(s,p,n):
    for _ in range(n):
        s = one(s,p).end
    return s


def row(s, site):
    return s.loads[ix(site)]


def scaled(s, site):
    v = twelve(s, site)
    assert v.denominator == 1
    return int(v)


def edges(s,z):
    return {a+b: str(q(z,a+b)-q(s,a+b)) for i,a in enumerate(NAMES)
            for j,b in enumerate(NAMES) if j>i and s.loads[i][j] != z.loads[i][j]}
