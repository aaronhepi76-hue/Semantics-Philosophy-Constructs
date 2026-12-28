"""A second way of changing the connections. Can the examining process tell?"""
import sys
from pathlib import Path
from itertools import product

sys.path.insert(0, str(Path(__file__).resolve().parent))
from body import SETUPS, VALUES, operate
from reconstruct import ContactBank, LINK
from trials import output, digits


class Deferred(ContactBank):
    """Hold every change until the first step with no comparison in progress."""
    def __init__(self, *args):
        super().__init__(*args)
        self.waiting = []

    def prepare(self, t, report):
        now = set() if report is None else {g[-1] for g in report['grounds']}
        if self.support != now:
            self.waiting.extend(self.pending)
        self.pending = ()
        if report is None:
            self.weights.update(self.waiting)
            self.waiting.clear()
        return super().prepare(t, report)


def observed(a):
    # Compare actual behaviour and the comparison worker, without the private
    # forces or impulses which might have lost precedence to a request.
    return [(t['edge'], t['rails'], t['request'], t['strokes'], t['move'],
             t['sampled'], t['heard']) for t in a.events]


def example(body, setting, values, at=None, clear_waiting=False):
    def inspect(t, worker, bank, log):
        pending = getattr(bank, 'waiting', [])
        if t == at:
            bank.weights[LINK] = 0
            if clear_waiting:
                pending[:] = [k for k in pending if k != LINK]
        log[t] = (bank.weights[LINK], pending.count(LINK))
    return operate(setting, values, mechanism=body, inspect=inspect)


def compare(setting, values, at=None, clear_waiting=False):
    fast, slow = (example(b, setting, values, at, clear_waiting)
                  for b in (ContactBank, Deferred))
    left, right = observed(fast), observed(slow)
    first = next((t for t, pair in enumerate(zip(left, right, strict=True))
                  if pair[0] != pair[1]), None)
    if at is None:
        assert first is None
        assert fast.probe.slots == slow.probe.slots
        assert all(fast.snapshots[t][0] == sum(slow.snapshots[t]) for t in fast.snapshots)
    return fast, slow, first


def table():
    # Keep the common baseline and single clearance separate.
    for values, k in product(VALUES, SETUPS):
        a, b, _ = compare(k, values)
        x, y, first = compare(k, values, 30)
        u, v, after = compare(k, values, 30, True)
        assert after is None
        yield dict(values=digits(values), setting=digits(k), indications=digits(a.probe.slots),
                   ordinary_agree=1, actual_move=a.motion,
                   immediate30=a.snapshots[30][0], deferred30=b.snapshots[30][0],
                   waiting30=b.snapshots[30][1], clear_immediate49=x.motion,
                   clear_deferred49=y.motion, first_difference='-' if first is None else first,
                   clear_both_immediate=u.motion, clear_both_deferred=v.motion)


def windows():
    # Inspect time of clearance at all settings for 01. Repeat the focal example
    # for each of the four pairs, keeping the actual readings constant within a pair.
    for t in range(24, 49):
        rows = []
        for k in SETUPS:
            x, y, first = compare(k, (0, 1), t)
            _, _, other = compare(k, (0, 1), t, True)
            assert other is None
            rows.append((x.motion, y.motion, first))
        for values in VALUES:
            x, y, first = compare((0,0,0,0,0), values, t)
            assert (x.motion, y.motion, first) == rows[0]
        xx, yy, f = rows[0]
        yield dict(clear_after=t, immediate49=xx, deferred49=yy, first_difference=f or '-',
                   differences_among_32=sum(a!=b for a,b,_ in rows),
                   prior_differences=sum(a is not None and a < 49 for _,_,a in rows),
                   differences_with_waiting_cleared=0)


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    if sys.argv[1:] == ['--windows']:
        output(windows())
    elif len(sys.argv) == 1:
        output(table())
    else:
        sys.exit('python3 -ISB timing.py [--windows]')
