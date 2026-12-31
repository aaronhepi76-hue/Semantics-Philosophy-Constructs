"""The common field law. Only the initial strengths, contacts and geometry are new."""
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from field import State, scale, drive, step


def bits(*positions):
    value = 0
    for i in positions:
        value |= 1 << i
    return value


def link(role, e):
    return f"{role}{e[0]}-{e[1]}"


def colour(i, red):
    return "r" if red >> i & 1 else "b"


def round_limit(n):
    return ((n if n % 2 else n // 2) - 1) // 2


class Ring:
    """S and X supply the only film-sensitive external contacts."""
    def __init__(self, n):
        assert n >= 7
        self.n = n
        self.E = tuple((i, (i + s) % n) for i in range(n) for s in (-1, 1))
        self.near = {e: ((e[0], (2*e[0] - e[1]) % n),
                         ((2*e[1] - e[0]) % n, e[1])) for e in self.E}
        self.S = tuple(f"S{i}{c}" for i in range(n) for c in "rb")
        self.X = tuple(f"X{i}" for i in range(n))
        self.B = tuple(link("B", e) for e in self.E)
        self.F = tuple(link("F", e) for e in self.E)
        self.D = tuple(link("D", e) + c for e in self.E for c in "rb")
        self.Y = tuple(f"Y{i}{c}" for i in range(n) for c in "rb")
        self.sites = self.S + self.X + self.B + self.F + self.D + self.Y + tuple("ghatL")
        self.index = {name: i for i, name in enumerate(self.sites)}
        self.N = N = len(self.index)
        assert N == 13*n + 5
        self.d = N - 1
        self.unit = scale(N)
        self.rounds = round_limit(n)
        w = [[0] * N for _ in self.sites]

        def put(first, second, value):
            i, j = self.index[first], self.index[second]
            assert i != j and w[i][j] == w[j][i] == 0
            w[i][j] = w[j][i] = value

        for e in self.E:
            i, j = e
            b, f, y = (link(r, e) for r in "BFD")
            put(b, "a", 2)
            put(b, f"X{j}", -1)
            put(f, b, -2)
            for other in self.near[e]:
                put(f, link("B", other), 1)
            for c in "rb":
                put(b, f"S{i}{c}", -1)
                put(y + c, f"S{i}{c}", 1)
                put(y + c, b, -1)
                put(y + c, f"Y{j}{c}", 1)
        for row, label in zip(w[:-1], self.sites[:-1], strict=True):
            put(label, "L", -sum(row))
            assert not sum(row)
        self.mean = max(abs(q) for row in w for q in row) + self.rounds + 3
        self.initial = State(0, tuple(tuple((self.mean - q)*self.unit if i != j else 0
                                           for j, q in enumerate(row))
                                      for i, row in enumerate(w)))

    def contacts(self, A, X, red, rounds=None):
        """No correspondence, answer or intermediate result can enter this sequence."""
        assert 0 <= A < 1 << self.n and 0 <= X < 1 << self.n and 0 <= red and not red & ~A
        earlier = tuple(f"S{i}" + colour(i, red) for i in range(self.n) if A >> i & 1)
        later = tuple(f"X{i}" for i in range(self.n) if X >> i & 1)
        yield "early", ("g",) + earlier, ()
        yield "time", ("t",), ()
        yield "late", ("a",) + later, self.S
        yield "initial", ("g",), self.B
        for r in range(1, 1 + (self.rounds if rounds is None else rounds)):
            yield "force" + str(r), ("h",), self.F
            yield "block" + str(r), ("g",), self.B
        yield "clear", ("t",), ()
        yield "read", (), self.B + self.S
        yield "pass", (), self.D
        yield "receive", (), self.Y

    def enabled(self, state):
        return {name for j, name in enumerate(self.sites) if state.pulses >> j & 1}

    def weight(self, state, first, second):
        return Fraction(state.loads[self.index[first]][self.index[second]], self.unit)

    def amount(self, state, name):
        return Fraction(drive(state, self.index[name]), self.unit * self.d)

    def visit(self, state, high=(), allowed=(), *, law="share"):
        intensity = [-1] * self.N
        for v in allowed:
            intensity[self.index[v]] = 0
        for v in high:
            i = self.index[v]
            assert intensity[i] == -1
            intensity[i] = 1
        return step(state, intensity, law)

    def run(self, A, X, red, rounds=None, *, law="share"):
        state = self.initial
        for label, high, allowed in self.contacts(A, X, red, rounds):
            state = self.visit(state, high, allowed, law=law)
            yield label, state

    def tail(self, cut, *, clear=True):
        if clear:
            cut = self.visit(cut, ("t",))
        read = self.visit(cut, (), self.B + self.S)
        transfer = self.visit(read, (), self.D)
        receive = self.visit(transfer, (), self.Y)
        return read, transfer, receive
