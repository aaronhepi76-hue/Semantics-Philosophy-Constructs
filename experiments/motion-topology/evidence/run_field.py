"""Contact schedule and examiner interventions on the actual symmetric loads."""
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from field import State, step, drive


def temporary(board, state, terms, sign):
    # Each (input, receiving site, change to offset) changes two symmetric
    # entries and balances both rows at the never stimulated site.
    if not terms:
        return state
    rows = list(state.loads)
    changed = {}
    z = board.index['silent',]

    def shift(i, j, amount):
        if i not in changed:
            changed[i] = list(rows[i])
        changed[i][j] += amount
        assert changed[i][j] >= 0

    for x, y, h in terms:
        i, j = board.index[x], board.index[y]
        assert len({i, j, z}) == 3
        delta = sign * h * board.unit
        shift(i, j, -delta)
        shift(j, i, -delta)
        for k in (i, j):
            shift(k, z, delta)
            shift(z, k, delta)
    for i, row in changed.items():
        if i != z:
            assert sum(row) == sum(rows[i])
        rows[i] = tuple(row)
    return State(state.pulses, tuple(rows))


class Run:
    def __init__(self, board):
        self.b = board
        self.state = board.initial
        self.ever = set()
        self.ticks = 0
        self.arrived = {}
        self.delivery = set()
        self.answer = set()

    def continue_from_here(self):
        # State and board are read-only after construction. Copy the log.
        from copy import copy
        r = copy(self)
        r.ever = self.ever.copy()
        r.arrived = self.arrived.copy()
        return r

    def visit(self, high=(), allow=(), terms=(), monitor=None):
        b = self.b
        contacts = [-1]*b.n
        for x in high:
            contacts[b.index[x]] = 1
        for x in allow:
            assert contacts[b.index[x]] == -1
            contacts[b.index[x]] = 0
        before = temporary(b, self.state, terms, 1)
        if monitor is not None:
            measurement = Fraction(drive(before, b.index[monitor]), (b.n-1)*b.unit)
            assert contacts[b.index[monitor]] == 0
        self.state = temporary(b, step(before, contacts), terms, -1)
        active = {x for x in allow if self.state.pulses >> b.index[x] & 1}
        self.ever.update(active)
        self.ever.update(high)
        self.ticks += 1
        if monitor is not None:
            assert (measurement > 0) == (monitor in active)
            return active, str(measurement)
        return active

    def recall(self, inputs, bias='bias'):
        self.visit([('alone',)])
        expected = self.ever.intersection(inputs)
        returned = self.visit([(bias,)], inputs)
        assert returned == expected

    def form(self, red, blue, late, *, operations=None, cut=lambda q: False,
             remove_singletons=False, divert=()):
        b = self.b
        assert not set(red).intersection(blue)
        self.visit([('helper',)] + [('S', x, 'r') for x in red] +
                   [('S', x, 'b') for x in blue])
        self.visit([('helper',)] + [('X', j) for j in late])
        self.recall(b.group['S',] + b.group['X',])
        self.visit([('helper',)], b.group['B', 0])
        for r in range(1, b.rounds + 1):
            old = b.group['B', r-1]
            singles = b.group['F', r]
            turns = b.group['G', r]
            relays = [q for q in b.group['Q', r] if not cut(q)]
            self.recall(old)
            self.visit([('helper',)], singles + turns)
            for op in range(1, (len(b.V) if operations is None else operations) + 1):
                side = b.L if op % 2 else b.E
                incoming = ([g for g in turns if g[2] in side] +
                            [q for q in relays if q[4] not in side])
                self.recall(incoming, 'late' if op % 2 else 'early')
                allowed = [q for q in relays if q[4] in side]
                earlier = self.ever.intersection(allowed)
                fired = self.visit([('helper',)], allowed)
                assert earlier <= fired
                for q in fired:
                    self.arrived.setdefault(q, op)
            self.recall(old + singles + relays)
            edits = list(divert)
            if remove_singletons:
                edits.extend((f, link, -1) for link in b.group['B', r]
                             for f in b.terms[link])
            self.visit([('helper',)], b.group['B', r], edits)
        return self

    def read(self, *, omit=None, silent=None, watch=None, delivery_helper="helper", receiver_helper=None):
        b = self.b
        self.recall(b.group['B', b.rounds] + b.group['S',])
        self.size = self.count()
        terms = () if omit is None else [(('B', b.rounds, omit[1]), omit, 1)]
        recipients = [d for d in b.group['D',] if silent != d]
        self.delivery, self.delivery_drive = self.visit(
            [(delivery_helper,)], recipients, terms, watch if watch in recipients else recipients[0])
        self.delivery_size = self.count()
        self.answer, self.answer_drive = self.visit(
            [(receiver_helper,)] if receiver_helper else (), b.group['Y',],
            monitor=('Y', watch[1][1], watch[2]) if watch else b.group['Y',][0])
        if watch not in recipients:
            self.delivery_drive = None
        if not watch:
            self.answer_drive = None
        return self

    def count(self):
        return self.state.pulses.bit_count()

    def blocks(self, r):
        return {k[2] for k in self.b.group['B', r] if k in self.ever}
