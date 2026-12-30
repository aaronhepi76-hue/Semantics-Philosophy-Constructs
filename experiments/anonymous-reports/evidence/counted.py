"""Two signal kinds and anonymous reports in disjoint pairs.

Each kind has m copies of each bit. An eligible pair is formed outside
this component. No complete assignment is listed. Indices start at zero.
Bit i in a mask permits option i.
"""


class Counted:
    def __init__(self, signals):
        self.kind = tuple(map(int, signals))
        n = len(self.kind)
        self.m = n // 4
        if (not self.m or n % 4 or self.kind.count(0) != 2*self.m
                or self.kind.count(1) != 2*self.m):
            raise ValueError("expected two balanced kinds and even counts")
        self.remaining = [self.m] * 4  # X0, X1, Y0, Y1
        self.total = [0, 0]
        self.contacts = {}
        self.used_places = set()
        self.bits = []
        self.conflict = False
        self.origins = ()
        self.enabled = (3,) * n
        self.installed = []
        self.copies = []

    def add(self, i, j, v):
        if not (0 <= i < j < len(self.kind)) or v not in (0, 1):
            raise ValueError("two distinct earlier places and one bit required")
        if (i, j) not in self.contacts and self.used_places.intersection((i, j)):
            raise ValueError("this receiver requires identical or disjoint pairs")
        self.used_places.update((i, j))
        group = self.contacts.setdefault((i, j), [])
        k = len(self.bits)
        self.bits.append(v)
        group.append(k)
        self.total[v] += 1
        self.installed.append(None)
        if self.kind[i] == self.kind[j]:
            self.remaining[2*self.kind[i] + v] -= 1
        elif len(group) == 2 and self.bits[group[0]] == v:
            self.remaining[v] -= 1
            self.remaining[2 + v] -= 1
        if (self.conflict or len(group) > 2 or self.total[v] > 2*self.m
                or min(self.remaining) < 0):
            self.conflict = True
            self.enabled = (0,) * len(self.kind)
            self.origins = (0,) * (k + 1)
            self.installed[:] = [None] * (k + 1)
            return
        self._refresh()

    def _can_use(self, here, there, v, other):
        # Called on mixed pairs without a double equal return.
        return (self.remaining[2*self.kind[here] + v] > 0 and
                (other is None or self.remaining[2*self.kind[there] + other] > 0))

    def _refresh(self):
        possible = [0] * len(self.bits)
        values = [0] * len(self.kind)
        for (i, j), group in self.contacts.items():
            first = self.bits[group[0]]
            second = self.bits[group[1]] if len(group) == 2 else None
            for pos, r in enumerate(group):
                v, other = (first, second) if pos == 0 else (second, first)
                if self.kind[i] == self.kind[j] or first == second:
                    possible[r] = (1 << i) | (1 << j)
                else:
                    if self._can_use(i, j, v, other):
                        possible[r] |= 1 << i
                    if self._can_use(j, i, v, other):
                        possible[r] |= 1 << j
                assert possible[r]
                if possible[r].bit_count() == 1 and self.installed[r] is None:
                    location = possible[r].bit_length() - 1
                    self.installed[r] = location
                    self.copies.append((len(self.bits) - 1, r, location))
                if self.installed[r] is not None:
                    assert possible[r] == 1 << self.installed[r]
                if possible[r] >> i & 1:
                    values[i] |= 1 << v
                if possible[r] >> j & 1:
                    values[j] |= 1 << v
            if second is None:
                # An opposite bit at a silent partner amounts to adding it
                # there and requiring the actual receipt at the other place.
                v = 1 - first
                if self.total[v] < 2*self.m:
                    for here, there in ((i, j), (j, i)):
                        if (possible[group[0]] >> there & 1 and
                                self.remaining[2*self.kind[here] + v]):
                            values[here] |= 1 << v
        for i, g in enumerate(self.kind):
            if i not in self.used_places:
                for v in (0, 1):
                    if self.remaining[2*g + v] and self.total[v] < 2*self.m:
                        values[i] |= 1 << v
        assert all(values)
        self.origins = tuple(possible)
        self.enabled = tuple(values)

    def result(self):
        return None if self.conflict else (self.origins, self.enabled)

    def admit(self, i, bit):
        return bool(self.enabled[i] & (1 << bit))
