"""When can different private strengths make an ordinary difference?"""
import sys
from collections import Counter
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from body import operate, SETUPS, VALUES
from pause import E, OFFERS, DELAYS, L, main_stream, busy_stream, run, moves
from reconstruct import ContactBank
from timing import Deferred, example, observed
from trials import output

TRIPLE = ((0, E, 4), (1, E, 3), (4, E, 1))


class AtRelease(ContactBank):
    """Hold changes while a direct request prevents a spontaneous movement."""
    def __init__(self, *args):
        super().__init__(*args)
        self.waiting = Counter()

    def prepare(self, t, report):
        now = set() if report is None else {g[-1] for g in report['grounds']}
        if self.support != now:
            self.waiting.update(self.pending)
        self.pending = ()
        if report is None or report['ask'] is None:
            self.weights.update(self.waiting)
            self.waiting.clear()
        return super().prepare(t, report)


def suspended(until, *, omit=()):
    """Examiner intervention. Hold the three gains made at 29 until the stated time."""
    class Suspension(ContactBank):
        def prepare(self, t, report):
            if t == 29:
                assert all(k in self.pending for k in TRIPLE)
                assert self.support != {g[-1] for g in report['grounds']}
                self.pending = tuple(k for k in self.pending if k not in TRIPLE)
            if t == until:
                self.weights.update(k for k in TRIPLE if k not in omit)
            return super().prepare(t, report)
    return Suspension


def full_view(record):
    return moves([x['event'] for x in record])


def comparison(stream, kind):
    events = run(6, stream, mechanism=kind, detail=True)
    n = len(stream) - 7
    pickup = events[n]['event']
    assert pickup['request'] is None and pickup['move'] is not None
    assert events[n+5]['event']['request'] == E
    return dict(force=pickup['force'][E], reached=int(E in pickup['strokes']),
                reply=events[n+5]['event']['heard'],
                forecast=events[n+6]['event']['move']['forecast'])


def separated():
    for d, bit, gap in product((0, 1), OFFERS, (0, 1)):
        baseline = busy_stream(d, bit, 0, [None]*4)
        stream = baseline[:30] + [(None, {})]*gap + baseline[30:]
        tested = [('standard', ContactBank), ('wait_for_idle', Deferred), ('wait_for_free', AtRelease)]
        if not gap:
            tested.extend(('release_' + str(t), suspended(t)) for t in range(29, 36))
            tested.extend(('omit_' + str(k[0]), suspended(29, omit=[k])) for k in TRIPLE)
        for name, kind in tested:
            r = comparison(stream, kind)
            lose = (not gap and name in ('wait_for_idle', 'release_35')) or name.startswith('omit')
            assert r['reached'] == int(not lose)
            assert r['force'] == (2 if name.startswith('omit') else 0 if lose else 3)
            assert r['reply'] == (None if lose else bit)
            assert r['forecast'] == (None if r['reply'] == 1 else 0)
            yield dict(early=d, offered=bit, inserted=gap, mechanism=name, step=34+gap, **r)


def older():
    for setup, bits in product(SETUPS, VALUES):
        base = operate(setup,bits)
        slow = operate(setup,bits,mechanism=AtRelease)
        assert base.probe.slots == slow.probe.slots and observed(base) == observed(slow)
    base = example(ContactBank, (0,0,0,0,0), (0,1), at=30)
    # Keep the unspent gains. Only the already entered strength is cleared.
    def clear(t, worker, bank, snap):
        if t == 30:
            bank.weights[4,1,4] = 0
    alternate = operate((0,0,0,0,0), mechanism=AtRelease, inspect=clear)
    assert base.motion == 0 and alternate.motion == 1
    assert observed(base)[:49] == observed(alternate)[:49]
    for d,pulse,cover,delay in product((0,1), OFFERS,(E,L,None),DELAYS):
        s = main_stream(d,pulse,cover,delay)
        assert full_view(run(5,s)) == full_view(run(5,s,mechanism=AtRelease))


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    older()
    output(separated())
