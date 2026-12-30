"""Independent scalar reference and contact replays for the four-acts record."""
from collections import namedtuple as _four_tuple
from operator import index as _four_index


def _four_mix(z):
    z &= 0xffffffff
    z ^= z >> 16
    z = (z * 0x7feb352d) & 0xffffffff
    z ^= z >> 15
    z = (z * 0x846ca68b) & 0xffffffff
    return z ^ (z >> 16)


def _four_pack(bits):
    return sum(int(value) << bit for bit, value in enumerate(bits))


def _four_same(values):
    it = iter(values)
    first = next(it)
    return all(v == first for v in it)


def _four_counts(state):
    counts = [0, 0, 0, 0]
    for p, r in zip(state.p, state.r):
        counts[2*p + r] += 1
    return tuple(counts)


FourState = _four_tuple("FourState", "s p r")


class FourLife(_four_tuple("_FourLife", "start end act marks states incoming pulses d")):
    """For a traced life, states[t] and pulses[t] precede update t. Index 64 is final."""
    __slots__ = ()

    def inputs(self, i=0):
        if not self.incoming:
            raise ValueError("Site inputs require a traced life")
        return tuple(row[i] for row in self.incoming)

    def offer(self, left, right, i=0):
        return (left, right)[self.end.s[i] >> (self.d - 1)]


class FourReplay:
    """Scalar ring. Cached rule rows, marks and masks are pure functions of the case."""

    def __init__(self, k, n, d, family, seed=230237):
        self.k, self.n, self.d, self.family, self.seed = map(
            _four_index, (k, n, d, family, seed))
        if not 0 <= self.k < 2**64 or self.family not in (0, 1):
            raise ValueError("Expected an unsigned 64-bit case and family 0 or 1")
        if self.n not in (4, 8, 16, 32, 64) or self.d not in (2, 4, 8, 16):
            raise ValueError("Unsupported ring or store size")
        self.a = _four_mix((self.k & 0xffffffff) ^ self.seed)
        self.b = _four_mix((self.k >> 32) ^ self.a ^ 0x9e3779b9)
        self.q = 1 << self.d
        self._site = tuple((i & (self.q - 1)) if self.family == 0 else int(i == 0)
                           for i in range(self.n))
        self.blank = FourState((self.q - 1,) * self.n, (0,) * self.n, (0,) * self.n)
        self._rows = [None] * (4 * self.q)
        self._marks, self._masks, self._founders = {}, {}, {}

    def marks(self, g, parent="P"):
        if parent not in ("P", "Q"):
            raise ValueError("Founder history must be P or Q")
        key = (g, parent if g == 0 else None)
        if key not in self._marks:
            values = [1] + [_four_mix(self.b ^ (g * 0x85ebca6b) ^ (t * 0xc2b2ae35)) & 1
                            for t in range(1, 64)]
            if g == 0:
                values[16:18] = (1, 0) if parent == "P" else (0, 1)
            self._marks[key] = tuple(values)
        return self._marks[key]

    def birth(self, g, source, vary=False):
        """Reset ordinary stores and optionally apply the generation's common flips."""
        p, r = source.p, source.r
        if vary:
            if g not in self._masks:
                values = [_four_mix(self.b ^ 0xa511e9b3 ^ (g * 0x9e3779b9) ^ (i * 0x7f4a7c15))
                          for i in range(self.n)]
                self._masks[g] = (tuple(int((v & 63) == 0) for v in values),
                                  tuple(int(((v >> 6) & 63) == 0) for v in values))
            dp, dr = self._masks[g]
            p = tuple(x ^ y for x, y in zip(p, dp))
            r = tuple(x ^ y for x, y in zip(r, dr))
        return FourState(self.blank.s, p, r)

    def life(self, g, start=None, *, change=True, mode="ring", parent="P",
             trace=True, clamp=None, inputs=None, marks=None, offers=(0, 1)):
        """Use the supplied start as is, after any birth variation.

        clamp is a schedule such as another life.states. Only its p and r are
        imposed, immediately before each read. inputs maps site numbers to
        replacement sequences of 64 received pulses. No clamp follows update 63.
        """
        n, shift, mask = self.n, self.d - 1, self.q - 1
        if mode not in ("ring", "zero", "self"):
            raise ValueError("Expected ring, zero or self")
        s, p, r = self.blank if start is None else FourState(*map(tuple, start))
        if any(len(row) != n for row in (s, p, r)):
            raise ValueError("All state vectors must match the ring size")
        marks = self.marks(g, parent) if marks is None else tuple(marks)
        if len(marks) != 64 or any(x not in (0, 1) for x in marks):
            raise ValueError("Expected 64 binary marks")
        if clamp is not None and len(clamp) < 64:
            raise ValueError("A schedule must cover all 64 contacts")
        if inputs:
            for i, seq in inputs.items():
                if not 0 <= i < n or len(seq) != 64 or any(m not in (0, 1) for m in seq):
                    raise ValueError("Expected 64 binary inputs for each specified site")

        rows, site = self._rows, self._site
        states, incoming, pulses = [], [], []
        for t, x in enumerate(marks):
            if clamp is not None:
                p, r = tuple(clamp[t].p), tuple(clamp[t].r)
            if t == 0:
                initial = FourState(s, p, r)
            out = tuple(value >> shift for value in s)
            if mode == "ring":
                received = [out[(i - 1 - p[i]) % n] for i in range(n)]
            elif mode == "self":
                received = list(out)
            else:
                received = [0] * n
            if inputs:
                for i, seq in inputs.items():
                    received[i] = seq[t]
            if trace:
                states.append(FourState(s, p, r))
                pulses.append(out)
                incoming.append(tuple(received))

            new_s = [0] * n
            if change:
                new_p, new_r = list(p), list(r)
            for i, m in enumerate(received):
                index = 4 * s[i] + 2 * x + m
                row = rows[index]
                if row is None:
                    h = _four_mix(self.a ^ (index * 0x27d4eb2d))
                    row = (h & mask, int(((h >> 16) & 7) == 0), int(((h >> 19) & 7) == 0))
                    rows[index] = row
                value, dp, dr = row
                if s[i] == mask and x == m == 1:
                    value ^= site[i]
                new_s[i] = value ^ (r[i] & m)
                if change:
                    new_p[i] ^= dp
                    new_r[i] ^= dr
            s = tuple(new_s)
            if change:
                p, r = tuple(new_p), tuple(new_r)

        final = FourState(s, p, r)
        if trace:
            states.append(final)
            pulses.append(tuple(value >> shift for value in s))
        return FourLife(initial, final, offers[s[0] >> shift], marks, tuple(states),
                        tuple(incoming), tuple(pulses), self.d)

    def founders(self, mode="ring", change=True, trace=True):
        key = (mode, change, trace)
        if key not in self._founders:
            self._founders[key] = tuple(self.life(0, mode=mode, change=change, parent=h,
                                                  trace=trace) for h in ("P", "Q"))
        return self._founders[key]

    def cross(self, parents):
        """PP, PQ, QP, QQ before variation. The first letter supplies connections."""
        return tuple(FourState(self.blank.s, a.end.p, b.end.r)
                     for a in parents for b in parents)

    def path(self, condition, age=64, *, parents=None, reset=False, trace_ages=()):
        """Yield all generations through age. reset erases both maps at every birth."""
        if condition not in range(4) or age < 1:
            raise ValueError("Expected condition 0..3 and positive age")
        if parents is None:
            parents = self.founders()
        sources = self.cross(parents)
        for g in range(1, age + 1):
            lives = tuple(self.life(g, self.birth(g, self.blank if reset else source,
                                                  vary=bool(condition & 2)),
                                    change=bool(condition & 1), trace=g in trace_ages)
                          for source in sources)
            yield lives
            sources = tuple(life.end for life in lives)

    def lines(self, condition, age, *, parents=None, reset=False, trace=True):
        """Replay every generation, returning only the four lives at age."""
        for lives in self.path(condition, age, parents=parents, reset=reset,
                               trace_ages=(age,) if trace else ()):
            pass
        return lives

    def founder_word(self):
        u, v = self.founders("zero")
        f, h = self.founders(change=False)
        a, b = self.founders()
        p, q = a.end, b.end
        return _four_pack([
            u.act, v.act, f.act, h.act, a.act, b.act,
            u.end.s == v.end.s, p.p != q.p, p.r != q.r,
            p.p[0] != q.p[0], p.r[0] != q.r[0],
            sum(p.p) == sum(q.p), sum(p.r) == sum(q.r),
            p.s == q.s, _four_counts(p) == _four_counts(q), f.end.s == h.end.s,
            _four_same(_four_counts(x) for x in self.cross((a, b))),
            u.end.p == v.end.p and u.end.r == v.end.r,
        ])

    @staticmethod
    def word(lines):
        """Encode one generation from four traced lives."""
        if len(lines) != 4 or any(not life.pulses for life in lines):
            raise ValueError("A generation word requires four traced lives")
        return _four_pack([
            *(life.act for life in lines),
            _four_same(life.pulses for life in lines),
            _four_same(life.end.s for life in lines),
            _four_same(life.end.p for life in lines),
            _four_same(life.end.r for life in lines),
            _four_same((life.start.p[0], life.start.r[0]) for life in lines),
            not _four_same(life.inputs() for life in lines),
        ])


def reference(k, n, d, family, seed=230237):
    """Four rows in condition order. Columns are founders and ages 1, 4, 16, 64."""
    sim = FourReplay(k, n, d, family, seed)
    initial = sim.founder_word()
    ages = (1, 4, 16, 64)
    result = []
    for condition in range(4):
        row = [initial]
        for g, lives in enumerate(sim.path(condition, trace_ages=ages), 1):
            if g in ages:
                row.append(sim.word(lives))
        result.append(row)
    return result
