"""Local rules for one persistent circuit and two alternatives.

A report connects one directed pair of places. No outside switch state,
number of outstanding events or time is an argument of this receiver.
Integers 0 and 1 denote the terminal locations. Each has its own wiring.
"""
import hashlib
import importlib.util
from pathlib import Path

OLD = Path(__file__).resolve().parents[2] / 'continuity/evidence/receiving.py'
SHA = '827632639810541f46e4e8f92556c236b42b4d41d0d426cb09160fa300e63043'
if hashlib.sha256(OLD.read_bytes()).hexdigest() != SHA:
    raise ValueError('Different contrast operation')
spec = importlib.util.spec_from_file_location('receiving', OLD)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
SIGNS = ('above', 'below', 'equal')
ENDS = (0, 1)


def read(left, right, sample, set_report=None):
    """Two local end stores and one test. No receipt list, layout or source line."""
    assert sample in (1, 2, 3)
    if left is None and right is None:
        return None, None, 'waiting'
    if left is not None and right is not None:
        return None, None, 'inhibited'
    if left is not None:
        end, amount = 0, left
    else:
        end, amount = 1, right
    if set_report is None:
        sign = old.contrast(sample, (1, amount))
    else:   # Examiner replaces just the reporting assignment.
        assert set_report in SIGNS
        sign = set_report
    return end, amount, sign


class Relay:
    def __init__(self, kind='carry'):
        assert kind in ('carry', 'permission', 'opening')
        self.kind = kind
        self.gates = set()
        self.cells = {}
        self.offers = set()

    @property
    def source(self):
        # Examiner and late rival view the actual emitting cells. No duplicate register.
        return {a: self.cells[a, a] for a in ENDS if (a, a) in self.cells}

    def receive(self, event):
        kind, a, b = event
        if kind == 'level':
            assert a in ENDS and b in (1, 3)
            assert self.cells.get((a, a), b) == b
            self.cells[a, a] = b
            return
        assert kind == 'gate' and a != b
        if (a, b) not in self.gates:
            self.gates.add((a, b))
            if self.kind == 'opening':
                for origin in ENDS:
                    if (origin, a) in self.cells:
                        self.offers.add((origin, a, b))

    def ready(self):
        """The examiner can schedule any enabled local transfer, including none yet."""
        for a, b in sorted(self.gates):
            for origin in ENDS:
                if self.kind == 'opening' and (origin, a, b) not in self.offers:
                    continue
                if (origin, a) in self.cells and (origin, b) not in self.cells:
                    yield origin, a, b

    def transfer(self, move):
        origin, a, b = move
        assert (a, b) in self.gates and (origin, b) not in self.cells
        assert self.kind != 'opening' or move in self.offers
        assert (origin, a) in self.cells
        sent = 'on' if self.kind == 'permission' else self.cells[origin, a]
        stored = self.accept(origin, b, sent)
        return sent, stored

    def accept(self, origin, b, signal):
        # No access to the preceding store. The rival alone can fetch the original.
        if self.kind == 'permission':
            assert signal == 'on'
            stored = self.cells[origin, origin] if b == 1 - origin else signal
        else:
            assert signal in (1, 3)
            stored = signal
        self.cells[origin, b] = stored
        return stored

    def sample(self, value, set_report=None):
        return read(self.cells.get((0, 1)), self.cells.get((1, 0)), value, set_report)

    def state(self):
        return (self.kind, tuple(sorted(self.gates)),
                tuple(sorted(self.cells.items())), tuple(sorted(self.offers)))


def late(gates, sources, sample):
    """A different recipient traces currently open links on every sample."""
    def crossing(start):
        pending = [start]
        seen = set()
        while pending:
            p = pending.pop()
            if p == 1 - start:
                return sources.get(start)
            if p not in seen:
                seen.add(p)
                pending.extend(b for a, b in gates if a == p)
        return None
    return read(crossing(0), crossing(1), sample)
