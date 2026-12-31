"""Recompute exact drive signs from membership in past pulse groups."""
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_field import Run


class Groups(Run):
    def __init__(self, board):
        super().__init__(board)
        self.membership = [0] * board.n
        self.history = []
        self.weights = [[] for _ in range(board.n)]
        self.checked = 0
        self.shared = 0
        for (i, j), value in board.offset.items():
            self.weights[i].append((j, value))
            self.weights[j].append((i, value))

    def continue_from_here(self):
        child = super().continue_from_here()
        child.membership = self.membership.copy()
        child.history = self.history.copy()
        return child

    def count(self):
        return len(self.history[-1])

    def visit(self, high=(), allow=(), terms=(), monitor=None):
        b = self.b
        d = b.n-1
        lookup = b.index
        prev = self.history[-1] if self.history else set()
        older = self.membership
        common = 0
        for j in prev:
            common |= older[j]
        incoming = len(prev)
        members = {lookup[x] for x in high}
        extra = {}
        for source, target, amount in terms:
            # The source and the balancing site are both quiet on response.
            assert source not in high and source not in allow
            j = lookup[target]
            if lookup[source] in prev:
                extra[j] = extra.get(j, 0) + amount
        active = set()
        from_t = incoming == 1 and lookup['alone',] in prev
        for x in allow:
            i = lookup[x]
            assert i not in prev and i not in members
            self.checked += 1
            base = 0 if from_t else sum(w for j, w in self.weights[i] if j in prev)
            value = d*(base + extra.get(i, 0)) + incoming*older[i].bit_count()
            both = common & older[i]
            if both:
                self.shared += 1
                value = Fraction(value)
                while both:
                    bit = both & -both
                    group = self.history[bit.bit_length()-1]
                    value -= Fraction(d*len(group & prev), len(group)-1)
                    both -= bit
            if value > 0:
                members.add(i)
                active.add(x)
            if x == monitor:
                measurement = str(Fraction(value, d))
        if len(members) >= 2:
            bit = 1 << self.ticks
            for i in members:
                older[i] |= bit
        self.history.append(members)
        self.ever.update(high)
        self.ever.update(active)
        self.ticks += 1
        if monitor is not None:
            return active, measurement
        return active


class Record(Run):
    """Keep the raw array at the end and every pulse group for comparison."""
    def __init__(self, board):
        super().__init__(board)
        self.history = []

    def visit(self, *args, **kwargs):
        result = super().visit(*args, **kwargs)
        self.history.append({i for i in range(self.b.n) if self.state.pulses >> i & 1})
        return result


def check(dense, sparse):
    assert dense.history == sparse.history
    assert dense.answer == sparse.answer and dense.delivery == sparse.delivery
    assert dense.answer_drive == sparse.answer_drive
    assert dense.delivery_drive == sparse.delivery_drive
    b = dense.b
    loads = [list(row) for row in b.initial.loads]
    for group in sparse.history:
        if len(group) < 2:
            continue
        for i in group:
            for j in group - {i}:
                loads[i][j] += b.unit // (len(group)-1)
    assert tuple(map(tuple, loads)) == dense.state.loads
    return {'visits': dense.ticks, 'entries': b.n**2,
            'checks': sparse.checked, 'shared': sparse.shared}
