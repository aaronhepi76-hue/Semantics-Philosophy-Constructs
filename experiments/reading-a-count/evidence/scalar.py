"""Plan fixed contacts on a list of possible integers. Never sees a field."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter
from dataclasses import dataclass

from bench import exclude
from schedule import Contact, J


@dataclass
class Part:
    contacts: tuple
    outside: str
    repeats: int
    # Ordered counts of SJ and JC for each possible initial label.
    pairs: dict
    H: int

    def append(self, builder):
        """Defer SJ and JC accounting until their combined totals are fixed."""
        builder.items.extend(self.contacts)
        builder.count(self.outside, self.repeats)


class Designer:
    """Symbols here label alternatives for the designer, never a machine state."""
    def __init__(self, sites, labels, target):
        self.m = len(sites)-2
        self.target = target
        self.outside = exclude(sites, 'S'+target)
        self.z = {i:i for i in labels}
        self.h, self.c = Counter(), Counter()
        self.items = []
        self.w = 0

    def shift(self, amount):
        """Take enough subtractions, then add."""
        down = max(0, (-amount+self.m-1)//self.m)
        up = amount+self.m*down
        self.items.extend([Contact('S'+self.target)]*down)
        self.items.extend([Contact(self.target+'C')]*up)
        for i in self.z:
            self.z[i] += amount
            self.h[i] += down
            self.c[i] += up

    def test(self, host, lower=False, name=''):
        cue = self.outside if lower else 'S'
        self.items.extend((Contact(cue), Contact(host, self.target, name)))
        self.w += int(lower)
        yes = set()
        for i in self.z:
            if (self.z[i] <= 0) == lower:
                yes.add(i)
                if host == 'C':
                    self.z[i] += 1
                    self.c[i] += 1
                elif host == 'S':
                    self.z[i] -= self.m
                    self.h[i] += 1
                else:
                    assert host == ''
        return yes

    def layout(self, order, gaps):
        for i, gap in enumerate(gaps):
            a, b = order[i:i+2]
            distance = self.z[b] - self.z[a]
            assert distance > 0 and gap >= 0
            if gap == distance:
                continue
            # Translate the lower side to zero. Keep this common translation.
            self.shift(-self.z[a])
            down = max(0, (distance-gap+self.m-1)//self.m)
            for _ in range(gap-distance+self.m*down):
                self.test('C')
            for _ in range(down):
                self.test('S')
            assert self.z[b]-self.z[a] == gap
        assert [self.z[b]-self.z[a] for a,b in zip(order,order[1:])] == gaps

    def order(self, desired):
        now = sorted(self.z, key=self.z.get)
        for pos, label in enumerate(desired):
            k = now.index(label)
            while k > pos:
                gaps = [self.m+1]*(len(now)-1)
                gaps[k-1] = 1
                self.layout(now, gaps)
                self.shift(-self.z[now[k-1]])
                self.test('S')
                now[k], now[k-1] = now[k-1], now[k]
                assert all(self.z[a] < self.z[b] for a,b in zip(now,now[1:]))
                k -= 1
        assert now == desired

    def read(self, bits, lower, name):
        # With an upper tail, keep its representative at the far right.
        order = sorted(self.z, key=lambda k:bits[k] ^ lower)
        self.order(order)
        left = [self.z[i] for i in order if bits[i] == lower]
        self.shift(-max(left) if left else 1-self.z[order[0]])
        got = self.test('', lower, name)
        assert got == {i for i in bits if bits[i]}

    def finish(self, end):
        order = sorted(self.z, key=end.get)
        self.order(order)
        self.layout(order, [end[b]-end[a] for a,b in zip(order,order[1:])])
        self.shift(end[order[0]] - self.z[order[0]])
        assert self.z == end

    def pad(self, threshold, changes):
        if changes == 0:
            return
        before = self.z.copy()
        self.shift(-threshold)
        for _ in range(abs(changes)):
            if changes < 0:
                self.test('S', True)
                for _ in range(self.m):
                    self.test('C', True)
            else:
                for _ in range(self.m):
                    self.test('C')
                self.test('S')
        self.shift(threshold)
        assert before == self.z


def compile_part(sites, end, bits=None, extra=None, tail=False, name='read', target=J):
    """Given f, optional answer bits and e, return a fixed plan and gain counts."""
    assert target in sites[1:-1] and len(sites) >= 4
    labels = sorted(end)
    assert labels and all(type(t) is int for t in labels + list(end.values()))
    if extra is None:
        extra = dict.fromkeys(labels, 0)
    assert end.keys() == extra.keys()
    if tail:
        assert all(end[i]==i for i in labels)
    main = Designer(sites, labels, target)
    if bits is not None:
        assert bits.keys() == end.keys() and set(bits.values()) <= {0,1}
        main.read(bits, bool(tail and bits[labels[-1]] == 0), name)
    main.finish(end)
    padding = Designer(sites, labels, target)
    adjust = {i:extra[i]-main.h[i] for i in labels}
    for a,b in zip(labels,labels[1:]):
        padding.pad(a, adjust[b]-adjust[a])
    pairs = {i:(main.h[i]+padding.h[i],main.c[i]+padding.c[i]) for i in labels}
    H = pairs[labels[0]][0] - extra[labels[0]]
    for i,(sj,jc) in pairs.items():
        assert sj==H+extra[i] and jc==main.m*sj+end[i]-i
    return Part(tuple(padding.items+main.items),main.outside,main.w+padding.w,pairs,H)
