"""Six-contact loss of access and use of an old mark on a later job.

The first question here is what reached the old body. The last two columns
are tests applied outside that body. The complete external gap stays outside.
"""
import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pause import E, OFFERS, busy_stream, written, run
from reconstruct import ContactBank
from timing import Deferred
from closure import AtRelease, full_view
from states import fields
from trials import output


def tested_external(b, gap):
    """Defined only relative to a real past mark b, even if it has since expired."""
    if b is None:
        return None, None
    arrivals = [b] + [v for v in gap if v is not None]
    return int(arrivals[-1] == b), int(all(v == b for v in arrivals))


def groups():
    for dup, b, wait in product((0,1), OFFERS, (0,1)):
        sample = None
        for gap in product(OFFERS, repeat=4):
            states = []
            def save(t, worker, bank):
                if t == 34:
                    assert E not in worker.rows[-1] and worker.target is None
                    assert bank.retained.get(E, (None, None))[1] == b
                if t >= 35 + wait:
                    states.append((fields(worker, ordered=True), fields(bank, ordered=True)))
            tape = busy_stream(dup,b,wait,gap)
            record = run(6,tape,check=save)
            delayed = run(6,tape,mechanism=Deferred)
            free = run(6,tape,mechanism=AtRelease)
            assert full_view(free) == full_view(record)
            assert record[34]['event']['strokes'] == [E] and record[34]['event']['request'] is None
            assert delayed[34]['event']['strokes'] == []
            assert full_view(record[:34]) == full_view(delayed[:34])
            assert all(E not in x['event']['strokes'] for x in record[35:-2])
            assert len(states) == 6
            actual = states, record[-6:]
            if sample is None:
                sample = actual
            assert actual == sample
            at = record[-2]
            heard = at['event']['heard']
            assert at['event']['request'] == E and heard == (None if wait else b)
            assert at['source'] == (34 if heard is not None else None)
            answer = record[-1]['event']['move']['forecast']
            assert answer == (None if heard == 1 else 0)
            assert delayed[-2]['event']['heard'] is None
            latest, always = tested_external(b,gap)
            yield dict(dup=dup, captured=b, wait=wait, gap=written(gap), equal_steps=len(states),
                       heard=heard, answer=answer, source=at['source'],
                       delayed_heard=delayed[-2]['event']['heard'], latest=latest, unbroken=always)


def replacement():
    for dup, b, wait, other, now in product((0,1),OFFERS,(0,1,6),OFFERS,OFFERS):
        tape = busy_stream(dup,b,wait,[other]*4,now)
        seq = run(6,tape)
        end = seq[-2]
        assert all(E not in x['event']['strokes'] for x in seq[35:-2])
        assert end['event']['request'] == E and end['event']['move']['forecast'] == 0
        expected = now if now is not None else None if wait else b
        assert end['event']['heard'] == expected
        assert end['source'] == (39+wait if now is not None else 34 if expected is not None else None)
        assert seq[-1]['event']['move']['forecast'] == (None if expected == 1 else 0)
        yield dict(dup=dup, captured=b, wait=wait, repeated=other, now=now,
                   source=end['source'], heard=expected, answer=seq[-1]['event']['move']['forecast'])


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Keep assertions enabled.')
    if len(sys.argv) == 1:
        output(groups())
    elif sys.argv[1:] == ['--replacement']:
        output(replacement())
    else:
        sys.exit('python3 -ISB current.py [--replacement]')
