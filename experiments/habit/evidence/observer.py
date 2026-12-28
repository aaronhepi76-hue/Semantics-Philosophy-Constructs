"""A bounded process for relating five marks to a sixth.

It has no way of reading the contact apparatus, filenames or the examiner's
records. The channels are just five positions. An unseen result remains open.
"""
from dataclasses import dataclass
from itertools import combinations, product

BITS = (0, 1)
SLOTS = tuple(range(5))


def number(bits):
    n = 0
    for b in bits:
        n = 2 * n + b
    return n


def fillings(record):
    assert len(record) == 5
    assert all(v in (0, 1, None) for v in record)
    return product(*(BITS if b is None else (b,) for b in record))


@dataclass(frozen=True)
class Form:
    """Two binary tables on pairs plus one unpaired place, or no compression."""
    left: tuple = ()
    right: tuple = ()
    last: int = -1
    p: int = 0
    q: int = 0

    def row(self, values):
        if self.last == -1:
            return number(values)
        def apply(pair, mask):
            i, j = pair
            return (mask >> (2 * values[i] + values[j])) & 1
        return number((apply(self.left, self.p), apply(self.right, self.q), values[self.last]))

    def name(self):
        if self.last < 0:
            return 'unrestricted'
        def label(pair, mask):
            return ''.join(map(str, pair)) + '/' + ''.join(str((mask >> i) & 1) for i in range(4))
        return f'{label(self.left, self.p)} {label(self.right, self.q)} {self.last}'


def forms():
    # Relabelling either pair's answer 0 <-> 1 and the subsequent table
    # changes no predictions. Use the representative with answer 0 on 00.
    for last in SLOTS:
        available = [i for i in SLOTS if i != last]
        for partner in available[1:]:
            left = available[0], partner
            right = tuple(i for i in available if i not in left)
            for p, q in product(range(0, 16, 2), repeat=2):
                yield Form(left, right, last, p, q)


@dataclass(frozen=True)
class Account:
    """An unanswered position stands for BOTH possible entries, never a default."""
    form: Form
    table: tuple

    def expect(self, record):
        answer = self.table[self.form.row(record)]
        return BITS if answer is None else (answer,)

    def enter(self, record, result):
        assert result in BITS
        i = self.form.row(record)
        if self.table[i] == result:
            return self
        if self.table[i] is not None:
            return None
        return Account(self.form, self.table[:i] + (result,) + self.table[i+1:])

    def name(self):
        return self.form.name() + ' ' + ''.join('?' if x is None else str(x) for x in self.table)


@dataclass(frozen=True)
class Practice:
    """Earlier use. There is no score, preference or tie breaking."""
    accounts: tuple

    @classmethod
    def start(cls, unrestricted=False):
        if unrestricted:
            return cls((Account(Form(), (None,) * 32),))
        return cls(tuple(Account(f, (None,) * 8) for f in forms()))

    def before(self, marks):
        return frozenset(y for x in fillings(marks) for c in self.accounts for y in c.expect(x))

    def given(self, marks, movement):
        assert None not in marks and len(marks) == 5
        kept = (a.enter(marks, movement) for a in self.accounts)
        return Practice(tuple(a for a in kept if a is not None))

    def consider(self, marks, movement):
        """Keep each possible completion paired with its own consistent account."""
        ways = []
        for possible in fillings(marks):
            for a in self.accounts:
                after = a.enter(possible, movement)
                if after is not None:
                    ways.append((possible, after))
        return Enquiry(tuple(marks), tuple(ways))


@dataclass(frozen=True)
class Question:
    read: int = -1
    set_to: tuple = ()

    def replies(self, marks, account):
        if self.read >= 0:
            assert not self.set_to
            return (marks[self.read],)
        values = list(marks)
        for slot, bit in self.set_to:
            values[slot] = bit
        return account.expect(values)


@dataclass(frozen=True)
class Enquiry:
    marks: tuple
    ways: tuple

    def answers(self, question):
        return frozenset(y for x, a in self.ways for y in question.replies(x, a))

    def receive(self, index, value):
        assert value in BITS and self.marks[index] is None
        marks = list(self.marks)
        marks[index] = value
        return Enquiry(tuple(marks), tuple((x, a) for x, a in self.ways if x[index] == value))

    def requests(self, question, available):
        """Report every single accessible mark that settles this open question either way."""
        if len(self.answers(question)) != 2:
            return ()
        return tuple(i for i in sorted(available) if self.marks[i] is None and
                     all(len(self.receive(i, v).answers(question)) == 1 for v in BITS))

    def record(self, question):
        return [dict(earlier=list(x), rule=a.name(), allows=list(question.replies(x, a)))
                for x, a in self.ways]
