"""Recipient and examiner. Local integer updates without colours or a named origin.

Ends are indexed 0..n-1 individually within each picture for wiring.
Only the examiner measures sums of squares, compares successive gates,
recognises global rest or sees possible movements.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Supply:
    K: int
    D: int
    permanent: bool

    def constants(self):
        k, d = self.K, self.D
        assert 1 <= d <= k
        m = k * d
        q = (8 if self.permanent else 16) * m * m
        r = 1 if self.permanent else 8 * k * m
        return m, q, r, 2 * k * q * q // d


def update(p, pairs, live, n, grant, *, weak=True, delay=0):
    """One local visit. Only the examiner ever removes the weak report
    or delays closures. Pair positions identify connections in the wiring.
    """
    m, q, r, _ = grant.constants()
    total = [0] * (2*n)
    outputs = []
    y = []
    passing = 0
    for i, (u, v) in enumerate(pairs):
        diff = p[u] - p[n+v]
        y.append(diff)
        mask = 1 << i
        if grant.permanent:
            keep = live & mask and (diff > -grant.K*q or delay & mask)
            x = max(4*m if weak else 0, diff) if keep else 0
        else:
            keep = 2*diff > -3*grant.K*q
            x = max(0, r*diff, diff + 4*grant.K*q if weak else 0)
        if keep:
            passing |= mask
        outputs.append(x)
        total[u] += x
        total[n+v] += x
    div = 2 * grant.D * r
    delta = []
    for i, sent in enumerate(total):
        w = r*q - sent if i < n else sent - r*q
        delta.append(w // div if w >= 0 else -((-w) // div))
    return passing, y, outputs, total, delta


def read(colours, pairs, passing, n):
    """Return each red signal before and after pooling by later point."""
    sent = []
    pooled = [False] * n
    for i, (u, v) in enumerate(pairs):
        pulse = bool((passing >> i) & 1 and colours[u])
        sent.append(pulse)
        pooled[v] |= pulse
    return sent, pooled


def sample(n, pairs, grant, *, weak=True, hold=None, record=None):
    """Examiner. Tick t inspects p after t updates, before update t+1.
    Gates at t include any closure made using p(t). Skip a constant tail.
    hold can defer one indicated closure once. record is read-only.
    """
    m, q, r, allotted = grant.constants()
    assert n <= grant.K and len(pairs) == len(set(pairs)) <= m
    for col in (0, 1):
        ends = [e[col] for e in pairs]
        assert set(ends) == set(range(n))
        assert all(ends.count(x) <= grant.D for x in ends)
    p = [0] * (2*n)
    live = every = (1 << len(pairs)) - 1
    changes = []
    spend = 0
    delayed = None
    for t in range(allotted):
        args = p, pairs, live, n, grant
        passing, y, x, totals, delta = data = update(*args, weak=weak)
        if hold is not None and delayed is None and not (passing >> hold) & 1:
            assert grant.permanent
            delayed = t
            passing, y, x, totals, delta = data = update(*args, weak=weak, delay=1 << hold)
        if record:
            record(t, p, data)
        if passing != live:
            changes.append([t, live & ~passing, passing & ~live])
        every &= passing
        live = passing
        if grant.permanent:
            assert live == every
        if not any(delta) and t != delayed:
            assert update(p, pairs, live, n, grant, weak=weak) == data
            err = sum(abs(x - r*q) for x in totals)
            assert err < 4 * grant.K * grant.D * r
            assert max(map(abs, p), default=0) <= spend
            if weak and hold is None:
                bound = 4*grant.K+1 if grant.permanent else 6*grant.K
                assert 4 * grant.D * spend <= bound*q*q and spend < allotted
            return dict(settled=t, allotted=allotted, changes=changes, live=live,
                        kept_throughout=every, p=p, differences=y, sent=x,
                        discrepancy_numerator=err, discrepancy_denominator=r*q,
                        square_sum=spend, delayed=delayed)
        for i, h in enumerate(delta):
            spend += h*h
            p[i] += h
    raise AssertionError('no unchanged update by common time')
